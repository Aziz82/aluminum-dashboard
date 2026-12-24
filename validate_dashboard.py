#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""validate_dashboard.py — pre-publish gate for the Web_v3 dashboard (snake_case v3 contract).
Run AFTER build_data_json.py, BEFORE git push. Non-zero exit = DO NOT PUBLISH.
    python3 validate_dashboard.py "$ENGDIR" "$SITE"
Asserts every must-have section is present and non-empty (the fatal class is a blank/
placeholder section on the executive dashboard) and enforces freshness (as_of == today).
Prior schema gates kept as *.bak."""
import json, os, sys
ENGDIR = sys.argv[1] if len(sys.argv) > 1 else "."
SITE   = sys.argv[2] if len(sys.argv) > 2 else ENGDIR
SITE = os.path.abspath(SITE); ENGDIR = os.path.abspath(ENGDIR)
DATA   = os.path.join(SITE, "data.json")
INDEX  = os.path.join(SITE, "index.html")
if not os.path.exists(DATA):
    print("FATAL: %s not found — run build_data_json.py first." % DATA); sys.exit(2)
try:
    D = json.load(open(DATA, encoding="utf-8"))
except Exception as ex:
    print("FATAL: data.json is not valid JSON — %s" % ex); sys.exit(1)
f, warns = [], []
def ne(x): return isinstance(x, list) and len(x) > 0
brief=D.get('brief') or {}; lme=D.get('lme') or {}; ew=D.get('elliott_wave') or {}
outl=D.get('outlook') or {}; meta=D.get('meta') or {}
if not brief.get('headline'): f.append("brief.headline empty (hero brief)")
if not ne(brief.get('bullets')): f.append("brief.bullets empty")
if not ne(D.get('kpis')): f.append("kpis empty")
if not ne((lme.get('series') or {}).get('price')): f.append("lme.series.price empty (price chart)")
if not ne(lme.get('benchmarks')): f.append("lme.benchmarks empty")
if not ne((D.get('base_metals') or {}).get('board')): f.append("base_metals.board empty")
if not ne((D.get('premiums') or {}).get('regional')): f.append("premiums.regional empty")
fwd = D.get('forward') or {}
if not ne(fwd.get('cone')): f.append("forward.cone empty (probability range)")
if not ne(fwd.get('history')): f.append("forward.history empty (price chart)")
if not ne(fwd.get('drivers')): f.append("forward.drivers empty (condition diagnostics)")
if not (fwd.get('backtest') or {}).get('verdict'):
    f.append("forward.backtest.verdict missing — the measured-evidence disclosure must always publish")
if not ne((D.get('news') or {}).get('headlines')) and not ne((D.get('peers') or {}).get('earnings')):
    f.append("news AND peers both empty")
if not (ne(outl.get('catalysts')) or ne(outl.get('risks')) or ne(outl.get('consensus'))):
    f.append("outlook empty")
if not ne((D.get('sources') or {}).get('references')): f.append("sources.references empty")
# type sanity
for k in ['kpis']:
    if k in D and not isinstance(D[k], list): f.append("%s must be a LIST" % k)
# freshness
exp = os.environ.get("EXPECT_DATE"); gen = meta.get("as_of")
if exp and gen != exp: f.append("meta.as_of %r != expected %r (stale — refresh did not update)" % (gen, exp))
elif not gen: warns.append("meta.as_of empty — cannot verify freshness")
# shell sanity
if os.path.exists(INDEX):
    html = open(INDEX, encoding="utf-8", errors="ignore").read()
    if 'id="root"' not in html and 'id="embedded-data"' not in html:
        warns.append('index.html has neither id="root" (legacy SPA) nor id="embedded-data" (v4 portal shell) — wrong shell?')
else:
    warns.append("index.html not in SITE dir (shell committed once; ok if only data.json republished)")
print("── Contract (Web_v3, non-empty critical sections)")
if f:
    for x in f: print("  ✗ " + x)
else:
    print("  ✓ all critical sections present and non-empty")
for w in warns: print("  ! WARN: " + w)

# ─────────────────────────────────────────────────────────────────────────────
# LAYER 2 — ASSET / MODULE GRAPH (added 2026-07-26)
# The site is a Vite ESM React SPA. Charts and the hero canvas are LAZY chunks.
# A mixed deploy (entry from one build, chunks from another) leaves a chunk
# importing an entry hash that does not exist -> the dynamic import 404s -> every
# chart silently fails to mount while the text/tables still render. That happened
# on 2026-07-25 (EChart/HeroCanvas imported a missing index-DJLtjH6T.js) and the
# data-contract check above could not see it. This layer closes that hole by
# resolving the whole static graph on disk BEFORE publishing.
# It only runs when SITE mirrors the deploy (i.e. SITE/assets exists).
# ─────────────────────────────────────────────────────────────────────────────
import re
g_fail, g_warn, g_ok = [], [], []
ASSETS = os.path.join(SITE, "assets")
SELF_CONTAINED = not os.path.isdir(ASSETS)
if SELF_CONTAINED:
    # v4 portal (2026-07-31): the frontend is ONE self-contained index.html — no assets/.
    # The failure mode is no longer a mixed chunk graph; it is (a) a shell that secretly
    # references local files that are not deployed, (b) a broken embedded-data fallback,
    # or (c) a shell not wired to fetch data.json (daily refresh would go dark).
    if not os.path.exists(INDEX):
        g_fail.append("SITE/index.html missing — v4 shell must be mirrored in SITE")
    else:
        html = open(INDEX, encoding="utf-8", errors="ignore").read()
        locrefs = re.findall(r'(?:src|href)\s*=\s*["\'](?!https?:|#|data:)([^"\']+)["\']', html)
        # ignore JS template-literal placeholders inside the inline app script
        # (e.g. href="${esc(p.url)}") — they are runtime strings, not static file refs
        locrefs = [r for r in locrefs if r not in ("data.json",) and '${' not in r]
        if locrefs:
            g_fail.append("v4 shell references undeployed local files: %s" % sorted(set(locrefs))[:5])
        else:
            g_ok.append("shell is self-contained (no local file references)")
        m = re.search(r'<script id="embedded-data" type="application/json">(.*?)</script>', html, re.S)
        if not m:
            g_fail.append("v4 shell missing embedded-data block (offline/CDN-lag fallback)")
        else:
            try:
                emb = json.loads(m.group(1).replace('<\\/script>', '</script>'))
                g_ok.append("embedded-data parses (fallback as_of %s)" % (emb.get('meta', {}).get('as_of')))
            except Exception as ex:
                g_fail.append("embedded-data does not parse: %s" % ex)
        if not re.search(r"""fetch\(\s*['"]data\.json(?:\?[^'"]*)?['"]""", html):
            g_fail.append("v4 shell does not fetch data.json — daily data refresh would never appear")
        else:
            g_ok.append("shell fetches data.json (daily refresh wired)")
elif not os.path.exists(INDEX):
    g_warn.append("SITE/index.html missing — cannot verify shell->asset references.")
else:
    html = open(INDEX, encoding="utf-8", errors="ignore").read()
    refs = set(re.findall(r'(?:src|href)\s*=\s*["\'](?:\./)?(assets/[A-Za-z0-9._-]+\.(?:js|css))["\']', html))
    if not refs:
        g_fail.append("index.html references no assets/*.js — wrong or empty shell")
    for r in sorted(refs):
        (g_ok if os.path.isfile(os.path.join(SITE, r)) else g_fail).append(
            "shell -> %s" % r if os.path.isfile(os.path.join(SITE, r))
            else "shell -> %s MISSING (stale index.html vs deployed assets)" % r)
    entries = {os.path.basename(r) for r in refs if r.endswith(".js")}
    jsfiles = sorted(x for x in os.listdir(ASSETS) if x.endswith(".js"))
    for jf in jsfiles:
        src = open(os.path.join(ASSETS, jf), encoding="utf-8", errors="ignore").read()
        deps = set(re.findall(r'["\']\./([A-Za-z0-9._-]+\.js)["\']', src))
        for d in sorted(deps):
            if os.path.isfile(os.path.join(ASSETS, d)):
                g_ok.append("%s -> %s" % (jf, d))
            else:
                g_fail.append("%s -> %s MISSING (orphan chunk from a different build "
                              "— its dynamic import will 404 and the charts will not render)" % (jf, d))
    # orphan detection: a chunk nobody imports and the shell does not load
    imported = set()
    for jf in jsfiles:
        src = open(os.path.join(ASSETS, jf), encoding="utf-8", errors="ignore").read()
        imported |= set(re.findall(r'["\']\./([A-Za-z0-9._-]+\.js)["\']', src))
    for jf in jsfiles:
        if jf not in entries and jf not in imported:
            g_warn.append("%s is never imported by the shell or any chunk — dead file "
                          "(likely left over from a previous build)" % jf)
    # duplicate-React guard. Two React copies in one bundle render a BLANK page
    # ("TypeError: Cannot read properties of null (reading 'useRef')").
    # Signature = how many times React's client-internals key is DEFINED in a file.
    # Empirically calibrated 2026-07-26 against both bundles built that day:
    #   healthy entry = 3   |   duplicate-React entry = 4
    #   lazy chunks   = 0-1 (they reference the entry's single React)
    # Do NOT use React version strings for this — peer-dependency strings in the
    # three.js/drei chunk produce false positives (e.g. "19.2.0" in HeroCanvas).
    KEY = "__CLIENT_INTERNALS_DO_NOT_USE_OR_WARN_USERS_THEY_CANNOT_UPGRADE"
    for jf in jsfiles:
        src = open(os.path.join(ASSETS, jf), encoding="utf-8", errors="ignore").read()
        n = src.count(KEY)
        if n > 3:
            g_fail.append("%s defines React client-internals %d times (healthy = 3) — a "
                          "DUPLICATE REACT copy is bundled; the page will render blank" % (jf, n))

print("── Layer 2 — %s" % ("self-contained v4 shell" if SELF_CONTAINED else "asset / module graph (Vite ESM chunks)"))
for x in g_ok: print("  ✓ " + x)
for x in g_fail: print("  ✗ " + x)
for x in g_warn: print("  ! WARN: " + x)
if not g_fail and not g_warn and g_ok:
    print("  ✓ graph complete and closed — every import resolves on disk")

f += g_fail

# ─────────────────────────────────────────────────────────────────────────────
# LAYER 3 — RENDER CONTRACT: template expectations vs actual data.json types
# (added 2026-09-13)
# WHY THIS EXISTS. Layers 1 and 2 check that sections are non-empty and that the
# shell is intact. Neither executes the page, so a FIELD-SHAPE mismatch between
# data.json and the renderer was invisible to both. On 2026-09-13 the "Alumina &
# Inputs" tab had been silently dead: alumina.notes is authored as a narrative
# STRING, the renderer called .map() on it, the section threw mid-render, and
# because the tab strip repaints BEFORE the main column, the tab highlight moved
# while the previous tab's content stayed on screen — so "Premiums" and "Alumina
# & Inputs" showed identical content and nothing anywhere reported an error.
# Both prior layers passed clean that day.
# WHAT THIS CHECKS. Every `D.<path>.map(` in the SHIPPED shell must resolve to a
# LIST in the freshly built data.json. A path guarded by a coercion helper (e.g.
# asList(D.x.y).map(...)) is deliberately NOT matched by the regex and needs no
# entry here — guarding a field is how you opt out of this check.
r_fail, r_ok, r_warn = [], [], []
import re as _re
_shell = INDEX if os.path.exists(INDEX) else None
if _shell:
    _html = open(_shell, encoding="utf-8", errors="ignore").read()
    # strip the embedded fallback JSON so data content can never be scanned as code
    _html = _re.sub(r'(<script[^>]*id="embedded-data"[^>]*>).*?(</script>)',
                    r'\1\2', _html, flags=_re.S)
    _paths = sorted(set(_re.findall(r'\bD\.([A-Za-z_][A-Za-z_0-9]*(?:\.[A-Za-z_][A-Za-z_0-9]*)*)\.map\(', _html)))
    for _p in _paths:
        _cur, _found = D, True
        for _part in _p.split('.'):
            if isinstance(_cur, dict) and _part in _cur:
                _cur = _cur[_part]
            else:
                _cur, _found = None, False
                break
        if not _found:
            r_fail.append("shell renders D.%s with .map() but data.json has no such path "
                          "— that tab will throw and show the PREVIOUS tab's content" % _p)
        elif not isinstance(_cur, list):
            r_fail.append("shell renders D.%s with .map() but data.json has type %s "
                          "— that tab will throw and show the PREVIOUS tab's content "
                          "(wrap it in asList() or fix the schema transform)"
                          % (_p, type(_cur).__name__))
    if _paths and not r_fail:
        r_ok.append("all %d .map() render paths resolve to lists in data.json" % len(_paths))
    if not _paths:
        r_warn.append("no D.<path>.map() calls found in the shell — regex may be stale, "
                      "this layer is not actually checking anything")
else:
    r_warn.append("index.html not in SITE dir — render contract not checked this run")

# Numeric-field contract: any key ending in _pct (or named 'value'/'price' on a
# board row) is formatted with arithmetic helpers in the shell. A STRING there does
# not throw — it silently renders "NaN%", which is why it survived unnoticed in the
# macro ticker and the whole Macro-tab Day column. Strings are rejected here.
_nan_fail = []
def _scan_numeric(node, path=""):
    if isinstance(node, dict):
        for k, v in node.items():
            p = path + "." + k
            if k.endswith("_pct") and isinstance(v, str):
                _nan_fail.append("%s is the string %r — the shell formats it numerically "
                                 "and will render 'NaN%%' (parse it in schema_v2)" % (p.lstrip("."), v[:24]))
            _scan_numeric(v, p)
    elif isinstance(node, list):
        for i, v in enumerate(node):
            _scan_numeric(v, "%s[%d]" % (path, i))
_scan_numeric(D)
r_fail += _nan_fail
if not _nan_fail:
    r_ok.append("all *_pct fields are numeric or null (no silent NaN%% renders)")

# Headless render sweep: actually EXECUTE every section builder against the real
# data.json and assert none throws and none emits the literal 'NaN'. The type rules
# above catch known-shaped mistakes; this catches the rest by running the code. Node
# is optional — if it is unavailable the sweep degrades to a warning rather than
# blocking the daily run. (2026-09-13)
_rt = os.path.join(ENGDIR, "render_test.js")
if os.path.exists(_rt):
    import subprocess, shutil
    if shutil.which("node"):
        try:
            _p = subprocess.run(["node", _rt, SITE], capture_output=True, text=True, timeout=120, cwd=ENGDIR)
            _o = (_p.stdout or "") + (_p.stderr or "")
            if _p.returncode != 0:
                for _ln in [l for l in _o.splitlines() if "FAIL" in l or "THREW" in l][:8]:
                    r_fail.append("render sweep: " + _ln.strip())
                if not any("render sweep" in x for x in r_fail):
                    r_fail.append("render sweep exited %d — a section failed to render" % _p.returncode)
            elif "IDENTICAL" in _o:
                r_fail.append("render sweep: two tabs produced identical output — a section is failing silently")
            else:
                _n = [l for l in _o.splitlines() if "NaN occurrences" in l]
                if _n:
                    for _ln in _n[:6]: r_fail.append("render sweep: " + _ln.strip())
                else:
                    r_ok.append("headless render sweep — all sections render, all distinct, zero NaN")
        except Exception as _ex:
            r_warn.append("render sweep could not run (%s) — type rules still applied" % _ex)
    else:
        r_warn.append("node not available — headless render sweep skipped, type rules still applied")
else:
    r_warn.append("render_test.js not found in ENGDIR — headless render sweep skipped")

print("── Layer 3 — render contract (template expectations vs data types)")
for x in r_ok: print("  ✓ " + x)
for x in r_fail: print("  ✗ " + x)
for x in r_warn: print("  ! WARN: " + x)

f += r_fail

# ─────────────────────────────────────────────────────────────────────────────
# LAYER 4 — CONTENT TRUTH GATE (added 2026-12-24)
# Every rule here corresponds to an error that was live on the public page.
# FAIL blocks the publish; WARN is printed and must be read by the daily run.
# Negative tests: team/eng_tests/test_gate.py.
import datetime as _dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    from schema_v2 import find_dates as _find_dates, event_date as _event_date
except Exception as _ex:
    print("FATAL: cannot import date helpers from schema_v2 — %s" % _ex); sys.exit(1)
c_fail, c_warn = [], {}
def W(kind, where): c_warn.setdefault(kind, []).append(where)
def N(v): return v if isinstance(v, (int, float)) and not isinstance(v, bool) else None
def near(a, b, tol=0.02): return a is not None and b is not None and abs(a - b) <= tol
def walk(node, path=""):
    if isinstance(node, dict):
        for k, v in node.items(): yield from walk(v, path + "." + k if path else k)
    elif isinstance(node, list):
        for i, v in enumerate(node): yield from walk(v, "%s[%d]" % (path, i))
    elif isinstance(node, str):
        yield path, node
def _load(name):
    try: return json.load(open(os.path.join(ENGDIR, name), encoding="utf-8"))
    except Exception as ex:
        c_fail.append("cannot read %s for cross-checks — %s" % (name, ex)); return {}
MD, PH = _load("market_data.json"), _load("price_history.json")
TODAY = _dt.date.fromisoformat(os.environ["TODAY_OVERRIDE"]) if os.environ.get("TODAY_OVERRIDE") \
        else _dt.datetime.now(_dt.timezone(_dt.timedelta(hours=3))).date()
try: ASOF = _dt.date.fromisoformat(str(meta.get("as_of"))[:10])
except ValueError:
    ASOF = TODAY; c_fail.append("meta.as_of %r is not an ISO date" % meta.get("as_of"))

kpis = D.get("kpis") or []
K = {}
for k in kpis:
    lab = (k.get("label") or "").lower()
    key = "fx" if "eur/usd" in lab else "spread" if "spread" in lab else "stock" if "stock" in lab \
          else "cash" if "cash" in lab else "m3" if "3-month" in lab else None
    if key: K[key] = k
for need in ("cash", "m3", "stock", "spread", "fx"):
    if need not in K: c_fail.append("kpis: the %s row is missing" % need)

# daily-move bounds
for r in (D.get("base_metals") or {}).get("board") or []:
    if N(r.get("day_pct")) is not None and abs(r["day_pct"]) > 12:
        c_fail.append("base_metals %s day_pct %s%% is outside +/-12%%" % (r.get("name"), r["day_pct"]))
for key, lim in (("cash", 12), ("m3", 12), ("fx", 4)):
    v = N(K.get(key, {}).get("change_pct"))
    if v is not None and abs(v) > lim: c_fail.append("kpi %s change_pct %s%% is outside +/-%d%%" % (key, v, lim))
for r in (D.get("macro") or {}).get("row") or []:
    lab, v = (r.get("label") or ""), N(r.get("day_pct"))
    if v is None: continue
    l = lab.lower()
    lim = 10 if re.search(r"yield|treasury", l) else 25 if re.search(r"brent|wti|crude|oil|gas|ttf|coal|power", l) \
          else 4 if re.search(r"dollar|dxy|eur|usd|cny|jpy", l) else 25
    if abs(v) > lim: c_fail.append("macro %s day_pct %s%% is outside +/-%d%%" % (lab, v, lim))
    if near(v, N(r.get("value")), 1e-6): c_fail.append("macro %s day_pct equals its own level (%s) — parsed the value, not the move" % (lab, v))

# FX units
fx = K.get("fx") or {}
if fx and (fx.get("unit") not in ("", None) or (fx.get("decimals") or 0) < 4):
    c_fail.append("kpi EUR/USD must have no unit and 4 decimals (got unit %r, decimals %r)" % (fx.get("unit"), fx.get("decimals")))
for key, unit in (("cash", "$/t"), ("m3", "$/t"), ("spread", "$/t"), ("stock", "t")):
    if key in K and K[key].get("unit") != unit: c_fail.append("kpi %s unit %r should be %r" % (key, K[key].get("unit"), unit))

# benchmark arithmetic against the engine inputs
B = {}
for b in MD.get("benchmark") or []:
    n = (b.get("name") or "").lower()
    B["fx" if "eur/usd" in n else "spread" if "spread" in n else "stock" if "stock" in n
      else "cash" if "cash" in n else "m3"] = b
for key, b in B.items():
    k = K.get(key)
    if not k: continue
    cur, prev = N(b.get("cur")), N(b.get("prev"))
    if not near(N(k.get("value")), cur, 0.02 if key != "fx" else 0.00005):
        c_fail.append("kpi %s value %s != benchmark cur %s" % (key, k.get("value"), cur))
    if key == "spread":
        if k.get("change_pct") is not None: c_fail.append("kpi spread must not carry a % change")
    elif cur is not None and prev and not near(N(k.get("change_pct")), (cur / prev - 1) * 100):
        c_fail.append("kpi %s change_pct %s != cur/prev (%.2f)" % (key, k.get("change_pct"), (cur / prev - 1) * 100))
    if "change_abs" in k and cur is not None and prev is not None and not near(N(k.get("change_abs")), cur - prev, 0.02 if key != "fx" else 0.00005):
        c_fail.append("kpi %s change_abs %s != cur - prev" % (key, k.get("change_abs")))
for col in ("cur", "prev"):
    a, b_, s = (N((B.get(x) or {}).get(col)) for x in ("cash", "m3", "spread"))
    if None not in (a, b_, s) and not near(s, a - b_): c_fail.append("benchmark %s spread %s != cash - 3m (%.2f)" % (col, s, a - b_))
for r in (D.get("lme") or {}).get("benchmarks") or []:
    a, b_, s = N(r.get("cash")), N(r.get("three_month")), N(r.get("spread"))
    if None not in (a, b_, s) and not near(s, a - b_): c_fail.append("lme.benchmarks %s spread %s != cash - 3m" % (r.get("metal"), s))
for r in (D.get("premiums") or {}).get("regional") or []:
    if "prev" in r and None not in (N(r.get("premium")), N(r.get("prev")), N(r.get("change"))) and not near(r["change"], r["premium"] - r["prev"], 0.11):
        c_fail.append("premium %s change %s != current - previous" % (r.get("region"), r.get("change")))
m3, m3p = N((B.get("m3") or {}).get("cur")), N((B.get("m3") or {}).get("prev"))
rows = PH.get("rows") or []
for r, src in zip((D.get("base_metals") or {}).get("board") or [], MD.get("metals_board") or []):
    al = (r.get("symbol") == "AL")
    if al and m3 and m3p:
        if not near(N(r.get("price")), m3): c_fail.append("board Aluminum price %s != LME 3-month %s" % (r.get("price"), m3))
        if not near(N(r.get("day_pct")), (m3 / m3p - 1) * 100): c_fail.append("board Aluminum day_pct %s != 3-month cur/prev" % r.get("day_pct"))
    bases = [src["ytd_base"]] if N(src.get("ytd_base")) else []
    if al and not bases and rows:
        yr = ASOF.year
        prior = [x[2] for x in rows if x[0] < "%d-01-01" % yr]; this = [x[2] for x in rows if x[0] >= "%d-01-01" % yr]
        bases = prior[-1:] + this[:1]
    if bases and N(r.get("price")) and N(r.get("ytd_pct")) is not None and not any(near(r["ytd_pct"], (r["price"] / b - 1) * 100) for b in bases):
        c_fail.append("board %s ytd_pct %s does not match price against base %s" % (r.get("name"), r.get("ytd_pct"), bases))

# price series head = headline figures
ser = (D.get("lme") or {}).get("series") or {}
for col, key in (("price", "cash"), ("three_month", "m3"), ("stocks", "stock")):
    arr = ser.get(col) or []
    if len(arr) != len(ser.get("dates") or []): c_fail.append("lme.series.%s length differs from dates" % col)
    elif arr and key in K and not near(N(arr[0]), N(K[key].get("value"))):
        c_fail.append("lme.series.%s[0] %s != kpi %s %s" % (col, arr[0], key, K[key].get("value")))

# session date named in every LME kpi note
sdates = _find_dates((ser.get("dates") or [""])[0], ASOF)
if not sdates: c_fail.append("lme.series.dates[0] is not a date")
else:
    s = sdates[0]
    for k in kpis:
        if s not in _find_dates(k.get("note"), ASOF):
            c_fail.append("kpi %s note does not name the LME session date %s" % (k.get("id"), s.strftime("%d-%b")))
    if rows and rows[-1][0] != s.isoformat(): c_fail.append("price_history last row %s != newest LME session %s" % (rows[-1][0], s))

# nothing dated in the future
asofs = [("meta.as_of", meta.get("as_of")), ("meta.generated_at", str(meta.get("generated_at"))[:10]),
         ("forward.as_of", (D.get("forward") or {}).get("as_of")), ("trade.asof", (D.get("trade") or {}).get("asof"))]
asofs += [("lme.series.dates[%d]" % i, v) for i, v in enumerate(ser.get("dates") or [])]
asofs += [("alumina.prices[%d].asof" % i, r.get("asof")) for i, r in enumerate((D.get("alumina") or {}).get("prices") or [])]
asofs += [("news[%d].ts" % i, r.get("ts")) for i, r in enumerate((D.get("news") or {}).get("headlines") or [])]
asofs += [("peers[%d].reported_iso" % i, r.get("reported_iso")) for i, r in enumerate((D.get("peers") or {}).get("earnings") or [])]
asofs += [("producers[%d].asof" % i, r.get("asof")) for i, r in enumerate((D.get("producers") or {}).get("status") or [])]
for where, v in asofs:
    if any(d > TODAY for d in _find_dates(v, ASOF)): c_fail.append("%s is dated in the future (%s)" % (where, v))

# Maaden appears only as a listed company in the peer table (and in that row's own sources)
MAADEN = re.compile(r"ma[\u2019'`]?aden", re.I)
peer_rows = (D.get("peers") or {}).get("earnings") or []
ok_rows = {i for i, p in enumerate(peer_rows) if MAADEN.search(p.get("company") or "")}
ok_urls = set()
for i in ok_rows:
    ok_urls.update(v for _, v in walk(peer_rows[i]) if v.startswith("http"))
refs = (D.get("sources") or {}).get("references") or []
for path, v in walk(D):
    if not MAADEN.search(v): continue
    m = re.match(r"peers\.earnings\[(\d+)\]\.(company|headline|url|history|readthrough|note)\b", path)
    if m and int(m.group(1)) in ok_rows: continue
    m = re.match(r"sources\.references\[(\d+)\]", path)
    if m and refs[int(m.group(1))].get("url") in ok_urls: continue
    c_fail.append('"Maaden" outside the peer earnings row: %s' % path)

# calendar
for i, c in enumerate((D.get("outlook") or {}).get("catalysts") or []):
    if c.get("status") not in ("upcoming", "resolved"): c_fail.append("catalyst[%d] has no status" % i); continue
    label = str(c.get("date") or "")
    d = _event_date(c.get("date_iso") or label, ASOF)
    if c["status"] == "upcoming" and d and d < ASOF and not re.search(r"ongoing|daily", label, re.I):
        c_fail.append("catalyst marked upcoming with a past date: %r" % label)
    if d is None and not re.search(r"ongoing|daily", label, re.I): W("catalyst date not readable", label)

for i, h in enumerate((D.get("news") or {}).get("headlines") or []):
    if not str(h.get("source") or "").strip(): c_fail.append("news[%d] has no source" % i)
    if not h.get("ts"): W("news item without a date", "news[%d]" % i)
for c in (D.get("outlook") or {}).get("consensus") or []:
    t = c.get("target")
    if t is not None and not (N(t) is not None and 1500 <= t <= 6000):
        c_fail.append("consensus target %r (%s) is not a $/t price between 1500 and 6000" % (t, c.get("bank")))

# a missing price must say why
def needs_note(rows_, field, where, notes=("note", "basis")):
    for i, r in enumerate(rows_ or []):
        if r.get(field) is None and not any(str(r.get(n) or "").strip() for n in notes + ("value_text",)):
            c_fail.append("%s[%d].%s is empty with no note" % (where, i, field))
needs_note(kpis, "value", "kpis")
needs_note((D.get("lme") or {}).get("benchmarks"), "cash", "lme.benchmarks")
needs_note((D.get("lme") or {}).get("benchmarks"), "three_month", "lme.benchmarks")
needs_note((D.get("base_metals") or {}).get("board"), "price", "base_metals.board")
needs_note((D.get("premiums") or {}).get("regional"), "premium", "premiums.regional")
needs_note((D.get("alumina") or {}).get("prices"), "value", "alumina.prices")
needs_note((D.get("inputs") or {}).get("items"), "value", "inputs.items")
needs_note((D.get("macro") or {}).get("row"), "value", "macro.row")

hist = (D.get("base_metals") or {}).get("history") or {}
for sym, arr in (hist.get("series") or {}).items():
    if len(arr) != len(hist.get("dates") or []):
        c_fail.append("base_metals.history %s has %d points for %d labels" % (sym, len(arr), len(hist.get("dates") or [])))

VENDOR = re.compile(r"\b(claude|anthropic|chatgpt|openai|copilot|gpt-\d)\b", re.I)
for path, v in walk(D):
    if VENDOR.search(v): c_fail.append("AI tool/vendor name in %s" % path)

# the page as a reader gets it
if os.path.exists(INDEX):
    shell = open(INDEX, encoding="utf-8", errors="ignore").read()
    code = re.sub(r'(<script[^>]*id="embedded-data"[^>]*>).*?(</script>)', r"\1\2", shell, flags=re.S)
    if MAADEN.search(code): c_fail.append('"Maaden" is written into the page shell itself')
    import subprocess, shutil
    rd = os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_dump.js")
    if not (shutil.which("node") and os.path.exists(rd)):
        c_fail.append("cannot render the page (node or render_dump.js missing)")
    else:
        p = subprocess.run(["node", rd, SITE], capture_output=True, text=True, timeout=120)
        try: R = json.loads(p.stdout)
        except ValueError:
            R = {"parts": {}, "errors": ["render_dump failed: " + (p.stderr or "")[:300]]}
        for e in R["errors"]: c_fail.append("page render: " + e[:200])
        if not R["parts"]: c_fail.append("page render produced no output")
        for name, h in R["parts"].items():
            for bad in ("NaN", "undefined", "[object Object]"):
                if bad in h:
                    at = h.index(bad)
                    c_fail.append('rendered %s contains "%s": …%s…' % (name, bad, re.sub(r"\s+", " ", h[max(0, at - 60):at + 40])))
        page = " ".join(R["parts"].values()).replace("&amp;", "&")
        for r in (D.get("inputs") or {}).get("items") or []:
            if r.get("value_low") is not None and str(r.get("value_text")) not in page:
                W("range not shown (page prints only its lower bound)", r.get("label"))
        for r in (D.get("inputs") or {}).get("logistics") or []:
            if r.get("value") and str(r["value"])[:25] not in page: W("logistics figure not shown on the page", r.get("label"))
else:
    c_fail.append("index.html not in SITE dir — the rendered page cannot be checked")

# ---- R2 additions (paste into validate_dashboard.py just above the line "# ---- warnings") ----
# (a) names the private reports match on must not move or change
PIN_KPI = ["lme-cash-settlement", "lme-3-month", "lme-warehouse-stock-t", "cash-to-3m-spread", "eur-usd-lme-fixing"]
if [k.get("id") for k in kpis] != PIN_KPI: c_fail.append("kpis ids/order changed: %s" % [k.get("id") for k in kpis])
_reg = (D.get("premiums") or {}).get("regional") or []
if not (_reg and str(_reg[0].get("region") or "").startswith("MJP")): c_fail.append("premiums.regional[0] must be the MJP row")
elif N(_reg[0].get("premium")) is None: c_fail.append("premiums.regional[0] (MJP) has no number")
if not any(str(r.get("label") or "").startswith("Alumina FOB East Australia") for r in (D.get("alumina") or {}).get("prices") or []):
    c_fail.append('alumina.prices lost the row "Alumina FOB East Australia..."')
if not any(r.get("label") == "Pre-baked anodes" for r in (D.get("inputs") or {}).get("items") or []):
    c_fail.append('inputs.items lost the row "Pre-baked anodes"')
if [r.get("label") for r in (D.get("macro") or {}).get("row") or []][:5] != ["Brent crude", "European gas TTF", "US dollar index", "EUR/USD", "US 10-year Treasury yield"]:
    c_fail.append("macro.row labels/order changed")
# (b) one session, correctly named
if sdates:
    s = sdates[0]
    if s.weekday() >= 5: c_fail.append("LME session %s is a weekend day" % s)
    if s > ASOF: c_fail.append("LME session %s is after the report date" % s)
    if s == ASOF: W("LME session equals the report date (a pre-ring run can only have the previous session)", s.isoformat())
    for k in kpis:
        m = re.search(r"Official for (Mon|Tue|Wed|Thu|Fri|Sat|Sun)", str(k.get("note") or ""))
        if not m: c_fail.append('kpi %s note must start "Official for <Ddd dd-Mmm-yyyy>"' % k.get("id"))
        elif m.group(1) != s.strftime("%a"): c_fail.append("kpi %s note says %s but %s is a %s" % (k.get("id"), m.group(1), s, s.strftime("%a")))
    ms_asof = str((MD.get("metals_series") or {}).get("asof") or "")
    if ms_asof != s.isoformat(): c_fail.append("metals_series.asof %s != LME session %s (board not on one session)" % (ms_asof, s))
    for dt in MD.get("metals_detail") or []:
        if s not in _find_dates(dt.get("src"), ASOF): c_fail.append("metals_detail %s note does not name session %s" % (dt.get("name"), s))
for brow, dt in zip((MD.get("metals_board") or [])[1:], MD.get("metals_detail") or []):
    if not near(N(brow.get("price")), N(dt.get("m3"))): c_fail.append("board %s price != metals_detail 3-month" % brow.get("name"))
# (c) previous values = the session before, and stock sanity
ls_ = MD.get("lme_series") or []
if len(ls_) >= 2:
    for key, col in (("cash", 1), ("m3", 2), ("stock", 3)):
        if key in B and not near(N(B[key].get("prev")), N(ls_[-2][col])): c_fail.append("benchmark %s prev %s != prior session %s" % (key, B[key].get("prev"), ls_[-2][col]))
v = N(K.get("stock", {}).get("change_pct"))
if v is not None and abs(v) > 15: c_fail.append("kpi stock change %s%% is outside +/-15%%" % v)
# (d) the same EUR/USD in both places
_fxrow = next((r for r in (D.get("macro") or {}).get("row") or [] if r.get("label") == "EUR/USD"), None)
if _fxrow and "fx" in K and not near(N(_fxrow.get("value")), N(K["fx"].get("value")), 0.00005): c_fail.append("macro EUR/USD %s != LME fixing %s" % (_fxrow.get("value"), K["fx"].get("value")))
# (e) words that must never publish (was WARN or unchecked)
BAN = [(re.compile(r"\b(gemini|perplexity|grok|deepseek|llm|ai[- ](?:generated|assisted|written)|language model)\b", re.I), "AI tool wording"),
       (re.compile(r"\bma[\s\u2019'`_-]?aden|saudi arabian mining", re.I), "Maaden"),
       (re.compile(r"\bElliott\b|\bwave \([ivxabc1-5]+\)|\bwave [1-5]\b", re.I), "Elliott-wave wording"),
       (re.compile(r"\bhot metal\b", re.I), '"hot metal"'),
       (re.compile(r"\bUPDATE[D]? \d{1,2}[- ][A-Z]|\b(THIS RUN|COMPILED|CARRIED|REVIEWED)\b"), "run-log wording")]
for path, v in walk(D):
    if v.startswith("http") or re.match(r"sources\.references\[\d+\]\.url|.*\.url$|.*\.src\[1\]$", path): continue
    for rx, what in BAN:
        if what == "Maaden":
            m = re.match(r"peers\.earnings\[(\d+)\]\.", path)
            if (m and int(m.group(1)) in ok_rows) or path.startswith("sources.references"): continue
        if rx.search(v): c_fail.append("%s in %s" % (what, path))
    leaf = re.sub(r"\[\d+\]", "", path).split(".")[-1]
    if leaf in ("note", "basis", "update", "bullets", "headline", "title") and len(v) > 600: c_fail.append("text over 600 characters in %s (%d)" % (path, len(v)))
# (f) brief must talk about the session on the board
_b = " ".join([str(brief.get("headline") or "")] + [str(x) for x in brief.get("bullets") or []]).replace(",", "")
_m3 = N(K.get("m3", {}).get("value"))
if _m3 is not None and ("%g" % _m3) not in _b and ("%.0f" % _m3) not in _b: W("brief does not quote today's 3-month price", "%g" % _m3)
_hl = (D.get("base_metals") or {}).get("history", {}).get("dates") or []
if len(set(_hl)) != len(_hl): c_fail.append("base_metals.history has duplicate month labels")
# (g) raw codes in reference names
for _r in (D.get("sources") or {}).get("references") or []:
    if re.search(r"[A-Z0-9]{16,}|\b[0-9a-f]{8} [0-9a-f]{4}\b", str(_r.get("name") or "")): c_fail.append("reference name shows a raw code: %r" % _r.get("name")[:60])

# ---- warnings
British = re.compile(r"(?<![-/\w.])[Aa]luminium(?![-/\w])")
for path, v in walk(D):
    leaf = re.sub(r"\[\d+\]", "", path).split(".")[-1]
    if leaf in ("url", "src", "label", "metal", "name", "region") or v.startswith("http"): continue  # match keys keep their spelling
    if leaf in ("note", "basis", "text", "update", "commentary", "bullets", "caveats", "notes"):
        letters = [ch for ch in v if ch.isalpha()]
        if len(v) > 300: W("text longer than 300 characters", path)
        if len(letters) > 40 and sum(ch.isupper() for ch in letters) / len(letters) > 0.4: W("text mostly in capitals", path)
    for m in British.finditer(v):
        before = v[:m.start()].split()[-1:] ; after = v[m.end():].lstrip()[:1]
        proper = m.group(0)[0] == "A" and ((before and before[0].lstrip("(\"'")[:1].isupper()) or after.isupper())
        if not proper: W("British spelling 'aluminium'", path); break
    if re.search(r"\bELLIOTT\b|\bElliott\b|\bwave \([ivxabc]+\)", v): W("Elliott-wave jargon", path)
for i, r in enumerate((D.get("alumina") or {}).get("prices") or []):
    ds = _find_dates(r.get("asof"), ASOF)
    if ds and (ASOF - ds[0]).days > 45 and not _find_dates(r.get("note"), ASOF): W("mark older than 45 days with no visible as-of", r.get("label"))
for where, rows_, field in (("inputs", (D.get("inputs") or {}).get("items"), "note"),
                            ("logistics", (D.get("inputs") or {}).get("logistics"), "note"),
                            ("premiums", (D.get("premiums") or {}).get("regional"), "basis")):
    for r in rows_ or []:
        ds = _find_dates(r.get(field), ASOF)
        if not ds: W("row with no as-of date in its note", "%s: %s" % (where, r.get("label") or r.get("region")))
        elif (ASOF - max(ds)).days > 45: W("newest date in the note is older than 45 days", "%s: %s" % (where, r.get("label") or r.get("region")))
for i, r in enumerate((D.get("outlook") or {}).get("risks") or []):
    if not r.get("title"): W("risk without a title", "risks[%d]" % i)

print("── Layer 4 — content truth gate")
for x in c_fail[:40]: print("  ✗ " + x)
if len(c_fail) > 40: print("  ✗ … and %d more" % (len(c_fail) - 40))
if not c_fail: print("  ✓ arithmetic, dates, units, names and rendered page all pass")
for kind, where in c_warn.items():
    print("  ! WARN: %s — %d (e.g. %s)" % (kind, len(where), ", ".join(str(x) for x in where[:3])))
f += c_fail

if f:
    print("\n=== VALIDATION FAILED — DO NOT PUBLISH (%d) ===" % len(f)); sys.exit(1)
print("=== VALIDATION PASSED — safe to publish ==="); sys.exit(0)
