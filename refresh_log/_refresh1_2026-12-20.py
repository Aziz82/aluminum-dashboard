# Daily data refresh - 2026-12-20 (SUNDAY ~02:40 UTC; LME shut). Board CARRIED on the FRIDAY 18-Dec official (verified this run).
# Cache-busted EN + DE overviews both show 18-Dec (Al 2,925.00/2,713.00/218,350 +325; MTLE 1.07060); Al per-metal table newest row 18-Dec (no later row), 17/16/15/14/11-Dec rows match stored.
# No lme_series / metals_series / price_history roll (same session). Text, news, producer_status asof, EW review, caveats refreshed.
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-12-20'; assert d['report_date']=='2026-12-19'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"
S_ST="https://straits.live/briefs/2026-12-20"; L_ST="Straits Daily Brief - Strait of Hormuz, 20-Dec-2026 (listed 'Closed'; IMF PortWatch 1 transit on 13-Dec vs ~85/day pre-crisis; 32 AIS-visible vessels holding in the watch box at 23:30 UTC, flagged as an undercount; IRGC claims two more tankers hit mines - unconfirmed by any maritime authority; Brent settled $90.02 (+0.40%) Friday)"
S_CA="https://www.alcircle.com/news/canada-expands-25-aluminium-tariff-to-non-us-goods-with-russian-inputs-122421"; L_CA="AL Circle (about 19/20-Dec-2026) - Canada amends its Steel and Aluminum Goods Surtax Order (PC 2026-1269, effective 17-Dec-2026): 25% surtax extended to non-US aluminium goods where Russia (as well as China) supplied the largest or second-largest share of primary metal or where it was last melted and cast; certificate of origin required"
S_NV="https://www.alcircle.com/news/novelis-produces-first-aluminium-ingots-at-5-billion-bay-minette-recycling-and-rolling-plant-122410"; L_NV="AL Circle (18-Dec-2026) - Novelis casts first ingots (12-Dec) at its $5bn Bay Minette, Alabama recycling and rolling plant; 600,000 t/yr rolled capacity at full run; commercial production expected Q2 calendar 2027"
S_MJ="https://www.mining.com/web/marubeni-sees-japan-aluminum-premiums-at-100-250-in-2027/"
def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==2925.0 and B['LME 3-month']['cur']==2713.0 and B['LME warehouse stock (t)']['cur']==218350
assert d['lme_series'][-1]==["18-Dec",2925.0,2713.0,218350] and d['metals_series']['asof']=='2026-12-18'

REPL=[
 ("COMPILED SATURDAY 19-DECEMBER-2026 (ABOUT 02:40 UTC). THE BOARD IS THE FRIDAY 18-DECEMBER-2026 LME OFFICIAL - THE LAST SESSION OF THE WEEK AND THE LATEST PUBLISHED; there is no ring on Saturday or Sunday, so this board is carried until Monday 21-December's official prints at 13:20 London. It ROLLED ONE SESSION (the Thursday 17-December official is the PREVIOUS column).",
  "COMPILED SUNDAY 20-DECEMBER-2026 (ABOUT 02:40 UTC). THE BOARD IS THE FRIDAY 18-DECEMBER-2026 LME OFFICIAL - THE LAST SESSION OF THE WEEK AND THE LATEST PUBLISHED; there is no ring on Saturday or Sunday, so this board is carried until Monday 21-December's official prints at 13:20 London. It was CARRIED UNCHANGED this run (it rolled on 19-December; the Thursday 17-December official is the PREVIOUS column)."),
 ("COMPILED SATURDAY 19-DECEMBER-2026 (LME BOARD ROLLED TO THE FRIDAY 18-DECEMBER OFFICIAL,",
  "COMPILED SUNDAY 20-DECEMBER-2026 (LME BOARD CARRIED ON THE FRIDAY 18-DECEMBER OFFICIAL,"),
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
ms['basis']=("Last fifteen PUBLISHED LME official cash sessions per metal, ending FRIDAY 18-DECEMBER-2026 (the latest published session; no ring at the weekend). CARRIED UNCHANGED ON SUNDAY 20-DECEMBER: the window (30-November to 18-December) rolled on 19-December, when the 18-December points were read from the cache-busted Westmetall English and German overviews; the 20-December English and German overviews still carry the identical 18-December figures.")
for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1]==["18-Dec",11866.0] and len(i['hist'])==15
        i['src']=i['src'].replace("rolled ONE SESSION to the FRIDAY 18-DECEMBER-2026 session","ending on the FRIDAY 18-DECEMBER-2026 session (rolled 19-December; carried unchanged 20-December - no weekend ring)")
        assert 'carried unchanged 20-December' in i['src']

d['premium_outlook']=("UPDATE 20-DECEMBER: STILL NO Q1-2027 SETTLEMENT - an extended search on 20-December ('Japanese aluminium buyers agree premium January-March 2027') again found only producer offers of $195-220/t (14-24% below Q4's $255/t) and Marubeni's $100-200/t forecast; an undated MarketScreener headline citing '$195' could not be verified as a settlement and is not used. Q1 stays PENDING. "+d['premium_outlook'])

NEW="HELD 20-DECEMBER AT 10/25/65: no new session at the weekend (the board stays on the 18-December official, three-month $2,713.00), so the weights set on 19-December are unchanged. "
for s in d['outlook']['scenarios']:
    assert s['drivers'].startswith("HELD 19-DECEMBER"); s['drivers']=NEW+s['drivers']

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('STRAIT OF HORMUZ'):
        r['risk']+=" UPDATE 20-DECEMBER: Straits Daily Brief still lists the strait 'Closed' (one transit on 13-December per IMF PortWatch); the IRGC claims two more tankers struck mines (unconfirmed by any maritime authority) and Iranian statements say the closure continues until US conditions are met. Trend held at UP."; hit+=1
    elif r['risk'].startswith('TARIFF POLICY'):
        r['risk']+=" UPDATE 20-DECEMBER: Canada extended its 25% aluminium surtax to non-US goods containing Russian (as well as Chinese) primary metal, effective 17-December (PC 2026-1269; origin certificate required) - another melt-and-cast rule fragmenting regional pricing, but no change to the US Section 232 rate was located. Trend held at FLAT."; hit+=1
assert hit==2,hit
for cat in d['outlook']['catalysts']:
    if cat['date']=='Dec 2026' and cat['event'].startswith('Q1-2027 JAPANESE'):
        cat['event']+=" UPDATE 20-DECEMBER: still no settlement found on an extended search."
d['outlook']['ai_analysis'].insert(0,"SUNDAY 20-DECEMBER, NO NEW SESSION: the board stays on the Friday 18-December official - three-month $2,713.00 (YTD about -9.9%), cash $2,925.00, backwardation $212.00, visible stock 218,350 t. The week closed below the $2,750 weekly trigger, so the deeper weekly path toward about $2,633 stays preferred. Weekend news adds trade-policy friction rather than price-moving fundamentals: Canada widened its 25% surtax to Russian-content metal, Hormuz remains closed with unverified mine-strike claims, and Novelis cast first ingots at its 600 kt/yr Bay Minette rolling plant. Q1-2027 MJP still unsettled.")

EWP="REVIEWED 20-DECEMBER (SUNDAY, NO NEW SESSION): the count is unchanged from 19-December - base case (about 70%) wave (v) of C completes in the 2,633-2,600 zone; alternate (about 30%) the 2,669.00 low ended a throw-over, needing a settled close above 2,850. Invalidation of the count 3,097.50; of the bearish C-wave count 3,289. Confidence moderate-to-low; Monday's official is the next test. "
EWL="REVIEWED 20-DECEMBER (SUNDAY, NO NEW SESSION): the weekly count is unchanged - the w/c 14-December close of 2,713.00 sits below the 2,750 trigger, so the extension toward the 78.6% retracement near 2,633 stays preferred (about 60%) over the 2,700-2,850 completion zone (about 40%). A weekly close above 2,994.50 would favour a completed correction; above 3,110 negates the deeper path. "
for k,pfx in (('short_term',EWP),('long_term',EWL)):
    w=d['ew'][k]['writeup']; assert w.startswith('REVIEWED 19-DECEMBER'),k
    d['ew'][k]['writeup']=pfx+w
d['ew']['updated']=RD

hit=0
for p in d['producer_status']:
    p['asof']=RD
    if p['name'].startswith('US / Canada trade policy'):
        p['update']=("UPDATED 20-DECEMBER (AL Circle): Canada amended its Steel and Aluminum Goods Surtax Order (PC 2026-1269, effective 17-December) to apply its 25% surtax to non-US aluminium goods, including extrusions, where Russia or China supplied the largest or second-largest share of the primary metal or where the metal was last melted and cast; importers need an origin certificate, US-origin goods stay exempt. "+p['update']); hit+=1
assert hit==1

C=d['caveats']
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE FRIDAY 18-DECEMBER-2026 LME OFFICIAL, the latest published session. THIS SUNDAY 20-DECEMBER RUN CARRIES FRIDAY'S OFFICIAL BECAUSE THE LME IS SHUT AT THE WEEKEND - there is no Saturday or Sunday ring; the next official prints Monday 21-December at 13:20 London. Nothing was estimated or taken intraday. The board did NOT roll this run (it rolled on 19-December); 17-December forms the previous column. Reference marks seen in the press (Trading Economics aluminium about $2,744.20 for 18-December) are not officials and are not used in the board.")
C[1]=("SOURCE CHECK THIS RUN (20-DECEMBER): the cache-busted Westmetall ENGLISH AND GERMAN overviews were both re-fetched and AGREE on the full 18-December session (aluminium 2,925.00/2,713.00/218,350 (+325); copper 11,866.00/11,920.00/345,150; nickel 14,805.00/15,010.00/271,914; zinc 3,536.50/3,523.00/144,700; lead 1,847.00/1,872.00/228,825; tin 41,150.00/41,225.00/3,390; EUR/USD MTLE 1.07060). The English aluminium per-metal table was re-fetched and shows 18-December as its newest row with NO later row; its 17-, 16-, 15-, 14- and 11-December rows match the stored series. The copper, nickel, zinc and lead per-metal tables were not re-fetched; both overviews carry their full session with stock changes.")
hit=0
for i,cv in enumerate(C):
    if cv.startswith("FETCH NOTE"):
        C[i]=("FETCH NOTE 20-DECEMBER (SUNDAY, MARKET SHUT): no authorised fetch was blocked. Westmetall EN and DE overviews and the English aluminium per-metal table, the Straits Daily Brief (20-December) and AL Circle news (items to about 20-December) were fetched directly; the Q1-2027 MJP status was checked by an extended WebSearch (no settlement - Q1 stays PENDING). Trading Economics, SMM and the mining.com search page were not re-fetched (no weekend session; macro rows carried from 19-December; the Straits brief quotes Brent's Friday settle at $90.02 against Trading Economics' $90.48 - the difference is noted, not averaged). No new smelter operational change was located for 19-20 December. No inputs[].hist mark appended (no new session, no newly published input mark). Iranian claims of mine strikes are reported, not verified."); hit+=1
assert hit==1

d['so_what']={"line":"No LME session this weekend: aluminium holds Friday's close below $2,750 - three-month $2,713, cash $2,925, a $212 backwardation - and Monday's official decides whether the slide extends toward about $2,633.",
 "points":[
 "WHAT MOVED: nothing on the LME - the market is shut, so the board carries the Friday 18-December official, re-verified this run. Three-month $2,713.00 is $44 above the 15-December 2026 low of $2,669.00; cash $2,925.00 sits $212.00 above it (backwardation: nearby metal dearer than forward); visible stock 218,350 t.",
 "WHY IT MATTERS: prompt metal stays tight while the forward is weighed by 2027 surplus forecasts and a firmer dollar - the week closed below the $2,750 weekly trigger, so the chart lean is toward a deeper dip.",
 "48H DEVELOPMENTS: Canada widened its 25% aluminium surtax to non-US goods made with Russian primary metal (effective 17-December); Hormuz remains closed with unverified mine-strike claims; Novelis cast first ingots at its 600,000 t/yr Bay Minette rolling plant (commercial output from Q2-2027); still no Q1-2027 Japanese premium settlement (offers $195-220/t).",
 "WHAT TO WATCH: Monday 21-December's official - a three-month settle below $2,669 opens about $2,633-2,600, a settle back above $2,850 would signal a false break; the January backwardation; any Q1 MJP settlement."]}

d['feed']=([
 {"when":"Sun 20-Dec","impact":"Mixed","text":"TRADE: Canada extends 25% aluminium surtax to non-US goods with Russian primary metal, effective 17-Dec (PC 2026-1269; AL Circle)."},
 {"when":"Sun 20-Dec","impact":"Bullish (logistics)","text":"HORMUZ: still listed closed; IRGC claims two more tanker mine strikes, unconfirmed; Brent settled $90.02 Friday (Straits brief)."},
 {"when":"Sun 20-Dec","impact":"Mixed","text":"LME: no weekend ring - board carried on the 18-December official (3M $2,713.00, cash $2,925.00, stock 218,350 t)."},
]+d['feed'])[:12]

d['news']=[
 {"theme":"Trade policy","horizon":"0-6 months","impact":"Mixed","url":S_CA,
  "headline":"CANADA EXTENDS 25% ALUMINIUM SURTAX TO RUSSIAN-CONTENT METAL (AL Circle): an amendment to Canada's Steel and Aluminum Goods Surtax Order (PC 2026-1269), effective 17-December, applies the 25% surtax to non-US aluminium goods, including extrusions, where Russia or China supplied the largest or second-largest share of the primary metal or where it was last melted and cast. Importers must certify origin or the surtax applies; US-origin goods remain exempt. It tightens melt-and-cast tracing in North America and adds friction for third-country semis."},
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish (logistics)","url":S_ST,
  "headline":"HORMUZ STILL CLOSED; NEW MINE-STRIKE CLAIMS UNVERIFIED (Straits Daily Brief, 20-December): IMF PortWatch recorded one transit on 13-December against about 85 a day pre-crisis; the IRGC claims two more tankers struck mines and caught fire, with no maritime-authority confirmation, and Iranian statements say the closure continues until US conditions are met. Brent settled at $90.02 (+0.40%) on Friday."},
 {"theme":"Demand","horizon":"6-12 months","impact":"Mixed","url":S_NV,
  "headline":"NOVELIS CASTS FIRST INGOTS AT $5BN BAY MINETTE PLANT (AL Circle, 18-December): the Alabama recycling and rolling plant cast its first ingots on 12-December during cast-house commissioning; at full run it adds 600,000 t/yr of rolled capacity for can, automotive and specialty products and can process more than 15 billion used beverage cans a year. Commercial production is expected in Q2 of calendar 2027 - supportive for US scrap and sheet-ingot demand."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

d['sources'].insert(0,["Westmetall - LME official prices and stocks, 18-Dec-2026 session re-verified 20-Dec (EN and DE overviews agree; aluminium per-metal table newest row 18-Dec)",W])
for x in ([L_ST,S_ST],[L_CA,S_CA],[L_NV,S_NV]): d['sources'].append(x)
for x in ([L_ST,S_ST],[L_CA,S_CA]): d['outlook']['sources'].append(x)

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-12-18',2925.0,2713.0,218350]
ph['updated']=RD
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok')
