# Daily data refresh - 2026-12-21 (MONDAY ~02:40 UTC, BEFORE the LME ring; Monday's official prints 13:20 London).
# Board CARRIED on FRIDAY 18-Dec official (latest published). Cache-busted EN + DE overviews both show 18-Dec; Al per-metal newest row 18-Dec, no later row.
# No lme_series / metals_series / price_history roll (same session; no session yet in w/c 21-Dec). Macro (DXY, TTF, Brent), news, producer asof, EW review, caveats refreshed.
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-12-21'; assert d['report_date']=='2026-12-20'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"
S_ST="https://straits.live/briefs/2026-12-21"; L_ST="Straits Daily Brief - Strait of Hormuz, 21-Dec-2026 ('effectively closed to normal shipping'; IMF PortWatch 1 transit on 13-Dec vs ~85/day pre-crisis; 35 AIS-visible vessels holding at 00:00 UTC, flagged as an undercount; Reuters/Anadolu citing UKMTO: bulk carrier hit by a projectile in the strait 21-Dec, fire, attacker not identified; US-Iran talks via Qatari/Omani mediators, nothing signed; Brent $90.58 (+0.62%) at 23:44 UTC 20-Dec)"
S_AU="https://www.alcircle.com/news/aughinish-aluminas-180m-pre-tax-reversal-coincides-with-new-eu-export-reporting-rules-122420"; L_AU="AL Circle (19-Dec-2026) - Aughinish Alumina operator LARL 2025 accounts: pre-tax loss $60.7m on lower alumina prices, auditor going-concern uncertainty; EU 22nd sanctions package (adopted 17-Dec-2026) requires quarterly reporting of alumina sales to Russia (volumes, value, origin)"
S_DX="https://tradingeconomics.com/united-states/currency"; S_TTF="https://tradingeconomics.com/commodity/eu-natural-gas"; S_BR="https://tradingeconomics.com/commodity/brent-crude-oil"
S_TE="https://tradingeconomics.com/commodity/aluminum"
def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==2925.0 and B['LME 3-month']['cur']==2713.0 and B['LME warehouse stock (t)']['cur']==218350
assert d['lme_series'][-1]==["18-Dec",2925.0,2713.0,218350] and d['metals_series']['asof']=='2026-12-18'

REPL=[
 ("COMPILED SUNDAY 20-DECEMBER-2026 (ABOUT 02:40 UTC). THE BOARD IS THE FRIDAY 18-DECEMBER-2026 LME OFFICIAL - THE LAST SESSION OF THE WEEK AND THE LATEST PUBLISHED; there is no ring on Saturday or Sunday, so this board is carried until Monday 21-December's official prints at 13:20 London. It was CARRIED UNCHANGED this run (it rolled on 19-December; the Thursday 17-December official is the PREVIOUS column).",
  "COMPILED MONDAY 21-DECEMBER-2026 (ABOUT 02:40 UTC, BEFORE THE LONDON RING). THE BOARD IS THE FRIDAY 18-DECEMBER-2026 LME OFFICIAL - THE LATEST PUBLISHED SESSION; Monday 21-December's official prints at 13:20 London, after this run, so Friday's board is carried. It was CARRIED UNCHANGED this run (it rolled on 19-December; the Thursday 17-December official is the PREVIOUS column)."),
 ("COMPILED SUNDAY 20-DECEMBER-2026 (LME BOARD CARRIED ON THE FRIDAY 18-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION - NO WEEKEND RING;",
  "COMPILED MONDAY 21-DECEMBER-2026 (LME BOARD CARRIED ON THE FRIDAY 18-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION - MONDAY'S RING IS AFTER THIS RUN;"),
]
cnt={}
def f(s):
    for a,b in REPL:
        if a in s: cnt[a[:45]]=cnt.get(a[:45],0)+s.count(a); s=s.replace(a,b)
    return s
for k in list(d.keys()):
    if k in ('report_date','ew','sources'): continue
    d[k]=walk(d[k],f)
print(cnt); assert len(cnt)==2,cnt

ms=d['metals_series']
ms['basis']=("Last fifteen PUBLISHED LME official cash sessions per metal, ending FRIDAY 18-DECEMBER-2026 (the latest published session). CARRIED UNCHANGED ON MONDAY 21-DECEMBER (run before the 13:20 London official): the window (30-November to 18-December) rolled on 19-December from the cache-busted Westmetall English and German overviews; the 21-December English and German overviews still carry the identical 18-December figures.")
for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1]==["18-Dec",11866.0] and len(i['hist'])==15
        i['src']=i['src'].replace("carried unchanged 20-December - no weekend ring","carried unchanged 20- and 21-December - no weekend ring; Monday's official prints after the run")
        assert 'carried unchanged 20- and 21-December' in i['src']

d['premium_outlook']=("UPDATE 21-DECEMBER: STILL NO Q1-2027 SETTLEMENT - an extended search on 21-December found only the producer offers of $195-220/t (14-24% below Q4's $255/t), buyer reports of spot deals below $150/t and Marubeni's $100-200/t view; Japan's three-port stocks were 202,700 t at end-October, the lowest since March 2011. Q1 stays PENDING. "+d['premium_outlook'])

NEW="HELD 21-DECEMBER AT 10/25/65: no new session yet (the run precedes Monday's ring; the board stays on the 18-December official, three-month $2,713.00), so the weights are unchanged. "
for s in d['outlook']['scenarios']:
    assert s['drivers'].startswith("HELD 20-DECEMBER"); s['drivers']=NEW+s['drivers']

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('STRAIT OF HORMUZ'):
        r['risk']+=" UPDATE 21-DECEMBER: Reuters and Anadolu, citing UKMTO, report a bulk carrier hit by a projectile in the strait with a fire on board (attacker not identified) - the first maritime-authority-sourced incident after two days of unverified IRGC mine claims; US-Iran talks via Qatar and Oman continue with nothing signed. Trend held at UP."; hit+=1
    elif r['risk'].startswith('TARIFF POLICY'):
        r['risk']+=" UPDATE 21-DECEMBER: the EU's 22nd sanctions package (adopted 17-December) adds quarterly reporting of alumina sales to Russia (volumes, value, origin) rather than a ban; no change to the US Section 232 rate located. Trend held at FLAT."; hit+=1
assert hit==2,hit
for cat in d['outlook']['catalysts']:
    if cat['date']=='Dec 2026' and cat['event'].startswith('Q1-2027 JAPANESE'):
        cat['event']+=" UPDATE 21-DECEMBER: still no settlement found on an extended search."
d['outlook']['ai_analysis'].insert(0,"MONDAY 21-DECEMBER, BEFORE THE RING: the board stays on the Friday 18-December official - three-month $2,713.00 (YTD about -9.9%), cash $2,925.00, backwardation $212.00, visible stock 218,350 t - until Monday's 13:20 London official. Macro is mildly negative for the forward: the dollar index holds near 106.3, close to its highest since February 2025, ahead of this week's PCE data, while European gas fell back below EUR 70/MWh (about EUR 68.5) on record LNG arrivals - easing the energy-cost floor for EU smelters. Hormuz risk re-escalated with a UKMTO-reported projectile strike on a bulk carrier. Q1-2027 MJP still unsettled.")

EWP="REVIEWED 21-DECEMBER (MONDAY, BEFORE THE RING - NO NEW SESSION): the count is unchanged - base case (about 70%) wave (v) of C completes in the 2,633-2,600 zone; alternate (about 30%) the 2,669.00 low ended a throw-over, needing a settled close above 2,850. Invalidation of the count 3,097.50; of the bearish C-wave count 3,289. Confidence moderate-to-low; today's official is the next test. "
EWL="REVIEWED 21-DECEMBER (NO NEW SESSION): the weekly count is unchanged - the w/c 14-December close of 2,713.00 sits below the 2,750 trigger, so the extension toward the 78.6% retracement near 2,633 stays preferred (about 60%) over the 2,700-2,850 completion zone (about 40%). A weekly close above 2,994.50 would favour a completed correction; above 3,110 negates the deeper path. "
for k,pfx in (('short_term',EWP),('long_term',EWL)):
    w=d['ew'][k]['writeup']; assert w.startswith('REVIEWED 20-DECEMBER'),k
    d['ew'][k]['writeup']=pfx+w
d['ew']['updated']=RD

for p in d['producer_status']: p['asof']=RD

# macro
hit=0
for m in d['macro']:
    n=m['name']
    if n.startswith('Brent'):
        m['value']='90.76'; m['day']="about $90.76 (+0.83%) on the Trading Economics commodity table, 21-December (Asian trade); Straits Daily Brief shows $90.58 (+0.62%) at 23:44 UTC 20-December - the two marks differ by timing and are not averaged"
        m['note']="REFRESHED MONDAY 21-DECEMBER-2026: Brent holds near $90 after a roughly 5% weekly gain, supported by renewed attacks on Gulf shipping (a UKMTO-reported projectile strike on a bulk carrier in Hormuz on 21-December). SOURCE: "+S_TE+" ; "+S_ST; hit+=1
    elif n.startswith('European gas'):
        m['value']='68.5'; m['day']="about EUR 68.47/MWh (-4.5%) at Friday 18-December's close per Trading Economics (page sections differ: EUR 68.47-68.72; -4.2% to -4.5%); down about 23% on the month"
        m['note']="REFRESHED MONDAY 21-DECEMBER-2026 (Trading Economics): TTF fell back below EUR 70/MWh as record LNG arrivals, largely from the US, offset disrupted Qatari exports; EU storage about 56% on 16-December, the lowest for the time of year in at least a decade (Germany 44.8%). SOURCE: "+S_TTF; hit+=1
    elif n.startswith('US dollar index'):
        m['value']='106.29'; m['day']="about 106.29 on 21-December (flat on the day; +1.9% on the month, +8.1% on the year, Trading Economics)"
        m['note']="REFRESHED MONDAY 21-DECEMBER-2026 (Trading Economics): the dollar held near its highest since February 2025 on safe-haven demand amid Middle East shipping attacks, after the Fed's December 25 bp hike and signalled further 2027 increases; the PCE inflation gauge is due this week. A firm dollar weighs on dollar-priced metals. SOURCE: "+S_DX; hit+=1
assert hit==3,hit

C=d['caveats']
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE FRIDAY 18-DECEMBER-2026 LME OFFICIAL, the latest published session. THIS MONDAY 21-DECEMBER RUN (ABOUT 02:40 UTC) CARRIES FRIDAY'S OFFICIAL BECAUSE MONDAY'S OFFICIAL PRINTS AT 13:20 LONDON, AFTER THE RUN - the board is the latest published, not lagging. Nothing was estimated or taken intraday. The board did NOT roll this run (it rolled on 19-December); 17-December forms the previous column. Reference marks seen in the press (Trading Economics aluminium about $2,744.20 for 18-December) are not officials and are not used in the board.")
C[1]=("SOURCE CHECK THIS RUN (21-DECEMBER): the cache-busted Westmetall ENGLISH AND GERMAN overviews were both re-fetched and AGREE on the full 18-December session (aluminium 2,925.00/2,713.00/218,350 (+325); copper 11,866.00/11,920.00/345,150; nickel 14,805.00/15,010.00/271,914; zinc 3,536.50/3,523.00/144,700; lead 1,847.00/1,872.00/228,825; tin 41,150.00/41,225.00/3,390; EUR/USD MTLE 1.07060). The English aluminium per-metal table was re-fetched and shows 18-December as its newest row with NO later row; its 17-, 16-, 15-, 14- and 11-December rows match the stored series.")
hit=0
for i,cv in enumerate(C):
    if cv.startswith("FETCH NOTE"):
        C[i]=("FETCH NOTE 21-DECEMBER (MONDAY, BEFORE THE RING): no authorised fetch was blocked. Westmetall EN and DE overviews and the English aluminium per-metal table, the Straits Daily Brief (21-December), AL Circle news, SMM news and Trading Economics (aluminium, dollar index, EU gas) were fetched directly; the Q1-2027 MJP status was checked by an extended WebSearch (no settlement - Q1 stays PENDING). One SMM article link (Steel Dynamics guidance) returned 404 and is not used. No new smelter operational change was located for 19-21 December. No inputs[].hist mark appended (no new session, no newly published input mark located). IRGC claims of tanker strikes are reported, not verified; the 21-December bulk-carrier strike is UKMTO-sourced via Reuters/Anadolu."); hit+=1
    elif cv.startswith("MACRO ROWS ARE MIXED-SESSION"):
        C[i]=("MACRO UPDATE 21-DECEMBER: Brent ($90.76, Trading Economics 21-December), TTF (EUR 68.5, 18-December close) and the dollar index (106.29, 21-December) were refreshed this run; EUR/USD stays on the 18-December LME fixing. Other macro rows keep their labelled dates. "+cv); hit+=1
assert hit==2,hit

d['so_what']={"line":"Aluminium starts the week on Friday's sub-$2,750 close - three-month $2,713, cash $2,925, a $212 backwardation - with a near-record dollar and renewed Hormuz shipping attacks framing Monday's official, which decides whether the slide extends toward about $2,633.",
 "points":[
 "WHAT MOVED: nothing on the LME yet - this run precedes Monday's 13:20 London official, so the board carries the Friday 18-December session, re-verified this run. Three-month $2,713.00 is $44 above the 15-December low of $2,669.00; cash $2,925.00 sits $212.00 above it (backwardation: nearby metal dearer than forward); visible stock 218,350 t.",
 "WHY IT MATTERS: prompt metal stays tight while the forward is weighed by 2027 surplus forecasts and a dollar index near 106.3, close to its highest since February 2025; European gas back below EUR 70/MWh eases the energy-cost floor for EU smelters.",
 "48H DEVELOPMENTS: a bulk carrier was hit by a projectile in the Strait of Hormuz (UKMTO via Reuters/Anadolu) as the strait stays effectively closed; the EU's 22nd sanctions package adds quarterly reporting of alumina sales to Russia; Canada's 25% surtax on Russian-content aluminium is in force since 17-December; no Q1-2027 Japanese premium settlement yet (offers $195-220/t, spot talk below $150/t).",
 "WHAT TO WATCH: today's official - a three-month settle below $2,669 opens about $2,633-2,600, a settle back above $2,850 would signal a false break; the January backwardation; US PCE data this week; any Q1 MJP settlement."]}

d['feed']=([
 {"when":"Mon 21-Dec","impact":"Bullish (logistics)","text":"HORMUZ: bulk carrier hit by a projectile in the strait, fire on board (UKMTO via Reuters/Anadolu); strait still effectively closed (Straits brief)."},
 {"when":"Mon 21-Dec","impact":"Bearish","text":"MACRO: dollar index about 106.29, near its highest since Feb-2025; TTF about EUR 68.5/MWh, down ~23% on the month (Trading Economics)."},
 {"when":"Mon 21-Dec","impact":"Mixed","text":"LME: board carried on the 18-December official before Monday's ring (3M $2,713.00, cash $2,925.00, stock 218,350 t)."},
]+d['feed'])[:12]

d['news']=[
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish (logistics)","url":S_ST,
  "headline":"BULK CARRIER STRUCK IN HORMUZ AS STRAIT STAYS CLOSED (Straits Daily Brief, 21-December): Reuters and Anadolu, citing UKMTO, report a bulk carrier was hit by a projectile in the strait, causing a fire; neither identifies the attacker. IMF PortWatch still shows one transit on 13-December against about 85 a day pre-crisis, with 35 AIS-visible vessels holding in the watch box (an undercount). US-Iran talks through Qatari and Omani mediators continue with nothing signed; Brent about $90.6. Dry-bulk exposure matters for Gulf alumina, bauxite and metal flows."},
 {"theme":"Macro","horizon":"0-3 months","impact":"Bearish","url":S_DX,
  "headline":"DOLLAR HOLDS NEAR 106, GAS FALLS BELOW EUR 70 (Trading Economics, 21-December): the dollar index sits about 106.29, near its highest since February 2025, on safe-haven demand and a hawkish Fed (25 bp hike in December, more signalled for 2027), with PCE inflation data due this week - a headwind for dollar-priced metals. Dutch TTF gas fell about 4.5% to roughly EUR 68.5/MWh on record LNG arrivals, though EU storage (about 56%) is the lowest for the time of year in at least a decade."},
 {"theme":"Sanctions / alumina","horizon":"0-6 months","impact":"Mixed","url":S_AU,
  "headline":"EU 22ND SANCTIONS PACKAGE ADDS ALUMINA-TO-RUSSIA REPORTING (AL Circle, 19-December): the package adopted on 17-December requires operators with Russian commercial ties to report alumina sales to Russia every quarter (volumes, value, origin). It coincides with 2025 accounts for the operator of Ireland's Aughinish refinery showing a $60.7m pre-tax loss on lower alumina prices and an auditor going-concern uncertainty. Reporting rather than a ban leaves Atlantic alumina flows intact for now."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

d['sources'].insert(0,["Westmetall - LME official prices and stocks, 18-Dec-2026 session re-verified 21-Dec before Monday's ring (EN and DE overviews agree; aluminium per-metal table newest row 18-Dec)",W])
for x in ([L_ST,S_ST],[L_AU,S_AU],["Trading Economics - US dollar index, 21-Dec-2026 (about 106.29)",S_DX],["Trading Economics - EU natural gas TTF, 18/21-Dec-2026 (about EUR 68.5/MWh; EU storage ~56% on 16-Dec)",S_TTF]): d['sources'].append(x)
for x in ([L_ST,S_ST],[L_AU,S_AU]): d['outlook']['sources'].append(x)

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-12-18',2925.0,2713.0,218350]
ph['updated']=RD
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok')
