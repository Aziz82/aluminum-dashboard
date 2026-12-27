#!/usr/bin/env python3
"""schema_v2.py — Map the enriched engine dict (snake_case market_data.json) into the Web_v3
dashboard data.json contract. Faithful: real values only, no fabrication.
Exposes to_dashboard(e) -> dict. Standalone run maps /home/claude/market_data.json."""
import json, re, datetime

_MON = {'jan':1,'feb':2,'mar':3,'apr':4,'may':5,'jun':6,'jul':7,'aug':8,'sep':9,'oct':10,'nov':11,'dec':12}

def pnum(s):
    if s is None: return None
    if isinstance(s,(int,float)): return float(s)
    m = re.search(r'[-+]?\d+(?:\.\d+)?', str(s).replace(',',''))
    return float(m.group()) if m else None

def trim(s, n=320):
    # v4 (2026-07-31): pass-through. The portal frontend renders full text with
    # click-to-expand; data-layer truncation chopped executive write-ups.
    # Signature kept so existing call sites need no changes.
    return s

def _first_url(*vals):
    """Return the first real http(s) URL found in any of the given strings, else None.
    Source/driver fields often carry the URL embedded in descriptive text, so the raw
    field is NOT a safe href — extract the clean URL for anchors."""
    for v in vals:
        if not isinstance(v, str):
            continue
        m = re.search(r'https?://[^\s)\]]+', v)
        if m:
            return m.group(0).rstrip('.,);]')
    return None

def iso(d):
    if not isinstance(d,str): return d
    m = re.match(r'(\d{1,2})[- ]([A-Za-z]{3})[- ](\d{2,4})', d.strip())
    if not m: return d
    day=int(m.group(1)); mon=_MON.get(m.group(2).lower()); yr=int(m.group(3))
    if not mon: return d
    yr = 2000+yr if yr<100 else yr
    return f"{yr:04d}-{mon:02d}-{day:02d}"

def _asof_date(e):
    rd = e.get('report_date')
    m = re.match(r'(\d{4})-(\d{2})-(\d{2})', str(rd) or '')
    if m: return datetime.date(int(m.group(1)),int(m.group(2)),int(m.group(3)))
    raise ValueError('market_data report_date missing or not ISO: %r' % rd)

def _rag_from_risk(r):
    r = (r or '').lower()
    if 'high' in r: return 'red'
    if 'med' in r: return 'amber'
    if 'low' in r: return 'green'
    return None

def _num(v):
    """A real number only (no bools, no strings)."""
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) else None

# ---------- dates ----------
_DATE = re.compile(r'(?<![\w$.])(?:(\d{4})-(\d{2})-(\d{2})|(\d{1,2})(?:\s*-\s*(\d{1,2}))?[- ]'
                   r'(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*(?:-(\d{4}|\d{2}(?![\d%]))| (20\d{2}))?)(?![a-z])')
_MONTH_ONLY = re.compile(r'(?<![a-z])(mid[- ]|early[- ]|late[- ])?(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)'
                         r'[a-z]*[- ](\d{4})', re.I)

def _mkdate(y, m, d):
    try: return datetime.date(y, m, d)
    except ValueError: return None

def find_dates(text, ref):
    """All day-level dates in text. A date without a year takes the year closest to ref."""
    out = []
    for m in _DATE.finditer(str(text or '')):
        if m.group(1):
            d = _mkdate(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        else:
            day = int(m.group(5) or m.group(4)); mon = _MON[m.group(6).lower()]
            if m.group(7) or m.group(8):
                y = int(m.group(7) or m.group(8)); d = _mkdate(2000 + y if y < 100 else y, mon, day)
            else:
                c = [x for x in (_mkdate(ref.year + k, mon, day) for k in (-1, 0, 1)) if x]
                d = min(c, key=lambda x: abs((x - ref).days)) if c else None
        if d: out.append(d)
    return out

def event_date(text, ref):
    """End date of a calendar label: last day-level date, else a month label (mid = 15th)."""
    ds = find_dates(text, ref)
    if ds: return max(ds)
    m = _MONTH_ONLY.search(str(text or ''))
    if not m: return None
    y, mon = int(m.group(3)), _MON[m.group(2).lower()]
    q = (m.group(1) or '').lower()
    if q.startswith('mid'): return datetime.date(y, mon, 15)
    if q.startswith('early'): return datetime.date(y, mon, 10)
    nxt = datetime.date(y + (mon == 12), mon % 12 + 1, 1)
    return nxt - datetime.timedelta(days=1)

# ---------- text ----------
_PROPER = ['China', 'Chinese', 'Gulf', 'Federal Reserve', 'Hormuz', 'Strait', 'EU', 'US', 'LME', 'Japan', 'Japanese',
           'Europe', 'European', 'Iran', 'India', 'Indonesia', 'Russia', 'MJP', 'CBAM']

def short_title(text, n=80):
    """First clause of a risk write-up, sentence case, at most n characters."""
    t = re.sub(r'^\s*(RESOLVED|UPDATED?)\b[^-–—:]*?\d{1,2}[- ][A-Za-z]+\s*[-–—:]\s*', '', str(text or ''), flags=re.I)
    t = re.split(r'(?:[.;:,](?:\s|$)|\s[-–—]\s|\s(?:IS|ARE|REMAINS|is|are|remains)\s)', t, maxsplit=1)[0].strip()
    letters = [c for c in t if c.isalpha()]
    if letters and sum(c.isupper() for c in letters) / len(letters) > 0.6:
        t = t.lower(); t = t[:1].upper() + t[1:]
        for w in _PROPER:
            t = re.sub(r'\b%s\b' % re.escape(w), w, t, flags=re.I if len(w) > 2 else 0)
        t = re.sub(r'\b(eu|lme|mjp|cbam)\b', lambda m: m.group(1).upper(), t, flags=re.I)
    if len(t) > n:
        t = t[:n - 1].rsplit(' ', 1)[0] + '…'
    return t or None

def american(s):
    """aluminium -> aluminum in reader text. Proper names (capitalised word before or after) and URLs are kept."""
    if s.startswith('http'): return s
    s = re.sub(r'(?<![-/\w.])aluminium(?![-/\w])', 'aluminum', s)
    def cap(m):
        before = s[:m.start()].rstrip()
        prev = before.split()[-1] if before else ''
        if prev and prev[-1] not in '.!?:;' and prev.lstrip('("\'')[:1].isupper():
            return m.group(0)
        return 'Aluminum'
    return re.sub(r"(?<![-/\w.])Aluminium(?='s\b| [a-z(])", cap, s)

# URLs, and names that downstream reports match on: never respelled (the page converts spelling at display time).
MATCH_KEYS = ('url', 'label', 'metal', 'name', 'region')

def _walk(o, fn, key=None):
    if isinstance(o, dict): return {k: _walk(v, fn, k) for k, v in o.items()}
    if isinstance(o, list): return [_walk(v, fn, key) for v in o]
    if isinstance(o, str) and key not in MATCH_KEYS: return fn(o)
    return o

def domain(url):
    m = re.match(r'https?://(?:www\.)?([^/?#]+)', str(url or ''))
    return m.group(1) if m else None

# ---------- value strings ----------
def value_fields(raw, unit):
    """'value' stays numeric (contract). When the authored string is more than one plain number (a range,
    two marks, 'contract'), 'value_text' carries it so a range is never shown as its lower bound."""
    out = {'value': pnum(raw)}
    if isinstance(raw, str):
        t = raw.strip()
        if unit and t.endswith(str(unit)): t = t[:-len(str(unit))].strip()
        if not re.fullmatch(r'[-+]?[\d,]+(?:\.\d+)?', t):
            out['value_text'] = t or None
            m = re.match(r'~?\s*([\d,]+(?:\.\d+)?)\s*[-–]\s*([\d,]+(?:\.\d+)?)', t)
            if m: out['value_low'], out['value_high'] = pnum(m.group(1)), pnum(m.group(2))
    return out

# ---------- peers ----------
def _peer_figures(p):
    """Structured keys only. A figure without its currency or metric is not published (no prose parsing)."""
    cur = (p.get('currency') or '').strip().upper() or None
    eps = p.get('eps'); unit = (p.get('eps_currency') or p.get('currency') or '').strip() or None
    basis_eps = (p.get('eps_basis') or '').strip() or None
    # sub-units keep their own name ("13 fils"); three-letter currency codes go in front ("MYR 0.1038")
    ecur = unit.upper() if unit and len(unit) == 3 else unit
    if _num(eps) is not None:
        if ecur != 'USD':
            n = f'{eps:,.4f}'.rstrip('0').rstrip('.')
            eps = None if not ecur else (f'{ecur} {n}' if len(ecur) == 3 else f'{n} {ecur}')
            if eps and basis_eps: eps += f' ({basis_eps})'
    elif not (isinstance(eps, str) and re.match(r'\s*[A-Z$]{1,4}\$?\s*-?\d', eps)):
        eps = None
    text = (p.get('revenue_text') or '').strip() or None
    rev = p.get('revenue_bn')
    if _num(rev) is not None and cur == 'USD':
        pass
    elif text:
        rev = text
    elif not (isinstance(rev, str) and re.match(r'\s*(US\$|USD|MYR|RMB|CNY|INR|RS\b|Rs\b|SAR|AED|BHD|EUR|NOK|\$)', rev)):
        rev = None
    metric = (p.get('yoy_metric') or '').strip() or None
    raw = p.get('yoy_pct')
    yoy = _num(raw) if metric else None
    basis = metric if yoy is not None else (raw.strip() if isinstance(raw, str) and '%' in raw else None)
    return {'eps': eps, 'eps_currency': ecur if eps is not None else None, 'eps_basis': basis_eps if eps is not None else None,
            'revenue_bn': rev, 'revenue_text': text, 'currency': cur,
            'yoy_pct': yoy, 'yoy_metric': metric if yoy is not None else None, 'yoy_basis': basis}

def _ticker(comp, history):
    m = re.search(r'\(([^)]+)\)', comp)
    if not m: return None
    toks = [t.strip() for t in re.split(r'[,/]', m.group(1)) if t.strip()]
    for t in toks:
        if t in history: return t
        if t.split('.')[0] in history: return t.split('.')[0]
    return toks[-1] if toks else None

# ---------- macro ----------
def _macro_change(m, label):
    """Explicit daily move only: numeric 'day_pct' key, else a signed % inside brackets '(-0.22%'.
    Yields move in basis points and only when given."""
    day = str(m.get('day') or '')
    if 'yield' in label.lower():
        bp = _num(m.get('change_bp'))
        if bp is None:
            mm = re.search(r'\(\s*([+-]\d+(?:\.\d+)?)\s*bp', day)
            bp = float(mm.group(1)) if mm else None
        return _num(m.get('day_pct')), (f'{bp:+g} bp' if bp is not None else None)
    pct = _num(m.get('day_pct'))
    if pct is None:
        mm = re.search(r'\(\s*([+-]\d+(?:\.\d+)?)\s*%(?!\s*(?:on the (?:week|month|year)|y/y|m/m|w/w|ytd))', day, re.I)
        pct = float(mm.group(1)) if mm else None
    return pct, (f'{pct:+.2f}%' if pct is not None else None)

def to_dashboard(e):
    asof = _asof_date(e)
    out = {}
    # meta / brief
    out['meta'] = {'generated_at': e.get('generated') or (e.get('report_date')),
                   'as_of': e.get('report_date'), 'engine_version': 'daily',
                   'timezone': 'Asia/Riyadh (UTC+3)'}
    sw = e.get('so_what', {}) or {}
    out['brief'] = {'headline': sw.get('line'), 'bullets': sw.get('points', [])}

    # kpis from benchmark (numeric)
    kpis = []
    for b in e.get('benchmark', []):
        cur, prev = b.get('cur'), b.get('prev')
        name = b.get('name', '')
        is_stock = 'stock' in name.lower(); is_spread = 'spread' in name.lower() or 'cash-3m' in name.lower()
        is_fx = 'eur/usd' in name.lower()
        both = _num(cur) is not None and _num(prev) is not None
        chg = ((cur-prev)/prev*100) if both and prev and not is_spread else None  # a % on a spread misleads
        trend = 'flat'
        if both:
            trend = 'up' if cur>prev else ('down' if cur<prev else 'flat')
        dec = 4 if is_fx else (0 if is_stock else 1)
        kpis.append({'id': re.sub(r'[^a-z0-9]+','-',name.lower()).strip('-'), 'label': name,
                     'value': cur, 'unit': '' if is_fx else ('t' if is_stock else '$/t'),
                     'change_pct': round(chg,2) if chg is not None else None,
                     'change_abs': round(cur-prev, dec) if both else None,
                     'trend': trend, 'note': b.get('note'), 'decimals': dec})
    out['kpis'] = kpis

    # lme
    bench_rows = []
    bm = {b.get('name'): b for b in e.get('benchmark', [])}
    cash = next((b for n,b in bm.items() if 'cash' in (n or '').lower()), {})
    thr  = next((b for n,b in bm.items() if '3-month' in (n or '').lower() or '3m' in (n or '').lower()), {})
    spr  = next((b for n,b in bm.items() if 'spread' in (n or '').lower()), {})
    al_spread = spr.get('cur')
    bench_rows.append({'metal':'Aluminium','cash':cash.get('cur'),'three_month':thr.get('cur'),
                       'average':cash.get('avg'),'spread':al_spread,
                       'structure':('Backwardation' if (al_spread or 0)>0 else 'Contango') if al_spread is not None else None})
    _det = {d.get('name'): d for d in e.get('metals_detail', []) or []}
    for m in e.get('metals_board', []):
        nm = m.get('name','')
        if nm.lower().startswith('alum'): continue
        d = _det.get(nm) or {}
        _c, _m3 = d.get('cash'), d.get('m3', m.get('price'))
        _sp = round(_c - _m3, 1) if isinstance(_c,(int,float)) and isinstance(_m3,(int,float)) else None
        bench_rows.append({'metal':nm,'cash':_c,'three_month':_m3 if _m3 is not None else m.get('price'),
                           'average':d.get('avg'),'spread':_sp,
                           'structure':('Backwardation' if _sp>0 else 'Contango') if _sp is not None else None})
        if _c is None or _m3 is None: bench_rows[-1]['note'] = d.get('src')  # a gap must say why
    series = e.get('lme_series', []) or []
    ser = list(reversed(series))
    out['lme'] = {'commentary': trim(e.get('lme_commentary'), 400),
                  'benchmarks': bench_rows,
                  'series': {'dates':[iso(r[0]) for r in ser if len(r)>=4],
                             'price':[r[1] for r in ser if len(r)>=4],
                             'stocks':[r[3] for r in ser if len(r)>=4],
                             'three_month':[r[2] for r in ser if len(r)>=4]}}

    # base_metals
    SYM = {'aluminium':'AL','aluminum':'AL','copper':'CU','nickel':'NI','zinc':'ZN','lead':'PB'}
    board = [{'symbol':SYM.get(m.get('name','').lower(), m.get('name','')[:2].upper()),
              'name':m.get('name'),'price':m.get('price'),
              'day_pct':m.get('day'),'ytd_pct':m.get('ytd'),'note':m.get('note')}
             for m in e.get('metals_board', [])]
    mh = e.get('metals_history', {}) or {}
    hseries = {}
    for sym,key in (('AL','al'),('CU','cu'),('NI','ni'),('ZN','zn'),('PB','pb')):
        if mh.get(key): hseries[sym] = mh[key]
    out['base_metals'] = {'board': board,
                          'history': {'dates': mh.get('labels', []), 'rebased_base': 100, 'series': hseries},
                          'series15': (e.get('metals_series', {}) or {}).get('rows', {}) or {}}

    # premiums
    reg = []
    for p in e.get('premiums', []):
        cur, prev = p.get('cur'), p.get('prev')
        chg = (cur-prev) if isinstance(cur,(int,float)) and isinstance(prev,(int,float)) else None
        reg.append({'region':p.get('name'),'premium':cur,'unit':'$/t',
                    'change':round(chg,1) if chg is not None else None,
                    'basis':p.get('basis') or p.get('src'), 'prev':prev,
                    'status':p.get('status') or 'amber',
                    'url':_first_url(p.get('url'), p.get('src_url'))})
    ph = e.get('premium_history', {}) or {}
    settlements = []
    labels = ph.get('labels_reg', [])
    for i,q in enumerate(labels):
        row = {'quarter': q}
        if i < len(ph.get('mjp',[])): row['MJP'] = ph['mjp'][i]
        if i < len(ph.get('cif',[])): row['CIF Japan'] = ph['cif'][i]
        if i < len(ph.get('edu',[])): row['EU duty-unpaid'] = ph['edu'][i]
        settlements.append(row)
    pt = e.get('premium_tariff', {}) or {}
    tariffs = []
    if pt.get('us_rate') is not None:
        tariffs.append({'region':'United States','rate':f"{pt['us_rate']*100:.0f}%",'instrument':'Section 232',
                        'status':'amber','note':pt.get('us_note') or 'Headline tariff rate; see Sources',
                        'url':_first_url(pt.get('us_url'))})
    if pt.get('eu_duty') is not None:
        tariffs.append({'region':'European Union','rate':f"{pt['eu_duty']*100:.0f}% + CBAM",'instrument':'Import duty',
                        'status':'amber','note':pt.get('eu_note') or 'Import duty; carbon border adjustment applies separately',
                        'url':_first_url(pt.get('eu_url'))})
    drivers = []
    for d in e.get('premium_drivers', []):
        src = d.get('src'); srctxt = src[0] if isinstance(src,list) and src else (src if isinstance(src,str) else None)
        srcurl = _first_url(src[1], src[0]) if isinstance(src,list) and len(src)>=2 else _first_url(src if isinstance(src,str) else '')
        drivers.append({'text': trim((d.get('t','') + ' — ' + (d.get('d') or '')).strip(' —'), 800), 'source': srctxt, 'url': srcurl})
    out['premiums'] = {'regional':reg,'settlements':settlements,'tariffs':tariffs,'drivers':drivers}

    # alumina (+ raw_materials feedstock)
    prices = []
    for a in list(e.get('alumina', [])) + list(e.get('raw_materials', [])):
        ad = find_dates(a.get('asof'), asof)
        prices.append({'label':a.get('name'), **value_fields(a.get('val'), a.get('unit')), 'unit':a.get('unit'),
                       'note':a.get('src'), 'asof':ad[0].isoformat() if ad else None,
                       'url':_first_url(a.get('url'), a.get('src_url')), 'status':None})
    ah = e.get('alumina_history', {}) or {}
    ahser = {}
    if ah.get('fob'): ahser['FOB Australia ($/t)'] = ah['fob']
    if ah.get('api'): ahser['API ex-China ($/t)'] = ah['api']
    # alumina_notes is authored in market_data.json as a narrative STRING, but the
    # portal renders it with .map() and needs a LIST. Normalising here (rather than
    # forcing a shape change on market_data.json, which the schema contract forbids)
    # keeps both sides valid. A string becomes a one-element list; a list passes
    # through; None/empty becomes []. See the 2026-09-13 tab-render incident.
    _an = e.get('alumina_notes') or []
    if isinstance(_an, str):
        _an = [_an] if _an.strip() else []
    elif not isinstance(_an, list):
        _an = [str(_an)]
    out['alumina'] = {'prices':prices,'notes':_an,
                      'history':{'dates':ah.get('labels', []),'series':ahser}}

    # inputs
    items = []
    for it in e.get('inputs', []):
        items.append({'label':it.get('name'), **value_fields(it.get('val'), it.get('unit')), 'unit':it.get('unit'),
                      'note':it.get('src'), 'status':_rag_from_risk(it.get('risk')), 'trend':it.get('trend'),
                      'url':_first_url(it.get('url'), it.get('src_url')), 'hist':it.get('hist') or []})
    logistics = []
    for l in e.get('logistics', []):
        tr = (l.get('trend') or '').lower()
        logistics.append({'label':l.get('name'),'status':('red' if tr=='up' else 'green' if tr=='down' else 'amber'),
                          'value':l.get('val'), 'note':l.get('note'),
                          'url':_first_url(l.get('url'), l.get('src_url'), l.get('src'))})
    out['inputs'] = {'items':items,'logistics':logistics}

    # macro
    row = []
    fx = next((b for b in e.get('benchmark', []) if 'eur/usd' in (b.get('name') or '').lower()), {})
    for m in e.get('macro', []):
        nm = m.get('name',''); um = re.search(r'\(([^)]+)\)', nm)
        label = re.sub(r'\s*\([^)]*\)','',nm).strip(); value = pnum(m.get('value'))
        day_pct, change_text = _macro_change(m, label)
        if label.upper() == 'EUR/USD':  # computed from the LME fixing, current vs previous
            c, p = _num(fx.get('cur')), _num(fx.get('prev'))
            same = c is not None and p and value is not None and abs(c - value) < 5e-5
            day_pct = round((c/p-1)*100, 2) if same else None
            change_text = f'{day_pct:+.2f}%' if day_pct is not None else None
        row.append({'label':label,'value':value,'unit':um.group(1) if um else None,
                    'day_pct':day_pct,'change_text':change_text,'decimals':4 if label.upper()=='EUR/USD' else 2,
                    'note':m.get('note'),'url':_first_url(m.get('url'), m.get('src_url'), m.get('note')),'status':None})
    events = []
    for f in e.get('feed', []):
        txt = f.get('text',''); title = txt.split(':')[0] if ':' in txt[:80] else txt
        if len(title) > 80: title = title[:79].rsplit(' ',1)[0] + '…'
        imp = (f.get('impact') or '').lower()
        events.append({'date':f.get('when'),'event':title,
                       'importance':imp if imp in ('high','medium','low') else None,
                       'note':txt})
    events.sort(key=lambda x: event_date(x['date'], asof) or datetime.date.min, reverse=True)
    out['macro'] = {'row':row,'events':events}

    # news
    heads = []
    for n in e.get('news', []):
        url = _first_url(n.get('url'), n.get('source'))
        title = n.get('headline')
        ds = find_dates(n.get('ts') or n.get('date'), asof) or find_dates(url, asof) or find_dates(title, asof)
        ds = [d for d in ds if d <= asof]  # publication date = latest date the item itself mentions
        src_name = n.get('source') if n.get('source') and not str(n.get('source')).startswith('http') else domain(url)
        heads.append({'ts':max(ds).isoformat() if ds else None,'title':title,'source':src_name,
                      'tag':n.get('theme'),'impact':n.get('impact'),'url':url})
    out['news'] = {'headlines':heads}

    # forward outlook (market-implied baseline + probability cone + condition diagnostics).
    # Computed by forward_model.py from LME official history; passed through as-is.
    if e.get('forward'):
        out['forward'] = e['forward']

    # peers — prefer EXPLICIT sourced fields; fall back to parsing prose only if absent.
    # Sorted newest-first by reported_iso; entries within 14 days of the report date flagged recent.
    _rd = _asof_date(e)
    earnings = []
    for p in e.get('earnings', []):
        comp = p.get('company','')
        hist = e.get('earnings_history', {}) or {}
        tk = _ticker(comp, hist)
        note = ' '.join(x for x in [p.get('headline'), p.get('readthrough')] if x)
        riso = p.get('reported_iso')
        try:
            recent = bool(riso) and (_rd - datetime.date.fromisoformat(riso)).days <= 14
        except ValueError:
            recent = False
        earnings.append({'company':re.sub(r'\s*\([^)]*\)','',comp).strip(),
                         'ticker':tk,'period':p.get('period'), **_peer_figures(p),
                         'reported':p.get('reported'),'reported_iso':riso,'recent':recent,
                         'url':p.get('url'),'note':note,
                         'headline':p.get('headline'),'readthrough':p.get('readthrough'),
                         'sentiment':p.get('sentiment'),'group':p.get('group'),
                         'history':hist.get(tk) if tk else None})
    earnings.sort(key=lambda x: x.get('reported_iso') or '0000-00-00', reverse=True)
    out['peers'] = {'earnings':earnings}

    # producers / trade / balance / sentiment (v4.1 additive passthroughs, 2026-07-31)
    out['producers'] = {'status': e.get('producer_status', []) or []}
    out['trade'] = e.get('trade_flows', {}) or {}

    # outlook
    o = e.get('outlook', {}) or {}
    consensus = []
    for c in o.get('consensus', []):
        raw = str(c.get('y2026') or '').strip()
        target = _num(c.get('target'))
        if target is None and 'target' not in c and not re.match(r'~?\s*[-−]', raw):
            mm = re.search(r'\$\s*(\d[\d,]*(?:\.\d+)?)', raw)
            target = pnum(mm.group(1)) if mm else None
            if target is not None and not 1500 <= target <= 6000: target = None
        horizon = c.get('horizon')
        if not horizon and target is not None:
            q = re.search(r'\bQ[1-4]\b', raw)
            horizon = f'{q.group()}-2026' if q else ('2026 average' if 'avg' in raw.lower() else '2026')
        consensus.append({'bank':c.get('source'),'target':target,'horizon':horizon,
                          'stance':c.get('stance'),'note':c.get('note'),'url':_first_url(c.get('url'))})
    DIR = {'positive':'up','bullish':'up','negative':'down','bearish':'down'}
    LEVEL = {'high':'High','medium':'Medium','low':'Low'}
    up, done = [], []
    for c in o.get('catalysts', []):
        label, text = str(c.get('date') or ''), str(c.get('event') or '')
        d = event_date(c.get('date_iso') or label, asof)
        status = c.get('status')
        if status not in ('upcoming','resolved'):
            if re.match(r'\s*(resolved|settled|located)', label, re.I) or re.match(r'\s*(resolved|settled)\b', text, re.I):
                status = 'resolved'
            elif re.search(r'ongoing|daily', label, re.I):
                status = 'upcoming'
            else:
                status = 'resolved' if d and d < asof else 'upcoming'
        if status == 'resolved' and d and (asof - d).days > 30:
            continue  # resolved entries leave the calendar after 30 days
        item = {'text':c.get('event'),'date':c.get('date'),
                'direction':DIR.get((c.get('direction') or c.get('impact') or '').split(' ')[0].lower(),'flat'),
                'impact':LEVEL.get((c.get('impact') or '').lower()),'status':status,'url':_first_url(c.get('url')),
                'date_iso':d.isoformat() if d else None}
        (up if status == 'upcoming' else done).append(item)
    up.sort(key=lambda x: x['date_iso'] or asof.isoformat())
    done.sort(key=lambda x: x['date_iso'] or '', reverse=True)
    catalysts = up + done
    TREND = {'up':'rising','down':'fading','flat':'stable'}
    risks = []
    for r in o.get('risks', []):
        risks.append({'title':r.get('title') or short_title(r.get('risk')),
                      'text':r.get('risk'), 'url':_first_url(r.get('url')),'likelihood':(r.get('likelihood') or '').lower().capitalize() or None,
                      'impact':(r.get('impact') or '').lower().capitalize() or None,
                      'trend':TREND.get((r.get('trend') or '').lower())})
    out['outlook'] = {'consensus':consensus,'catalysts':catalysts,'risks':risks, 'balance': o.get('balance', []) or [], 'sentiment_history': o.get('sentiment_history', []) or []}

    # sources: only references the published content cites, plus the last 45 days; one row per URL
    cited = set()
    def _collect(node):
        if isinstance(node, dict):
            for v in node.values(): _collect(v)
        elif isinstance(node, list):
            for v in node: _collect(v)
        elif isinstance(node, str):
            cited.update(u.rstrip('.,);]') for u in re.findall(r'https?://[^\s)\]"]+', node))
    _collect(out)
    raw_refs = []
    for s in e.get('sources', []):
        if isinstance(s,list) and s:
            name = str(s[0]); url = _first_url(s[1], s[0]) if len(s)>=2 else _first_url(s[0])
            ds = [d for d in find_dates(name, asof) if d <= asof]
            raw_refs.append((max(ds) if ds else datetime.date.min, name, url))
    raw_refs.sort(key=lambda x: x[0], reverse=True)
    for c in consensus:  # keep the newest reference naming each forecaster
        bank = (c['bank'] or '').split(' (')[0]
        hit = next((u for _,n,u in raw_refs if bank and bank.lower() in n.lower() and u), None)
        if hit: cited.add(hit)
    refs, seen = [], set()
    for d, name, url in raw_refs:
        key = url or name
        if key in seen or not (url in cited or 'westmetall.com' in (url or '') or (asof - d).days <= 45): continue
        seen.add(key); refs.append({'name':name,'url':url})
    if not any('westmetall.com' in (r['url'] or '') for r in refs):  # the price source is always listed
        refs.insert(0, {'name':'Westmetall - LME official prices and stocks','url':'https://www.westmetall.com/en/markdaten.php'})
    out['sources'] = {'caveats':e.get('caveats', []),'references':refs}
    return _walk(out, american)
