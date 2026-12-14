# Daily data refresh - 2026-12-14 (MONDAY, ~02:35 UTC, BEFORE the LME ring; Monday's official prints 13:20 London).
# Board CARRIED on the FRIDAY 11-Dec official: cache-busted EN + DE overviews both show 11-Dec (Al 2,975.00/2,757.00/209,425; MTLE 1.08280);
# Al per-metal table newest row 11-Dec (no later row). No lme_series / metals_series / price_history roll (same session).
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-12-14'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"
S_ST="https://straits.live/briefs/2026-12-14"; L_ST="Straits Daily Brief - Strait of Hormuz, 14-Dec-2026 (status 'Closed'; last transit count 2 on 6-Dec; 55 AIS-visible vessels holding at 00:00 UTC, a floor given weaker AIS reception; IRGC claims via Tasnim/Anadolu of five tankers striking mines, disputed by CENTCOM and unverified; Brent about $84.96 late 13-Dec; AI-assisted)"
S_LME="https://www.alcircle.com/news/the-lme-aluminium-market-is-under-fire-as-physical-premiums-fall-and-backwardation-surges-122323"; L_LME="AL Circle (about 12/13-Dec-2026) - LME aluminium market 'under fire': European duty-paid premiums down about 34% in a month to about $375/t while backwardation surged (above $400/t on 23-Nov, highest since 1988); LME tightened rules twice; industry comment from Hammerer Aluminium Industries and Oddo BHF Metals"
S_NA="https://www.alcircle.com/news/alumina-shortage-looms-as-nalco-flags-supply-squeeze-despite-aluminium-surplus-122319"; L_NA="AL Circle (11-Dec-2026) - NALCO CMD says the alumina market may move to a 2027 shortage (reversing an earlier 1.3 Mt surplus forecast) while aluminium could see a 1.77 Mt surplus; LME-linked Platts alumina benchmark $403.59/t on 10-Dec; NALCO expects $400-420/t over coming quarters"
S_MJ="https://www.brecorder.com/news/40396703/global-aluminium-producers-seek-q1-premiums-of-190-203t-from-japan-buyers-sources-say"

def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==2975.0 and B['LME 3-month']['cur']==2757.0 and B['LME warehouse stock (t)']['cur']==209425
assert d['lme_series'][-1]==["11-Dec",2975.0,2757.0,209425] and d['metals_series']['asof']=='2026-12-11'

REPL=[
 ("COMPILED SUNDAY 13-DECEMBER-2026 ABOUT 02:35 LONDON. THERE IS NO LME RING AT THE WEEKEND, SO THE BOARD IS THE FRIDAY 11-DECEMBER-2026 LME OFFICIAL - THE LATEST PUBLISHED SESSION AND THE CORRECT FIGURE TO CARRY UNTIL MONDAY 14-DECEMBER; it was CARRIED UNCHANGED this run",
  "COMPILED MONDAY 14-DECEMBER-2026 ABOUT 02:35 LONDON, BEFORE THE RING. MONDAY'S OFFICIAL PRINTS AT 13:20 LONDON, SO THE BOARD IS STILL THE FRIDAY 11-DECEMBER-2026 LME OFFICIAL - THE LATEST PUBLISHED SESSION; it was CARRIED UNCHANGED this run"),
 ("(2) re-checked 13-December: the aluminium per-metal daily table shows 11-December as its newest row",
  "(2) re-checked 14-December: the aluminium per-metal daily table shows 11-December as its newest row"),
 ("COMPILED SUNDAY 13-DECEMBER-2026, NO RING AT THE WEEKEND (LME BOARD CARRIED ON THE FRIDAY 11-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS).",
  "COMPILED MONDAY 14-DECEMBER-2026 BEFORE THE RING (LME BOARD CARRIED ON THE FRIDAY 11-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)."),
 ("REVIEWED 13-DECEMBER","REVIEWED 14-DECEMBER"),
]
cnt={}
def f(s):
    for a,b in REPL:
        if a in s: cnt[a[:45]]=cnt.get(a[:45],0)+s.count(a); s=s.replace(a,b)
    return s
for k in list(d.keys()):
    if k in ('report_date','ew','sources'): continue
    d[k]=walk(d[k],f)
print(cnt)

ms=d['metals_series']
ms['basis']=("Last fifteen PUBLISHED LME official cash sessions per metal, ending FRIDAY 11-DECEMBER-2026 (the latest published session; Monday 14-December's official prints at 13:20 London, after this run). CARRIED UNCHANGED ON 13 AND 14-DECEMBER: the window (23-November to 11-December) rolled on 12-December from the Westmetall copper, nickel, zinc and lead per-metal tables; the 14-December English and German overviews still show the same 11-December session, so no newer point exists.")
for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1]==["11-Dec",12007.0] and len(i['hist'])==15
        i['src']=i['src'].replace("carried unchanged 13-December - no weekend ring","carried unchanged 13 and 14-December - no newer published official")

# Alumina: LME-linked Platts benchmark $403.59 on 10-Dec (AL Circle/NALCO)
for a in d['alumina']:
    if a['name'].startswith('LME Alumina'):
        a['val']=403.59; a['asof']='10-Dec-26'; a['trend']='flat'
        a['src']=("UPDATED 14-DECEMBER to $403.59/t for 10-December, the LME-linked Platts alumina benchmark quoted by AL Circle in its 11-December NALCO report ("+S_NA+"); prior mark $404.00/t on 01-December, so essentially flat above $400/t. "+a['src'])

d['premium_outlook']=("UPDATE 14-DECEMBER: STILL NO Q1-2027 SETTLEMENT - an extended search on 14-December again found no report of an agreed Q1 premium; producers' offers remain $195-220/t (14-24% below Q4's $255/t), a buyer cites spot deals below $150/t and Marubeni forecasts $100-200/t. AL Circle also reports European duty-paid premiums down about 34% in a month to about $375/t - physical weakness spreading beyond Japan. "+d['premium_outlook'])

NEW="HELD 14-DECEMBER AT 10/25/65: no new session before Monday's ring (the board stays on the 11-December official, three-month $2,757.00; Trading Economics' forward reference about $2,748.75), so the weights set on 12-December are unchanged. "
for s in d['outlook']['scenarios']:
    assert s['drivers'].startswith("HELD 13-DECEMBER AT 10/25/65"); s['drivers']=NEW+s['drivers']

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('STRAIT OF HORMUZ'):
        r['risk']+=" UPDATE 14-DECEMBER: Straits Daily Brief still lists the strait as 'Closed' (last transit count 2 on 6-December); 55 AIS-visible vessels holding (a floor, AIS reception weaker); the IRGC claims five tankers struck mines (Tasnim, Anadolu), which CENTCOM disputes - unverified. Trend held at UP."; r['trend']='up'; hit+=1
assert hit==1,hit
for cat in d['outlook']['catalysts']:
    if cat['date']=='Dec 2026' and cat['event'].startswith('Q1-2027 JAPANESE'):
        cat['event']+=" UPDATE 14-DECEMBER: still no settlement found on an extended search."
d['outlook']['ai_analysis'].insert(0,"MONDAY 14-DECEMBER, BEFORE THE RING: the board stays on the Friday 11-December official - three-month $2,757.00 (a 2026 low), cash $2,975.00, backwardation $218.00, visible stock 209,425 t (series low). Physical signals keep softening - European duty-paid premiums are down about a third in a month and Q1 Japanese offers of $195-220/t remain unsettled - while alumina holds above $400/t and NALCO flags a possible 2027 alumina shortage, a cost-side support. Weights held at 10/25/65; today's 13:20 official decides whether wave (v) extends toward 2,700.")

EWP="REVIEWED 14-DECEMBER (MONDAY, BEFORE THE RING): the count is unchanged - base case (about 60%) wave (v) of C extending toward 2,700 then 2,633 after the 2,757.00 settle below 2,760; alternate (about 40%) reads the $3.00 undercut as a throw-over, favoured by a settled close above 2,850. Invalidation of the count 3,097.50; of the bearish C-wave count 3,289. Confidence low until today's official confirms or rejects the break. "
EWL="REVIEWED 14-DECEMBER (MONDAY, BEFORE THE RING): the weekly count is unchanged - the w/c 07-December close of 2,757.00 sits $7.00 above the 2,750 weekly trigger and inside the 2,700-2,850 completion zone; base case about 60%, alternate toward 2,633 about 40%. A weekly close below 2,750 makes the alternate preferred; above 2,994.50 favours a completed correction; the base case loses preference only on a weekly close above 3,110. Confidence moderate-to-low. "
for k,pfx in (('short_term',EWP),('long_term',EWL)):
    w=d['ew'][k]['writeup']; assert w.startswith('REVIEWED 13-DECEMBER'),k
    d['ew'][k]['writeup']=pfx+w
d['ew']['updated']=RD

for p in d['producer_status']: p['asof']=RD

C=d['caveats']
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE FRIDAY 11-DECEMBER-2026 LME OFFICIAL, the latest published session. THIS MONDAY 14-DECEMBER RUN IS COMPILED ABOUT 02:35 LONDON, BEFORE THE RING - Monday's official prints at 13:20 London - so Friday's official is the latest available and is carried. Nothing was estimated or taken intraday. The board did NOT roll this run (it rolled on 12-December; 10-December forms the previous column), and the LME series, metals series, Copper input history and weekly price-history row are unchanged. "
 "The Trading Economics aluminium reference (about $2,748.75, -0.48% on 11-December, page updated 14-December) is a reference that tracks the forward, not an official, and is cited in text only.")
C[1]=("SOURCE CHECK THIS RUN (14-DECEMBER): the cache-busted Westmetall ENGLISH AND GERMAN overviews were both re-fetched and AGREE on the full 11-December session (aluminium cash 2,975.00, three-month 2,757.00, stock 209,425; copper 12,007.00/12,055.50; nickel 15,025.00/15,230.00; zinc 3,495.00/3,470.00; lead 1,872.50/1,886.00; EUR/USD MTLE 1.08280). The aluminium per-metal table was re-fetched and shows 11-December as its newest row with NO later row (10-, 09-, 08- and 07-December rows match the stored series), confirming the board is complete rather than lagging. The copper, nickel, zinc and lead per-metal tables were verified on 12-December and not re-fetched; the identical overview figures confirm no newer session.")
hit=0
for i,cv in enumerate(C):
    if cv.startswith("MACRO ROWS ARE MIXED-SESSION"):
        C[i]=cv+" 14-DECEMBER NOTE: the Straits Daily Brief (14-December) shows Brent about $84.96 (+0.22%) late on 13-December, an early-week indication only; the dashboard keeps Trading Economics' 11-December $84.49 close."; hit+=1
    elif cv.startswith("FETCH NOTE"):
        C[i]=("FETCH NOTE 14-DECEMBER (MONDAY, BEFORE THE RING): the mining.com search page returned HTTP 403 and was not retried; fallback = AL Circle news, SMM (metal.com) headlines and WebSearch. SMM's overnight-market article returned 404, so no SHFE mark was refreshed. Westmetall EN and DE overviews and the aluminium per-metal table, Trading Economics aluminium, AL Circle news and the Straits Daily Brief (14-December) were fetched. An extended WebSearch for a Q1-2027 JAPANESE PREMIUM settlement found NONE (an undated MarketScreener '$195' headline matches the Q1-2026 settlement and is disregarded). The LME Alumina row was updated to $403.59/t (10-December, AL Circle). No inputs[].hist mark appended (no new session or settlement); no earnings_history back-fill this run."); hit+=1
assert hit==2,hit

d['so_what']={"line":"Aluminium starts the week on Friday's 2026 low - three-month $2,757, cash $2,975, a $218 backwardation and LME stock at a 209,425 t series low - with physical premiums softening and today's 13:20 London official deciding whether the break below $2,760 extends.",
 "points":[
 "WHAT MOVED: nothing on the LME yet - this run precedes Monday's ring, so the board carries the Friday 11-December official, re-verified this run. Three-month $2,757.00 is $3.00 under November's $2,760 low; cash $2,975.00 sits $218.00 above it (backwardation: nearby metal dearer than forward); visible stock is at a 209,425 t series low.",
 "WHY IT MATTERS: the physical market is weakening even as the prompt LME spread stays wide - European duty-paid premiums have fallen about a third in a month to about $375/t and Q1 Japanese offers of $195-220/t are still unsettled - while alumina holds above $400/t, keeping smelter costs high.",
 "48H DEVELOPMENTS: Hormuz is still listed closed, with unverified IRGC claims of tanker mine strikes disputed by CENTCOM; NALCO warns the alumina market could tip into shortage in 2027 as new smelters start; still no Q1-2027 Japanese premium settlement.",
 "WHAT TO WATCH: today's 14-December official - a settle below $2,757 targets about $2,700 then $2,633, while a settle back above $2,850 would mark Friday's break as false; then the EU Circular Economy Act (15-December) and EU-India FTA signing (16-December)."]}

d['feed']=([
 {"when":"Mon 14-Dec","impact":"Bullish","text":"HORMUZ: still listed closed; IRGC claims five tankers hit mines, disputed by CENTCOM - unverified (Straits brief)."},
 {"when":"Sun 13-Dec","impact":"Bearish","text":"PREMIUMS: European duty-paid premiums down about 34% in a month to about $375/t while LME backwardation stays wide (AL Circle)."},
 {"when":"Fri 11-Dec","impact":"Bullish (cost)","text":"ALUMINA: NALCO flags possible 2027 alumina shortage; LME-linked Platts benchmark $403.59/t on 10-Dec (AL Circle)."},
 {"when":"Mon 14-Dec","impact":"Mixed","text":"LME: before the ring - board carried on the 11-December official (3M $2,757.00, cash $2,975.00, stock 209,425 t)."},
]+d['feed'])[:12]

d['news']=[
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish","url":S_ST,
  "headline":"HORMUZ STILL CLOSED, MINE-STRIKE CLAIMS DISPUTED (Straits Daily Brief, 14-December): the strait remains listed as closed (last transit count 2 on 6-December) with 55 AIS-visible vessels holding position, a floor because AIS reception has weakened. Iran's Revolutionary Guard claimed five tankers struck mines (Tasnim, Anadolu); CENTCOM disputed the claim and none is verified. Brent was about $84.96 late on 13-December after Friday's 6% drop."},
 {"theme":"Premiums","horizon":"0-3 months","impact":"Bearish (premiums)","url":S_LME,
  "headline":"PHYSICAL PREMIUMS FALL AS LME BACKWARDATION STAYS WIDE (AL Circle, about 12/13-December): European duty-paid premiums fell about 34% over the past month to about $375/t, while the LME cash-to-three-month spread topped $400/t on 23-November (the highest since 1988) before the exchange tightened its rules twice. Industry participants quoted say the gap between a tight exchange and a well-supplied physical market questions LME price formation."},
 {"theme":"Alumina","horizon":"6-12 months","impact":"Bullish (cost)","url":S_NA,
  "headline":"NALCO FLAGS A POSSIBLE 2027 ALUMINA SHORTAGE (AL Circle, 11-December): the NALCO chairman says new smelters in the Middle East, Indonesia and Vietnam could tip alumina into deficit next year, reversing a 1.3 Mt surplus forecast, even as aluminium faces a 1.77 Mt surplus; the LME-linked Platts alumina benchmark was $403.59/t on 10-December and NALCO expects $400-420/t over coming quarters."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

d['sources'].insert(0,["Westmetall - LME official prices and stocks, 11-Dec-2026 session re-verified 14-Dec (EN and DE overviews agree; aluminium per-metal table newest row 11-Dec)",W])
for x in ([L_ST,S_ST],[L_LME,S_LME],[L_NA,S_NA]): d['sources'].append(x)
for x in ([L_ST,S_ST],[L_LME,S_LME],[L_NA,S_NA]): d['outlook']['sources'].append(x)

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-12-11',2975.0,2757.0,209425]
ph['updated']=RD
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok')
