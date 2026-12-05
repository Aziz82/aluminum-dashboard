# Daily data refresh - 2026-12-05 (SATURDAY, ~02:40 UTC; no ring today). Board ROLLED ONE SESSION to the FRIDAY 04-Dec LME official (the last
# trading session of the week). Cache-busted EN + DE overviews agree on 04-Dec (Al cash 2,997.50 / 3M 2,842.00 / stock 211,600; MTLE 1.08030);
# Al, Cu, Ni, Zn, Pb per-metal tables all show 04-Dec as newest row with 03-Dec rows matching stored values.
# Spread WIDENED 103.00 -> 155.50 while three-month ROSE (+34.50) -> SAME direction (cash led the rise). No EW trigger (2,760 < 2,842 < 2,994.50).
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-12-05'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"
S_ST="https://straits.live/briefs/2026-12-05"; L_ST="Straits Daily Brief - Strait of Hormuz, 05-Dec-2026 (closed; 3 transits on 29-Nov per IMF PortWatch vs 85/day pre-crisis; 77 AIS-visible vessels holding at 23:30 UTC (a floor); US forces reportedly destroyed an Iranian mine-laying drone boat; IRGC claims three tankers struck mines (unconfirmed); Iran threatens to keep the strait closed until seven conditions are met (IranWire); AI-assisted)"
S_BR="https://tradingeconomics.com/commodity/brent-crude-oil"; L_BR="Trading Economics - Brent about $91.44-91.63/bbl on 04-Dec-2026 (about -1.4% to -1.6%; page figures differ), still about +3% on the week; Gulf loadings above 80% of pre-war in November; US crude stocks 422.2m bbl after four weekly builds"
S_TD="https://tradingeconomics.com/united-states/currency"; L_TD="Trading Economics - Dollar index about 104.95 on 04-Dec-2026 (-0.09%) after US payrolls unexpectedly fell 6,000 in November (forecast +90,000); unemployment 4.0%; odds of a December Fed hike about 88% from about 94%; still up about 1% on the week"
S_TE="https://tradingeconomics.com/commodity/aluminum"; L_TE="Trading Economics - Aluminum about $2,851.10/t on 04-Dec-2026 (+0.36%; -6.87% on the month; CFD reference); EGA Al Taweelah 75% restored, full capacity expected Q1-2027; LME moving toward approving a major new Indonesian smelter; China output on track above a record 46 Mt; forecast about $2,764 end-Q4"
S_MJ="https://rallies.ai/news/global-aluminium-producers-seek-q1-premiums-of-195-220t-from-japan-buyers-01a79259a3d4704a"; L_MJ="Reuters via rallies.ai - Global aluminium producers seek Q1-2027 premiums of $195-220/t from Japan buyers (14-24% below Q4's $255/t); buyers cite spot deals below $150/t; talks expected to run through December"

def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==2910.5 and B['LME 3-month']['cur']==2807.5
nov_c,nov_m,nov_s,nov_sp=B['LME Cash settlement']['avg'],B['LME 3-month']['avg'],B['LME warehouse stock (t)']['avg'],B['Cash-to-3M spread']['avg']
NAV={m['name']:m['avg'] for m in d['metals_detail']}
pc,pm,ps=2910.5,2807.5,211825
cash,m3,stk=2997.5,2842.0,211600
spr=cash-m3; psp=pc-pm; assert spr==155.5 and psp==103.0 and ps-225==stk
ytd=(m3/3010.5-1)*100
CU=(12106.5,12175.0,343825); NI=(15430.0,15620.0,278010); ZN=(3538.5,3541.5,142100); PB=(1860.0,1887.0,241375)
CU0=(12276.5,12322.0,347525); NI0=(15625.0,15850.0,278040); ZN0=(3525.5,3519.0,142275); PB0=(1837.5,1866.0,241025)
R=d['metals_series']['rows']; assert d['metals_series']['asof']=='2026-12-03'
for k,c0 in (('CU',CU0),('NI',NI0),('ZN',ZN0),('PB',PB0)): assert R[k][-1]==c0[0],k

VER=("COMPILED SATURDAY 05-DECEMBER-2026 ABOUT 02:40 LONDON. THERE IS NO LME RING ON SATURDAY OR SUNDAY, SO THE BOARD IS THE FRIDAY 04-DECEMBER-2026 LME OFFICIAL - THE LAST TRADING SESSION OF THE WEEK AND THE LATEST PUBLISHED SESSION; it ROLLED ONE SESSION this run (the Thursday 03-December official is the PREVIOUS column). The next official prints Monday 07-December 13:20 London. "
 "COMPLETENESS CHECKS: (1) the cache-busted Westmetall ENGLISH AND GERMAN overviews were BOTH fetched and AGREE on the full 04-December official for all metals with stocks and FX (EUR/USD MTLE 1.08030); (2) the aluminium, copper, nickel, zinc and lead per-metal daily tables all show 04-December as their newest row (no later row) and their 03-December rows match the stored values; (3) aluminium stock reconciles (-225 t). "
 "The whole board sits on ONE UNIFORM SESSION (04-December). AVERAGE COLUMNS remain the completed NOVEMBER-2026 official means (21 sessions, 02- to 30-November) - the prior-month average.")
ALT=(f" FRIDAY 04-DECEMBER (the board): CASH SETTLED $2,997.50, UP $87.00 FROM THURSDAY'S $2,910.50; THREE-MONTH SETTLED $2,842.00, UP $34.50 OR {(m3/pm-1)*100:.2f}% FROM $2,807.50 - $82.00 above the 2,760.00 low and $52.00 below the 2,894 weekly 61.8%; $168.50 BELOW the first-published 2026 three-month official of $3,010.50 (year to date {ytd:+.2f}%). "
 "THE BACKWARDATION WIDENED $52.50 TO $155.50 - the widest since 24-November, a thirty-seventh straight backwardation and the twenty-sixth above $15.00. Three-month ROSE and the spread WIDENED - the SAME direction (cash led the rise). "
 "VISIBLE LME STOCK FELL 225 t TO 211,600 t - twelve straight draws and a NEW SERIES LOW. The Trading Economics aluminium reference showed about $2,851.10 (+0.36%) on 04-December - a CFD reference, cited in text only.")
d['kpi_cards']=[
 {"label":"LME CASH ($/t)","value":"2,997.5","pos":True,"delta":VER+ALT+f" November's official cash mean was ${nov_c:,.2f}; cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it."},
 {"label":"LME 3-MONTH ($/t)","value":"2,842.0","pos":True,"delta":VER+ALT+" ELLIOTT: three-month rose to 2,842.00, a seventh session holding above the 2,760.00 settlement of 25-November; no rule break and no trigger - the low is a CANDIDATE wave (v) end but is not promoted to a confirmed pivot until a settled close back above 2,994.50 (completed C wave). A settled close below 2,760 resumes wave (v); above 3,097.50 negates the count; daily invalidation of the bearish count remains 3,289."},
 {"label":"CASH-TO-3M SPREAD ($/t)","value":"+155.5","pos":True,"delta":VER+f" CONVENTION: CASH ABOVE THREE-MONTH IS BACKWARDATION; CASH BELOW THREE-MONTH IS CONTANGO. Cash $2,997.50 against three-month $2,842.00 is a $155.50 BACKWARDATION, up $52.50 from $103.00 on 03-December and the widest since 24-November. THREE-MONTH ROSE AND THE SPREAD WIDENED (SAME DIRECTION). It stays above the published $15.00 reversal condition for a twenty-sixth session and is a thirty-seventh straight backwardation; a contango beyond $24.50 would reverse the structural signal. The completed November mean spread was a ${nov_sp:,.2f} backwardation."},
 {"label":"LME STOCK (t)","value":"211,600","pos":True,"delta":VER+f" VISIBLE LME ALUMINIUM STOCK FELL 225 t TO 211,600 t ON 04-DECEMBER - twelve straight draws and a NEW SERIES LOW. November's mean stock was {nov_s:,} tonnes; the level is {nov_s-stk:,} t below it."},
]
d['benchmark']=[
 {"name":"LME Cash settlement","cur":cash,"prev":pc,"avg":nov_c,"note":VER+ALT+f" AVERAGE COLUMN = the completed NOVEMBER-2026 official cash mean of ${nov_c:,.2f} (21 sessions); cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it. PREVIOUS COLUMN = the 03-December official."},
 {"name":"LME 3-month","cur":m3,"prev":pm,"avg":nov_m,"note":VER+f" THREE-MONTH SETTLED $2,842.00, UP $34.50 FROM THE 03-DECEMBER $2,807.50 - $82.00 above the 2,760.00 low, $52.00 BELOW the 2,894 weekly 61.8% and $152.50 BELOW 2,994.50; $168.50 BELOW the 02-January three-month official (year-to-date {ytd:+.2f}%). AVERAGE COLUMN = the completed NOVEMBER-2026 official three-month mean of ${nov_m:,.2f}; three-month sits ${abs(nov_m-m3):,.2f} "+("below" if m3<nov_m else "above")+" it."},
 {"name":"LME warehouse stock (t)","cur":stk,"prev":ps,"avg":nov_s,"note":VER+f" STOCK DOWN 225 t TO 211,600 t on 04-December - twelve straight draws and a NEW SERIES LOW. AVERAGE COLUMN = the November-2026 mean of {nov_s:,} tonnes; level {nov_s-stk:,} tonnes below it."},
 {"name":"Cash-to-3M spread","cur":spr,"prev":psp,"avg":nov_sp,"note":VER+f" A $155.50 BACKWARDATION, UP $52.50 FROM $103.00 ON 03-DECEMBER - the widest since 24-November. CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. AVERAGE COLUMN = the November-2026 mean spread of ${nov_sp:,.2f}. On 04-December cash rose $87.00 and three-month $34.50, so the spread WIDENED in the SAME direction as the forward. REVERSAL CONDITION (a BACKWARDATION BEYOND $15.00 on a settled official): confirmed 23-October, lost 27-October, regained 28-October, lost 29-October, regained 30-October, held every session since - latest $116.00, $103.00 and $155.50."},
 {"name":"EUR/USD LME fixing","cur":1.0803,"prev":1.083,"avg":1.1465,"note":VER+" THE LME EURO FIXING WAS 1.08030 ON 04-DECEMBER (03-December 1.08300); the dollar index eased to about 104.95 on 04-December after an unexpected fall in US payrolls but held about 1% higher on the week (Trading Economics). PREVIOUS COLUMN = the 03-December fixing. AVERAGE CAVEAT: this cell still carries the AUGUST-2026 mean (1.1465) because a full later-month fixing series was not available from the public source; it is labelled rather than estimated."},
]
d['outlook']['forward_path']=[
 {"tenor":"Cash (04-Dec official)","price":"2,997.5","basis":"THE FRIDAY 04-DECEMBER-2026 OFFICIAL CASH SETTLEMENT OF $2,997.50, UP $87.00 (03-December $2,910.50). No ring at the weekend; next print Monday 07-December 13:20 London."},
 {"tenor":"3-month (04-Dec official)","price":"2,842.0","basis":"THE 04-DECEMBER-2026 OFFICIAL THREE-MONTH OF $2,842.00, UP $34.50 - $82.00 above the 2,760.00 low and $52.00 below 2,894."},
 {"tenor":"Cash-to-3M structure","price":"+155.5 (BACKWARDATION)","basis":"A $155.50 BACKWARDATION, widened from $103.00 and the widest since 24-November; cash led a rise in which the forward and the spread moved the same way on 04-December."},
 {"tenor":"Visible LME stock","price":"211,600 t","basis":f"DOWN 225 t on 04-December, twelve straight draws and a new series low; November mean {nov_s:,} t."},
]
d['outlook']['curve_note']=("THE PROMPT PREMIUM RE-WIDENED. On the 04-December official cash $2,997.50 sits $155.50 ABOVE three-month $2,842.00, a BACKWARDATION widened from $103.00 on 03-December and the widest since 24-November (the LME cut its aluminium Tom-Next lending threshold from 50% to 30% on 25-November). "
 "CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. Since 30-October every session has been a backwardation above $15.00; the recent sequence read $123.00, $87.00, $116.00, $103.00 and now $155.50. "
 f"READ: cash rose $87.00 and the forward $34.50 - the spread and the three-month moved in the SAME direction - while visible stock drew for a twelfth session to a 211,600 t series low. The completed November mean spread was ${nov_sp:,.2f}; a contango beyond $24.50 would be the bearish structural confirmation.")
assert d['chart_price_axis']==[2600,3450] and d['chart_stock_axis']==[180000,255000]
ls=d['lme_series']; assert ls[-1][0]=='03-Dec' and len(ls)==15
d['lme_series']=ls[1:]+[["04-Dec",cash,m3,stk]]
assert all(180000<r[3]<255000 and 2600<r[1]<3450 and 2600<r[2]<3450 for r in d['lme_series'])
d['metals_board']=[
 {"name":"Aluminium","price":m3,"day":round((m3/pm-1)*100,2),"ytd":round(ytd,2)},
 {"name":"Copper","price":CU[1],"day":round((CU[1]/CU0[1]-1)*100,2),"ytd":round((CU[1]/12511-1)*100,2)},
 {"name":"Nickel","price":NI[1],"day":round((NI[1]/NI0[1]-1)*100,2),"ytd":round((NI[1]/16915-1)*100,2)},
 {"name":"Zinc","price":ZN[1],"day":round((ZN[1]/ZN0[1]-1)*100,2),"ytd":round((ZN[1]/3130.5-1)*100,2)},
 {"name":"Lead","price":PB[1],"day":round((PB[1]/PB0[1]-1)*100,2),"ytd":round((PB[1]/2008-1)*100,2)}]
mh=d['metals_history']; assert mh['labels'][-1]=='now'
mh['al'][-1]=round(mh['al'][-1]*m3/pm,1); mh['cu'][-1]=round(mh['cu'][-1]*CU[1]/CU0[1],1); mh['ni'][-1]=round(mh['ni'][-1]*NI[1]/NI0[1],1)
# zn/pb: 'now' = December MTD cash mean; 3-session (01-03 Dec) -> 4-session (01-04 Dec)
ZN3=[3707.0,3711.0,3525.5]; PB3=[1843.0,1856.0,1837.5]
mh['zn'][-1]=round(mh['zn'][-1]*((sum(ZN3)+ZN[0])/4)/(sum(ZN3)/3),1); mh['pb'][-1]=round(mh['pb'][-1]*((sum(PB3)+PB[0])/4)/(sum(PB3)/3),1)
ms=d['metals_series']
for k,c in (('CU',CU),('NI',NI),('ZN',ZN),('PB',PB)): R[k]=R[k][1:]+[c[0]]; assert len(R[k])==15
ms['asof']='2026-12-04'
ms['basis']=("Last fifteen PUBLISHED LME official cash sessions per metal, ending FRIDAY 04-DECEMBER-2026 (the latest published session; no ring at the weekend). THE WINDOW ROLLED ONE SESSION THIS RUN: 13-November dropped and 04-December appended, so the window is 16-November to 04-December. The 04-December points were read directly from the Westmetall copper, nickel, zinc and lead per-metal tables on 05-December, whose 03-December rows match the stored series.")
ms['src']=["Westmetall - LME official cash settlements, per-metal tables and English/German overviews (04-December-2026 session)",W]
AVGNOTE=" AVERAGE COLUMN: the completed NOVEMBER-2026 mean of official cash (21 sessions, 02- to 30-November, from the Westmetall per-metal table) - the prior-month average for December. No reference or contract-for-difference mark is used in this panel."
def chg(a,b): return "unchanged" if a==b else f"{'up' if a>b else 'down'} ${abs(a-b):,.2f} or {abs(a/b-1)*100:.2f}%"
MD=[
 ("Copper",CU,CU0," STRUCTURE: a $68.50 CONTANGO (03-December a $45.50 contango). Stock fell 3,700 t to 343,825 t."),
 ("Nickel",NI,NI0," STRUCTURE: CONTANGO $190.00 (03-December $225.00). Stock fell 30 t to 278,010 t."),
 ("Zinc",ZN,ZN0," STRUCTURE: a $3.00 CONTANGO (03-December a $6.50 backwardation) - the zinc prompt premium has flipped to a marginal contango after collapsing from $109 on 02-December. Stock fell 175 t to 142,100 t. Zinc remains the strongest metal on this board year to date."),
 ("Lead",PB,PB0," STRUCTURE: CONTANGO $27.00 (03-December $28.50). Stock rose 350 t to 241,375 t."),
]
CROSS=(f" CROSS-METAL 04-DECEMBER: mixed - three-month aluminium {(m3/pm-1)*100:+.2f}%, zinc {(ZN[1]/ZN0[1]-1)*100:+.2f}% and lead {(PB[1]/PB0[1]-1)*100:+.2f}% rose while copper {(CU[1]/CU0[1]-1)*100:+.2f}% and nickel {(NI[1]/NI0[1]-1)*100:+.2f}% fell; the dollar index eased to about 104.95 after an unexpected fall in US payrolls (Trading Economics 04-December). The LME euro fixing was 1.0803.")
d['metals_detail']=[{"name":n,"cash":c[0],"m3":c[1],"avg":NAV[n],"src":VER+AVGNOTE+f" {n.upper()} 04-DECEMBER: cash ${c[0]:,.2f}, {chg(c[0],c0[0])} from 03-December; three-month ${c[1]:,.2f}, {chg(c[1],c0[1])}."+txt+f" November cash mean ${NAV[n]:,.2f}; cash sits ${abs(c[0]-NAV[n]):,.2f} "+("above" if c[0]>NAV[n] else "below")+" it."+CROSS,"src_url":W} for (n,c,c0,txt) in MD]

for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1][0]=='03-Dec' and i['hist'][0][0]=='13-Nov'
        i['hist']=i['hist'][1:]+[["04-Dec",CU[0]]]; assert i['hist'][0][0]=='16-Nov' and [v for _,v in i['hist']]==R['CU']
        i['val']="~12,175.00 (3M); 12,106.50 (cash) $/t"; i['ratio']="~12,106.50 $/t cash vs LME 3M 12,175.00 $/t"; i['trend']='down'
        i['src']=("LME official cash settlement, rolled ONE SESSION to the FRIDAY 04-DECEMBER-2026 session at $12,106.50 (03-December $12,276.50). 13-November dropped and 04-December appended, so the series is the last fifteen published official cash sessions, 16-November to 04-December - the same window as the LME Board sparklines. Official settlement only, from the Westmetall copper per-metal table. "
                  f"Copper structure for context: a $68.50 contango on 04-December; stock 343,825 t; November official cash mean ${NAV['Copper']:,.2f}.")
d['inputs_summary']=("UPDATE 05-DECEMBER: Copper rolled one session to the Friday 04-December LME official cash of $12,106.50 (window 16-November to 04-December). No new carbon, fluoride, silicon or magnesium mark was located on SMM or AL Circle (gaps stay gaps). Energy: Brent fell about 1.5% to about $91.5 on 04-December but held about 3% higher on the week (Trading Economics). "+d['inputs_summary'])

tl=0.5*cash; resid=2403-tl; share=tl/2403*100
N1="COMPILED FRIDAY 04-DECEMBER-2026 BEFORE THE RING (LME BOARD ROLLED TO THE THURSDAY 03-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)."
X1="COMPILED SATURDAY 05-DECEMBER-2026, NO RING AT THE WEEKEND (LME BOARD ROLLED TO THE FRIDAY 04-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)."
ALR=f"{404/m3*100:.2f}%"
REPL=[(N1,X1),
 ("0.50 times the 03-December official cash of $2,910.50, or $1,455.25, DOWN $25.25 against the 02-December figure used previously",f"0.50 times the 04-December official cash of $2,997.50, or ${tl:,.2f}, UP ${tl-1455.25:,.2f} against the 03-December figure used previously"),
 ("residual market leg of $947.75, so 60.6%",f"residual market leg of ${resid:,.2f}, so {share:.1f}%"),
 ("LME Alumina at $404.00/t (01-December, AL Circle) against the 03-December aluminium three-month of $2,807.50 is 14.39%",f"LME Alumina at $404.00/t (01-December, AL Circle) against the 04-December aluminium three-month of $2,842.00 is {ALR}"),
 ("the 03-December aluminium three-month of $2,807.50 is 14.39%",f"the 04-December aluminium three-month of $2,842.00 is {ALR}"),
 ("REVIEWED 04-DECEMBER: no newer public disclosure","REVIEWED 05-DECEMBER: no newer public disclosure"),
 ("REVIEWED 04-DECEMBER. NO NEW DATED","REVIEWED 05-DECEMBER. NO NEW DATED")]
cnt={}
def f(s):
    for a,b in REPL:
        if a in s: cnt[a[:30]]=cnt.get(a[:30],0)+s.count(a); s=s.replace(a,b)
    return s
for k in list(d.keys()):
    if k in ('report_date','ew','sources','kpi_cards','benchmark','metals_detail'): continue
    d[k]=walk(d[k],f)
print(cnt); assert len(cnt)>=5,cnt
assert N1 not in json.dumps(d,ensure_ascii=False)

d['lme_commentary']=("CASH-LED REBOUND; PROMPT PREMIUM RE-WIDENS AS STOCKS KEEP DRAWING. Friday 04-December: cash $2,997.50 (+$87.00), three-month $2,842.00 (+$34.50), backwardation $155.50 (from $103.00, the widest since 24-November) - the forward and the spread moved in the SAME direction - and visible stock 211,600 t, a twelfth straight draw and a new series low. "
 "Three-month recovered most of Thursday's loss and sits $82.00 above the 2,760.00 low but still below the 2,894 weekly 61.8% and well below 2,994.50. Base metals were mixed: zinc and lead firmed while copper and nickel fell; the dollar eased to about 104.95 after US payrolls unexpectedly fell 6,000 in November. "
 f"Average columns are the completed November means (cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}); three-month sits ${nov_m-m3:,.2f} below its November average. Upstream, LME alumina at $404/t (01-December) puts the alumina-to-metal ratio at about {ALR}.")
d['net_read']=("NET: BEARISH-TO-NEUTRAL ON THE FORWARD; PROMPT SUPPORT STRENGTHENING. Against: three-month at $2,842.00, $168.50 below the 2026 starting official and under the 2,894 weekly 61.8% and its November mean; the dollar near its highest since March 2025 with a December Fed hike still about 88% priced; Q1-2027 Japanese premium offers of $195-220/t, 14-24% below Q4, with buyers citing spot below $150; supply returning (EGA 75% restored, full capacity expected Q1-2027; Chinese output seen above 46 Mt). "
 "Supportive: a $155.50 backwardation, visible stock at a 211,600 t series low after twelve draws, LME alumina above $400/t lifting smelter costs, a softer US jobs print, and Hormuz still closed with Iran setting conditions for reopening.")
d['bottom_line']=("BOTTOM LINE: the board rolled to Friday 04-December - cash $2,997.50 (+$87.00), three-month $2,842.00 (+$34.50, $82.00 above the 2,760.00 low), a $155.50 backwardation and visible stock at a 211,600 t series low. "
 "Scenario weights hold at 10% bull / 30% base / 60% bear (no pre-registered trigger fired). A settled close back above 2,994.50 would mark a completed C wave; below 2,760 resumes wave (v); above 3,097.50 negates the count; daily invalidation 3,289. No ring at the weekend; next print Monday 07-December 13:20 London; the Fed decides 9-December; Q1-2027 MJP offers are $195-220/t with talks expected through December.")
c2=d['commercial']
a0=c2.find("FIRST, THE PROMPT PREMIUM EASED BUT HOLDS:"); a1=c2.find("SECOND,",a0); assert a0>=0 and a1>a0
c2=c2[:a0]+"FIRST, THE PROMPT PREMIUM RE-WIDENED: on 04-December cash settled $2,997.50 and three-month $2,842.00, leaving a $155.50 backwardation (from $103.00 on 03-December and $116.00 on 02-December), the widest since 24-November; nearby metal carries a growing premium over forward metal, so there is no carry reward for holding stock, and visible LME stock drew for a twelfth session to a 211,600 t series low. "+c2[a1:]
o="the tariff leg of the US Midwest duty-paid premium is $1,455.25 on 03-December cash, 60.6% of the $2,403/t premium."
assert o in c2; c2=c2.replace(o,f"the tariff leg of the US Midwest duty-paid premium is ${tl:,.2f} on 04-December cash, {share:.1f}% of the $2,403/t premium.")
b0=c2.find("FOURTH, WATCH THE CALENDAR: "); b1=c2.find("; the dollar index near",b0); assert b0>=0 and b1>b0
c2=c2[:b0]+"FOURTH, WATCH THE CALENDAR: three-month at $2,842.00 and cash at $2,997.50 on 04-December; US November payrolls unexpectedly fell 6,000 and December Fed-hike odds eased to about 88% (Trading Economics 04-December); the Fed decides 9-December; Q1-2027 Japanese premium talks (offers $195-220/t); the EU's 31-December review point on US duties above 15% on steel and aluminium derivatives; and the EU's provisional extension of CBAM to 417 downstream products, including aluminium goods, from 2028 (AL Circle, 02-December)"+c2[b1:]
d['commercial']=c2

OLD="HELD 04-DECEMBER AT 10/30/60: the 03-December official eased three-month to $2,807.50 (-$37.50), still between the 2,760.00 low and the 2,994.50 reversal trigger, so no pre-registered trigger fired; the backwardation narrowed to $103.00. "
NEW="HELD 05-DECEMBER AT 10/30/60: the 04-December official lifted three-month to $2,842.00 (+$34.50), still between the 2,760.00 low and the 2,994.50 reversal trigger, so no pre-registered trigger fired; the backwardation widened to $155.50. "
for s in d['outlook']['scenarios']:
    assert s['prob']=={'Bull':'10%','Base':'30%','Bear':'60%'}[s['case']] and s['drivers'].startswith(OLD)
    s['drivers']=NEW+s['drivers'][len(OLD):]
for k in ('bull','base','bear'): d['outlook']['scenario_paths'][k][0]=m3

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('THE CONTANGO RISK'):
        r['risk']+=" UPDATE 05-DECEMBER: the backwardation widened to $155.50 on 04-December (from $103.00), the widest since 24-November; $180.00 from a $24.50 contango. Trend held at DOWN."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('THE STOCK DRAWDOWN'):
        r['risk']+=" UPDATE 05-DECEMBER: stock fell 225 t to 211,600 t on 04-December, a twelfth straight draw and a new series low. Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE COST FLOOR'):
        r['risk']+=" UPDATE 05-DECEMBER: Brent fell about 1.5% to about $91.5 on 04-December as Gulf loadings exceeded 80% of pre-war levels and US crude stocks rose to 422.2m bbl (Trading Economics); LME alumina holds above $400/t. Trend held at DOWN."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('STRAIT OF HORMUZ'):
        r['risk']+=" UPDATE 05-DECEMBER: Straits Daily Brief - closed; 3 transits on 29-November vs 85/day pre-crisis; US forces reportedly destroyed an Iranian mine-laying drone boat; the IRGC claims three tankers struck mines (unconfirmed by any maritime authority); Iran threatens to keep the strait closed until seven conditions are met (IranWire). Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE FEDERAL RESERVE PATH'):
        r['risk']+=" UPDATE 05-DECEMBER: US payrolls unexpectedly fell 6,000 in November (forecast +90,000) with prior months revised lower; odds of a December hike eased to about 88% from about 94%, and the dollar index slipped to about 104.95 but held about 1% up on the week (Trading Economics). Trend held at UP."; r['trend']='up'; hit+=1
assert hit==5,hit
hc=0
for cat in d['outlook']['catalysts']:
    if cat['date']=='Daily, from Fri 04-Dec':
        hc+=1; cat['date']='Daily, from Mon 07-Dec'
        cat['event']=("FRIDAY 04-DECEMBER OFFICIAL: cash $2,997.50 (+$87.00); three-month $2,842.00 (+$34.50; $82.00 above the 2,760.00 low); backwardation $155.50; stock a new 211,600 t low. NEXT: Monday 07-December official (13:20 London; no ring at the weekend) - whether three-month holds above 2,760 (a settled close below resumes wave (v)) or recovers toward 2,894 and 2,994.50 (a settled close above it marks a completed C wave); whether the backwardation holds above $15.00; above 3,097.50 negates the count; invalidation 3,289. The Fed on 9-December.")
assert hc==1
d['outlook']['ai_analysis'].insert(0,"SATURDAY 05-DECEMBER ON THE FRIDAY 04-DECEMBER OFFICIAL: cash rose $87.00 to $2,997.50 and three-month $34.50 to $2,842.00, widening the backwardation to $155.50 - the widest since 24-November, with spread and forward moving the same way - while visible stock drew for a twelfth session to a 211,600 t series low. The dollar eased after an unexpected fall in US payrolls, though a December Fed hike stays about 88% priced. Weights hold at 10/30/60.")

# ---- ELLIOTT WAVE ----
st=d['ew']['short_term']; nx=st['now_x']
st['proj']={'bull':[[nx,m3],[0.99997,2994.5],[1.0,3100]],'base':[[nx,m3],[0.99997,2894],[1.0,2950]],'bear':[[nx,m3],[0.99997,2760],[1.0,2700]]}
st['fwd_pivots'][0]['w']=("COUNT HELD 05-DECEMBER: three-month settled 2,842.00 on 04-December (+34.50), recovering most of the prior day's loss and a seventh settle above the 2,760.00 low of 25-November (sequence 2,820.50, 2,835.50, 2,806.00, 2,818.00, 2,845.00, 2,807.50, 2,842.00) - a sideways, overlapping base inside the 2,700-2,850 objective zone. Cardinal rules intact - wave (ii) at 3,289 below the 3,374 origin, wave (iii) ($294.50) longer than wave (i) ($191), wave (iv) at 3,097.50 clear of the 3,183 wave (i) low. 2,760 remains the CANDIDATE wave (v) end; a settled close above 2,994.50 confirms a completed C wave. A settled close back below 2,760 resumes wave (v) toward 2,750-2,700; above 3,097.50 negates this count.")
lt=d['ew']['long_term']
lt['proj']={'bull':[[lt['now_x'],m3],[0.78,3200],[0.9,3400],[1.0,3550]],'base':[[lt['now_x'],m3],[0.78,2900],[0.9,2980],[1.0,3080]],'bear':[[lt['now_x'],m3],[0.8,2633],[1.0,2550]]}
EWP=("REVIEWED 05-DECEMBER ON THE 04-DECEMBER OFFICIAL - COUNT HELD: three-month settled 2,842.00 (+34.50), a seventh session above the 2,760.00 low but again capped below 2,850 - a sideways, overlapping range that fits a corrective base after a wave (v) low, while the repeated failure near 2,845-2,850 keeps the alternate alive. "
 "BASE CASE (about 60%): wave (v) - and the C wave from 3,374 - completed near 2,760, with a corrective rebound toward 2,894 then 2,994.50-3,097.50; a settled close above 2,850 would be the first sign of it. ALTERNATE (about 40%): the range is a minor fourth within an unfinished wave (v); a settled close below 2,760 targets 2,700 and 2,633. INVALIDATION: of the count, a settled close above 3,097.50; of the bearish C-wave count, 3,289. Confidence low. ")
EWL=("REVIEWED 05-DECEMBER: the weekly close on the 04-December official, 2,842.00 (week w/c 30-November: 2,806.00 to 2,842.00), sits inside the 2,700-2,850 completion zone for the correction of the 2,300-3,855 advance and above 2,750, so the base case (about 65%) holds and the alternate toward the 78.6% retracement near 2,633 stays at about 35%. A weekly close above 2,994.50 would favour a completed correction; a weekly close below 2,750 would raise the alternate; the base case loses preference only on a weekly close above 3,110. Confidence moderate. ")
for k,pfx in (('short_term',EWP),('long_term',EWL)):
    w=d['ew'][k]['writeup']; assert w.startswith('REVIEWED 04-DECEMBER'),k
    d['ew'][k]['writeup']=pfx+w[w.index('REVIEWED 28-NOVEMBER'):]
d['ew']['updated']=RD

M={m['name']:m for m in d['macro']}
M['Brent crude ($/bbl)'].update(value="91.4",day="about $91.44-91.63 on 04-December (about -1.4% to -1.6%; Trading Economics page figures differ), about +3% on the week",
 note="REFRESHED SATURDAY 05-DECEMBER-2026 (Trading Economics, 04-December session): Brent fell as Gulf loadings reached over 80% of pre-war levels in November and US crude stocks rose for a fourth week to 422.2m bbl, against tanker attacks in Hormuz and Houthi strikes on Saudi energy infrastructure; analysts see a possible surplus as early as this quarter. SOURCE: "+S_BR)
M['US dollar index (DXY)'].update(value="104.95",day="about 104.95 on 04-December (-0.09%, Trading Economics), still about +1% on the week",
 note="REFRESHED SATURDAY 05-DECEMBER-2026 (Trading Economics): US payrolls unexpectedly fell 6,000 in November (forecast +90,000), unemployment 4.0%, wages +0.2%; odds of a December Fed hike eased to about 88% from about 94%; the index stays near its highest since March 2025. SOURCE: "+S_TD)
M['EUR/USD'].update(value='1.08030',day="LME fixing on 04-December, down from 1.08300 on 03-December",note="REFRESHED SATURDAY 05-DECEMBER-2026 to the 04-December LME fixing via Westmetall, the same session as the LME board.")

for p in d['producer_status']:
    p['asof']=RD
    if p['name'].startswith('China operators'):
        p['src']=[L_TE,S_TE]

C=d['caveats']
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE FRIDAY 04-DECEMBER-2026 LME OFFICIAL, the latest published session. THIS SATURDAY 05-DECEMBER RUN FALLS ON A WEEKEND WITH NO LME RING, so Friday's official is the correct figure to show - nothing was estimated or taken intraday; the next official prints Monday 07-December 13:20 London. The board rolled ONE session this run (03-December forms the previous column). "
 "The Trading Economics aluminium reference (about $2,851.10, +0.36% on 04-December) is a reference, not an official, and is cited in text only.")
C[1]=("SOURCE CHECK THIS RUN (05-DECEMBER): the cache-busted Westmetall ENGLISH AND GERMAN overviews were both fetched and AGREE on the full 04-December session (aluminium cash 2,997.50, three-month 2,842.00, stock 211,600; copper 12,106.50/12,175.00; nickel 15,430.00/15,620.00; zinc 3,538.50/3,541.50; lead 1,860.00/1,887.00; tin 41,700.00/41,050.00; EUR/USD MTLE 1.08030). All five per-metal tables were fetched and show 04-December as their newest row, with no later row - confirming the weekend carry is complete rather than lagging.")
C[2]=("COMPENSATING CHECKS: the aluminium, copper, nickel, zinc and lead per-metal tables' 03-December (and aluminium's 27-November to 02-December) rows match the stored series; aluminium's 04-December stock change (-225 t) reconciles with the stored 03-December stock.")
C[3]=("STOCK CHANGES 04-December: aluminium -225 to 211,600 (twelve straight draws, new series low); copper -3,700 to 343,825; nickel -30 to 278,010; zinc -175 to 142,100; lead +350 to 241,375; tin -30 to 3,455.")
C[4]=(f"THE WHOLE BOARD SITS ON ONE UNIFORM SESSION (04-December) AND NO INTRADAY OR UNOFFICIAL MARK IS USED IN IT. LME AVERAGE COLUMNS are the completed NOVEMBER-2026 official means (the prior month; 21 sessions) - aluminium cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}, stock {nov_s:,} t, spread ${nov_sp:,.2f}; copper ${NAV['Copper']:,.2f}, nickel ${NAV['Nickel']:,.2f}, zinc ${NAV['Zinc']:,.2f}, lead ${NAV['Lead']:,.2f}. The EUR/USD average cell still carries the August mean and is labelled as such. Zinc and lead in the history chart use the DECEMBER month-to-date cash average (four sessions, 01-04 December) as their latest point. "
 "The price chart axis (floor 2,600 / ceiling 3,450) brackets cash 2,997.50 and three-month 2,842.00; the stock chart axis floor of 180,000 t leaves 31,600 t headroom below visible stock of 211,600 t; both are re-checked each run.")
C[5]="SPREAD CONVENTION, STATED EVERY RUN BECAUSE IT IS THE MOST MISREAD FIGURE ON THE PAGE: cash ABOVE three-month is BACKWARDATION; cash BELOW three-month is CONTANGO. Cash $2,997.50 against three-month $2,842.00 is therefore a $155.50 BACKWARDATION, up from $103.00 on 03-December. On 04-December the spread WIDENED while three-month ROSE - the SAME direction (cash led). The dashboard uses the settled officials only."
hit=0
for i,cv in enumerate(C):
    if cv.startswith("MACRO ROWS ARE MIXED-SESSION"):
        C[i]=("MACRO ROWS ARE MIXED-SESSION AND LABELLED: Brent (about $91.44-91.63 on Trading Economics for 04-December; the page's own figures differ, and the Straits brief shows $91.44) and the dollar index (about 104.95) are readings for 04-December; TTF and the US ten-year row are CARRIED from earlier sessions (not re-fetched). Trading Economics prices are contract-for-difference references, not official benchmarks. The Straits Daily Brief (05-December) is AI-assisted; its transit figure (29-November) is six days old, its AIS holding count (77) is a floor, the IMO '150 ships attacked' figure is single-source, and the IRGC claim that three tankers struck mines is unconfirmed by any maritime authority."); hit+=1
    elif cv.startswith("FETCH NOTE"):
        C[i]=("FETCH NOTE 05-DECEMBER (SATURDAY, NO RING): no authorised fetch was blocked. Westmetall EN and DE overviews and all five per-metal tables, Trading Economics aluminium/Brent/dollar, AL Circle news (no new price, premium, outage or tariff items dated 04-05 December) and the Straits Daily Brief (05-December) were fetched. Q1-2027 JAPANESE PREMIUM: a fresh web search found no settlement - Reuters-sourced reports still show producer offers of $195-220/t with buyers citing spot deals below $150/t and talks expected through December - so the offer band is carried. No inputs hist mark other than the Copper roll was appended; no earnings_history back-fill this run."); hit+=1
assert hit==2,hit

d['so_what']={"line":"Aluminium rebounded on Friday 4 December - cash +$87 to $2,997.50 and three-month +$34.50 to $2,842 - as the cash premium over three-month widened to $155.50 and LME stocks fell for a twelfth day to a new 211,600 t low; the board is carried over the weekend.",
 "points":[
 "WHAT MOVED: the board rolled to Friday 04-December, the last session of the week (no ring at the weekend). Cash rose $87.00 to $2,997.50 and three-month $34.50 to $2,842.00, so the backwardation (cash above three-month) widened to $155.50 from $103.00, the widest since 24-November - spread and forward moved the same way. Visible LME stock fell 225 t to a 211,600 t series low.",
 "WHY: nearby tightness is doing the work - twelve straight stock draws and a widening prompt premium - helped by a softer dollar after US payrolls unexpectedly fell 6,000 in November. The forward stays capped by the supply outlook: EGA's Al Taweelah 75% restored with full capacity expected in Q1-2027 and Chinese output seen above a record 46 Mt.",
 "48H DEVELOPMENTS: December Fed-hike odds eased to about 88% from about 94% after the jobs data; Brent fell to about $91.5 as Gulf loadings topped 80% of pre-war levels, though Hormuz stays closed and Iran has set conditions for reopening. Q1-2027 Japanese premium offers remain $195-220/t (Q4 $255/t), with buyers pointing to spot deals below $150/t.",
 "WHAT TO WATCH: Monday's official against $2,760 (a settle below resumes the decline) and $2,850-2,894 / $2,994.50 (a settle above $2,994.50 would mark a low); whether the backwardation keeps widening; the Fed on 9-December; the Q1-2027 MJP settlement."]}

d['feed']=([
 {"when":"Fri 04-Dec","impact":"Bullish","text":"04-DECEMBER OFFICIAL: cash $2,997.50 (+$87.00); three-month $2,842.00 (+$34.50); backwardation $155.50 (from $103.00); stock -225 t to a new 211,600 t low."},
 {"when":"Fri 04-Dec","impact":"Bullish","text":"US PAYROLLS: -6,000 in November vs +90,000 forecast; dollar index eases to about 104.95; December Fed-hike odds about 88% (Trading Economics)."},
 {"when":"Fri 04-Dec","impact":"Bearish (cost)","text":"BRENT: about $91.5 (-1.5%) as Gulf loadings top 80% of pre-war levels; US crude stocks 422.2m bbl (Trading Economics)."},
 {"when":"Sat 05-Dec","impact":"Mixed","text":"HORMUZ: still closed; Iran threatens to keep it shut until seven conditions are met; IRGC mine claims unconfirmed (Straits Daily Brief)."},
]+d['feed'])[:12]

d['news']=[
 {"theme":"LME","horizon":"Immediate","impact":"Bullish","url":W,
  "headline":f"LME ALUMINIUM REBOUNDS AS PROMPT PREMIUM RE-WIDENS. The Friday 04-December official put cash at $2,997.50 (+$87.00) and three-month at $2,842.00 (+$34.50), a $155.50 backwardation (from $103.00, widest since 24-November) - forward and spread moved in the same direction; visible stock fell to a 211,600 t series low after twelve straight draws. Base metals were mixed: zinc and lead rose, copper and nickel fell. November's completed official means were cash ${nov_c:,.2f} and three-month ${nov_m:,.2f}."},
 {"theme":"Macro","horizon":"Immediate","impact":"Bullish","url":S_TD,
  "headline":"US PAYROLLS UNEXPECTEDLY FALL; DOLLAR EASES (Trading Economics, 04-December): the US lost 6,000 jobs in November against a forecast gain of about 90,000, with prior months revised lower; unemployment edged down to 4.0%. The dollar index slipped to about 104.95 but held about 1% up on the week; odds of a December Fed hike eased to about 88% from about 94%."},
 {"theme":"Premiums","horizon":"0-3 months","impact":"Bearish","url":S_MJ,
  "headline":"Q1-2027 JAPAN PREMIUM TALKS STILL OPEN (Reuters-sourced): producers are offering $195-220/t for January-March, 14-24% below Q4's $255/t; Japanese buyers seek lower levels, one citing spot deals below $150/t, while a producer source points to low inventories and semiconductor and AI demand. Talks are expected to run through December."},
 {"theme":"Energy","horizon":"0-3 months","impact":"Bearish (cost)","url":S_BR,
  "headline":"BRENT SLIPS TO ABOUT $91.5 (Trading Economics, 04-December): Gulf loadings of crude, condensate and products topped 80% of pre-war levels in November and US crude stocks rose for a fourth week to 422.2m bbl, outweighing tanker attacks in Hormuz and Houthi strikes on Saudi energy infrastructure; Brent still gained about 3% on the week."},
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish","url":S_ST,
  "headline":"HORMUZ STILL CLOSED (Straits Daily Brief, 05-December): 3 transits on 29-November vs 85/day pre-crisis; 77 AIS-visible vessels holding (a floor). US forces reportedly destroyed an Iranian mine-laying drone boat; the IRGC claims three tankers struck mines (unconfirmed by any maritime authority); IranWire reports Iran threatens to keep the strait closed until seven conditions are met."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

d['sources'].insert(0,["Westmetall - LME official prices and stocks, 04-Dec-2026 session (EN and DE overviews agree; all five per-metal tables newest row 04-Dec)",W])
for x in ([L_ST,S_ST],[L_BR,S_BR],[L_TD,S_TD],[L_TE,S_TE],[L_MJ,S_MJ]): d['sources'].append(x)
for x in ([L_ST,S_ST],[L_BR,S_BR],[L_TD,S_TD],[L_MJ,S_MJ]): d['outlook']['sources'].append(x)

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-12-03',2910.5,2807.5,211825]
ph['rows'][-1]=['2026-12-04',cash,m3,stk]; ph['updated']=RD   # same week (w/c 30-Nov): replace
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok',tl,resid,round(share,1),ALR,mh['al'][-1],mh['zn'][-1],mh['pb'][-1])
