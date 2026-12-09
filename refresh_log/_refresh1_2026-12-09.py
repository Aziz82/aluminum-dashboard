# Daily data refresh - 2026-12-09 (WEDNESDAY, ~02:40 UTC; before Wednesday's ring). Board ROLLED ONE SESSION to the TUESDAY 08-Dec LME official.
# Cache-busted EN + DE overviews agree on 08-Dec (Al cash 2,949.00 / 3M 2,814.00 / stock 210,700; MTLE 1.08470); Al/Cu/Ni/Zn/Pb per-metal tables
# all show 08-Dec as newest row with 07-Dec rows matching stored values. Spread NARROWED 144.00 -> 135.00 while three-month FELL (-2.50) -> SAME direction.
# No EW trigger (2,760 < 2,814 < 2,994.50). Same week (w/c 07-Dec) -> price_history current-week row REPLACED.
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-12-09'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"
S_ST="https://straits.live/briefs/2026-12-09"; L_ST="Straits Daily Brief - Strait of Hormuz, 09-Dec-2026 (listed CLOSED; IMF PortWatch 2 transits on 6-Dec vs 85/day pre-crisis, uncorroborated; 82 AIS-visible vessels holding at 00:00 UTC (a floor); UKMTO: projectile struck an LNG tanker, fire near Oman (8-Dec); Nakilat: Qatar LNG carrier Umm Salal damaged by an unidentified object; gCaptain: near-daily missile/drone attacks; AI-assisted)"
S_BR="https://tradingeconomics.com/commodity/brent-crude-oil"; L_BR="Trading Economics - Brent about $90.95/bbl on 09-Dec-2026 (+0.22%; page stats 91.01); rising Gulf tanker attacks since Friday, two Japanese-controlled supertankers halted in the Arabian Sea; US Treasury expects tighter Iran sanctions; Aramco cut January OSPs for Asia"
S_TD="https://tradingeconomics.com/united-states/currency"; L_TD="Trading Economics - Dollar index about 104.73 on 09-Dec-2026 (-0.02%); a 25 bp Fed hike this week priced at about 95%, remainder on 50 bp; US CPI due Thursday"
S_TE="https://tradingeconomics.com/commodity/aluminum"; L_TE="Trading Economics - Aluminum about $2,818.90/t on 08-Dec-2026 (+0.81%; CFD reference, not an official); EGA smelter 75% restored, full Q1-2027; LME moving to approve Hua Chin (Indonesia, 480 kt/yr) deliveries; China output on track above a record 46 Mt"
S_AC="https://www.alcircle.com/news/aluminium-gains-0-41-as-china-inventories-fall-24-while-lme-cash-offer-drops-1-23-on-supply-outlook-122267"; L_AC="AL Circle (08-Dec-2026) - China domestic aluminium +0.41% to $3.27/kg on 07-Dec as SHFE-monitored stocks fell 24% from 04-Dec; LME alumina (Platts) $397.18/t"
S_MB="https://wisevoter.com/world/2026/12/08/japan-aluminum-premiums-forecast-2027"; L_MB="Wisevoter Business Desk citing MINING.COM (08-Dec-2026) - Marubeni forecasts Japanese premiums of $100-200/t for Q1-2027 and $100-250/t across 2027; producer offers of $195-220/t called too high; Indonesian smelters to ease Asian supply"
S_VD="https://www.alcircle.com/news/vedanta-targets-1-25-mtpa-aluminium-billet-capacity-to-lead-global-market-outside-china-122279"; L_VD="AL Circle (08-Dec-2026) - Vedanta targets 1.25 Mtpa of aluminium billet capacity via upgrades at Jharsuguda and BALCO, incl. a second BALCO billet caster"
S_NB="https://www.alcircle.com/news/nalco-starts-mining-at-south-block-2-as-odisha-bauxite-supplies-support-for-future-aluminium-expansion-122265"; L_NB="AL Circle (08-Dec-2026) - NALCO began bauxite extraction at South Block-2 of the Panchpatmali mines, Odisha, on 05-Dec-2026"

def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==2960.5 and B['LME 3-month']['cur']==2816.5
nov_c,nov_m,nov_s,nov_sp=B['LME Cash settlement']['avg'],B['LME 3-month']['avg'],B['LME warehouse stock (t)']['avg'],B['Cash-to-3M spread']['avg']
NAV={m['name']:m['avg'] for m in d['metals_detail']}
pc,pm,ps=2960.5,2816.5,211350
cash,m3,stk=2949.0,2814.0,210700
spr=cash-m3; psp=pc-pm; assert spr==135.0 and psp==144.0 and ps-650==stk
ytd=(m3/3010.5-1)*100
CU=(12095.5,12160.0,338925); NI=(15065.0,15260.0,281046); ZN=(3481.0,3480.0,144225); PB=(1858.0,1881.0,239050)
CU0=(12075.5,12145.0,340650); NI0=(15270.0,15490.0,278010); ZN0=(3506.0,3510.0,142525); PB0=(1857.0,1881.0,240100)
R=d['metals_series']['rows']; assert d['metals_series']['asof']=='2026-12-07'
for k,c0 in (('CU',CU0),('NI',NI0),('ZN',ZN0),('PB',PB0)): assert R[k][-1]==c0[0],k

VER=("COMPILED WEDNESDAY 09-DECEMBER-2026 ABOUT 02:40 LONDON, BEFORE WEDNESDAY'S RING. THE BOARD IS THE TUESDAY 08-DECEMBER-2026 LME OFFICIAL - THE LATEST PUBLISHED SESSION; it ROLLED ONE SESSION this run (the Monday 07-December official is the PREVIOUS column). Wednesday's official prints at 13:20 London. "
 "COMPLETENESS CHECKS: (1) the cache-busted Westmetall ENGLISH AND GERMAN overviews were BOTH fetched and AGREE on the full 08-December official for all metals with stocks and FX (EUR/USD MTLE 1.08470); (2) the aluminium, copper, nickel, zinc and lead per-metal daily tables all show 08-December as their newest row and their 07-December rows match the stored values; (3) aluminium stock reconciles (-650 t). "
 "The whole board sits on ONE UNIFORM SESSION (08-December). AVERAGE COLUMNS remain the completed NOVEMBER-2026 official means (21 sessions, 02- to 30-November) - the prior-month average.")
ALT=(f" TUESDAY 08-DECEMBER (the board): CASH SETTLED $2,949.00, DOWN $11.50 FROM MONDAY'S $2,960.50; THREE-MONTH SETTLED $2,814.00, DOWN $2.50 OR {(m3/pm-1)*100:.2f}% FROM $2,816.50 - $54.00 above the 2,760.00 low and $80.00 below the 2,894 weekly 61.8%; $196.50 BELOW the first-published 2026 three-month official of $3,010.50 (year to date {ytd:+.2f}%). "
 "THE BACKWARDATION NARROWED $9.00 TO $135.00 - a thirty-ninth straight backwardation and the twenty-eighth above $15.00. Three-month FELL and the spread NARROWED - the SAME direction (cash led the fall again). "
 "VISIBLE LME STOCK FELL 650 t TO 210,700 t - fourteen straight draws and a NEW SERIES LOW. The Trading Economics aluminium reference showed about $2,818.90 (+0.81%) on 08-December - a CFD reference, cited in text only.")
d['kpi_cards']=[
 {"label":"LME CASH ($/t)","value":"2,949.0","pos":False,"delta":VER+ALT+f" November's official cash mean was ${nov_c:,.2f}; cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it."},
 {"label":"LME 3-MONTH ($/t)","value":"2,814.0","pos":False,"delta":VER+ALT+" ELLIOTT: three-month eased to 2,814.00, a ninth session holding above the 2,760.00 settlement of 25-November; no rule break and no trigger - the low is a CANDIDATE wave (v) end but is not promoted to a confirmed pivot until a settled close back above 2,994.50 (completed C wave). A settled close below 2,760 resumes wave (v); above 3,097.50 negates the count; daily invalidation of the bearish count remains 3,289."},
 {"label":"CASH-TO-3M SPREAD ($/t)","value":"+135.0","pos":True,"delta":VER+f" CONVENTION: CASH ABOVE THREE-MONTH IS BACKWARDATION; CASH BELOW THREE-MONTH IS CONTANGO. Cash $2,949.00 against three-month $2,814.00 is a $135.00 BACKWARDATION, down $9.00 from $144.00 on 07-December. THREE-MONTH FELL AND THE SPREAD NARROWED (SAME DIRECTION). It stays above the published $15.00 reversal condition for a twenty-eighth session and is a thirty-ninth straight backwardation; a contango beyond $24.50 would reverse the structural signal. The completed November mean spread was a ${nov_sp:,.2f} backwardation."},
 {"label":"LME STOCK (t)","value":"210,700","pos":True,"delta":VER+f" VISIBLE LME ALUMINIUM STOCK FELL 650 t TO 210,700 t ON 08-DECEMBER - fourteen straight draws and a NEW SERIES LOW. November's mean stock was {nov_s:,} tonnes; the level is {nov_s-stk:,} t below it."},
]
d['benchmark']=[
 {"name":"LME Cash settlement","cur":cash,"prev":pc,"avg":nov_c,"note":VER+ALT+f" AVERAGE COLUMN = the completed NOVEMBER-2026 official cash mean of ${nov_c:,.2f} (21 sessions); cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it. PREVIOUS COLUMN = the 07-December official."},
 {"name":"LME 3-month","cur":m3,"prev":pm,"avg":nov_m,"note":VER+f" THREE-MONTH SETTLED $2,814.00, DOWN $2.50 FROM THE 07-DECEMBER $2,816.50 - $54.00 above the 2,760.00 low, $80.00 BELOW the 2,894 weekly 61.8% and $180.50 BELOW 2,994.50; $196.50 BELOW the 02-January three-month official (year-to-date {ytd:+.2f}%). AVERAGE COLUMN = the completed NOVEMBER-2026 official three-month mean of ${nov_m:,.2f}; three-month sits ${abs(nov_m-m3):,.2f} "+("below" if m3<nov_m else "above")+" it."},
 {"name":"LME warehouse stock (t)","cur":stk,"prev":ps,"avg":nov_s,"note":VER+f" STOCK DOWN 650 t TO 210,700 t on 08-December - fourteen straight draws and a NEW SERIES LOW. AVERAGE COLUMN = the November-2026 mean of {nov_s:,} tonnes; level {nov_s-stk:,} tonnes below it."},
 {"name":"Cash-to-3M spread","cur":spr,"prev":psp,"avg":nov_sp,"note":VER+f" A $135.00 BACKWARDATION, DOWN $9.00 FROM $144.00 ON 07-DECEMBER. CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. AVERAGE COLUMN = the November-2026 mean spread of ${nov_sp:,.2f}. On 08-December cash fell $11.50 and three-month $2.50, so the spread NARROWED in the SAME direction as the forward. REVERSAL CONDITION (a BACKWARDATION BEYOND $15.00 on a settled official): confirmed 23-October, lost 27-October, regained 28-October, lost 29-October, regained 30-October, held every session since - latest $155.50, $144.00 and $135.00."},
 {"name":"EUR/USD LME fixing","cur":1.0847,"prev":1.0864,"avg":1.1465,"note":VER+" THE LME EURO FIXING WAS 1.08470 ON 08-DECEMBER (07-December 1.08640); the dollar index held about 104.73 on 09-December ahead of the Fed decision later today (Trading Economics). PREVIOUS COLUMN = the 07-December fixing. AVERAGE CAVEAT: this cell still carries the AUGUST-2026 mean (1.1465) because a full later-month fixing series was not available from the public source; it is labelled rather than estimated."},
]
d['outlook']['forward_path']=[
 {"tenor":"Cash (08-Dec official)","price":"2,949.0","basis":"THE TUESDAY 08-DECEMBER-2026 OFFICIAL CASH SETTLEMENT OF $2,949.00, DOWN $11.50 (07-December $2,960.50). Next print Wednesday 09-December 13:20 London."},
 {"tenor":"3-month (08-Dec official)","price":"2,814.0","basis":"THE 08-DECEMBER-2026 OFFICIAL THREE-MONTH OF $2,814.00, DOWN $2.50 - $54.00 above the 2,760.00 low and $80.00 below 2,894."},
 {"tenor":"Cash-to-3M structure","price":"+135.0 (BACKWARDATION)","basis":"A $135.00 BACKWARDATION, narrowed from $144.00; cash led a second dip in which the forward and the spread moved the same way."},
 {"tenor":"Visible LME stock","price":"210,700 t","basis":f"DOWN 650 t on 08-December, fourteen straight draws and a new series low; November mean {nov_s:,} t."},
]
d['outlook']['curve_note']=("THE PROMPT PREMIUM EASED AGAIN BUT STAYS WIDE. On the 08-December official cash $2,949.00 sits $135.00 ABOVE three-month $2,814.00, a BACKWARDATION narrowed from $144.00 on 07-December and $155.50 on 04-December (the LME cut its aluminium Tom-Next lending threshold from 50% to 30% on 25-November). "
 "CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. Since 30-October every session has been a backwardation above $15.00; the recent sequence read $116.00, $103.00, $155.50, $144.00 and now $135.00. "
 f"READ: cash fell $11.50 and the forward $2.50 - the spread and the three-month moved in the SAME direction - while visible stock drew for a fourteenth session to a 210,700 t series low. The completed November mean spread was ${nov_sp:,.2f}; a contango beyond $24.50 would be the bearish structural confirmation.")
assert d['chart_price_axis']==[2600,3450] and d['chart_stock_axis']==[180000,255000]
ls=d['lme_series']; assert ls[-1][0]=='07-Dec' and len(ls)==15
d['lme_series']=ls[1:]+[["08-Dec",cash,m3,stk]]
assert all(180000<r[3]<255000 and 2600<r[1]<3450 and 2600<r[2]<3450 for r in d['lme_series'])
d['metals_board']=[
 {"name":"Aluminium","price":m3,"day":round((m3/pm-1)*100,2),"ytd":round(ytd,2)},
 {"name":"Copper","price":CU[1],"day":round((CU[1]/CU0[1]-1)*100,2),"ytd":round((CU[1]/12511-1)*100,2)},
 {"name":"Nickel","price":NI[1],"day":round((NI[1]/NI0[1]-1)*100,2),"ytd":round((NI[1]/16915-1)*100,2)},
 {"name":"Zinc","price":ZN[1],"day":round((ZN[1]/ZN0[1]-1)*100,2),"ytd":round((ZN[1]/3130.5-1)*100,2)},
 {"name":"Lead","price":PB[1],"day":round((PB[1]/PB0[1]-1)*100,2),"ytd":round((PB[1]/2008-1)*100,2)}]
mh=d['metals_history']; assert mh['labels'][-1]=='now'
mh['al'][-1]=round(mh['al'][-1]*m3/pm,1); mh['cu'][-1]=round(mh['cu'][-1]*CU[1]/CU0[1],1); mh['ni'][-1]=round(mh['ni'][-1]*NI[1]/NI0[1],1)
ZN5=[3707.0,3711.0,3525.5,3538.5,3506.0]; PB5=[1843.0,1856.0,1837.5,1860.0,1857.0]   # Dec MTD 5 -> 6 sessions
mh['zn'][-1]=round(mh['zn'][-1]*((sum(ZN5)+ZN[0])/6)/(sum(ZN5)/5),1); mh['pb'][-1]=round(mh['pb'][-1]*((sum(PB5)+PB[0])/6)/(sum(PB5)/5),1)
ms=d['metals_series']
for k,c in (('CU',CU),('NI',NI),('ZN',ZN),('PB',PB)): R[k]=R[k][1:]+[c[0]]; assert len(R[k])==15
ms['asof']='2026-12-08'
ms['basis']=("Last fifteen PUBLISHED LME official cash sessions per metal, ending TUESDAY 08-DECEMBER-2026 (the latest published session). THE WINDOW ROLLED ONE SESSION THIS RUN: 17-November dropped and 08-December appended, so the window is 18-November to 08-December. The 08-December points were read directly from the Westmetall copper, nickel, zinc and lead per-metal tables on 09-December, whose 07-December rows match the stored series.")
ms['src']=["Westmetall - LME official cash settlements, per-metal tables and English/German overviews (08-December-2026 session)",W]
AVGNOTE=" AVERAGE COLUMN: the completed NOVEMBER-2026 mean of official cash (21 sessions, 02- to 30-November, from the Westmetall per-metal table) - the prior-month average for December. No reference or contract-for-difference mark is used in this panel."
def chg(a,b): return "unchanged" if a==b else f"{'up' if a>b else 'down'} ${abs(a-b):,.2f} or {abs(a/b-1)*100:.2f}%"
MD=[
 ("Copper",CU,CU0," STRUCTURE: a $64.50 CONTANGO (07-December a $69.50 contango). Stock fell 1,725 t to 338,925 t."),
 ("Nickel",NI,NI0," STRUCTURE: CONTANGO $195.00 (07-December $220.00). Stock rose 3,036 t to 281,046 t."),
 ("Zinc",ZN,ZN0," STRUCTURE: flipped to a $1.00 BACKWARDATION (cash above three-month; 07-December a $4.00 contango). Stock rose 1,700 t to 144,225 t. Zinc remains the strongest metal on this board year to date."),
 ("Lead",PB,PB0," STRUCTURE: CONTANGO $23.00 (07-December $24.00). Stock fell 1,050 t to 239,050 t."),
]
CROSS=(f" CROSS-METAL 08-DECEMBER: mixed - three-month aluminium {(m3/pm-1)*100:+.2f}%, copper {(CU[1]/CU0[1]-1)*100:+.2f}%, nickel {(NI[1]/NI0[1]-1)*100:+.2f}%, zinc {(ZN[1]/ZN0[1]-1)*100:+.2f}% and lead {(PB[1]/PB0[1]-1)*100:+.2f}%, with the dollar index near 104.7 ahead of the Fed decision on 9-December (Trading Economics). The LME euro fixing was 1.0847.")
d['metals_detail']=[{"name":n,"cash":c[0],"m3":c[1],"avg":NAV[n],"src":VER+AVGNOTE+f" {n.upper()} 08-DECEMBER: cash ${c[0]:,.2f}, {chg(c[0],c0[0])} from 07-December; three-month ${c[1]:,.2f}, {chg(c[1],c0[1])}."+txt+f" November cash mean ${NAV[n]:,.2f}; cash sits ${abs(c[0]-NAV[n]):,.2f} "+("above" if c[0]>NAV[n] else "below")+" it."+CROSS,"src_url":W} for (n,c,c0,txt) in MD]

for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1][0]=='07-Dec' and i['hist'][0][0]=='17-Nov'
        i['hist']=i['hist'][1:]+[["08-Dec",CU[0]]]; assert i['hist'][0][0]=='18-Nov' and [v for _,v in i['hist']]==R['CU']
        i['val']="~12,160.00 (3M); 12,095.50 (cash) $/t"; i['ratio']="~12,095.50 $/t cash vs LME 3M 12,160.00 $/t"; i['trend']='up'
        i['src']=("LME official cash settlement, rolled ONE SESSION to the TUESDAY 08-DECEMBER-2026 session at $12,095.50 (07-December $12,075.50). 17-November dropped and 08-December appended, so the series is the last fifteen published official cash sessions, 18-November to 08-December - the same window as the LME Board sparklines. Official settlement only, from the Westmetall copper per-metal table. "
                  f"Copper structure for context: a $64.50 contango on 08-December; stock 338,925 t; November official cash mean ${NAV['Copper']:,.2f}.")
d['inputs_summary']=("UPDATE 09-DECEMBER: Copper rolled one session to the Tuesday 08-December LME official cash of $12,095.50 (window 18-November to 08-December). No new carbon, fluoride, silicon or magnesium mark was located on SMM or AL Circle (gaps stay gaps). Alumina: AL Circle reports the LME alumina (Platts) price at $397.18/t for 07-December; NALCO began bauxite mining at Panchpatmali South Block-2 on 05-December. Energy: Brent firmed back above $90 (about $90.95 on 09-December) as Gulf tanker attacks rose (Trading Economics). "+d['inputs_summary'])

tl=0.5*cash; resid=2403-tl; share=tl/2403*100
N1="COMPILED TUESDAY 08-DECEMBER-2026 BEFORE THE TUESDAY RING (LME BOARD ROLLED TO THE MONDAY 07-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)."
X1="COMPILED WEDNESDAY 09-DECEMBER-2026 BEFORE THE WEDNESDAY RING (LME BOARD ROLLED TO THE TUESDAY 08-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)."
ALR=f"{404/m3*100:.2f}%"
REPL=[(N1,X1),
 ("0.50 times the 07-December official cash of $2,960.50, or $1,480.25, DOWN $18.50 against the 04-December figure used previously",f"0.50 times the 08-December official cash of $2,949.00, or ${tl:,.2f}, DOWN ${1480.25-tl:,.2f} against the 07-December figure used previously"),
 ("residual market leg of $922.75, so 61.6%",f"residual market leg of ${resid:,.2f}, so {share:.1f}%"),
 ("against the 07-December aluminium three-month of $2,816.50 is 14.34%",f"against the 08-December aluminium three-month of $2,814.00 is {ALR}"),
 ("REVIEWED 08-DECEMBER: no newer public disclosure","REVIEWED 09-DECEMBER: no newer public disclosure"),
 ("REVIEWED 08-DECEMBER. NO NEW DATED","REVIEWED 09-DECEMBER. NO NEW DATED")]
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

# premium outlook: new public forecast (no settlement)
d['premium_outlook']=("UPDATE 09-DECEMBER: NO Q1-2027 SETTLEMENT YET (extended search). Marubeni, a major Japanese trader, forecasts Q1-2027 Japanese premiums of $100-200/t and $100-250/t across 2027, calling producer offers of $195-220/t too high and expecting new Indonesian smelters to ease Asian supply; EU-Indonesia and EU-India trade deals could divert metal from Asia later in 2027 (Wisevoter citing MINING.COM, 08-December). The pending band on the chart stays the producer OFFER range; the Marubeni range is a third-party forecast, labelled as such. "+d['premium_outlook'])

d['lme_commentary']=("SECOND CASH-LED DIP; PROMPT PREMIUM STILL WIDE AS STOCKS KEEP DRAWING. Tuesday 08-December: cash $2,949.00 (-$11.50), three-month $2,814.00 (-$2.50), backwardation $135.00 (from $144.00) - the forward and the spread moved in the SAME direction - and visible stock 210,700 t, a fourteenth straight draw and a new series low. "
 "Three-month is a ninth session above the 2,760.00 low and below the 2,894 weekly 61.8%. Base metals were mixed (copper and lead firmer, nickel and zinc lower; zinc flipped to a $1.00 backwardation). The dollar index held near 104.7 ahead of the Fed decision later on 9-December (25 bp hike about 95% priced). "
 f"Average columns are the completed November means (cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}); three-month sits ${nov_m-m3:,.2f} below its November average. Upstream, LME alumina (Platts) at $397.18/t (07-December, AL Circle) puts the alumina-to-metal ratio near {397.18/m3*100:.2f}%; Chinese SHFE-monitored stocks fell 24% in the week to 07-December (AL Circle).")
d['net_read']=("NET: BEARISH-TO-NEUTRAL ON THE FORWARD; PROMPT SUPPORT INTACT. Against: three-month at $2,814.00, $196.50 below the 2026 starting official and under the 2,894 weekly 61.8% and its November mean; the dollar near 104.7 with a Fed hike about 95% priced today; Q1-2027 Japanese premium offers of $195-220/t, with Marubeni forecasting $100-200/t; Gulf supply returning (EGA smelter 75% restored, alumina refinery at full rate; LME moving to list Indonesia's 480 kt Hua Chin; Chinese output seen above 46 Mt). "
 "Supportive: a $135.00 backwardation, visible stock at a 210,700 t series low after fourteen draws, falling Chinese exchange stocks, alumina near $400/t, Brent back above $90 and Hormuz still closed with near-daily attacks on shipping.")
d['bottom_line']=("BOTTOM LINE: the board rolled to Tuesday 08-December - cash $2,949.00 (-$11.50), three-month $2,814.00 (-$2.50, $54.00 above the 2,760.00 low), a $135.00 backwardation and visible stock at a 210,700 t series low. "
 "Scenario weights hold at 10% bull / 30% base / 60% bear (no pre-registered trigger fired). A settled close back above 2,994.50 would mark a completed C wave; below 2,760 resumes wave (v); above 3,097.50 negates the count; daily invalidation 3,289. Next print Wednesday 09-December 13:20 London; the Fed decides 9-December (a 25 bp hike about 95% priced); US CPI Thursday; Q1-2027 MJP offers are $195-220/t against a Marubeni forecast of $100-200/t, with no settlement yet.")
c2=d['commercial']
a0=c2.find("FIRST, THE PROMPT PREMIUM EASED BUT STAYS WIDE:"); a1=c2.find("SECOND,",a0); assert a0>=0 and a1>a0
c2=c2[:a0]+"FIRST, THE PROMPT PREMIUM EASED AGAIN BUT STAYS WIDE: on 08-December cash settled $2,949.00 and three-month $2,814.00, leaving a $135.00 backwardation (from $144.00 on 07-December and $155.50 on 04-December); nearby metal carries a large premium over forward metal, so there is no carry reward for holding stock, and visible LME stock drew for a fourteenth session to a 210,700 t series low. "+c2[a1:]
o="the tariff leg of the US Midwest duty-paid premium is $1,480.25 on 07-December cash, 61.6% of the $2,403/t premium."
assert o in c2; c2=c2.replace(o,f"the tariff leg of the US Midwest duty-paid premium is ${tl:,.2f} on 08-December cash, {share:.1f}% of the $2,403/t premium.")
b0=c2.find("FOURTH, WATCH THE CALENDAR: "); b1=c2.find("; the dollar index near",b0); assert b0>=0 and b1>b0
c2=c2[:b0]+"FOURTH, WATCH THE CALENDAR: three-month at $2,814.00 and cash at $2,949.00 on 08-December; the Fed decides 9-December with a 25 bp hike about 95% priced and US CPI follows on Thursday (Trading Economics 09-December); Q1-2027 Japanese premium talks (offers $195-220/t, Marubeni forecast $100-200/t, no settlement); the EU's 31-December review point on US duties above 15% on steel and aluminium derivatives; and the EU's provisional extension of CBAM to 417 downstream products, including aluminium goods, from 2028 (AL Circle, 02-December)"+c2[b1:]
d['commercial']=c2

OLD="HELD 08-DECEMBER AT 10/30/60: the 07-December official eased three-month to $2,816.50 (-$25.50), still between the 2,760.00 low and the 2,994.50 reversal trigger, so no pre-registered trigger fired; the backwardation narrowed to $144.00. "
NEW="HELD 09-DECEMBER AT 10/30/60: the 08-December official eased three-month to $2,814.00 (-$2.50), still between the 2,760.00 low and the 2,994.50 reversal trigger, so no pre-registered trigger fired; the backwardation narrowed to $135.00. "
for s in d['outlook']['scenarios']:
    assert s['prob']=={'Bull':'10%','Base':'30%','Bear':'60%'}[s['case']] and s['drivers'].startswith(OLD)
    s['drivers']=NEW+s['drivers'][len(OLD):]
for k in ('bull','base','bear'): d['outlook']['scenario_paths'][k][0]=m3

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('THE CONTANGO RISK'):
        r['risk']+=" UPDATE 09-DECEMBER: the backwardation narrowed to $135.00 on 08-December (from $144.00); $159.50 from a $24.50 contango. Trend held at DOWN."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('THE STOCK DRAWDOWN'):
        r['risk']+=" UPDATE 09-DECEMBER: stock fell 650 t to 210,700 t on 08-December, a fourteenth straight draw and a new series low; SHFE-monitored Chinese stocks also fell 24% in the week to 07-December (AL Circle). Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE COST FLOOR'):
        r['risk']+=" UPDATE 09-DECEMBER: Brent recovered to about $90.95 on 09-December as Gulf tanker attacks rose and the US signalled tighter Iran sanctions (Trading Economics); LME alumina (Platts) $397.18/t on 07-December (AL Circle). Trend held at DOWN."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('STRAIT OF HORMUZ'):
        r['risk']+=" UPDATE 09-DECEMBER: Straits Daily Brief - listed CLOSED; 2 transits on 6-December (IMF PortWatch, uncorroborated) and 82 AIS-visible vessels holding (a floor); UKMTO reported a projectile strike and fire on an LNG tanker near Oman; Nakilat reports the Qatari LNG carrier Umm Salal damaged by an unidentified object; gCaptain describes near-daily missile and drone attacks; two Japanese-controlled supertankers halted in the Arabian Sea (Trading Economics). Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE FEDERAL RESERVE PATH'):
        r['risk']+=" UPDATE 09-DECEMBER: the Fed decides later today; about 95% odds of a 25 bp hike, remainder on 50 bp; US CPI is due Thursday; the dollar index holds about 104.73 (Trading Economics). Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE GULF SUPPLY PICTURE'):
        r['risk']+=" UPDATE 09-DECEMBER: no new Gulf producer disclosure; EGA smelter restoration stays 75% (full Q1-2027) with its alumina refinery at full production. Trend held at FLAT."; r['trend']='flat'; hit+=1
assert hit==6,hit
hc=0
for cat in d['outlook']['catalysts']:
    if cat['date']=='Daily, from Tue 08-Dec':
        hc+=1; cat['date']='Daily, from Wed 09-Dec'
        cat['event']=("TUESDAY 08-DECEMBER OFFICIAL: cash $2,949.00 (-$11.50); three-month $2,814.00 (-$2.50; $54.00 above the 2,760.00 low); backwardation $135.00; stock a new 210,700 t low. NEXT: Wednesday 09-December official (13:20 London) - whether three-month holds above 2,760 (a settled close below resumes wave (v)) or recovers toward 2,894 and 2,994.50 (a settled close above it marks a completed C wave); whether the backwardation holds above $15.00; above 3,097.50 negates the count; invalidation 3,289. The Fed decides 9-December (25 bp hike about 95% priced); US CPI Thursday 10-December.")
    if cat['date']=='Dec 2026' and cat['event'].startswith('Q1-2027 JAPANESE'):
        cat['event']+=" UPDATE 09-DECEMBER: still no settlement; Marubeni forecasts $100-200/t for Q1-2027 against producer offers of $195-220/t (Wisevoter citing MINING.COM, 08-December)."; hc+=1
assert hc==2,hc
d['outlook']['ai_analysis'].insert(0,"WEDNESDAY 09-DECEMBER ON THE TUESDAY 08-DECEMBER OFFICIAL: cash fell $11.50 to $2,949.00 and three-month $2.50 to $2,814.00, narrowing the backwardation to $135.00 - spread and forward moved the same way - while visible stock drew for a fourteenth session to a 210,700 t series low. Base metals were mixed ahead of the Fed decision (25 bp hike about 95% priced). Marubeni's $100-200/t Q1 premium forecast undercuts producer offers; Hormuz attacks persist and Brent is back above $90. Weights hold at 10/30/60.")

# ---- ELLIOTT WAVE ----
st=d['ew']['short_term']; nx=st['now_x']
st['proj']={'bull':[[nx,m3],[0.99997,2994.5],[1.0,3100]],'base':[[nx,m3],[0.99997,2894],[1.0,2950]],'bear':[[nx,m3],[0.99997,2760],[1.0,2700]]}
st['fwd_pivots'][0]['w']=("COUNT HELD 09-DECEMBER: three-month settled 2,814.00 on 08-December (-2.50), a ninth settle above the 2,760.00 low of 25-November (sequence 2,820.50, 2,835.50, 2,806.00, 2,818.00, 2,845.00, 2,807.50, 2,842.00, 2,816.50, 2,814.00) - a sideways, overlapping base inside the 2,700-2,850 objective zone, capped repeatedly near 2,845. Cardinal rules intact - wave (ii) at 3,289 below the 3,374 origin, wave (iii) ($294.50) longer than wave (i) ($191), wave (iv) at 3,097.50 clear of the 3,183 wave (i) low. 2,760 remains the CANDIDATE wave (v) end; a settled close above 2,994.50 confirms a completed C wave. A settled close back below 2,760 resumes wave (v) toward 2,750-2,700; above 3,097.50 negates this count.")
lt=d['ew']['long_term']
lt['proj']={'bull':[[lt['now_x'],m3],[0.78,3200],[0.9,3400],[1.0,3550]],'base':[[lt['now_x'],m3],[0.78,2900],[0.9,2980],[1.0,3080]],'bear':[[lt['now_x'],m3],[0.8,2633],[1.0,2550]]}
EWP=("REVIEWED 09-DECEMBER ON THE 08-DECEMBER OFFICIAL - COUNT HELD: three-month settled 2,814.00 (-2.50), a ninth session above the 2,760.00 low, holding the mid-point of the 2,806-2,845 range - a sideways, overlapping structure that fits a corrective base after a wave (v) low, while the repeated cap near 2,845 keeps the alternate alive. "
 "BASE CASE (about 60%): wave (v) - and the C wave from 3,374 - completed near 2,760, with a corrective rebound toward 2,894 then 2,994.50-3,097.50; a settled close above 2,850 would be the first sign of it. ALTERNATE (about 40%): the range is a minor fourth within an unfinished wave (v); a settled close below 2,760 targets 2,700 and 2,633. INVALIDATION: of the count, a settled close above 3,097.50; of the bearish C-wave count, 3,289. Confidence low. ")
EWL=("REVIEWED 09-DECEMBER: the week w/c 07-December is trading at 2,814.00 on the Tuesday official, still inside the 2,700-2,850 completion zone for the correction of the 2,300-3,855 advance and above 2,750; the last completed weekly close was 2,842.00 (04-December). The base case (about 65%) holds and the alternate toward the 78.6% retracement near 2,633 stays at about 35%. A weekly close above 2,994.50 would favour a completed correction; a weekly close below 2,750 would raise the alternate; the base case loses preference only on a weekly close above 3,110. Confidence moderate. ")
for k,pfx in (('short_term',EWP),('long_term',EWL)):
    w=d['ew'][k]['writeup']; assert w.startswith('REVIEWED 08-DECEMBER'),k
    d['ew'][k]['writeup']=pfx+w[w.index('REVIEWED 05-DECEMBER'):]
d['ew']['updated']=RD

M={m['name']:m for m in d['macro']}
M['Brent crude ($/bbl)'].update(value="90.95",day="about $90.95 on 09-December (+0.22%, Trading Economics; page stats 91.01), back above $90",
 note="REFRESHED WEDNESDAY 09-DECEMBER-2026 (Trading Economics): Brent held above $90 as attacks on Gulf tankers rose since Friday, two Japanese-controlled supertankers bound for Fujairah halted in the Arabian Sea, and the US Treasury said Iran sanctions are expected to tighten; Gulf crude exports are recovering and Aramco cut January prices to Asia. SOURCE: "+S_BR)
M['US dollar index (DXY)'].update(value="104.73",day="about 104.73 on 09-December (-0.02%, Trading Economics)",
 note="REFRESHED WEDNESDAY 09-DECEMBER-2026 (Trading Economics): the dollar held near 104.7 ahead of the Fed decision this week, with a 25 bp hike about 95% priced and the rest on 50 bp; November payrolls unexpectedly fell; US CPI due Thursday; the Bank of Canada is expected to hike 25 bp. SOURCE: "+S_TD)
M['EUR/USD'].update(value='1.08470',day="LME fixing on 08-December, down from 1.08640 on 07-December",note="REFRESHED WEDNESDAY 09-DECEMBER-2026 to the 08-December LME fixing via Westmetall, the same session as the LME board.")

for p in d['producer_status']:
    p['asof']=RD
    if p['name'].startswith('China operators'):
        p['update']=("UPDATED 09-DECEMBER: SHFE-monitored Chinese aluminium stocks fell 24% in the week to 07-December and domestic prices rose 0.41% (AL Circle, 08-December); output remains on track above a record 46 Mt this year, above the 45 Mt capacity cap (Trading Economics). "+p['update'])
        p['src']=[L_AC,S_AC]

C=d['caveats']
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE TUESDAY 08-DECEMBER-2026 LME OFFICIAL, the latest published session. THIS WEDNESDAY 09-DECEMBER RUN IS COMPILED AT ABOUT 02:40 LONDON, BEFORE TODAY'S RING (Wednesday's official prints at 13:20 London), so Tuesday's official is the latest published figure - nothing was estimated or taken intraday. The board rolled ONE session this run (07-December forms the previous column). "
 "The Trading Economics aluminium reference (about $2,818.90, +0.81% on 08-December) is a reference, not an official, and is cited in text only.")
C[1]=("SOURCE CHECK THIS RUN (09-DECEMBER): the cache-busted Westmetall ENGLISH AND GERMAN overviews were both fetched and AGREE on the full 08-December session (aluminium cash 2,949.00, three-month 2,814.00, stock 210,700; copper 12,095.50/12,160.00; nickel 15,065.00/15,260.00; zinc 3,481.00/3,480.00; lead 1,858.00/1,881.00; tin 42,200.00/42,000.00; EUR/USD MTLE 1.08470). All five per-metal tables were fetched and show 08-December as their newest row.")
C[2]=("COMPENSATING CHECKS: the aluminium, copper, nickel, zinc and lead per-metal tables' 07-December (and aluminium's 02- to 04-December) rows match the stored series; aluminium's 08-December stock change (-650 t) reconciles with the stored 07-December stock.")
C[3]=("STOCK CHANGES 08-December: aluminium -650 to 210,700 (fourteen straight draws, new series low); copper -1,725 to 338,925; nickel +3,036 to 281,046; zinc +1,700 to 144,225; lead -1,050 to 239,050; tin unchanged at 3,405.")
C[4]=(f"THE WHOLE BOARD SITS ON ONE UNIFORM SESSION (08-December) AND NO INTRADAY OR UNOFFICIAL MARK IS USED IN IT. LME AVERAGE COLUMNS are the completed NOVEMBER-2026 official means (the prior month; 21 sessions) - aluminium cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}, stock {nov_s:,} t, spread ${nov_sp:,.2f}; copper ${NAV['Copper']:,.2f}, nickel ${NAV['Nickel']:,.2f}, zinc ${NAV['Zinc']:,.2f}, lead ${NAV['Lead']:,.2f}. The EUR/USD average cell still carries the August mean and is labelled as such. Zinc and lead in the history chart use the DECEMBER month-to-date cash average (six sessions, 01-08 December) as their latest point. "
 "The price chart axis (floor 2,600 / ceiling 3,450) brackets cash 2,949.00 and three-month 2,814.00; the stock chart axis floor of 180,000 t leaves 30,700 t headroom below visible stock of 210,700 t; both are re-checked each run.")
C[5]="SPREAD CONVENTION, STATED EVERY RUN BECAUSE IT IS THE MOST MISREAD FIGURE ON THE PAGE: cash ABOVE three-month is BACKWARDATION; cash BELOW three-month is CONTANGO. Cash $2,949.00 against three-month $2,814.00 is therefore a $135.00 BACKWARDATION, down from $144.00 on 07-December. On 08-December the spread NARROWED while three-month FELL - the SAME direction (cash led). The dashboard uses the settled officials only."
hit=0
for i,cv in enumerate(C):
    if cv.startswith("MACRO ROWS ARE MIXED-SESSION"):
        C[i]=("MACRO ROWS ARE MIXED-SESSION AND LABELLED: Brent (about $90.95 on Trading Economics for 09-December; page stats 91.01) and the dollar index (about 104.73, 09-December) are early-session readings; TTF and the US ten-year row are CARRIED from earlier sessions (not re-fetched). Trading Economics prices are contract-for-difference references, not official benchmarks. The Straits Daily Brief (09-December) is AI-assisted; its transit count (2 on 6-December) is uncorroborated by any maritime authority, its AIS holding count (82) is a floor, and attributions of the Umm Salal strike are reported claims (Qatar, UAE), not independently confirmed."); hit+=1
    elif cv.startswith("FETCH NOTE"):
        C[i]=("FETCH NOTE 09-DECEMBER (WEDNESDAY, PRE-RING): no authorised source was blocked except that a mining.com article on Marubeni's premium forecast (found by search, not on the authorised list) returned HTTP 403; the same Marubeni figures were taken from a Wisevoter report citing MINING.COM. Westmetall EN and DE overviews and all five per-metal tables, Trading Economics aluminium/Brent/dollar, AL Circle news (items dated 08-December), SMM news (no new aluminium items dated 08-09 December) and the Straits Daily Brief (09-December) were fetched. Q1-2027 JAPANESE PREMIUM: a fresh extended web search found NO settlement; producer offers remain $195-220/t, so the offer band is carried as pending. Only the Copper hist roll was appended to inputs; no earnings_history back-fill this run."); hit+=1
assert hit==2,hit

d['so_what']={"line":"Aluminium slipped again on Tuesday 8 December - cash -$11.50 to $2,949 and three-month -$2.50 to $2,814 - but LME stocks fell for a fourteenth day to a new 210,700 t low and cash still trades $135 over three-month, as markets await today's expected Fed hike.",
 "points":[
 "WHAT MOVED: the board rolled to Tuesday 08-December. Cash fell $11.50 to $2,949.00 and three-month $2.50 to $2,814.00, so the backwardation (cash above three-month) narrowed to $135.00 from $144.00 - spread and forward moved the same way. Visible LME stock fell 650 t to a 210,700 t series low; copper and lead edged up, nickel and zinc fell.",
 "WHY: the dollar is firm near 104.7 with a 25 bp Fed hike about 95% priced for today, and the supply outlook keeps improving (Gulf restarts, Indonesian capacity heading for LME listing, Chinese output above 46 Mt). Nearby tightness - fourteen straight LME draws and a 24% weekly fall in SHFE-monitored Chinese stocks - still holds the prompt premium up.",
 "48H DEVELOPMENTS: Hormuz stays closed with near-daily attacks on shipping, including a strike on an LNG tanker near Oman; Brent is back above $90. Marubeni forecasts Q1-2027 Japanese premiums of $100-200/t, below producer offers of $195-220/t; no settlement yet.",
 "WHAT TO WATCH: Wednesday's official against $2,760 (a settle below resumes the decline) and $2,850-2,894 / $2,994.50 (a settle above $2,994.50 would mark a low); the Fed decision on 9-December and US CPI on 10-December; whether the backwardation holds; the Q1-2027 MJP settlement."]}

d['feed']=([
 {"when":"Tue 08-Dec","impact":"Bearish","text":"08-DECEMBER OFFICIAL: cash $2,949.00 (-$11.50); three-month $2,814.00 (-$2.50); backwardation $135.00 (from $144.00); stock -650 t to a new 210,700 t low."},
 {"when":"Tue 08-Dec","impact":"Bearish","text":"PREMIUMS: Marubeni forecasts Q1-2027 Japanese premiums of $100-200/t vs producer offers of $195-220/t (Wisevoter citing MINING.COM)."},
 {"when":"Tue 08-Dec","impact":"Bullish","text":"CHINA: SHFE-monitored aluminium stocks -24% in the week to 07-Dec; domestic price +0.41% (AL Circle)."},
 {"when":"Wed 09-Dec","impact":"Bullish","text":"HORMUZ: still closed; UKMTO strike and fire on an LNG tanker near Oman; 82 vessels holding (Straits brief)."},
 {"when":"Wed 09-Dec","impact":"Mixed","text":"MACRO: dollar index about 104.73 with a 25 bp Fed hike about 95% priced today; Brent back near $91 (Trading Economics)."},
]+d['feed'])[:12]

d['news']=[
 {"theme":"LME","horizon":"Immediate","impact":"Bearish","url":W,
  "headline":f"LME ALUMINIUM EDGES LOWER; STOCKS AT NEW LOW. The Tuesday 08-December official put cash at $2,949.00 (-$11.50) and three-month at $2,814.00 (-$2.50), a $135.00 backwardation (from $144.00) - forward and spread moved in the same direction; visible stock fell to a 210,700 t series low after fourteen straight draws. Copper and lead edged up; nickel and zinc fell, and zinc flipped to a $1.00 backwardation. November's completed official means were cash ${nov_c:,.2f} and three-month ${nov_m:,.2f}."},
 {"theme":"Premiums","horizon":"0-3 months","impact":"Bearish","url":S_MB,
  "headline":"MARUBENI SEES JAPAN PREMIUMS AT $100-200/T FOR Q1-2027 (Wisevoter citing MINING.COM, 08-December): the trader forecasts $100-250/t across 2027 ($120-220/t in Q2 and Q3, $125-250/t later), calls producer offers of $195-220/t too high and expects new Indonesian smelters to ease Asian supply; EU trade deals with Indonesia and India could divert metal later in 2027. Q4-2026 settled at $255/t; Q3 peaked at $395/t."},
 {"theme":"China","horizon":"Immediate","impact":"Bullish","url":S_AC,
  "headline":"CHINESE EXCHANGE STOCKS FALL 24% (AL Circle, 08-December): SHFE-monitored aluminium inventories fell 24% from 04-December and the domestic price rose 0.41% to $3.27/kg on 07-December, while LME prices fell; LME alumina (Platts) was $397.18/t."},
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish","url":S_ST,
  "headline":"HORMUZ: ATTACKS ON SHIPPING CONTINUE (Straits Daily Brief, 09-December): the strait is listed closed - 2 transits on 6-December (IMF PortWatch, uncorroborated) vs 85 a day pre-crisis - with 82 AIS-visible vessels holding (a floor). UKMTO reported a projectile strike and fire on an LNG tanker near Oman; Nakilat says the Qatari carrier Umm Salal was damaged by an unidentified object (Qatar and the UAE blame Iran); gCaptain describes near-daily missile and drone attacks."},
 {"theme":"Macro","horizon":"Immediate","impact":"Mixed","url":S_BR,
  "headline":"BRENT BACK ABOVE $90; FED DECIDES TODAY (Trading Economics, 09-December): Brent about $90.95 as attacks on Gulf tankers rose since Friday and two Japanese-controlled supertankers halted in the Arabian Sea; the US Treasury expects tighter Iran sanctions. The dollar index holds about 104.73 with a 25 bp Fed hike about 95% priced; US CPI is due Thursday."},
 {"theme":"Downstream","horizon":"Structural","impact":"Mixed","url":S_VD,
  "headline":"VEDANTA TARGETS 1.25 MTPA BILLET CAPACITY (AL Circle, 08-December): upgrades at Jharsuguda and BALCO, including a second billet caster at BALCO, aim to lift value-added billet output for markets outside China."},
 {"theme":"Bauxite","horizon":"Structural","impact":"Bearish","url":S_NB,
  "headline":"NALCO STARTS MINING AT PANCHPATMALI SOUTH BLOCK-2 (AL Circle, 08-December): bauxite extraction began on 05-December, supporting NALCO's planned alumina and aluminium expansion in Odisha."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

d['sources'].insert(0,["Westmetall - LME official prices and stocks, 08-Dec-2026 session (EN and DE overviews agree; all five per-metal tables newest row 08-Dec)",W])
for x in ([L_ST,S_ST],[L_BR,S_BR],[L_TD,S_TD],[L_TE,S_TE],[L_AC,S_AC],[L_MB,S_MB],[L_VD,S_VD],[L_NB,S_NB]): d['sources'].append(x)
for x in ([L_ST,S_ST],[L_TD,S_TD],[L_AC,S_AC],[L_MB,S_MB]): d['outlook']['sources'].append(x)

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-12-07',2960.5,2816.5,211350]
ph['rows'][-1]=['2026-12-08',cash,m3,stk]; ph['updated']=RD   # same week w/c 07-Dec: replace
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok',tl,resid,round(share,1),ALR,mh['al'][-1],mh['zn'][-1],mh['pb'][-1])
