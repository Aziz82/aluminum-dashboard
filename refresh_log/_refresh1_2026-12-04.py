# Daily data refresh - 2026-12-04 (FRIDAY, ~02:40 UTC, BEFORE the 13:20 ring). Board ROLLED ONE SESSION to the THURSDAY 03-Dec LME official.
# Cache-busted EN + DE overviews agree on 03-Dec (Al cash 2,910.50 / 3M 2,807.50 / stock 211,825; MTLE 1.08300); Al, Cu, Ni, Zn, Pb per-metal
# tables all show 03-Dec as newest row with 02-Dec rows matching stored values. Averages stay = completed November means.
# Spread NARROWED 116.00 -> 103.00 while three-month FELL (-37.50) -> SAME direction (cash led the fall). No EW trigger (2,760 < 2,807.50 < 2,994.50).
# NEW: LME alumina $404/t on 01-Dec (AL Circle 03-Dec). MJP Q1-2027: no settlement found by search; offers $195-220/t carried.
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-12-04'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"
S_ST="https://straits.live/briefs/2026-12-04"; L_ST="Straits Daily Brief - Strait of Hormuz, 04-Dec-2026 (closed; 3 transits on 29-Nov per IMF PortWatch vs 85/day pre-crisis; 160 AIS-visible vessels holding (a floor); LNG carrier hit by unknown projectile 02-Dec per UKMTO; reported strike on two Saudi bases claimed by the Houthis (single-source, via Syrian officials); no diplomacy developments; AI-assisted)"
S_BR="https://tradingeconomics.com/commodity/brent-crude-oil"; L_BR="Trading Economics - Brent about $92.36/bbl on 04-Dec-2026 (-0.63%) after a sharp drop on 03-Dec; Gulf output back to pre-war levels, possible surplus this quarter; US crude stocks +3.3m bbl, fourth weekly build"
S_TD="https://tradingeconomics.com/united-states/currency"; L_TD="Trading Economics - Dollar index about 105.07 on 04-Dec-2026, fifth straight gain, highest since March 2025; jobless claims lowest since 1969; a 25bp Fed hike priced for next week; payrolls due 04-Dec"
S_TE="https://tradingeconomics.com/commodity/aluminum"; L_TE="Trading Economics - Aluminum about $2,841.00/t on 03-Dec-2026 (-0.44%; -7.45% on the month; CFD reference); EGA Al Taweelah 75% restored, full capacity expected Q1-2027; China output on track above a record 46 Mt despite the 45 Mt cap; forecast about $2,764 end-Q4"
S_AA="https://www.alcircle.com/news/lme-alumina-price-crosses-400-t-amidst-china-s-supply-glut-and-overseas-tightness-what-awaits-in-2027-122206"; L_AA="AL Circle - LME alumina price crosses $400/t ($404/t on 01-Dec-2026, +27% y/y) amid China's supply glut and overseas tightness; S&P Global CERA sees 2027 surplus narrowing to ~332 kt (03-Dec-2026)"

def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==2961.0 and B['LME 3-month']['cur']==2845.0
nov_c,nov_m,nov_s,nov_sp=B['LME Cash settlement']['avg'],B['LME 3-month']['avg'],B['LME warehouse stock (t)']['avg'],B['Cash-to-3M spread']['avg']
NAV={m['name']:m['avg'] for m in d['metals_detail']}
pc,pm,ps=2961.0,2845.0,212050
cash,m3,stk=2910.5,2807.5,211825
spr=cash-m3; psp=pc-pm; assert spr==103.0 and psp==116.0 and ps-225==stk
ytd=(m3/3010.5-1)*100
CU=(12276.5,12322.0,347525); NI=(15625.0,15850.0,278040); ZN=(3525.5,3519.0,142275); PB=(1837.5,1866.0,241025)
CU0=(12296.5,12330.0,352375); NI0=(15650.0,15850.0,278256); ZN0=(3711.0,3602.0,142650); PB0=(1856.0,1876.0,242525)
R=d['metals_series']['rows']; assert d['metals_series']['asof']=='2026-12-02'
for k,c0 in (('CU',CU0),('NI',NI0),('ZN',ZN0),('PB',PB0)): assert R[k][-1]==c0[0],k

VER=("COMPILED FRIDAY 04-DECEMBER-2026 ABOUT 02:40 LONDON, BEFORE THE RING (FRIDAY'S OFFICIAL PRINTS 13:20 LONDON). THE BOARD IS THE THURSDAY 03-DECEMBER-2026 LME OFFICIAL - THE LATEST PUBLISHED SESSION; it ROLLED ONE SESSION this run (the Wednesday 02-December official is the PREVIOUS column). "
 "COMPLETENESS CHECKS: (1) the cache-busted Westmetall ENGLISH AND GERMAN overviews were BOTH fetched and AGREE on the full 03-December official for all metals with stocks and FX (EUR/USD MTLE 1.08300); (2) the aluminium, copper, nickel, zinc and lead per-metal daily tables all show 03-December as their newest row and their 02-December rows match the stored values; (3) aluminium stock reconciles (-225 t). "
 "The whole board sits on ONE UNIFORM SESSION (03-December). AVERAGE COLUMNS remain the completed NOVEMBER-2026 official means (21 sessions, 02- to 30-November) - the prior-month average.")
ALT=(f" THURSDAY 03-DECEMBER (the board): CASH SETTLED $2,910.50, DOWN $50.50 FROM WEDNESDAY'S $2,961.00; THREE-MONTH SETTLED $2,807.50, DOWN $37.50 OR {(m3/pm-1)*100:.2f}% FROM $2,845.00 - still $47.50 above the 2,760.00 low; $203.00 BELOW the first-published 2026 three-month official of $3,010.50 (year to date {ytd:+.2f}%). "
 "THE BACKWARDATION NARROWED $13.00 TO $103.00 - a thirty-sixth straight backwardation and the twenty-fifth above $15.00. Three-month FELL and the spread NARROWED - the SAME direction (cash led the fall), reversing most of Wednesday's rebound. "
 "VISIBLE LME STOCK FELL 225 t TO 211,825 t - eleven straight draws and a NEW SERIES LOW. The Trading Economics aluminium reference showed about $2,841.00 (-0.44%) on 03-December - a CFD reference, cited in text only.")
d['kpi_cards']=[
 {"label":"LME CASH ($/t)","value":"2,910.5","pos":False,"delta":VER+ALT+f" November's official cash mean was ${nov_c:,.2f}; cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it."},
 {"label":"LME 3-MONTH ($/t)","value":"2,807.5","pos":False,"delta":VER+ALT+" ELLIOTT: three-month eased to 2,807.50, a sixth session holding above the 2,760.00 settlement of 25-November; no rule break and no trigger - the low is a CANDIDATE wave (v) end but is not promoted to a confirmed pivot until a settled close back above 2,994.50 (completed C wave). A settled close below 2,760 resumes wave (v); above 3,097.50 negates the count; daily invalidation of the bearish count remains 3,289."},
 {"label":"CASH-TO-3M SPREAD ($/t)","value":"+103.0","pos":True,"delta":VER+f" CONVENTION: CASH ABOVE THREE-MONTH IS BACKWARDATION; CASH BELOW THREE-MONTH IS CONTANGO. Cash $2,910.50 against three-month $2,807.50 is a $103.00 BACKWARDATION, down $13.00 from $116.00 on 02-December. THREE-MONTH FELL AND THE SPREAD NARROWED (SAME DIRECTION). It stays above the published $15.00 reversal condition for a twenty-fifth session and is a thirty-sixth straight backwardation; a contango beyond $24.50 would reverse the structural signal. The completed November mean spread was a ${nov_sp:,.2f} backwardation."},
 {"label":"LME STOCK (t)","value":"211,825","pos":True,"delta":VER+f" VISIBLE LME ALUMINIUM STOCK FELL 225 t TO 211,825 t ON 03-DECEMBER - eleven straight draws and a NEW SERIES LOW. November's mean stock was {nov_s:,} tonnes; the level is {nov_s-stk:,} t below it."},
]
d['benchmark']=[
 {"name":"LME Cash settlement","cur":cash,"prev":pc,"avg":nov_c,"note":VER+ALT+f" AVERAGE COLUMN = the completed NOVEMBER-2026 official cash mean of ${nov_c:,.2f} (21 sessions); cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it. PREVIOUS COLUMN = the 02-December official."},
 {"name":"LME 3-month","cur":m3,"prev":pm,"avg":nov_m,"note":VER+f" THREE-MONTH SETTLED $2,807.50, DOWN $37.50 FROM THE 02-DECEMBER $2,845.00 - $47.50 above the 2,760.00 low, $86.50 BELOW the 2,894 weekly 61.8% and $187.00 BELOW 2,994.50; $203.00 BELOW the 02-January three-month official (year-to-date {ytd:+.2f}%). AVERAGE COLUMN = the completed NOVEMBER-2026 official three-month mean of ${nov_m:,.2f}; three-month sits ${abs(nov_m-m3):,.2f} "+("below" if m3<nov_m else "above")+" it."},
 {"name":"LME warehouse stock (t)","cur":stk,"prev":ps,"avg":nov_s,"note":VER+f" STOCK DOWN 225 t TO 211,825 t on 03-December - eleven straight draws and a NEW SERIES LOW. AVERAGE COLUMN = the November-2026 mean of {nov_s:,} tonnes; level {nov_s-stk:,} tonnes below it."},
 {"name":"Cash-to-3M spread","cur":spr,"prev":psp,"avg":nov_sp,"note":VER+f" A $103.00 BACKWARDATION, DOWN $13.00 FROM $116.00 ON 02-DECEMBER. CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. AVERAGE COLUMN = the November-2026 mean spread of ${nov_sp:,.2f}. On 03-December cash fell $50.50 and three-month $37.50, so the spread NARROWED in the SAME direction as the forward. REVERSAL CONDITION (a BACKWARDATION BEYOND $15.00 on a settled official): confirmed 23-October, lost 27-October, regained 28-October, lost 29-October, regained 30-October, held every session since - latest $87.00, $116.00 and $103.00."},
 {"name":"EUR/USD LME fixing","cur":1.083,"prev":1.0864,"avg":1.1465,"note":VER+" THE LME EURO FIXING WAS 1.08300 ON 03-DECEMBER (02-December 1.08640), with the dollar index about 105.07 on 04-December, a fifth straight gain and its highest since March 2025 (Trading Economics). PREVIOUS COLUMN = the 02-December fixing. AVERAGE CAVEAT: this cell still carries the AUGUST-2026 mean (1.1465) because a full later-month fixing series was not available from the public source; it is labelled rather than estimated."},
]
d['outlook']['forward_path']=[
 {"tenor":"Cash (03-Dec official)","price":"2,910.5","basis":"THE THURSDAY 03-DECEMBER-2026 OFFICIAL CASH SETTLEMENT OF $2,910.50, DOWN $50.50 (02-December $2,961.00). Next print Friday 04-December 13:20 London."},
 {"tenor":"3-month (03-Dec official)","price":"2,807.5","basis":"THE 03-DECEMBER-2026 OFFICIAL THREE-MONTH OF $2,807.50, DOWN $37.50 - $47.50 above the 2,760.00 low."},
 {"tenor":"Cash-to-3M structure","price":"+103.0 (BACKWARDATION)","basis":"A $103.00 BACKWARDATION, narrowed from $116.00; cash led a fall in which the forward and the spread moved the same way on 03-December."},
 {"tenor":"Visible LME stock","price":"211,825 t","basis":f"DOWN 225 t on 03-December, eleven straight draws and a new series low; November mean {nov_s:,} t."},
]
d['outlook']['curve_note']=("THE PROMPT PREMIUM EASED BUT STAYS A WIDE BACKWARDATION. On the 03-December official cash $2,910.50 sits $103.00 ABOVE three-month $2,807.50, a BACKWARDATION narrowed from $116.00 on 02-December (the LME cut its aluminium Tom-Next lending threshold from 50% to 30% on 25-November). "
 "CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. Since 30-October every session has been a backwardation above $15.00; the recent sequence read $147.50, $123.00, $87.00, $116.00 and now $103.00. "
 f"READ: cash fell $50.50 and the forward $37.50 - the spread and the three-month moved in the SAME direction - while visible stock drew for an eleventh session to a 211,825 t series low. The completed November mean spread was ${nov_sp:,.2f}; a contango beyond $24.50 would be the bearish structural confirmation.")
assert d['chart_price_axis']==[2600,3450] and d['chart_stock_axis']==[180000,255000]
ls=d['lme_series']; assert ls[-1][0]=='02-Dec' and len(ls)==15
d['lme_series']=ls[1:]+[["03-Dec",cash,m3,stk]]
assert all(180000<r[3]<255000 and 2600<r[1]<3450 and 2600<r[2]<3450 for r in d['lme_series'])
d['metals_board']=[
 {"name":"Aluminium","price":m3,"day":round((m3/pm-1)*100,2),"ytd":round(ytd,2)},
 {"name":"Copper","price":CU[1],"day":round((CU[1]/CU0[1]-1)*100,2),"ytd":round((CU[1]/12511-1)*100,2)},
 {"name":"Nickel","price":NI[1],"day":round((NI[1]/NI0[1]-1)*100,2),"ytd":round((NI[1]/16915-1)*100,2)},
 {"name":"Zinc","price":ZN[1],"day":round((ZN[1]/ZN0[1]-1)*100,2),"ytd":round((ZN[1]/3130.5-1)*100,2)},
 {"name":"Lead","price":PB[1],"day":round((PB[1]/PB0[1]-1)*100,2),"ytd":round((PB[1]/2008-1)*100,2)}]
mh=d['metals_history']; assert mh['labels'][-1]=='now'
mh['al'][-1]=round(mh['al'][-1]*m3/pm,1); mh['cu'][-1]=round(mh['cu'][-1]*CU[1]/CU0[1],1); mh['ni'][-1]=round(mh['ni'][-1]*NI[1]/NI0[1],1)
# zn/pb: 'now' = December MTD cash mean; 2-session (01-02 Dec) -> 3-session (01-03 Dec)
ZN1,PB1=3707.0,1843.0
mh['zn'][-1]=round(mh['zn'][-1]*((ZN1+ZN0[0]+ZN[0])/3)/((ZN1+ZN0[0])/2),1); mh['pb'][-1]=round(mh['pb'][-1]*((PB1+PB0[0]+PB[0])/3)/((PB1+PB0[0])/2),1)
ms=d['metals_series']
for k,c in (('CU',CU),('NI',NI),('ZN',ZN),('PB',PB)): R[k]=R[k][1:]+[c[0]]; assert len(R[k])==15
ms['asof']='2026-12-03'
ms['basis']=("Last fifteen PUBLISHED LME official cash sessions per metal, ending THURSDAY 03-DECEMBER-2026 (the latest published session). THE WINDOW ROLLED ONE SESSION THIS RUN: 12-November dropped and 03-December appended, so the window is 13-November to 03-December. The 03-December points were read directly from the Westmetall copper, nickel, zinc and lead per-metal tables on 04-December, whose 02-December rows match the stored series.")
ms['src']=["Westmetall - LME official cash settlements, per-metal tables and English/German overviews (03-December-2026 session)",W]
AVGNOTE=" AVERAGE COLUMN: the completed NOVEMBER-2026 mean of official cash (21 sessions, 02- to 30-November, from the Westmetall per-metal table) - the prior-month average for December. No reference or contract-for-difference mark is used in this panel."
def chg(a,b): return "unchanged" if a==b else f"{'up' if a>b else 'down'} ${abs(a-b):,.2f} or {abs(a/b-1)*100:.2f}%"
MD=[
 ("Copper",CU,CU0," STRUCTURE: a $45.50 CONTANGO (02-December a $33.50 contango). Stock fell 4,850 t to 347,525 t."),
 ("Nickel",NI,NI0," STRUCTURE: CONTANGO $225.00 (02-December $200.00). Stock fell 216 t to 278,040 t."),
 ("Zinc",ZN,ZN0," STRUCTURE: BACKWARDATION $6.50 (02-December $109.00) - the zinc prompt premium all but collapsed as cash fell $185.50. Stock fell 375 t to 142,275 t. Zinc remains the strongest metal on this board year to date."),
 ("Lead",PB,PB0," STRUCTURE: CONTANGO $28.50 (02-December $20.00). Stock fell 1,500 t to 241,025 t."),
]
CROSS=(f" CROSS-METAL 03-DECEMBER: broadly lower - three-month aluminium {(m3/pm-1)*100:+.2f}%, copper {(CU[1]/CU0[1]-1)*100:+.2f}%, nickel {(NI[1]/NI0[1]-1)*100:+.2f}%, lead {(PB[1]/PB0[1]-1)*100:+.2f}% and zinc {(ZN[1]/ZN0[1]-1)*100:+.2f}% (the largest faller), with the dollar index near 105.07 (Trading Economics 04-December). The LME euro fixing was 1.0830.")
d['metals_detail']=[{"name":n,"cash":c[0],"m3":c[1],"avg":NAV[n],"src":VER+AVGNOTE+f" {n.upper()} 03-DECEMBER: cash ${c[0]:,.2f}, {chg(c[0],c0[0])} from 02-December; three-month ${c[1]:,.2f}, {chg(c[1],c0[1])}."+txt+f" November cash mean ${NAV[n]:,.2f}; cash sits ${abs(c[0]-NAV[n]):,.2f} "+("above" if c[0]>NAV[n] else "below")+" it."+CROSS,"src_url":W} for (n,c,c0,txt) in MD]

for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1][0]=='02-Dec' and i['hist'][0][0]=='12-Nov'
        i['hist']=i['hist'][1:]+[["03-Dec",CU[0]]]; assert i['hist'][0][0]=='13-Nov' and [v for _,v in i['hist']]==R['CU']
        i['val']="~12,322.00 (3M); 12,276.50 (cash) $/t"; i['ratio']="~12,276.50 $/t cash vs LME 3M 12,322.00 $/t"; i['trend']='down'
        i['src']=("LME official cash settlement, rolled ONE SESSION to the THURSDAY 03-DECEMBER-2026 session at $12,276.50 (02-December $12,296.50). 12-November dropped and 03-December appended, so the series is the last fifteen published official cash sessions, 13-November to 03-December - the same window as the LME Board sparklines. Official settlement only, from the Westmetall copper per-metal table. "
                  f"Copper structure for context: a $45.50 contango on 03-December; stock 347,525 t; November official cash mean ${NAV['Copper']:,.2f}.")
d['inputs_summary']=("UPDATE 04-DECEMBER: Copper rolled one session to the Thursday 03-December LME official cash of $12,276.50 (window 13-November to 03-December). No new carbon, fluoride, silicon or magnesium mark was located on SMM or AL Circle (gaps stay gaps). Alumina: the LME (Platts) alumina contract reached $404/t on 01-December, up about 27% year on year (AL Circle, 03-December). Energy: Brent eased to about $92 on 04-December as Gulf output returned to pre-war levels (Trading Economics). "+d['inputs_summary'])

tl=0.5*cash; resid=2403-tl; share=tl/2403*100
N1="COMPILED THURSDAY 03-DECEMBER-2026 BEFORE THE RING (LME BOARD ROLLED TO THE WEDNESDAY 02-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)."
X1="COMPILED FRIDAY 04-DECEMBER-2026 BEFORE THE RING (LME BOARD ROLLED TO THE THURSDAY 03-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)."
ALR=f"{404/m3*100:.2f}%"
REPL=[(N1,X1),
 ("0.50 times the 02-December official cash of $2,961.00, or $1,480.50, UP $28.00 against the 01-December figure used previously",f"0.50 times the 03-December official cash of $2,910.50, or ${tl:,.2f}, DOWN ${1480.50-tl:,.2f} against the 02-December figure used previously"),
 ("residual market leg of $922.50, so 61.6%",f"residual market leg of ${resid:,.2f}, so {share:.1f}%"),
 ("LME Alumina at $398.24/t against the 02-December aluminium three-month of $2,845.00 is 14.00%",f"LME Alumina at $404.00/t (01-December, AL Circle) against the 03-December aluminium three-month of $2,807.50 is {ALR}"),
 ("the 02-December aluminium three-month of $2,845.00 is 14.00%",f"the 03-December aluminium three-month of $2,807.50 is {ALR} (alumina at $404.00/t, 01-December)"),
 ("REVIEWED 03-DECEMBER: no newer public disclosure","REVIEWED 04-DECEMBER: no newer public disclosure"),
 ("REVIEWED 03-DECEMBER. NO NEW DATED","REVIEWED 04-DECEMBER. NO NEW DATED")]
cnt={}
def f(s):
    for a,b in REPL:
        if a in s: cnt[a[:30]]=cnt.get(a[:30],0)+s.count(a); s=s.replace(a,b)
    return s
for k in list(d.keys()):
    if k in ('report_date','ew','sources','kpi_cards','benchmark','metals_detail'): continue
    d[k]=walk(d[k],f)
print(cnt); assert len(cnt)>=6,cnt
assert N1 not in json.dumps(d,ensure_ascii=False)

# alumina LME row -> 404 on 01-Dec
for a in d['alumina']:
    if a['name'].startswith('LME Alumina'):
        a['val']=404.0; a['asof']='01-Dec-26'; a['trend']='up'
        a['src']=X1+f" THE LME ALUMINA (PLATTS) ROW IS UPDATED THIS RUN to $404/t for 01-December, after $400.40/t at end-November and a $400.50/t touch on 24-November - up about 27% from $318.50/t a year earlier (AL Circle, 03-December, {S_AA}); S&P Global CERA sees the global alumina surplus narrowing from about 1.5 Mt in 2026 to about 332 kt in 2027, while SMM expects over 3 Mtpa of new Chinese refining capacity in 2027. PRIOR MARK: $398.24/t for 05-November. "+a['src'][len(X1):]

d['lme_commentary']=("THE REBOUND STALLS; PROMPT PREMIUM EASES BUT STOCKS KEEP DRAWING. Thursday 03-December: cash $2,910.50 (-$50.50), three-month $2,807.50 (-$37.50), backwardation $103.00 (from $116.00) - the forward and the spread moved in the SAME direction - and visible stock 211,825 t, an eleventh straight draw and a new series low. "
 "Three-month gave back most of Wednesday's gain but holds $47.50 above the 2,760.00 low, below the 2,894 weekly 61.8% and well below 2,994.50. The whole base-metals complex fell: zinc dropped 2.3% on the three-month as its backwardation collapsed from $109 to $6.50, nickel and lead slipped and copper eased, with the dollar at about 105.07, its highest since March 2025. "
 f"Average columns are the completed November means (cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}); three-month sits ${nov_m-m3:,.2f} below its November average. Upstream, LME alumina crossed $400/t ($404 on 01-December), squeezing the alumina-to-metal ratio to about {ALR}.")
d['net_read']=("NET: BEARISH-TO-NEUTRAL ON THE FORWARD; PROMPT SUPPORT INTACT. Against: three-month at $2,807.50, $203.00 below the 2026 starting official and under the 2,894 weekly 61.8% and its November mean; the dollar at about 105.07 with a Fed hike next week priced; Q1-2027 Japanese premium offers of $195-220/t, 14-24% below Q4; supply returning (EGA 75% restored, full capacity expected Q1-2027; Chinese output seen above 46 Mt); Brent easing to about $92 as Gulf oil output normalises. "
 "Supportive: a $103.00 backwardation, visible stock at a 211,825 t series low after eleven draws, LME alumina above $400/t lifting smelter costs, and Hormuz still closed with continued attacks on shipping.")
d['bottom_line']=("BOTTOM LINE: the board rolled to Thursday 03-December - cash $2,910.50 (-$50.50), three-month $2,807.50 (-$37.50, $47.50 above the 2,760.00 low), a $103.00 backwardation and visible stock at a 211,825 t series low. "
 "Scenario weights hold at 10% bull / 30% base / 60% bear (no pre-registered trigger fired). A settled close back above 2,994.50 would mark a completed C wave; below 2,760 resumes wave (v); above 3,097.50 negates the count; daily invalidation 3,289. Next print Friday 04-December 13:20 London; US payrolls Friday 04-December; the Fed decides 9-December; Q1-2027 MJP offers are $195-220/t with talks expected through December.")
c2=d['commercial']
a0=c2.find("FIRST, THE PROMPT PREMIUM RE-WIDENED:"); a1=c2.find("SECOND,",a0); assert a0>=0 and a1>a0
c2=c2[:a0]+"FIRST, THE PROMPT PREMIUM EASED BUT HOLDS: on 03-December cash settled $2,910.50 and three-month $2,807.50, leaving a $103.00 backwardation (from $116.00 on 02-December and $87.00 on 01-December); nearby metal still carries a premium over forward metal, so there is no carry reward for holding stock, and visible LME stock drew for an eleventh session to a 211,825 t series low. "+c2[a1:]
o="the tariff leg of the US Midwest duty-paid premium is $1,480.50 on 02-December cash, 61.6% of the $2,403/t premium."
assert o in c2; c2=c2.replace(o,f"the tariff leg of the US Midwest duty-paid premium is ${tl:,.2f} on 03-December cash, {share:.1f}% of the $2,403/t premium.")
b0=c2.find("FOURTH, WATCH THE CALENDAR: "); b1=c2.find("; the dollar index near",b0); assert b0>=0 and b1>b0
c2=c2[:b0]+"FOURTH, WATCH THE CALENDAR: three-month at $2,807.50 and cash at $2,910.50 on 03-December; US payrolls on Friday 04-December after jobless claims fell to their lowest since 1969; the Fed decides 9-December with a 25bp hike priced (Trading Economics 04-December); Q1-2027 Japanese premium talks (offers $195-220/t); the EU's 31-December review point on US duties above 15% on steel and aluminium derivatives; and the EU's provisional extension of CBAM to 417 downstream products, including aluminium goods, from 2028 (AL Circle, 02-December)"+c2[b1:]
d['commercial']=c2

OLD="HELD 03-DECEMBER AT 10/30/60: the 02-December official lifted three-month to $2,845.00 (+$27.00), between the 2,760.00 low and the 2,994.50 reversal trigger, so no pre-registered trigger fired; the backwardation widened to $116.00. "
NEW="HELD 04-DECEMBER AT 10/30/60: the 03-December official eased three-month to $2,807.50 (-$37.50), still between the 2,760.00 low and the 2,994.50 reversal trigger, so no pre-registered trigger fired; the backwardation narrowed to $103.00. "
for s in d['outlook']['scenarios']:
    assert s['prob']=={'Bull':'10%','Base':'30%','Bear':'60%'}[s['case']] and s['drivers'].startswith(OLD)
    s['drivers']=NEW+s['drivers'][len(OLD):]
for k in ('bull','base','bear'): d['outlook']['scenario_paths'][k][0]=m3

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('THE CONTANGO RISK'):
        r['risk']+=" UPDATE 04-DECEMBER: the backwardation narrowed to $103.00 on 03-December (from $116.00); $127.50 from a $24.50 contango. Trend held at DOWN."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('THE STOCK DRAWDOWN'):
        r['risk']+=" UPDATE 04-DECEMBER: stock fell 225 t to 211,825 t on 03-December, an eleventh straight draw and a new series low. Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE COST FLOOR'):
        r['risk']+=" UPDATE 04-DECEMBER: Brent fell to about $92 on 04-December as Persian Gulf output returned to pre-war levels and US crude stocks built for a fourth week (Trading Economics); against that, LME alumina crossed $400/t ($404 on 01-December, AL Circle). Trend held at DOWN."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('STRAIT OF HORMUZ'):
        r['risk']+=" UPDATE 04-DECEMBER: Straits Daily Brief - closed; 3 transits on 29-November vs 85/day pre-crisis; 160 AIS-visible vessels holding (a floor); the brief also relays a single-source report (Syrian officials) of a Houthi-claimed strike on two Saudi bases - not independently confirmed; no diplomacy developments. Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE FEDERAL RESERVE PATH'):
        r['risk']+=" UPDATE 04-DECEMBER: dollar index about 105.07, a fifth straight gain and highest since March 2025; jobless claims fell to their lowest since 1969 and a 25bp Fed hike next week is priced (Trading Economics). Trend held at UP."; r['trend']='up'; hit+=1
assert hit==5,hit
hc=0
for cat in d['outlook']['catalysts']:
    if cat['date']=='Daily, from Thu 03-Dec':
        hc+=1; cat['date']='Daily, from Fri 04-Dec'
        cat['event']=("THURSDAY 03-DECEMBER OFFICIAL: cash $2,910.50 (-$50.50); three-month $2,807.50 (-$37.50; $47.50 above the 2,760.00 low); backwardation $103.00; stock a new 211,825 t low. NEXT: Friday 04-December official (13:20 London) - whether three-month holds above 2,760 (a settled close below resumes wave (v)) or recovers toward 2,894 and 2,994.50 (a settled close above it marks a completed C wave); whether the backwardation holds above $15.00; above 3,097.50 negates the count; invalidation 3,289. US payrolls Friday 04-December; the Fed on 9-December.")
assert hc==1
d['outlook']['ai_analysis'].insert(0,"FRIDAY 04-DECEMBER ON THE THURSDAY 03-DECEMBER OFFICIAL: cash fell $50.50 to $2,910.50 and three-month $37.50 to $2,807.50, narrowing the backwardation to $103.00 - spread and forward moved in the same direction - while visible stock drew for an eleventh session to a 211,825 t series low. The whole base-metals complex fell, led by zinc, as the dollar rose to about 105.07 ahead of Friday's payrolls and a widely priced Fed hike. LME alumina crossed $400/t, tightening the cost side. Weights hold at 10/30/60.")

# ---- ELLIOTT WAVE ----
st=d['ew']['short_term']; nx=st['now_x']
st['proj']={'bull':[[nx,m3],[0.99997,2994.5],[1.0,3100]],'base':[[nx,m3],[0.99997,2894],[1.0,2950]],'bear':[[nx,m3],[0.99997,2760],[1.0,2700]]}
st['fwd_pivots'][0]['w']=("COUNT HELD 04-DECEMBER: three-month settled 2,807.50 on 03-December (-37.50), giving back most of the prior day's rise but a sixth settle above the 2,760.00 low of 25-November (sequence 2,820.50, 2,835.50, 2,806.00, 2,818.00, 2,845.00, 2,807.50) - a sideways base inside the 2,700-2,850 objective zone. Cardinal rules intact - wave (ii) at 3,289 below the 3,374 origin, wave (iii) ($294.50) longer than wave (i) ($191), wave (iv) at 3,097.50 clear of the 3,183 wave (i) low. 2,760 remains the CANDIDATE wave (v) end; a settled close above 2,994.50 confirms a completed C wave. A settled close back below 2,760 resumes wave (v) toward 2,750-2,700; above 3,097.50 negates this count.")
lt=d['ew']['long_term']
lt['proj']={'bull':[[lt['now_x'],m3],[0.78,3200],[0.9,3400],[1.0,3550]],'base':[[lt['now_x'],m3],[0.78,2900],[0.9,2980],[1.0,3080]],'bear':[[lt['now_x'],m3],[0.8,2633],[1.0,2550]]}
EWP=("REVIEWED 04-DECEMBER ON THE 03-DECEMBER OFFICIAL - COUNT HELD: three-month settled 2,807.50 (-37.50), failing to extend the rebound but holding above the 2,760.00 low for a sixth session - a sideways, overlapping base that fits a corrective bounce after a wave (v) low, though the failure to clear 2,850 keeps the alternate alive. "
 "BASE CASE (about 60%): wave (v) - and the C wave from 3,374 - completed near 2,760, with a corrective rebound toward 2,894 then 2,994.50-3,097.50. ALTERNATE (about 40%): the bounce is a minor fourth within an unfinished wave (v); a settled close below 2,760 targets 2,700 and 2,633. INVALIDATION: of the count, a settled close above 3,097.50; of the bearish C-wave count, 3,289. Confidence low. ")
EWL=("REVIEWED 04-DECEMBER: three-month at 2,807.50 sits inside the 2,700-2,850 completion zone for the correction of the 2,300-3,855 advance and above 2,750, so the base case (about 65%) holds and the alternate toward the 78.6% retracement near 2,633 stays at about 35%. A weekly close above 2,994.50 would favour a completed correction; a weekly close below 2,750 would raise the alternate; the base case loses preference only on a weekly close above 3,110. Confidence moderate. ")
for k,pfx in (('short_term',EWP),('long_term',EWL)):
    w=d['ew'][k]['writeup']; assert w.startswith('REVIEWED 03-DECEMBER'),k
    d['ew'][k]['writeup']=pfx+w[w.index('REVIEWED 28-NOVEMBER'):]
d['ew']['updated']=RD

M={m['name']:m for m in d['macro']}
M['Brent crude ($/bbl)'].update(value="92.4",day="about $92.36 on 04-December (-0.63%, Trading Economics) after a sharp drop on 03-December; Straits brief shows $92.89 at 23:36 UTC 03-December (timestamps differ)",
 note="REFRESHED FRIDAY 04-DECEMBER-2026 (Trading Economics): Brent just below $93 after a sharp fall as ample supply outweighs Middle East tensions - Persian Gulf output back to pre-war levels, Russian exports steady, a possible surplus this quarter and a fourth straight US crude build (+3.3m bbl); still on track for a weekly gain above 2%. SOURCE: "+S_BR)
M['US dollar index (DXY)'].update(value="105.07",day="about 105.07 on 04-December (+0.02%, a fifth straight gain, Trading Economics)",
 note="REFRESHED FRIDAY 04-DECEMBER-2026 (Trading Economics): highest since March 2025; initial jobless claims fell to their lowest since 1969 and ISM services beat expectations; a 25bp Fed hike next week is priced; payrolls due 04-December. SOURCE: "+S_TD)
M['EUR/USD'].update(value='1.08300',day="LME fixing on 03-December, down from 1.08640 on 02-December",note="REFRESHED FRIDAY 04-DECEMBER-2026 to the 03-December LME fixing via Westmetall, the same session as the LME board.")

# ---- PRODUCER STATUS ----
for p in d['producer_status']:
    p['asof']=RD
    if p['name'].startswith('China operators'):
        p['src']=[L_TE,S_TE]

C=d['caveats']
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE THURSDAY 03-DECEMBER-2026 LME OFFICIAL, the latest published session. THIS FRIDAY 04-DECEMBER RUN IS COMPILED AT ABOUT 02:40 LONDON, BEFORE THE RING; Friday's official prints at 13:20 London, so Thursday's official is the correct figure to show - nothing was estimated or taken intraday. The board rolled ONE session this run (02-December forms the previous column). "
 "The Trading Economics aluminium reference (about $2,841.00, -0.44% on 03-December) is a reference, not an official, and is cited in text only.")
C[1]=("SOURCE CHECK THIS RUN (04-DECEMBER): the cache-busted Westmetall ENGLISH AND GERMAN overviews were both fetched and AGREE on the full 03-December session (aluminium cash 2,910.50, three-month 2,807.50, stock 211,825; copper 12,276.50/12,322.00; nickel 15,625.00/15,850.00; zinc 3,525.50/3,519.00; lead 1,837.50/1,866.00; tin 43,000.00/42,700.00; EUR/USD MTLE 1.08300). All five per-metal tables were fetched and show 03-December as their newest row.")
C[2]=("COMPENSATING CHECKS: the aluminium, copper, nickel, zinc and lead per-metal tables' 02-December (and aluminium's 26-November to 01-December) rows match the stored series; aluminium's 03-December stock change (-225 t) reconciles with the stored 02-December stock.")
C[3]=("STOCK CHANGES 03-December: aluminium -225 to 211,825 (eleven straight draws, new series low); copper -4,850 to 347,525; nickel -216 to 278,040; zinc -375 to 142,275; lead -1,500 to 241,025; tin +10 to 3,485.")
C[4]=(f"THE WHOLE BOARD SITS ON ONE UNIFORM SESSION (03-December) AND NO INTRADAY OR UNOFFICIAL MARK IS USED IN IT. LME AVERAGE COLUMNS are the completed NOVEMBER-2026 official means (the prior month; 21 sessions) - aluminium cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}, stock {nov_s:,} t, spread ${nov_sp:,.2f}; copper ${NAV['Copper']:,.2f}, nickel ${NAV['Nickel']:,.2f}, zinc ${NAV['Zinc']:,.2f}, lead ${NAV['Lead']:,.2f}. The EUR/USD average cell still carries the August mean and is labelled as such. Zinc and lead in the history chart use the DECEMBER month-to-date cash average (three sessions, 01-03 December) as their latest point. "
 "The price chart axis (floor 2,600 / ceiling 3,450) brackets cash 2,910.50 and three-month 2,807.50; the stock chart axis floor of 180,000 t leaves 31,825 t headroom below visible stock of 211,825 t; both are re-checked each run.")
C[5]="SPREAD CONVENTION, STATED EVERY RUN BECAUSE IT IS THE MOST MISREAD FIGURE ON THE PAGE: cash ABOVE three-month is BACKWARDATION; cash BELOW three-month is CONTANGO. Cash $2,910.50 against three-month $2,807.50 is therefore a $103.00 BACKWARDATION, down from $116.00 on 02-December. On 03-December the spread NARROWED while three-month FELL - the SAME direction (cash led). The dashboard uses the settled officials only."
hit=0
for i,cv in enumerate(C):
    if cv.startswith("MACRO ROWS ARE MIXED-SESSION"):
        C[i]=("MACRO ROWS ARE MIXED-SESSION AND LABELLED: Brent (about $92.36 on Trading Economics 04-December; $92.89 in the Straits brief at 23:36 UTC 03-December - timestamps differ) and the dollar index (about 105.07) are readings for 04-December; TTF and the US ten-year row are CARRIED from earlier sessions (not re-fetched). Trading Economics prices are contract-for-difference references, not official benchmarks. The Straits Daily Brief (04-December) is AI-assisted; its transit figure (29-November) is five days old, its AIS holding count (160) is a floor, the IMO '150 incidents' figure is single-source, and the reported strike on two Saudi bases (Syrian officials; claimed by the Houthis) is single-source and not independently confirmed."); hit+=1
    elif cv.startswith("FETCH NOTE"):
        C[i]=("FETCH NOTE 04-DECEMBER (FRIDAY, PRE-RING): no authorised fetch was blocked. Westmetall EN and DE overviews and all five per-metal tables, Trading Economics aluminium/Brent/dollar, AL Circle news (LME alumina above $400/t), SMM news (no aluminium or input items dated 02-04 December) and the Straits Daily Brief (04-December) were fetched. Q1-2027 JAPANESE PREMIUM: a fresh web search found no settlement or revised offers after AL Circle's 03-December report, so the $195-220/t offer band is carried. The LME alumina row moved to $404/t (01-December). No inputs hist mark other than the Copper roll was appended; no earnings_history back-fill this run."); hit+=1
assert hit==2,hit

d['so_what']={"line":"Aluminium gave back most of Wednesday's bounce on 3 December - cash -$50.50 to $2,910.50 and three-month -$37.50 to $2,807.50 - but the cash premium stays wide at $103 and LME stocks fell for an eleventh day to a new 211,825 t low, while alumina crossed $400/t.",
 "points":[
 "WHAT MOVED: the board rolled to Thursday 03-December. Cash fell $50.50 to $2,910.50 and three-month $37.50 to $2,807.50, so the backwardation (cash above three-month) narrowed to $103.00 from $116.00 - spread and forward moved the same way. Visible LME stock fell 225 t to a 211,825 t series low. All base metals fell; zinc dropped most (three-month -2.3%) as its own backwardation collapsed.",
 "WHY: a firmer dollar (about 105.07, a fifth straight gain and the highest since March 2025) ahead of US payrolls and a widely priced Fed hike next week, against a heavy supply outlook - EGA's Al Taweelah 75% restored with full capacity expected in Q1-2027 and Chinese output seen above a record 46 Mt.",
 "48H DEVELOPMENTS: LME alumina crossed $400/t ($404 on 01-December, +27% y/y), raising smelter input costs. Brent eased to about $92 as Gulf oil output returned to pre-war levels, though Hormuz stays closed to most shipping. Q1-2027 Japanese premium offers remain $195-220/t (Q4 $255/t) with no settlement yet.",
 "WHAT TO WATCH: Friday's official against $2,760 (a settle below resumes the decline) and $2,894 / $2,994.50 (a settle above $2,994.50 would mark a low); whether the backwardation holds above $100; US payrolls Friday; the Fed on 9-December; the Q1-2027 MJP settlement."]}

d['feed']=([
 {"when":"Thu 03-Dec","impact":"Bearish","text":"03-DECEMBER OFFICIAL: cash $2,910.50 (-$50.50); three-month $2,807.50 (-$37.50); backwardation $103.00 (from $116.00); stock -225 t to a new 211,825 t low."},
 {"when":"Thu 03-Dec","impact":"Bullish (cost)","text":"ALUMINA: LME (Platts) alumina crosses $400/t, $404 on 01-December, +27% y/y (AL Circle)."},
 {"when":"Fri 04-Dec","impact":"Bearish","text":"DOLLAR: index about 105.07, fifth straight gain, highest since March 2025; Fed hike next week priced (Trading Economics)."},
 {"when":"Fri 04-Dec","impact":"Mixed","text":"HORMUZ: still closed; 160 AIS-visible vessels holding; Brent eases to about $92 as Gulf oil output normalises."},
]+d['feed'])[:12]

d['news']=[
 {"theme":"LME","horizon":"Immediate","impact":"Bearish","url":W,
  "headline":f"LME ALUMINIUM GIVES BACK REBOUND; STOCKS DRAW AGAIN. The Thursday 03-December official put cash at $2,910.50 (-$50.50) and three-month at $2,807.50 (-$37.50), a $103.00 backwardation (from $116.00) - forward and spread moved in the same direction; visible stock fell to a 211,825 t series low after eleven straight draws. All base metals fell, led by zinc. November's completed official means were cash ${nov_c:,.2f} and three-month ${nov_m:,.2f}."},
 {"theme":"Alumina","horizon":"0-3 months","impact":"Bullish (cost)","url":S_AA,
  "headline":"LME ALUMINA CROSSES $400/t (AL Circle, 03-December): the Platts-settled LME contract reached $404/t on 01-December after $400.40/t at end-November, up about 27% year on year, as overseas tightness offsets China's supply glut; S&P Global CERA sees the global alumina surplus narrowing to about 332 kt in 2027 from about 1.5 Mt in 2026, while SMM expects over 3 Mtpa of new Chinese refining capacity next year."},
 {"theme":"Macro","horizon":"Immediate","impact":"Bearish","url":S_TD,
  "headline":"DOLLAR EXTENDS RALLY TO HIGHEST SINCE MARCH 2025 (Trading Economics, 04-December): the index rose for a fifth session to about 105.07 as US jobless claims fell to their lowest since 1969 and ISM services beat forecasts; a 25bp Fed hike next week is priced, with payrolls due Friday."},
 {"theme":"Energy","horizon":"0-3 months","impact":"Bearish (cost)","url":S_BR,
  "headline":"BRENT EASES TO ABOUT $92 (Trading Economics, 04-December): ample supply outweighs Middle East tensions - Persian Gulf output back to pre-war levels, steady Russian exports and a fourth weekly US crude build - though tanker attacks and stalled US-Iran diplomacy keep a risk premium."},
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish","url":S_ST,
  "headline":"HORMUZ STILL CLOSED (Straits Daily Brief, 04-December): 3 transits on 29-November vs 85/day pre-crisis; 160 AIS-visible vessels holding (a floor); an LNG carrier was hit by an unknown projectile on 02-December (UKMTO). The brief also relays a single-source report, attributed to Syrian officials and claimed by the Houthis, of a strike on two Saudi bases - not independently confirmed. No diplomacy developments."},
 {"theme":"Supply","horizon":"0-3 months","impact":"Bearish","url":S_TE,
  "headline":"SUPPLY GROWTH CAPS BARGAIN BUYING (Trading Economics, 03-December): aluminium held above $2,800 after a slide to a 13-month low, but EGA's Al Taweelah is 75% restored with full capacity expected in Q1-2027, the LME is moving toward approving deliveries from a major new Indonesian smelter, and Chinese output is on track above a record 46 Mt despite the 45 Mt cap."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

d['sources'].insert(0,["Westmetall - LME official prices and stocks, 03-Dec-2026 session (EN and DE overviews agree; all five per-metal tables newest row 03-Dec)",W])
for x in ([L_ST,S_ST],[L_BR,S_BR],[L_TD,S_TD],[L_TE,S_TE],[L_AA,S_AA]): d['sources'].append(x)
for x in ([L_ST,S_ST],[L_BR,S_BR],[L_TD,S_TD],[L_AA,S_AA]): d['outlook']['sources'].append(x)

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-12-02',2961.0,2845.0,212050]
ph['rows'][-1]=['2026-12-03',cash,m3,stk]; ph['updated']=RD   # same week (w/c 30-Nov): replace
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok',tl,resid,round(share,1),ALR,mh['al'][-1],mh['zn'][-1],mh['pb'][-1])
