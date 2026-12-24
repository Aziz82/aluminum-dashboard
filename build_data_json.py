#!/usr/bin/env python3
"""Merge market_data.json (+ weekly_data.json) into a single data.json for the hosted dashboard.
Usage: python3 build_data_json.py <engine_dir> <output_dir>
Writes <output_dir>/data.json
"""
import json, os, sys, datetime
eng = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
out = sys.argv[2] if len(sys.argv) > 2 else eng
# --- forward model: recompute the market-implied baseline, probability cone and
# condition diagnostics from price_history.json before assembling the payload, so the
# 'forward' block is always present and consistent with the latest LME history. ---
try:
    import subprocess
    _r = subprocess.run(["python3", os.path.join(eng, "forward_model.py"), eng],
                        capture_output=True, text=True, timeout=120)
    if _r.returncode != 0:
        sys.exit("forward_model FAILED - not building\n" + (_r.stderr or "")[:800])
    print("forward_model: ok")
except subprocess.TimeoutExpired as _e:
    sys.exit("forward_model timed out - not building: %s" % _e)

D = json.load(open(os.path.join(eng, "market_data.json"), encoding="utf-8"))
wkp = os.path.join(eng, "weekly_data.json")
_mh = D.get("metals_history") or {}
_bad = ["%s has %d points" % (k, len(v)) for k, v in _mh.items() if k != "labels" and isinstance(v, list)
        and len(v) != len(_mh.get("labels") or [])]
if _bad:
    sys.exit("metals_history: %d labels but %s - not building" % (len(_mh.get("labels") or []), ", ".join(_bad)))
D["weekly"] = json.load(open(wkp, encoding="utf-8")) if os.path.exists(wkp) else None
def _tone(s):
    s = str(s).lower()
    if "bull" in s or "pos" in s: return 1
    if "bear" in s or "neg" in s: return -1
    return 0
_items = [x.get("impact", "") for x in D.get("feed", [])] + [x.get("impact", "") for x in D.get("news", [])]
_pos = sum(1 for t in _items if _tone(t) > 0); _neg = sum(1 for t in _items if _tone(t) < 0); _tot = len(_items) or 1
_net = round((_pos - _neg) / _tot * 100)
_hp = os.path.join(eng, "sentiment_history.json")
try:
    _hist = json.load(open(_hp, encoding="utf-8"))
except Exception:
    _hist = []
_rd = D.get("report_date") or datetime.date.today().isoformat()
_hist = [h for h in _hist if h.get("date") != _rd]
_hist.append({"date": _rd, "net": _net})
_hist = _hist[-30:]
json.dump(_hist, open(_hp, "w", encoding="utf-8"))
D.setdefault("outlook", {})["sentiment_history"] = _hist

# Riyadh is UTC+3 all year (no daylight saving); never label the machine's local clock as Riyadh time.
D["generated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3))).strftime("%Y-%m-%dT%H:%M")

# --- v2 (2026-07-22): emit the NEW React dashboard schema (camelCase contract) ---
# The site is now a built React SPA that reads a camelCase data.json. We keep the
# full snake_case pipeline above (refresh, sentiment history)
# intact, then transform the enriched dict into the new contract as the final step.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from schema_v2 import to_dashboard  # noqa: E402
_out = to_dashboard(D)
path = os.path.join(out, "data.json")
json.dump(_out, open(path, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("saved", path, "(v2 schema —", len(_out), "sections)")
