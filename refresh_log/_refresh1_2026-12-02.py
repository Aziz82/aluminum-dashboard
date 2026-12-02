# Daily data refresh - 2026-12-02 (WEDNESDAY, ~02:40 UTC, BEFORE the 13:20 ring). Board ROLLED ONE SESSION to the TUESDAY 01-Dec LME official.
# Cache-busted EN + DE overviews agree on 01-Dec (Al cash 2,905.00 / 3M 2,818.00 / stock 213,025; MTLE 1.09090); Al, Cu, Ni, Zn, Pb per-metal
# tables all show 01-Dec as newest row with 30-Nov/27-Nov rows matching stored values. First December session: avg columns stay = completed November means.
# Spread NARROWED 123.00 -> 87.00 while three-month ROSE (+12.00) -> OPPOSITE directions. No EW trigger (2,760 < 2,818 < 2,994.50).
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-12-02'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"
S_ST="https://straits.live/briefs/2026-12-02"; L_ST="Straits Daily Brief - Strait of Hormuz, 02-Dec-2026 (effectively closed; 3 transits on 29-Nov per IMF PortWatch vs 85/day pre-crisis; 69 AIS-visible vessels holding; IRGC claims its mines struck 3 tankers (unconfirmed); a tanker reportedly hit by a drone 01-Dec, crew safe; report that Iran offered to reopen within two days if US conditions are met - no agreement; AI-assisted)"
S_BR="https://tradingeconomics.com/commodity/brent-crude-oil"; L_BR="Trading Economics - Brent about $95.07/bbl on 02-Dec-2026 (+0.30%), held above $94 after a sharp rise on Iranian claims that three tankers struck mines; down about 8% over the month"
S_TD="https://tradingeconomics.com/united-states/currency"; L_TD="Trading Economics - Dollar index about 104.75 on 02-Dec-2026, near its highest since March 2025; JOLTS openings 7.739m vs 7.43m expected, ISM manufacturing 55.4; markets price a high probability of a 25bp Fed hike"
S_TE="https://tradingeconomics.com/commodity/aluminum"; L_TE="Trading Economics - Aluminum about $2,831.80/t on 01-Dec-2026 (+1.46%; -8.49% on the month; CFD reference after the official); forecast about $2,764 end-Q4 and $2,587 in 12 months"
S_EGA="https://www.alcircle.com/news/ega-restarts-all-404-cells-of-potline-1-as-al-taweelah-smelter-restoration-reaches-75-122174"; L_EGA="AL Circle - EGA restarts all 404 cells of potline 1 as Al Taweelah smelter restoration reaches 75% (987 of 1,262 cells; full restart targeted Q1-2027) (01-Dec-2026)"
S_EU="https://www.alcircle.com/news/us-tariffs-on-50-of-eu-metal-exports-breach-15-cap-putting-transatlantic-aluminum-and-steel-trade-deal-under-pressure-122181"; L_EU="AL Circle - US tariffs on 50% of EU metal exports breach 15% cap, putting transatlantic aluminium and steel trade deal under pressure (Regulation (EU) 2026/1455: Commission report due 01-Dec; EU may act if duties above 15% persist after 31-Dec) (01-Dec-2026)"
S_BX="https://www.alcircle.com/news/imported-bauxite-market-in-the-us-watches-jamaicas-lng-duty-relief-and-guineas-proposed-export-quotas-closely-122175"; L_BX="AL Circle - Imported bauxite market in the US watches Jamaica's LNG duty relief and Guinea's proposed export quotas (01-Dec-2026)"
S_MJ="https://www.spglobal.com/energy/en/news-research/latest-news/metals/101326-japanese-q4-aluminum-premium-falls-35-to-255mt-cif-japan"; L_MJ="S&P Global Commodity Insights - Japanese Q4 aluminum premium falls 35% to $255/mt CIF Japan; some participants expect Q1-2027 MJP talks in a $190-200/mt CIF Japan range (13-Oct-2026)"

def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==2929.0 and B['LME 3-month']['cur']==2806.0
nov_c,nov_m,nov_s,nov_sp=B['LME Cash settlement']['avg'],B['LME 3-month']['avg'],B['LME warehouse stock (t)']['avg'],B['Cash-to-3M spread']['avg']
NAV={m['name']:m['avg'] for m in d['metals_detail']}
pc,pm,ps=2929.0,2806.0,215025
cash,m3,stk=2905.0,2818.0,213025
spr=cash-m3; psp=pc-pm; assert spr==87.0 and psp==123.0 and ps-2000==stk
ytd=(m3/3010.5-1)*100
CU=(12292.0,12310.0,352275); NI=(16030.0,16185.0,277134); ZN=(3707.0,3602.0,142475); PB=(1843.0,1873.0,244025)
CU0=(12177.0,12173.0,346175); NI0=(15720.0,15850.0,275604); ZN0=(3715.0,3592.5,142475); PB0=(1835.0,1860.0,248650)
R=d['metals_series']['rows']; assert d['metals_series']['asof']=='2026-11-30'
for k,c0 in (('CU',CU0),('NI',NI0),('ZN',ZN0),('PB',PB0)): assert R[k][-1]==c0[0],k

VER=("COMPILED WEDNESDAY 02-DECEMBER-2026 ABOUT 02:40 LONDON, BEFORE THE RING (WEDNESDAY'S OFFICIAL PRINTS 13:20 LONDON). THE BOARD IS THE TUESDAY 01-DECEMBER-2026 LME OFFICIAL - THE LATEST PUBLISHED SESSION AND THE FIRST SESSION OF DECEMBER; it ROLLED ONE SESSION this run (the Monday 30-November official is the PREVIOUS column). "
 "COMPLETENESS CHECKS: (1) the cache-busted Westmetall ENGLISH AND GERMAN overviews were BOTH fetched and AGREE on the full 01-December official for all metals with stocks and FX (EUR/USD MTLE 1.09090); (2) the aluminium, copper, nickel, zinc and lead per-metal daily tables all show 01-December as their newest row and their 30-November rows match the stored values; (3) aluminium stock reconciles (-2,000 t). "
 "The whole board sits on ONE UNIFORM SESSION (01-December). AVERAGE COLUMNS remain the completed NOVEMBER-2026 official means (21 sessions, 02- to 30-November) - the prior-month average.")
ALT=(f" TUESDAY 01-DECEMBER (the board): CASH SETTLED $2,905.00, DOWN $24.00 FROM MONDAY'S $2,929.00; THREE-MONTH SETTLED $2,818.00, UP $12.00 OR {(m3/pm-1)*100:.2f}% FROM $2,806.00 - $58.00 above the 2,760.00 low; $192.50 BELOW the first-published 2026 three-month official of $3,010.50 (year to date {ytd:+.2f}%). "
 "THE BACKWARDATION NARROWED $36.00 TO $87.00 - a thirty-fourth straight backwardation and the twenty-third above $15.00. Three-month ROSE while the spread NARROWED - OPPOSITE directions (the forward firmed as the prompt premium eased). "
 "VISIBLE LME STOCK FELL 2,000 t TO 213,025 t - nine straight draws and a NEW SERIES LOW. The Trading Economics aluminium reference showed about $2,831.80 (+1.46%) later on 01-December - a CFD reference after the official, cited in text only.")
d['kpi_cards']=[
 {"label":"LME CASH ($/t)","value":"2,905.0","pos":False,"delta":VER+ALT+f" November's official cash mean was ${nov_c:,.2f}; cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it."},
 {"label":"LME 3-MONTH ($/t)","value":"2,818.0","pos":True,"delta":VER+ALT+" ELLIOTT: three-month firmed to 2,818.00, holding the rebound from the 2,760.00 settlement of 25-November; no rule break and no trigger - the low is a CANDIDATE wave (v) end but is not promoted to a confirmed pivot until a settled close back above 2,994.50 (completed C wave). A settled close below 2,760 resumes wave (v); above 3,097.50 negates the count; daily invalidation of the bearish count remains 3,289."},
 {"label":"CASH-TO-3M SPREAD ($/t)","value":"+87.0","pos":True,"delta":VER+f" CONVENTION: CASH ABOVE THREE-MONTH IS BACKWARDATION; CASH BELOW THREE-MONTH IS CONTANGO. Cash $2,905.00 against three-month $2,818.00 is an $87.00 BACKWARDATION, down $36.00 from $123.00 on 30-November. THREE-MONTH ROSE WHILE THE SPREAD NARROWED (OPPOSITE DIRECTIONS). It stays above the published $15.00 reversal condition for a twenty-third session and is a thirty-fourth straight backwardation; a contango beyond $24.50 would reverse the structural signal. The completed November mean spread was a ${nov_sp:,.2f} backwardation."},
 {"label":"LME STOCK (t)","value":"213,025","pos":True,"delta":VER+f" VISIBLE LME ALUMINIUM STOCK FELL 2,000 t TO 213,025 t ON 01-DECEMBER - nine straight draws and a NEW SERIES LOW. November's mean stock was {nov_s:,} tonnes; the level is {nov_s-stk:,} t below it."},
]
d['benchmark']=[
 {"name":"LME Cash settlement","cur":cash,"prev":pc,"avg":nov_c,"note":VER+ALT+f" AVERAGE COLUMN = the completed NOVEMBER-2026 official cash mean of ${nov_c:,.2f} (21 sessions); cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it. PREVIOUS COLUMN = the 30-November official."},
 {"name":"LME 3-month","cur":m3,"prev":pm,"avg":nov_m,"note":VER+f" THREE-MONTH SETTLED $2,818.00, UP $12.00 FROM THE 30-NOVEMBER $2,806.00 - $76.00 BELOW the 2,894 weekly 61.8% and $176.50 BELOW 2,994.50; $192.50 BELOW the 02-January three-month official (year-to-date {ytd:+.2f}%). AVERAGE COLUMN = the completed NOVEMBER-2026 official three-month mean of ${nov_m:,.2f}; three-month sits ${abs(nov_m-m3):,.2f} "+("below" if m3<nov_m else "above")+" it."},
 {"name":"LME warehouse stock (t)","cur":stk,"prev":ps,"avg":nov_s,"note":VER+f" STOCK DOWN 2,000 t TO 213,025 t on 01-December - nine straight draws and a NEW SERIES LOW. AVERAGE COLUMN = the November-2026 mean of {nov_s:,} tonnes; level {nov_s-stk:,} tonnes below it."},
 {"name":"Cash-to-3M spread","cur":spr,"prev":psp,"avg":nov_sp,"note":VER+f" AN $87.00 BACKWARDATION, DOWN $36.00 FROM $123.00 ON 30-NOVEMBER. CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. AVERAGE COLUMN = the November-2026 mean spread of ${nov_sp:,.2f}. On 01-December three-month ROSE $12.00 while cash fell $24.00 and the spread NARROWED - OPPOSITE directions for the forward and the spread. REVERSAL CONDITION (a BACKWARDATION BEYOND $15.00 on a settled official): confirmed 23-October, lost 27-October, regained 28-October, lost 29-October, regained 30-October, held every session since - latest $147.50, $123.00 and $87.00."},
 {"name":"EUR/USD LME fixing","cur":1.0909,"prev":1.0899,"avg":1.1465,"note":VER+" THE LME EURO FIXING WAS 1.09090 ON 01-DECEMBER (30-November 1.08990), with the dollar index about 104.75 on 02-December (Trading Economics). PREVIOUS COLUMN = the 30-November fixing. AVERAGE CAVEAT: this cell still carries the AUGUST-2026 mean (1.1465) because a full later-month fixing series was not available from the public source; it is labelled rather than estimated."},
]
d['outlook']['forward_path']=[
 {"tenor":"Cash (01-Dec official)","price":"2,905.0","basis":"THE TUESDAY 01-DECEMBER-2026 OFFICIAL CASH SETTLEMENT OF $2,905.00, DOWN $24.00 (30-November $2,929.00). Next print Wednesday 02-December 13:20 London."},
 {"tenor":"3-month (01-Dec official)","price":"2,818.0","basis":"THE 01-DECEMBER-2026 OFFICIAL THREE-MONTH OF $2,818.00, UP $12.00 - $58.00 above the 2,760.00 low."},
 {"tenor":"Cash-to-3M structure","price":"+87.0 (BACKWARDATION)","basis":"An $87.00 BACKWARDATION, narrowed from $123.00; the forward firmed while the spread eased (opposite directions) on 01-December."},
 {"tenor":"Visible LME stock","price":"213,025 t","basis":f"DOWN 2,000 t on 01-December, nine straight draws and a new series low; November mean {nov_s:,} t."},
]
d['outlook']['curve_note']=("THE PROMPT PREMIUM KEEPS EASING BUT STAYS A BACKWARDATION. On the 01-December official cash $2,905.00 sits $87.00 ABOVE three-month $2,818.00, a BACKWARDATION narrowed from $123.00 on 30-November and $147.50 on 27-November, after the LME cut its aluminium Tom-Next lending threshold from 50% to 30% on 25-November. "
 "CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. Since 30-October every session has been a backwardation above $15.00; the late-November/early-December sequence read $331.50, $89.00, $159.50, $147.50, $123.00 and now $87.00. "
 f"READ: the forward firmed $12.00 while cash fell $24.00 - the spread and the three-month moved in OPPOSITE directions, consistent with the lending rule taking some heat out of the prompt even as visible stock drew to a 213,025 t series low. The completed November mean spread was ${nov_sp:,.2f}; a contango beyond $24.50 would be the bearish structural confirmation.")
assert d['chart_price_axis']==[2600,3450] and d['chart_stock_axis']==[190000,255000]
d['chart_stock_axis']=[180000,255000]   # re-bracketed early: 213,025 t is falling ~2,000 t/session toward the 190,000 floor
ls=d['lme_series']; assert ls[-1][0]=='30-Nov' and len(ls)==15
d['lme_series']=ls[1:]+[["01-Dec",cash,m3,stk]]
assert all(180000<r[3]<255000 and 2600<r[1]<3450 and 2600<r[2]<3450 for r in d['lme_series'])
d['metals_board']=[
 {"name":"Aluminium","price":m3,"day":round((m3/pm-1)*100,2),"ytd":round(ytd,2)},
 {"name":"Copper","price":CU[1],"day":round((CU[1]/CU0[1]-1)*100,2),"ytd":round((CU[1]/12511-1)*100,2)},
 {"name":"Nickel","price":NI[1],"day":round((NI[1]/NI0[1]-1)*100,2),"ytd":round((NI[1]/16915-1)*100,2)},
 {"name":"Zinc","price":ZN[1],"day":round((ZN[1]/ZN0[1]-1)*100,2),"ytd":round((ZN[1]/3130.5-1)*100,2)},
 {"name":"Lead","price":PB[1],"day":round((PB[1]/PB0[1]-1)*100,2),"ytd":round((PB[1]/2008-1)*100,2)}]
mh=d['metals_history']; assert mh['labels'][-1]=='now'
mh['al'][-1]=round(mh['al'][-1]*m3/pm,1); mh['cu'][-1]=round(mh['cu'][-1]*CU[1]/CU0[1],1); mh['ni'][-1]=round(mh['ni'][-1]*NI[1]/NI0[1],1)
# zn/pb: 'now' was the completed November cash average; December month-to-date average = the single 01-Dec session (same method as 03-Nov)
mh['zn'][-1]=round(mh['zn'][-1]*ZN[0]/NAV['Zinc'],1); mh['pb'][-1]=round(mh['pb'][-1]*PB[0]/NAV['Lead'],1)
ms=d['metals_series']
for k,c in (('CU',CU),('NI',NI),('ZN',ZN),('PB',PB)): R[k]=R[k][1:]+[c[0]]; assert len(R[k])==15
ms['asof']='2026-12-01'
ms['basis']=("Last fifteen PUBLISHED LME official cash sessions per metal, ending TUESDAY 01-DECEMBER-2026 (the latest published session). THE WINDOW ROLLED ONE SESSION THIS RUN: 10-November dropped and 01-December appended, so the window is 11-November to 01-December. The 01-December points were read directly from the Westmetall copper, nickel, zinc and lead per-metal tables on 02-December, whose 30-November rows match the stored series.")
ms['src']=["Westmetall - LME official cash settlements, per-metal tables and English/German overviews (01-December-2026 session)",W]
AVGNOTE=" AVERAGE COLUMN: the completed NOVEMBER-2026 mean of official cash (21 sessions, 02- to 30-November, from the Westmetall per-metal table) - the prior-month average for December. No reference or contract-for-difference mark is used in this panel."
def chg(a,b): return "unchanged" if a==b else f"{'up' if a>b else 'down'} ${abs(a-b):,.2f} or {abs(a/b-1)*100:.2f}%"
MD=[
 ("Copper",CU,CU0," STRUCTURE: an $18.00 CONTANGO (30-November a $4.00 backwardation). Stock rose 6,100 t to 352,275 t."),
 ("Nickel",NI,NI0," STRUCTURE: CONTANGO $155.00 (30-November $130.00). Stock rose 1,530 t to 277,134 t."),
 ("Zinc",ZN,ZN0," STRUCTURE: BACKWARDATION $105.00 (30-November $122.50). Stock unchanged at 142,475 t. Zinc remains the strongest metal on this board year to date."),
 ("Lead",PB,PB0," STRUCTURE: CONTANGO $30.00 (30-November $25.00). Stock fell 4,625 t to 244,025 t."),
]
CROSS=(f" CROSS-METAL 01-DECEMBER: a broad forward rebound - three-month nickel {(NI[1]/NI0[1]-1)*100:+.2f}%, copper {(CU[1]/CU0[1]-1)*100:+.2f}%, lead {(PB[1]/PB0[1]-1)*100:+.2f}%, aluminium {(m3/pm-1)*100:+.2f}% and zinc {(ZN[1]/ZN0[1]-1)*100:+.2f}%, despite a firm dollar (about 104.75, Trading Economics 02-December). The LME euro fixing was 1.0909.")
d['metals_detail']=[{"name":n,"cash":c[0],"m3":c[1],"avg":NAV[n],"src":VER+AVGNOTE+f" {n.upper()} 01-DECEMBER: cash ${c[0]:,.2f}, {chg(c[0],c0[0])} from 30-November; three-month ${c[1]:,.2f}, {chg(c[1],c0[1])}."+txt+f" November cash mean ${NAV[n]:,.2f}; cash sits ${abs(c[0]-NAV[n]):,.2f} "+("above" if c[0]>NAV[n] else "below")+" it."+CROSS,"src_url":W} for (n,c,c0,txt) in MD]

for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1][0]=='30-Nov' and i['hist'][0][0]=='10-Nov'
        i['hist']=i['hist'][1:]+[["01-Dec",CU[0]]]; assert i['hist'][0][0]=='11-Nov' and [v for _,v in i['hist']]==R['CU']
        i['val']="~12,310.00 (3M); 12,292.00 (cash) $/t"; i['ratio']="~12,292.00 $/t cash vs LME 3M 12,310.00 $/t"; i['trend']='up'
        i['src']=("LME official cash settlement, rolled ONE SESSION to the TUESDAY 01-DECEMBER-2026 session at $12,292.00 (30-November $12,177.00). 10-November dropped and 01-December appended, so the series is the last fifteen published official cash sessions, 11-November to 01-December - the same window as the LME Board sparklines. Official settlement only, from the Westmetall copper per-metal table. "
                  f"Copper structure for context: an $18.00 contango on 01-December; stock 352,275 t; November official cash mean ${NAV['Copper']:,.2f}.")
d['inputs_summary']=("UPDATE 02-DECEMBER: Copper rolled one session to the Tuesday 01-December LME official cash of $12,292.00 (window 11-November to 01-December). No new carbon, fluoride, silicon or magnesium mark was located (gaps stay gaps; the December Shandong anode tender has not been located). Raw materials: Jamaica's Senate approved duty-free LNG imports for bauxite and alumina producers, and Guinea's proposed bauxite export quotas are being watched by US importers (AL Circle, 01-December). Energy: Brent about $95 on 02-December after Iranian claims of tankers striking mines (Trading Economics). "+d['inputs_summary'])

tl=0.5*cash; resid=2403-tl; share=tl/2403*100
N1="COMPILED TUESDAY 01-DECEMBER-2026 BEFORE THE RING (LME BOARD ROLLED TO THE MONDAY 30-NOVEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; NOVEMBER AVERAGES ROLLED IN)."
X1="COMPILED WEDNESDAY 02-DECEMBER-2026 BEFORE THE RING (LME BOARD ROLLED TO THE TUESDAY 01-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)."
REPL=[(N1,X1),
 ("0.50 times the 30-November official cash of $2,929.00, or $1,464.50, DOWN $27.00 against the 27-November figure used previously",f"0.50 times the 01-December official cash of $2,905.00, or ${tl:,.2f}, DOWN ${1464.50-tl:,.2f} against the 30-November figure used previously"),
 ("residual market leg of $938.50, so 60.9%",f"residual market leg of ${resid:,.2f}, so {share:.1f}%"),
 ("the 30-November aluminium three-month of $2,806.00 is 14.19%",f"the 01-December aluminium three-month of $2,818.00 is {398.24/m3*100:.2f}%"),
 ("REVIEWED 01-DECEMBER: no newer public disclosure","REVIEWED 02-DECEMBER: no newer public disclosure"),
 ("REVIEWED 01-DECEMBER. NO NEW DATED","REVIEWED 02-DECEMBER. NO NEW DATED")]
cnt={}
def f(s):
    for a,b in REPL:
        if a in s: cnt[a[:30]]=cnt.get(a[:30],0)+s.count(a); s=s.replace(a,b)
    return s
for k in list(d.keys()):
    if k in ('report_date','ew','sources','kpi_cards','benchmark','metals_detail'): continue
    d[k]=walk(d[k],f)
print(cnt); assert len(cnt)==6,cnt
assert N1 not in json.dumps(d,ensure_ascii=False)

d['lme_commentary']=("DECEMBER OPENS WITH A FIRMER FORWARD AND A THINNER PROMPT PREMIUM. Tuesday 01-December: cash $2,905.00 (-$24.00), three-month $2,818.00 (+$12.00), backwardation $87.00 (from $123.00) - the forward and the spread moved in OPPOSITE directions - and visible stock 213,025 t, a ninth straight draw and a new series low. "
 "Three-month holds $58.00 above the 2,760.00 low but sits below the 2,894 weekly 61.8% and well below 2,994.50. All five base metals firmed on the forward, led by nickel (+2.11%) and copper (+1.13%). The Trading Economics CFD reference was about $2,831.80 after the official - a reference, not used on the board. "
 f"Average columns are the completed November means (cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}); three-month sits ${nov_m-m3:,.2f} below its November average. Forecasts still disagree on 2027 (Trading Economics-cited 830 kt surplus; others near balance or deficit).")
d['net_read']=("NET: BEARISH-TO-NEUTRAL ON THE FORWARD; PROMPT SUPPORT FADING BUT INTACT. Against: three-month at $2,818.00, $192.50 below the 2026 starting official and under the 2,894 weekly 61.8% and its November mean; a firm dollar (about 104.75, near its highest since March 2025) with strong US data and a December Fed hike widely priced; first public Q1-2027 MJP expectations ($190-200/t) sit well below Q4's $255/t; EGA's Al Taweelah restart has reached 75% of cells. "
 "Supportive: an $87.00 backwardation, visible stock at a 213,025 t series low after nine draws, and Hormuz still effectively closed with fresh tanker-mine claims lifting Brent back near $95.")
d['bottom_line']=("BOTTOM LINE: the board rolled to Tuesday 01-December - cash $2,905.00, three-month $2,818.00 (+$12.00, $58.00 above the 2,760.00 low), an $87.00 backwardation and visible stock at a 213,025 t series low. "
 "Scenario weights hold at 10% bull / 30% base / 60% bear (no pre-registered trigger fired). A settled close back above 2,994.50 would mark a completed C wave; below 2,760 resumes wave (v); above 3,097.50 negates the count; daily invalidation 3,289. Next print Wednesday 02-December 13:20 London; US payrolls this week; the Fed decides 9-December; Q1-2027 Japanese premium talks are opening.")
c2=d['commercial']
a0=c2.find("FIRST, THE PROMPT PREMIUM EASES BUT HOLDS WIDE:"); a1=c2.find("SECOND,",a0); assert a0>=0 and a1>a0
c2=c2[:a0]+"FIRST, THE PROMPT PREMIUM KEEPS EASING: on 01-December cash settled $2,905.00 and three-month $2,818.00, leaving an $87.00 backwardation (from $123.00 on 30-November and $147.50 on 27-November); nearby metal still carries a premium over forward metal, so there is no carry reward for holding stock, but the premium is narrowing even as visible LME stock drew for a ninth session to a 213,025 t series low. "+c2[a1:]
a2=c2.find("SECOND, ASIAN PREMIUMS ARE RESETTING LOWER:"); a3=c2.find("THIRD,",a2); assert a2>=0 and a3>a2
c2=c2[:a2]+"SECOND, ASIAN PREMIUMS ARE RESETTING LOWER: the Q4 MJP settled at $255/t for some Japanese buyers (Reuters, 07-October), down 35% from $395/t in Q3, and some participants expect Q1-2027 talks in a $190-200/t CIF Japan range (S&P Global, 13-October) as Q1-2027 negotiations open. "+c2[a3:]
o="the tariff leg of the US Midwest duty-paid premium is $1,464.50 on 30-November cash, 60.9% of the $2,403/t premium."
assert o in c2; c2=c2.replace(o,f"the tariff leg of the US Midwest duty-paid premium is ${tl:,.2f} on 01-December cash, {share:.1f}% of the $2,403/t premium.")
b0=c2.find("FOURTH, WATCH THE CALENDAR: "); b1=c2.find("; the dollar index near",b0); assert b0>=0 and b1>b0
c2=c2[:b0]+"FOURTH, WATCH THE CALENDAR: December opened with three-month at $2,818.00 and cash at $2,905.00; US payrolls this week after strong JOLTS (7.739m) and ISM manufacturing (55.4) readings; the Fed decides 9-December with a 25bp hike widely priced (Trading Economics 02-December); Q1-2027 Japanese premium negotiations (S&P-reported expectations $190-200/t); and the EU's 31-December review point on US duties above 15% on steel and aluminium derivatives (AL Circle, 01-December)"+c2[b1:]
d['commercial']=c2

OLD="HELD 01-DECEMBER AT 10/30/60: the 30-November official eased three-month to $2,806.00 (-$29.50), between the 2,760.00 low and the 2,994.50 reversal trigger, so no pre-registered trigger fired; the backwardation narrowed to $123.00. "
NEW="HELD 02-DECEMBER AT 10/30/60: the 01-December official lifted three-month to $2,818.00 (+$12.00), between the 2,760.00 low and the 2,994.50 reversal trigger, so no pre-registered trigger fired; the backwardation narrowed to $87.00. "
for s in d['outlook']['scenarios']:
    assert s['prob']=={'Bull':'10%','Base':'30%','Bear':'60%'}[s['case']] and s['drivers'].startswith(OLD)
    s['drivers']=NEW+s['drivers'][len(OLD):]
for k in ('bull','base','bear'): d['outlook']['scenario_paths'][k][0]=m3

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('THE CONTANGO RISK'):
        r['risk']+=" UPDATE 02-DECEMBER: the backwardation narrowed again to $87.00 on 01-December (from $123.00) after the LME's 25-November lending-rule change; still $111.50 from a $24.50 contango. Trend held at DOWN."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('THE STOCK DRAWDOWN'):
        r['risk']+=" UPDATE 02-DECEMBER: stock fell 2,000 t to 213,025 t on 01-December, a ninth straight draw and a new series low. Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE COST FLOOR'):
        r['risk']+=" UPDATE 02-DECEMBER: Brent rebounded to about $95 on 02-December on Iranian claims of tankers striking mines near Hormuz, but is still down about 8% over the month (Trading Economics). Trend held at DOWN pending a sustained move."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('STRAIT OF HORMUZ'):
        r['risk']+=" UPDATE 02-DECEMBER: Straits Daily Brief - effectively closed; 3 transits on 29-November vs 85/day pre-crisis; 69 AIS-visible vessels holding; the IRGC claims its mines struck three tankers (unconfirmed) and a tanker was reportedly hit by a drone on 01-December (crew safe); a single-source report says Iran offered to reopen within two days if US conditions are met - no agreement. Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE FEDERAL RESERVE PATH'):
        r['risk']+=" UPDATE 02-DECEMBER: dollar index about 104.75, near its highest since March 2025; JOLTS openings 7.739m (7.43m expected) and ISM manufacturing 55.4 beat forecasts; a 25bp December hike is widely priced, with some talk of 50bp (Trading Economics). Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('TARIFF POLICY'):
        r['risk']+=" UPDATE 02-DECEMBER: AL Circle (01-December) reports US duties on about half of EU metal exports exceed the 15% ceiling; under Regulation (EU) 2026/1455 the Commission could suspend concessions on Chapters 72, 73 and 76 goods if duties above 15% on derivatives persist after 31-December. Trend held at FLAT."; hit+=1
    elif r['risk'].startswith('THE GULF SUPPLY'):
        r['risk']+=" UPDATE 02-DECEMBER: EGA (AL Circle, 01-December) has restarted 987 of 1,262 Al Taweelah cells (75%), with all 404 cells of potline 1 back; full restart still targeted for Q1-2027 - Gulf supply returning on schedule. Trend held at FLAT."; hit+=1
assert hit==7,hit
hc=0
for cat in d['outlook']['catalysts']:
    if cat['date']=='Daily, from Tue 01-Dec':
        hc+=1; cat['date']='Daily, from Wed 02-Dec'
        cat['event']=("TUESDAY 01-DECEMBER OFFICIAL: cash $2,905.00; three-month $2,818.00 (+$12.00; $58.00 above the 2,760.00 low); backwardation $87.00; stock a new 213,025 t low. NEXT: Wednesday 02-December official (13:20 London) - whether three-month holds above 2,760 or extends toward 2,894 and 2,994.50 (a settled close above it marks a completed C wave); whether the backwardation holds above $15.00; above 3,097.50 negates the count; invalidation 3,289. US payrolls this week; the Fed on 9-December.")
assert hc==1
d['outlook']['catalysts'].insert(0,{"date":"Dec 2026","impact":"Medium","event":"Q1-2027 JAPANESE (MJP) PREMIUM NEGOTIATIONS: Q4 settled at $255/t (Reuters, 07-October). S&P Global (13-October) reported some participants expect Q1-2027 talks in a $190-200/t CIF Japan range on weak spot fundamentals and rising Indonesian supply; the chart carries that range as the pending Q1-27 band until a settlement is publicly reported."})
d['outlook']['catalysts'].insert(1,{"date":"Thu 31-Dec","impact":"Medium","event":"EU REVIEW POINT ON US METAL DUTIES: under Regulation (EU) 2026/1455 the Commission may suspend concessions on Chapters 72, 73 and 76 goods if US duties above the 15% ceiling on steel and aluminium derivatives persist after year-end (AL Circle, 01-December)."})
d['outlook']['ai_analysis'].insert(0,f"WEDNESDAY 02-DECEMBER ON THE TUESDAY 01-DECEMBER OFFICIAL: three-month firmed $12.00 to $2,818.00 while cash fell $24.00 to $2,905.00, so the backwardation narrowed to $87.00 - the forward and the spread moved in opposite directions - and visible stock drew to a 213,025 t series low. All five base metals firmed on the forward. EGA's Al Taweelah restart reached 75% of cells; public Q1-2027 MJP expectations ($190-200/t) sit below Q4's $255/t; Brent rebounded near $95 on Hormuz mine claims; the dollar is near 104.75. Weights hold at 10/30/60.")

# ---- ELLIOTT WAVE ----
st=d['ew']['short_term']; nx=st['now_x']
st['proj']={'bull':[[nx,m3],[0.99997,2994.5],[1.0,3100]],'base':[[nx,m3],[0.99997,2894],[1.0,2950]],'bear':[[nx,m3],[0.99997,2760],[1.0,2700]]}
st['fwd_pivots'][0]['w']=("COUNT HELD 02-DECEMBER: three-month settled 2,818.00 on 01-December (+12.00), after 2,806.00, 2,835.50 and 2,820.50 - a sideways consolidation above the 2,760.00 settlement of 25-November inside the 2,700-2,850 objective zone. Cardinal rules intact - wave (ii) at 3,289 below the 3,374 origin, wave (iii) ($294.50) longer than wave (i) ($191), wave (iv) at 3,097.50 clear of the 3,183 wave (i) low. 2,760 remains the CANDIDATE wave (v) end; a settled close above 2,994.50 confirms a completed C wave. A settled close back below 2,760 resumes wave (v) toward 2,750-2,700; above 3,097.50 negates this count.")
lt=d['ew']['long_term']
lt['proj']={'bull':[[lt['now_x'],m3],[0.78,3200],[0.9,3400],[1.0,3550]],'base':[[lt['now_x'],m3],[0.78,2900],[0.9,2980],[1.0,3080]],'bear':[[lt['now_x'],m3],[0.8,2633],[1.0,2550]]}
EWP=("REVIEWED 02-DECEMBER ON THE 01-DECEMBER OFFICIAL - COUNT HELD: three-month settled 2,818.00 (+12.00), a fourth session holding above the 2,760.00 low in a 2,806-2,836 range - consistent with a base forming after a wave (v) low, so the base case is unchanged at about 60%. "
 "BASE CASE: wave (v) - and the C wave from 3,374 - completed near 2,760, with a corrective rebound toward 2,894 then 2,994.50-3,097.50. ALTERNATE (about 40%): the bounce is a minor fourth within an unfinished wave (v); a settled close below 2,760 targets 2,700 and 2,633. INVALIDATION: of the count, a settled close above 3,097.50; of the bearish C-wave count, 3,289. Confidence low. ")
EWL=("REVIEWED 02-DECEMBER: three-month at 2,818.00 stays inside the 2,700-2,850 completion zone for the correction of the 2,300-3,855 advance and above 2,750, so the base case (about 65%) holds and the alternate toward the 78.6% retracement near 2,633 stays at about 35%. A weekly close above 2,994.50 would favour a completed correction; a weekly close below 2,750 would raise the alternate; the base case loses preference only on a weekly close above 3,110. Confidence moderate. ")
for k,pfx in (('short_term',EWP),('long_term',EWL)):
    w=d['ew'][k]['writeup']; assert w.startswith('REVIEWED 01-DECEMBER'),k
    d['ew'][k]['writeup']=pfx+w[w.index('REVIEWED 28-NOVEMBER'):]
d['ew']['updated']=RD

M={m['name']:m for m in d['macro']}
M['Brent crude ($/bbl)'].update(value="95.1",day="about $95.07 on 02-December (+0.30%, Trading Economics); Straits brief shows $94.47-94.96 late 01-December (timestamps differ)",
 note="REFRESHED WEDNESDAY 02-DECEMBER-2026 (Trading Economics): Brent held above $94 after a sharp rise on 01-December as Iran claimed three oil tankers struck mines near Hormuz, outweighing glut concerns; still down about 8% over the month. OPEC+ (29-November) deferred 2027 quotas to 6-June-2027. SOURCE: "+S_BR)
M['US dollar index (DXY)'].update(value="104.75",day="about 104.75 on 02-December (+0.02%, Trading Economics)",
 note="REFRESHED WEDNESDAY 02-DECEMBER-2026 (Trading Economics): near its highest since March 2025; JOLTS openings 7.739m vs 7.43m expected and ISM manufacturing 55.4 beat forecasts; markets price a high probability of a 25bp Fed hike, with some expecting 50bp. SOURCE: "+S_TD)
M['EUR/USD'].update(value='1.09090',day="LME fixing on 01-December, up from 1.08990 on 30-November",note="REFRESHED WEDNESDAY 02-DECEMBER-2026 to the 01-December LME fixing via Westmetall, the same session as the LME board.")

# ---- PREMIUMS: Q1-2027 pending band (public expectation range) ----
pq=d['premium_quarters']; assert pq[-1]=={'q':'Q4-26','v':255}
pq.append({"q":"Q1-27","v":None,"range":[190,200]})
d['premium_outlook']=("UPDATE 02-DECEMBER: Q1-2027 JAPANESE PREMIUM TALKS ARE OPENING. The chart now carries a PENDING Q1-27 band of $190-200/t - the range S&P Global (13-October) reported some participants expect for Q1-2027 MJP negotiations, citing weak spot fundamentals, the end of the Japanese financial year and rising Indonesian supply. It is an expectation range, not an offer or a settlement; Q4 settled at $255/t, so the band implies a further fall of roughly 22-25%. The band will be replaced by the settled value once a settlement is publicly reported. ")+d['premium_outlook']
d['premium_drivers'].append({"t":"Q1-2027 MJP expectations point lower again","d":"S&P Global (13-October) reported that some market participants expect Q1-2027 MJP negotiations in a $190-200/t CIF Japan range, below Q4's $255/t, citing weak spot fundamentals, subdued demand growth into the Japanese financial year-end and expanding Indonesian capacity. Separately, EGA reports 75% of Al Taweelah cells restarted (AL Circle, 01-December), adding to recovering Gulf availability.","src":["S&P Global - Japanese Q4 aluminum premium falls 35% to $255/mt CIF Japan (Q1-2027 expectations $190-200/mt) (13-Oct-2026)",S_MJ]})
d['premium_drivers']=d['premium_drivers'][-4:]

# ---- PRODUCER STATUS ----
for p in d['producer_status']:
    p['asof']=RD
    if p['name'].startswith('EGA'):
        p['status']="PARTIAL RESTART - 987 OF 1,262 AL TAWEELAH REDUCTION CELLS (75%) RESTARTED; ALL 404 CELLS OF POTLINE 1 BACK ONLINE; FULL RESTART TARGETED Q1-2027"
        p['update']="UPDATED 02-DECEMBER (AL Circle, 01-December): EGA has restarted all 404 cells of potline 1 and 987 of the 1,262 cells that must be recommissioned after the 28-March emergency shutdown (75%, up from 766 or 61% in its 9M-2026 report); first cell restarted 26-May, about half back by late October; full restart still targeted for Q1-2027. "+p['update']
        p['src']=[L_EGA,S_EGA]
    elif p['name'].startswith('US / Canada'):
        p['update']="UPDATED 02-DECEMBER (AL Circle, 01-December): US duties on about half of EU metal exports reportedly exceed the 15% ceiling of the July-2025 framework after the April-2026 move to full-customs-value duties (50% core, 25% other derivatives, 15% selected equipment); the EU may suspend concessions on Chapters 72, 73 and 76 goods if duties above 15% persist after 31-December (Regulation (EU) 2026/1455). Section 232 headline rate unchanged at 50%. "+p['update']
        p['src']=[L_EU,S_EU]

C=d['caveats']
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE TUESDAY 01-DECEMBER-2026 LME OFFICIAL, the latest published session. THIS WEDNESDAY 02-DECEMBER RUN IS COMPILED AT ABOUT 02:40 LONDON, BEFORE THE RING; Wednesday's official prints at 13:20 London, so Tuesday's official is the correct figure to show - nothing was estimated or taken intraday. The board rolled ONE session this run (30-November forms the previous column). "
 "The Trading Economics aluminium reference (about $2,831.80, +1.46% on 01-December) is a reference, not an official, and is cited in text only.")
C[1]=("SOURCE CHECK THIS RUN (02-DECEMBER): the cache-busted Westmetall ENGLISH AND GERMAN overviews were both fetched and AGREE on the full 01-December session (aluminium cash 2,905.00, three-month 2,818.00, stock 213,025; copper 12,292.00/12,310.00; nickel 16,030.00/16,185.00; zinc 3,707.00/3,602.00; lead 1,843.00/1,873.00; tin 41,050.00/40,900.00; EUR/USD MTLE 1.09090). All five per-metal tables were fetched and show 01-December as their newest row.")
C[2]=("COMPENSATING CHECKS: the aluminium, copper, nickel, zinc and lead per-metal tables' 30-November (and aluminium's 25- to 27-November) rows match the stored series; aluminium's 01-December stock change (-2,000 t) reconciles with the stored 30-November stock.")
C[3]=("STOCK CHANGES 01-December: aluminium -2,000 to 213,025 (nine straight draws, new series low); copper +6,100 to 352,275; nickel +1,530 to 277,134; zinc unchanged at 142,475; lead -4,625 to 244,025; tin 3,465.")
C[4]=(f"THE WHOLE BOARD SITS ON ONE UNIFORM SESSION (01-December) AND NO INTRADAY OR UNOFFICIAL MARK IS USED IN IT. LME AVERAGE COLUMNS are the completed NOVEMBER-2026 official means (the prior month; 21 sessions) - aluminium cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}, stock {nov_s:,} t, spread ${nov_sp:,.2f}; copper ${NAV['Copper']:,.2f}, nickel ${NAV['Nickel']:,.2f}, zinc ${NAV['Zinc']:,.2f}, lead ${NAV['Lead']:,.2f}. The EUR/USD average cell still carries the August mean and is labelled as such. Zinc and lead in the history chart now use the DECEMBER month-to-date cash average (one session, 01-December) as their latest point. "
 "The price chart axis (floor 2,600 / ceiling 3,450) brackets cash 2,905.00 and three-month 2,818.00; the stock chart axis floor was LOWERED this run from 190,000 to 180,000 t, leaving 33,025 t headroom below visible stock of 213,025 t, because stock is drawing about 2,000 t a session; both are re-checked each run.")
C[5]="SPREAD CONVENTION, STATED EVERY RUN BECAUSE IT IS THE MOST MISREAD FIGURE ON THE PAGE: cash ABOVE three-month is BACKWARDATION; cash BELOW three-month is CONTANGO. Cash $2,905.00 against three-month $2,818.00 is therefore an $87.00 BACKWARDATION, down from $123.00 on 30-November. On 01-December the spread NARROWED while three-month ROSE - OPPOSITE directions (cash fell). The dashboard uses the settled officials only."
hit=0
for i,cv in enumerate(C):
    if cv.startswith("MACRO ROWS ARE MIXED-SESSION"):
        C[i]=("MACRO ROWS ARE MIXED-SESSION AND LABELLED: Brent (about $95.07 on Trading Economics 02-December, $94.47-94.96 in the Straits brief late 01-December - timestamps differ) and the dollar index (about 104.75) are readings for 02-December; TTF and the US ten-year row are CARRIED from earlier sessions (not re-fetched). Trading Economics prices are contract-for-difference references, not official benchmarks; its aluminium page text says the metal 'traded flat' while its quote shows +1.46%, so only the quoted number is cited. The Straits Daily Brief (02-December) is AI-assisted; its transit figure (29-November) is three days old, its AIS holding count (69) likely undercounts, the IRGC claim of three tankers mined is unconfirmed, and the report of an Iranian offer to reopen within two days is single-source."); hit+=1
    elif cv.startswith("FETCH NOTE"):
        C[i]=("FETCH NOTE 02-DECEMBER (WEDNESDAY, PRE-RING): no authorised fetch was blocked. Westmetall EN and DE overviews and all five per-metal tables, Trading Economics aluminium/Brent/dollar, AL Circle news, SMM news (no new aluminium items dated 01-02 December on the front page) and the Straits Daily Brief (02-December) were fetched. Q1-2027 JAPANESE PREMIUM: the pending band uses S&P Global's published participant expectations ($190-200/t, 13-October). Web-search snippets also refer to a first producer Q1-2027 offer reported by SMM flash news on 01-December, but the item itself could not be opened or linked, so its figure is NOT published; it will be added once a fetchable source is located. No inputs hist mark other than the Copper roll was appended; no earnings_history back-fill this run."); hit+=1
assert hit==2,hit

d['so_what']={"line":"Aluminium's forward firmed $12 to $2,818 on 1 December while the cash premium shrank to $87 - the prompt squeeze is easing even as LME stocks hit a new low of 213,025 t, and Asian premiums look set to reset lower for Q1-2027.",
 "points":[
 "WHAT MOVED: the board rolled to Tuesday 01-December. Three-month rose $12.00 to $2,818.00 while cash fell $24.00 to $2,905.00, so the backwardation (cash above three-month) narrowed to $87.00 from $123.00 - the forward and the spread moved in opposite directions. Visible LME stock fell 2,000 t to a 213,025 t series low, a ninth straight draw. All five base metals firmed on the forward, led by nickel and copper.",
 "WHY: the LME's late-November lending-rule change is taking heat out of the prompt, while the forward steadied with the wider metals complex. A strong dollar (about 104.75) on firm US jobs and factory data and a widely priced December Fed hike cap the upside; supply is returning, with EGA's Al Taweelah restart now at 75% of cells.",
 "48H DEVELOPMENTS: Hormuz remains effectively closed - Iran claims its mines struck three tankers (unconfirmed) and Brent rebounded near $95. US duties on about half of EU metal exports reportedly breach the 15% cap, with an EU review point after 31-December. Public expectations for the Q1-2027 Japanese premium ($190-200/t) sit well below Q4's $255/t.",
 "WHAT TO WATCH: Wednesday's official against $2,760 (a settle below resumes the decline) and $2,894 / $2,994.50 (a settle above $2,994.50 would mark a low); whether the backwardation keeps narrowing; US payrolls this week; the Fed on 9-December; the first reported Q1-2027 MJP offers and settlement."]}

d['feed']=([
 {"when":"Tue 01-Dec","impact":"Mixed","text":"01-DECEMBER OFFICIAL: cash $2,905.00 (-$24.00); three-month $2,818.00 (+$12.00); backwardation $87.00 (from $123.00); stock -2,000 t to a new 213,025 t low."},
 {"when":"Tue 01-Dec","impact":"Bearish","text":"EGA: 987 of 1,262 Al Taweelah cells restarted (75%); potline 1 fully back; full restart Q1-2027 (AL Circle)."},
 {"when":"Tue 01-Dec","impact":"Bullish","text":"HORMUZ: effectively closed; IRGC claims mines struck 3 tankers (unconfirmed); Brent near $95 (Straits brief / Trading Economics)."},
 {"when":"Tue 01-Dec","impact":"Mixed","text":"EU-US: US duties on ~half of EU metal exports reportedly exceed the 15% cap; EU review point after 31-Dec (AL Circle)."},
]+d['feed'])[:12]

d['news']=[
 {"theme":"LME","horizon":"Immediate","impact":"Mixed","url":W,
  "headline":f"LME ALUMINIUM FORWARD FIRMS AS PROMPT PREMIUM NARROWS. The Tuesday 01-December official put cash at $2,905.00 (-$24.00) and three-month at $2,818.00 (+$12.00), an $87.00 backwardation (from $123.00) - forward and spread moved in opposite directions; visible stock fell to a 213,025 t series low after nine straight draws. November's completed official means were cash ${nov_c:,.2f} and three-month ${nov_m:,.2f}."},
 {"theme":"Supply","horizon":"0-3 months","impact":"Bearish","url":S_EGA,
  "headline":"EGA AL TAWEELAH RESTART REACHES 75% (AL Circle, 01-December): all 404 cells of potline 1 are back and 987 of the 1,262 cells needing recommissioning after the 28-March emergency shutdown have restarted (61% at the 9M report); full restart targeted for Q1-2027."},
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish","url":S_ST,
  "headline":"HORMUZ STILL EFFECTIVELY CLOSED (Straits Daily Brief, 02-December): 3 transits on 29-November vs 85/day pre-crisis; 69 AIS-visible vessels holding; the IRGC claims its mines struck three tankers (unconfirmed) and a tanker was reportedly hit by a drone on 01-December with crew safe; a single-source report says Iran offered to reopen within two days if US conditions are met - no agreement. Brent rebounded to about $95 (Trading Economics, 02-December)."},
 {"theme":"Trade policy","horizon":"0-3 months","impact":"Mixed","url":S_EU,
  "headline":"US DUTIES ON HALF OF EU METAL EXPORTS REPORTEDLY BREACH 15% CAP (AL Circle, 01-December): since April-2026 US duties apply to full customs value (50% core steel and aluminium, 25% other derivatives, 15% selected equipment); EU trade ministers (30-November) want the issue resolved, and Regulation (EU) 2026/1455 lets the Commission suspend concessions on Chapters 72, 73 and 76 goods if duties above 15% persist after 31-December."},
 {"theme":"Premiums","horizon":"0-3 months","impact":"Bearish","url":S_MJ,
  "headline":"Q1-2027 JAPANESE PREMIUM TALKS OPEN BELOW Q4: Q4 settled at $255/t; S&P Global (13-October) reported participants expecting Q1-2027 MJP negotiations at $190-200/t CIF Japan on weak spot fundamentals and rising Indonesian supply. Settlement not yet reported."},
 {"theme":"Macro","horizon":"Immediate","impact":"Bearish","url":S_TD,
  "headline":"DOLLAR NEAR 104.75 ON STRONG US DATA (Trading Economics, 02-December): JOLTS openings 7.739m vs 7.43m expected and ISM manufacturing 55.4 beat forecasts; markets price a high probability of a 25bp Fed hike at the 9-December meeting, with some expecting 50bp."},
 {"theme":"Bauxite","horizon":"1-5 years","impact":"Mixed","url":S_BX,
  "headline":"US BAUXITE IMPORTERS WATCH JAMAICA AND GUINEA (AL Circle, 01-December): Jamaica's Senate approved duty-free LNG imports for bauxite and alumina producers, while Guinea's proposed bauxite export quotas are being watched closely."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

d['sources'].insert(0,["Westmetall - LME official prices and stocks, 01-Dec-2026 session (EN and DE overviews agree; all five per-metal tables newest row 01-Dec)",W])
for x in ([L_ST,S_ST],[L_BR,S_BR],[L_TD,S_TD],[L_TE,S_TE],[L_EGA,S_EGA],[L_EU,S_EU],[L_BX,S_BX],[L_MJ,S_MJ]): d['sources'].append(x)
for x in ([L_ST,S_ST],[L_BR,S_BR],[L_TD,S_TD],[L_EGA,S_EGA],[L_EU,S_EU],[L_MJ,S_MJ]): d['outlook']['sources'].append(x)

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-11-30',2929.0,2806.0,215025]
ph['rows'][-1]=['2026-12-01',cash,m3,stk]; ph['updated']=RD   # same week (w/c 30-Nov): replace
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok',tl,resid,round(share,1),mh['al'][-1],mh['zn'][-1],mh['pb'][-1])
