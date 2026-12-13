# Daily data refresh - 2026-12-13 (SUNDAY, ~02:35 UTC; LME shut). Board CARRIED on the FRIDAY 11-Dec official (latest session, verified this run).
# Cache-busted EN + DE overviews both show 11-Dec (Al 2,975.00/2,757.00/209,425; MTLE 1.08280) and the Al per-metal table's newest row is 11-Dec (no later row).
# No lme_series / metals_series / price_history roll (same session). Text, news, producer_status asof, EW review, caveats refreshed.
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-12-13'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"
S_ST="https://straits.live/briefs/2026-12-13"; L_ST="Straits Daily Brief - Strait of Hormuz, 13-Dec-2026 (status 'Closed'; latest transit count still 2 on 6-Dec, stale; 87 AIS-visible vessels holding in the Hormuz/Gulf box at 23:30 UTC, a floor; UKMTO: outbound tanker hit by an unidentified projectile off Khasab on 11-Dec, crew safe; India confirmed a tanker with 19 Indian seafarers targeted, crew safe; IRGC/Mehr claim of a supertanker mine strike unconfirmed; AI-assisted)"
S_CI="https://www.alcircle.com/news/century-aluminum-s-oklahoma-smelter-could-double-us-output-the-4-billion-inola-project-moves-closer-to-fid-122327"; L_CI="AL Circle (about 12-Dec-2026) - Century Aluminum/EGA Inola, Oklahoma smelter (750,000 t/yr, about $4bn, EGA 60%/Century 40%, DOE grant up to $500m) moves toward FID: power talks with PSO near final documentation, financing terms largely agreed; air permit pending with ODEQ; town moratorium and a smelting-ban referendum on 07-Apr-2027; no FID date"
S_HB="https://www.alcircle.com/news/haldia-port-handles-the-first-ever-sandheads-transhipment-with-51-578-tonnes-of-guinean-bauxite-122322"; L_HB="AL Circle (11-Dec-2026) - Haldia Dock Complex's first Sandheads transhipment: about 51,578 t of Guinean metallurgical bauxite lightered from a Cape-size vessel for discharge at Visakhapatnam"
S_MJ="https://www.mining.com/web/marubeni-sees-japan-aluminum-premiums-at-100-250-in-2027/"

def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==2975.0 and B['LME 3-month']['cur']==2757.0 and B['LME warehouse stock (t)']['cur']==209425
assert d['lme_series'][-1]==["11-Dec",2975.0,2757.0,209425] and d['metals_series']['asof']=='2026-12-11'

REPL=[
 ("COMPILED SATURDAY 12-DECEMBER-2026 ABOUT 02:40 LONDON. THERE IS NO LME RING ON SATURDAY, SO THE BOARD IS THE FRIDAY 11-DECEMBER-2026 LME OFFICIAL - THE LATEST PUBLISHED SESSION AND THE CORRECT FIGURE TO CARRY UNTIL MONDAY 14-DECEMBER; it ROLLED ONE SESSION this run (the Thursday 10-December official is the PREVIOUS column).",
  "COMPILED SUNDAY 13-DECEMBER-2026 ABOUT 02:35 LONDON. THERE IS NO LME RING AT THE WEEKEND, SO THE BOARD IS THE FRIDAY 11-DECEMBER-2026 LME OFFICIAL - THE LATEST PUBLISHED SESSION AND THE CORRECT FIGURE TO CARRY UNTIL MONDAY 14-DECEMBER; it was CARRIED UNCHANGED this run (it rolled on 12-December; the Thursday 10-December official is the PREVIOUS column)."),
 ("(2) the aluminium, copper, nickel, zinc and lead per-metal daily tables all show 11-December as their newest row - no later row - and their 10-December rows match the stored values;",
  "(2) re-checked 13-December: the aluminium per-metal daily table shows 11-December as its newest row - no later row - with 10-December matching the stored values (the copper, nickel, zinc and lead tables were verified the same way on 12-December and the 13-December overviews still carry the identical 11-December figures);"),
 ("COMPILED SATURDAY 12-DECEMBER-2026, NO RING AT THE WEEKEND (LME BOARD ROLLED TO THE FRIDAY 11-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS).",
  "COMPILED SUNDAY 13-DECEMBER-2026, NO RING AT THE WEEKEND (LME BOARD CARRIED ON THE FRIDAY 11-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)."),
 ("REVIEWED 12-DECEMBER","REVIEWED 13-DECEMBER"),
]
cnt={}
def f(s):
    for a,b in REPL:
        if a in s: cnt[a[:45]]=cnt.get(a[:45],0)+s.count(a); s=s.replace(a,b)
    return s
for k in list(d.keys()):
    if k in ('report_date','ew','sources'): continue
    d[k]=walk(d[k],f)
print(cnt); assert len(cnt)==4,cnt

ms=d['metals_series']
ms['basis']=("Last fifteen PUBLISHED LME official cash sessions per metal, ending FRIDAY 11-DECEMBER-2026 (the latest published session; no ring at the weekend). CARRIED UNCHANGED ON SUNDAY 13-DECEMBER: the window (23-November to 11-December) rolled on 12-December, when the 11-December points were read from the Westmetall copper, nickel, zinc and lead per-metal tables; the 13-December English and German overviews still show the same 11-December session, so no newer point exists.")
for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1]==["11-Dec",12007.0] and len(i['hist'])==15
        i['src']=i['src'].replace("rolled ONE SESSION to the FRIDAY 11-DECEMBER-2026 session","ending on the FRIDAY 11-DECEMBER-2026 session (rolled 12-December; carried unchanged 13-December - no weekend ring)")

d['premium_outlook']=("UPDATE 13-DECEMBER: STILL NO Q1-2027 SETTLEMENT - an extended search on 13-December again found no report of an agreed Q1 premium; the latest coverage is producer offers of $195-220/t (14-24% below Q4's $255/t), a buyer citing spot deals below $150/t and a Marubeni forecast of $100-200/t (MINING.COM/Reuters). "+d['premium_outlook'])

NEW="HELD 13-DECEMBER AT 10/25/65: no new session at the weekend (the board stays on the 11-December official, three-month $2,757.00), so the weights set on 12-December are unchanged. "
for s in d['outlook']['scenarios']:
    assert s['drivers'].startswith("MOVED 12-DECEMBER TO 10/25/65"); s['drivers']=NEW+s['drivers']

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('STRAIT OF HORMUZ'):
        r['risk']+=" UPDATE 13-DECEMBER: Straits Daily Brief lists the strait as 'Closed'; 87 AIS-visible vessels holding in the Hormuz/Gulf box (a floor); UKMTO reported an outbound tanker hit by an unidentified projectile off Khasab on 11-December (crew safe) and India confirmed a tanker with 19 Indian crew was targeted (crew safe); an IRGC-attributed claim of a supertanker mine strike is unconfirmed. Attacks continue despite the oil market pricing de-escalation. Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE EX-CHINA RESTART PIPELINE'):
        r['risk']+=" UPDATE 13-DECEMBER: AL Circle reports the 750,000 t/yr Century Aluminum/EGA Inola (Oklahoma) smelter moving toward FID - power terms near final documentation and financing largely agreed - but its air permit is pending and a local smelting-ban referendum is set for 07-April-2027; no FID date. A long-dated supply item, not a 2027 balance factor. Trend unchanged."; hit+=1
assert hit==2,hit
for cat in d['outlook']['catalysts']:
    if cat['date']=='Dec 2026' and cat['event'].startswith('Q1-2027 JAPANESE'):
        cat['event']+=" UPDATE 13-DECEMBER: still no settlement found on an extended search."
d['outlook']['catalysts'].insert(1,{"date":"Wed 07-Apr-2027","event":"INOLA (OKLAHOMA) LOCAL REFERENDUM on a proposed smelting ban, coinciding with the end of the town's moratorium on heavy industrial construction - a gating item for the 750,000 t/yr Century Aluminum/EGA smelter, which has no FID date yet (AL Circle, about 12-December).","impact":"Mixed"})
d['outlook']['ai_analysis'].insert(0,"SUNDAY 13-DECEMBER, NO NEW SESSION: the board stays on the Friday 11-December official - three-month $2,757.00 (a 2026 low), cash $2,975.00, backwardation $218.00, visible stock 209,425 t (series low). Weekend news adds no price-moving fundamentals: Hormuz remains closed with fresh tanker attacks reported; the 750 kt Inola US smelter edges toward FID but faces permitting and a local referendum; Q1 MJP is still unsettled with offers at $195-220/t. Weights held at 10/25/65; Monday's official decides whether wave (v) extends toward 2,700.")

EWP="REVIEWED 13-DECEMBER (SUNDAY, NO NEW SESSION): the count is unchanged from 12-December - the base case (about 60%) remains wave (v) of C extending toward 2,700 then 2,633 after the 2,757.00 settle below 2,760; the alternate (about 40%) reads the $3.00 undercut as a throw-over, favoured by a settled close above 2,850. Invalidation of the count 3,097.50; of the bearish C-wave count 3,289. Confidence low until Monday's official confirms or rejects the break. "
EWL="REVIEWED 13-DECEMBER (SUNDAY, NO NEW SESSION): the weekly count is unchanged - the w/c 07-December close of 2,757.00 sits $7.00 above the 2,750 weekly trigger and inside the 2,700-2,850 completion zone; base case about 60%, alternate toward 2,633 about 40%. A weekly close below 2,750 makes the alternate preferred; above 2,994.50 favours a completed correction; the base case loses preference only on a weekly close above 3,110. Confidence moderate-to-low. "
for k,pfx in (('short_term',EWP),('long_term',EWL)):
    w=d['ew'][k]['writeup']; assert w.startswith('REVIEWED 12-DECEMBER'),k
    d['ew'][k]['writeup']=pfx+w
d['ew']['updated']=RD

for p in d['producer_status']:
    p['asof']=RD
    if p['name'].startswith('EGA'):
        p['update']=("UPDATED 13-DECEMBER (AL Circle, about 12-December): the 750,000 t/yr Inola, Oklahoma smelter (EGA 60% / Century Aluminum 40%, about $4bn, DOE grant up to $500m) is moving toward FID - power talks with Public Service Company of Oklahoma near final documentation and financing terms largely agreed - but its air permit is pending and a local smelting-ban referendum is set for 07-April-2027; no FID date. "+p['update'])

C=d['caveats']
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE FRIDAY 11-DECEMBER-2026 LME OFFICIAL, the latest published session. THIS SUNDAY 13-DECEMBER RUN CARRIES FRIDAY'S OFFICIAL BECAUSE THE LME IS SHUT AT THE WEEKEND - there is no Saturday or Sunday ring; the next official prints Monday 14-December at 13:20 London. Nothing was estimated or taken intraday. The board did NOT roll this run (it rolled on 12-December; 10-December forms the previous column), and the LME series, metals series, Copper input history and weekly price-history row are unchanged. "
 "The Trading Economics aluminium reference (about $2,748.75, -0.48% on 11-December) is a reference that tracks the forward, not an official, and is cited in text only.")
C[1]=("SOURCE CHECK THIS RUN (13-DECEMBER): the cache-busted Westmetall ENGLISH AND GERMAN overviews were both re-fetched and AGREE on the full 11-December session (aluminium cash 2,975.00, three-month 2,757.00, stock 209,425; copper 12,007.00/12,055.50; nickel 15,025.00/15,230.00; zinc 3,495.00/3,470.00; lead 1,872.50/1,886.00; EUR/USD MTLE 1.08280). The aluminium per-metal table was re-fetched and shows 11-December as its newest row with NO later row (10-, 09- and 08-December rows match the stored series), confirming the board is complete rather than lagging. The copper, nickel, zinc and lead per-metal tables were verified on 12-December and not re-fetched today; the identical overview figures confirm no newer session.")
hit=0
for i,cv in enumerate(C):
    if cv.startswith("MACRO ROWS ARE MIXED-SESSION"):
        C[i]=cv+" 13-DECEMBER NOTE: the Straits Daily Brief (13-December) quotes Brent settling at $84.77 (-6.00%) for the last session, against Trading Economics' $84.49 (-6.31%); the dashboard keeps the Trading Economics figure and notes the difference rather than averaging. Macro rows were not re-fetched on Sunday."; hit+=1
    elif cv.startswith("FETCH NOTE"):
        C[i]=("FETCH NOTE 13-DECEMBER (SUNDAY, MARKET SHUT): no authorised fetch was blocked. Westmetall EN and DE overviews and the aluminium per-metal table, AL Circle news (items dated 11- to about 12-December) and the Straits Daily Brief (13-December) were fetched; Trading Economics, SMM and the mining.com search page were not re-fetched (no weekend session; macro rows carried from 12-December). An extended WebSearch for a Q1-2027 JAPANESE PREMIUM settlement found NONE; producer offers remain $195-220/t, so the offer band is carried as pending. US premium rows are carried unchanged (no new named assessment). No inputs[].hist mark appended (no new session or settlement); no earnings_history back-fill this run."); hit+=1
assert hit==2,hit

d['so_what']={"line":"No new LME session this weekend: aluminium stays at Friday's 2026 low - three-month $2,757, cash $2,975, a $218 backwardation and LME stock at a 209,425 t series low - and Monday's official decides whether the break below $2,760 extends.",
 "points":[
 "WHAT MOVED: nothing on the LME - the market is shut, so the board carries the Friday 11-December official, re-verified this run. Three-month $2,757.00 is $3.00 under November's $2,760 low; cash $2,975.00 sits $218.00 above it (backwardation: nearby metal dearer than forward); visible stock is at a 209,425 t series low.",
 "WHY IT MATTERS: the forward is pressured by a dollar up seven straight weeks, a sharp Brent drop on de-escalation hopes and a heavy 2027 supply outlook, while scarce non-Russian warranted metal keeps prompt prices high - a split market rather than a uniform sell-off.",
 "48H DEVELOPMENTS: Hormuz remains closed with fresh tanker attacks reported off Oman; the 750,000 t/yr Inola smelter in Oklahoma edges toward an investment decision but faces permitting and a local referendum in April 2027; still no Q1-2027 Japanese premium settlement (offers $195-220/t, a forecast of $100-200/t).",
 "WHAT TO WATCH: Monday's 14-December official - a settle below $2,757 targets about $2,700 then $2,633, while a settle back above $2,850 would mark Friday's break as false; then the EU Circular Economy Act (15-December) and EU-India FTA signing (16-December)."]}

d['feed']=([
 {"when":"Sun 13-Dec","impact":"Bullish","text":"HORMUZ: listed closed; UKMTO reports tanker hit by projectile off Khasab (11-Dec); India confirms tanker with 19 Indian crew targeted, crew safe (Straits brief)."},
 {"when":"Sat 12-Dec","impact":"Bearish","text":"SUPPLY: 750 kt/yr Century/EGA Inola smelter moves toward FID; permit pending, local referendum 07-Apr-2027 (AL Circle)."},
 {"when":"Sun 13-Dec","impact":"Mixed","text":"LME: no weekend ring - board carried on the 11-December official (3M $2,757.00, cash $2,975.00, stock 209,425 t)."},
]+d['feed'])[:12]

d['news']=[
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish","url":S_ST,
  "headline":"HORMUZ ATTACKS CONTINUE DESPITE DE-ESCALATION HOPES (Straits Daily Brief, 13-December): the strait is listed as closed with 87 AIS-visible vessels holding position in the Hormuz/Gulf box; UKMTO reported an outbound tanker hit by an unidentified projectile off Khasab, Oman on 11-December (crew safe), and India confirmed a tanker with 19 Indian seafarers was targeted (crew safe). An IRGC-attributed claim of a supertanker mine strike is unconfirmed."},
 {"theme":"Supply","horizon":"12+ months","impact":"Bearish (long-dated supply)","url":S_CI,
  "headline":"US INOLA SMELTER EDGES TOWARD FID (AL Circle, about 12-December): the 750,000 t/yr Century Aluminum/EGA project in Oklahoma - enough to more than double US primary output - has power terms near final documentation and financing largely agreed, but its air permit is pending and the town holds a smelting-ban referendum on 07-April-2027; no FID date is set."},
 {"theme":"Raw materials","horizon":"0-6 months","impact":"Mixed","url":S_HB,
  "headline":"GUINEAN BAUXITE FLOWS TO INDIA'S EAST COAST (AL Circle, 11-December): Haldia Dock Complex carried out its first Sandheads transhipment, lightering about 51,578 t of Guinean metallurgical bauxite from a Cape-size vessel for discharge at Visakhapatnam - another sign of India's growing reliance on imported bauxite."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

d['sources'].insert(0,["Westmetall - LME official prices and stocks, 11-Dec-2026 session re-verified 13-Dec (EN and DE overviews agree; aluminium per-metal table newest row 11-Dec)",W])
for x in ([L_ST,S_ST],[L_CI,S_CI],[L_HB,S_HB]): d['sources'].append(x)
for x in ([L_ST,S_ST],[L_CI,S_CI]): d['outlook']['sources'].append(x)

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-12-11',2975.0,2757.0,209425]
ph['updated']=RD
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok')
