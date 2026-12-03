# Daily data refresh - 2026-12-03 (THURSDAY, ~02:45 UTC, BEFORE the 13:20 ring). Board ROLLED ONE SESSION to the WEDNESDAY 02-Dec LME official.
# Cache-busted EN + DE overviews agree on 02-Dec (Al cash 2,961.00 / 3M 2,845.00 / stock 212,050; MTLE 1.08640); Al, Cu, Ni, Zn, Pb per-metal
# tables all show 02-Dec as newest row with 01-Dec/30-Nov rows matching stored values. Averages stay = completed November means.
# Spread WIDENED 87.00 -> 116.00 while three-month ROSE (+27.00) -> SAME direction. No EW trigger (2,760 < 2,845 < 2,994.50).
# NEW: Q1-2027 MJP producer offers $195-220/t (AL Circle 03-Dec) -> pending band updated from S&P expectation range.
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-12-03'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"
S_ST="https://straits.live/briefs/2026-12-03"; L_ST="Straits Daily Brief - Strait of Hormuz, 03-Dec-2026 (closed; 3 transits on 29-Nov per IMF PortWatch vs 85/day pre-crisis; 65 AIS-visible vessels holding (likely undercount); UKMTO: LNG tanker hit by unknown projectile exiting the strait (02-Dec); IRGC claims 3 tankers struck mines (own tally); no diplomacy developments; AI-assisted)"
S_BR="https://tradingeconomics.com/commodity/brent-crude-oil"; L_BR="Trading Economics - Brent about $95.26/bbl on 03-Dec-2026 (-0.07%), near $96 after two straight gains on US-Iran clashes around Hormuz; EIA crude stocks +3.3m bbl"
S_TD="https://tradingeconomics.com/united-states/currency"; L_TD="Trading Economics - Dollar index about 104.96 on 03-Dec-2026 (+0.11%), highest since March 2025; markets put odds of a Fed hike next week above 90%"
S_TE="https://tradingeconomics.com/commodity/aluminum"; L_TE="Trading Economics - Aluminum about $2,853.45/t on 02-Dec-2026 (+0.76%; -6.29% on the month; CFD reference); bargain buying after a 13-month low; China output expected above a record 46 Mt despite the 45 Mt cap; forecast about $2,764 end-Q4"
S_MJ="https://www.alcircle.com/news/japan-aluminium-premium-talks-begin-with-q1-2027-offers-down-up-to-24-from-previous-quarter-122204"; L_MJ="AL Circle - Japan aluminium premium talks begin with Q1-2027 offers of $195-220/t, down 14-24% from Q4's $255/t; buyers push for deeper cuts after spot deals below $150/t (03-Dec-2026)"
S_HI="https://www.alcircle.com/news/hindalco-expects-global-aluminium-deficit-to-widen-to-0-8mt-in-calendar-year-2026-amid-supply-disruptions-122199"; L_HI="AL Circle - Hindalco expects global aluminium deficit to widen to 0.8 Mt in calendar 2026 amid supply disruptions (02-Dec-2026)"
S_CB="https://www.alcircle.com/news/eu-extends-cbam-to-417-products-from-2028-bringing-aluminium-goods-into-focus-122201"; L_CB="AL Circle - EU extends CBAM to 417 downstream products from 2028, bringing aluminium goods into focus (provisional agreement) (02-Dec-2026)"
S_LB="https://www.alcircle.com/news/lme-proposes-70-cut-in-brand-application-fees-alongside-proposed-volume-based-annual-charges-122200"; L_LB="AL Circle - LME proposes 70% cut in brand application fees alongside volume-based annual charges; consultation to 29-Jan-2027 (02-Dec-2026)"

def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==2905.0 and B['LME 3-month']['cur']==2818.0
nov_c,nov_m,nov_s,nov_sp=B['LME Cash settlement']['avg'],B['LME 3-month']['avg'],B['LME warehouse stock (t)']['avg'],B['Cash-to-3M spread']['avg']
NAV={m['name']:m['avg'] for m in d['metals_detail']}
pc,pm,ps=2905.0,2818.0,213025
cash,m3,stk=2961.0,2845.0,212050
spr=cash-m3; psp=pc-pm; assert spr==116.0 and psp==87.0 and ps-975==stk
ytd=(m3/3010.5-1)*100
CU=(12296.5,12330.0,352375); NI=(15650.0,15850.0,278256); ZN=(3711.0,3602.0,142650); PB=(1856.0,1876.0,242525)
CU0=(12292.0,12310.0,352275); NI0=(16030.0,16185.0,277134); ZN0=(3707.0,3602.0,142475); PB0=(1843.0,1873.0,244025)
R=d['metals_series']['rows']; assert d['metals_series']['asof']=='2026-12-01'
for k,c0 in (('CU',CU0),('NI',NI0),('ZN',ZN0),('PB',PB0)): assert R[k][-1]==c0[0],k

VER=("COMPILED THURSDAY 03-DECEMBER-2026 ABOUT 02:45 LONDON, BEFORE THE RING (THURSDAY'S OFFICIAL PRINTS 13:20 LONDON). THE BOARD IS THE WEDNESDAY 02-DECEMBER-2026 LME OFFICIAL - THE LATEST PUBLISHED SESSION; it ROLLED ONE SESSION this run (the Tuesday 01-December official is the PREVIOUS column). "
 "COMPLETENESS CHECKS: (1) the cache-busted Westmetall ENGLISH AND GERMAN overviews were BOTH fetched and AGREE on the full 02-December official for all metals with stocks and FX (EUR/USD MTLE 1.08640); (2) the aluminium, copper, nickel, zinc and lead per-metal daily tables all show 02-December as their newest row and their 01-December rows match the stored values; (3) aluminium stock reconciles (-975 t). "
 "The whole board sits on ONE UNIFORM SESSION (02-December). AVERAGE COLUMNS remain the completed NOVEMBER-2026 official means (21 sessions, 02- to 30-November) - the prior-month average.")
ALT=(f" WEDNESDAY 02-DECEMBER (the board): CASH SETTLED $2,961.00, UP $56.00 FROM TUESDAY'S $2,905.00; THREE-MONTH SETTLED $2,845.00, UP $27.00 OR {(m3/pm-1)*100:.2f}% FROM $2,818.00 - $85.00 above the 2,760.00 low; $165.50 BELOW the first-published 2026 three-month official of $3,010.50 (year to date {ytd:+.2f}%). "
 "THE BACKWARDATION WIDENED $29.00 TO $116.00 - a thirty-fifth straight backwardation and the twenty-fourth above $15.00. Three-month ROSE and the spread WIDENED - the SAME direction (cash led the rise). "
 "VISIBLE LME STOCK FELL 975 t TO 212,050 t - ten straight draws and a NEW SERIES LOW. The Trading Economics aluminium reference showed about $2,853.45 (+0.76%) later on 02-December - a CFD reference after the official, cited in text only.")
d['kpi_cards']=[
 {"label":"LME CASH ($/t)","value":"2,961.0","pos":True,"delta":VER+ALT+f" November's official cash mean was ${nov_c:,.2f}; cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it."},
 {"label":"LME 3-MONTH ($/t)","value":"2,845.0","pos":True,"delta":VER+ALT+" ELLIOTT: three-month firmed to 2,845.00, a fifth session holding the rebound from the 2,760.00 settlement of 25-November; no rule break and no trigger - the low is a CANDIDATE wave (v) end but is not promoted to a confirmed pivot until a settled close back above 2,994.50 (completed C wave). A settled close below 2,760 resumes wave (v); above 3,097.50 negates the count; daily invalidation of the bearish count remains 3,289."},
 {"label":"CASH-TO-3M SPREAD ($/t)","value":"+116.0","pos":True,"delta":VER+f" CONVENTION: CASH ABOVE THREE-MONTH IS BACKWARDATION; CASH BELOW THREE-MONTH IS CONTANGO. Cash $2,961.00 against three-month $2,845.00 is a $116.00 BACKWARDATION, up $29.00 from $87.00 on 01-December. THREE-MONTH ROSE AND THE SPREAD WIDENED (SAME DIRECTION). It stays above the published $15.00 reversal condition for a twenty-fourth session and is a thirty-fifth straight backwardation; a contango beyond $24.50 would reverse the structural signal. The completed November mean spread was a ${nov_sp:,.2f} backwardation."},
 {"label":"LME STOCK (t)","value":"212,050","pos":True,"delta":VER+f" VISIBLE LME ALUMINIUM STOCK FELL 975 t TO 212,050 t ON 02-DECEMBER - ten straight draws and a NEW SERIES LOW. November's mean stock was {nov_s:,} tonnes; the level is {nov_s-stk:,} t below it."},
]
d['benchmark']=[
 {"name":"LME Cash settlement","cur":cash,"prev":pc,"avg":nov_c,"note":VER+ALT+f" AVERAGE COLUMN = the completed NOVEMBER-2026 official cash mean of ${nov_c:,.2f} (21 sessions); cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it. PREVIOUS COLUMN = the 01-December official."},
 {"name":"LME 3-month","cur":m3,"prev":pm,"avg":nov_m,"note":VER+f" THREE-MONTH SETTLED $2,845.00, UP $27.00 FROM THE 01-DECEMBER $2,818.00 - $49.00 BELOW the 2,894 weekly 61.8% and $149.50 BELOW 2,994.50; $165.50 BELOW the 02-January three-month official (year-to-date {ytd:+.2f}%). AVERAGE COLUMN = the completed NOVEMBER-2026 official three-month mean of ${nov_m:,.2f}; three-month sits ${abs(nov_m-m3):,.2f} "+("below" if m3<nov_m else "above")+" it."},
 {"name":"LME warehouse stock (t)","cur":stk,"prev":ps,"avg":nov_s,"note":VER+f" STOCK DOWN 975 t TO 212,050 t on 02-December - ten straight draws and a NEW SERIES LOW. AVERAGE COLUMN = the November-2026 mean of {nov_s:,} tonnes; level {nov_s-stk:,} tonnes below it."},
 {"name":"Cash-to-3M spread","cur":spr,"prev":psp,"avg":nov_sp,"note":VER+f" A $116.00 BACKWARDATION, UP $29.00 FROM $87.00 ON 01-DECEMBER. CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. AVERAGE COLUMN = the November-2026 mean spread of ${nov_sp:,.2f}. On 02-December cash rose $56.00 and three-month $27.00, so the spread WIDENED in the SAME direction as the forward. REVERSAL CONDITION (a BACKWARDATION BEYOND $15.00 on a settled official): confirmed 23-October, lost 27-October, regained 28-October, lost 29-October, regained 30-October, held every session since - latest $123.00, $87.00 and $116.00."},
 {"name":"EUR/USD LME fixing","cur":1.0864,"prev":1.0909,"avg":1.1465,"note":VER+" THE LME EURO FIXING WAS 1.08640 ON 02-DECEMBER (01-December 1.09090), with the dollar index about 104.96 on 03-December, its highest since March 2025 (Trading Economics). PREVIOUS COLUMN = the 01-December fixing. AVERAGE CAVEAT: this cell still carries the AUGUST-2026 mean (1.1465) because a full later-month fixing series was not available from the public source; it is labelled rather than estimated."},
]
d['outlook']['forward_path']=[
 {"tenor":"Cash (02-Dec official)","price":"2,961.0","basis":"THE WEDNESDAY 02-DECEMBER-2026 OFFICIAL CASH SETTLEMENT OF $2,961.00, UP $56.00 (01-December $2,905.00). Next print Thursday 03-December 13:20 London."},
 {"tenor":"3-month (02-Dec official)","price":"2,845.0","basis":"THE 02-DECEMBER-2026 OFFICIAL THREE-MONTH OF $2,845.00, UP $27.00 - $85.00 above the 2,760.00 low."},
 {"tenor":"Cash-to-3M structure","price":"+116.0 (BACKWARDATION)","basis":"A $116.00 BACKWARDATION, widened from $87.00; cash led a rise in which the forward and the spread moved the same way on 02-December."},
 {"tenor":"Visible LME stock","price":"212,050 t","basis":f"DOWN 975 t on 02-December, ten straight draws and a new series low; November mean {nov_s:,} t."},
]
d['outlook']['curve_note']=("THE PROMPT PREMIUM RE-WIDENED AND STAYS A BACKWARDATION. On the 02-December official cash $2,961.00 sits $116.00 ABOVE three-month $2,845.00, a BACKWARDATION widened from $87.00 on 01-December (it had narrowed from $147.50 and $123.00 after the LME cut its aluminium Tom-Next lending threshold from 50% to 30% on 25-November). "
 "CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. Since 30-October every session has been a backwardation above $15.00; the recent sequence read $159.50, $147.50, $123.00, $87.00 and now $116.00. "
 f"READ: cash rose $56.00 and the forward $27.00 - the spread and the three-month moved in the SAME direction - as visible stock drew for a tenth session to a 212,050 t series low. The completed November mean spread was ${nov_sp:,.2f}; a contango beyond $24.50 would be the bearish structural confirmation.")
assert d['chart_price_axis']==[2600,3450] and d['chart_stock_axis']==[180000,255000]
ls=d['lme_series']; assert ls[-1][0]=='01-Dec' and len(ls)==15
d['lme_series']=ls[1:]+[["02-Dec",cash,m3,stk]]
assert all(180000<r[3]<255000 and 2600<r[1]<3450 and 2600<r[2]<3450 for r in d['lme_series'])
d['metals_board']=[
 {"name":"Aluminium","price":m3,"day":round((m3/pm-1)*100,2),"ytd":round(ytd,2)},
 {"name":"Copper","price":CU[1],"day":round((CU[1]/CU0[1]-1)*100,2),"ytd":round((CU[1]/12511-1)*100,2)},
 {"name":"Nickel","price":NI[1],"day":round((NI[1]/NI0[1]-1)*100,2),"ytd":round((NI[1]/16915-1)*100,2)},
 {"name":"Zinc","price":ZN[1],"day":round((ZN[1]/ZN0[1]-1)*100,2),"ytd":round((ZN[1]/3130.5-1)*100,2)},
 {"name":"Lead","price":PB[1],"day":round((PB[1]/PB0[1]-1)*100,2),"ytd":round((PB[1]/2008-1)*100,2)}]
mh=d['metals_history']; assert mh['labels'][-1]=='now'
mh['al'][-1]=round(mh['al'][-1]*m3/pm,1); mh['cu'][-1]=round(mh['cu'][-1]*CU[1]/CU0[1],1); mh['ni'][-1]=round(mh['ni'][-1]*NI[1]/NI0[1],1)
# zn/pb: 'now' was the December MTD cash average (1 session, 01-Dec); now 2-session MTD mean (01-02 Dec)
mh['zn'][-1]=round(mh['zn'][-1]*((ZN0[0]+ZN[0])/2)/ZN0[0],1); mh['pb'][-1]=round(mh['pb'][-1]*((PB0[0]+PB[0])/2)/PB0[0],1)
ms=d['metals_series']
for k,c in (('CU',CU),('NI',NI),('ZN',ZN),('PB',PB)): R[k]=R[k][1:]+[c[0]]; assert len(R[k])==15
ms['asof']='2026-12-02'
ms['basis']=("Last fifteen PUBLISHED LME official cash sessions per metal, ending WEDNESDAY 02-DECEMBER-2026 (the latest published session). THE WINDOW ROLLED ONE SESSION THIS RUN: 11-November dropped and 02-December appended, so the window is 12-November to 02-December. The 02-December points were read directly from the Westmetall copper, nickel, zinc and lead per-metal tables on 03-December, whose 01-December rows match the stored series.")
ms['src']=["Westmetall - LME official cash settlements, per-metal tables and English/German overviews (02-December-2026 session)",W]
AVGNOTE=" AVERAGE COLUMN: the completed NOVEMBER-2026 mean of official cash (21 sessions, 02- to 30-November, from the Westmetall per-metal table) - the prior-month average for December. No reference or contract-for-difference mark is used in this panel."
def chg(a,b): return "unchanged" if a==b else f"{'up' if a>b else 'down'} ${abs(a-b):,.2f} or {abs(a/b-1)*100:.2f}%"
MD=[
 ("Copper",CU,CU0," STRUCTURE: a $33.50 CONTANGO (01-December an $18.00 contango). Stock rose 100 t to 352,375 t."),
 ("Nickel",NI,NI0," STRUCTURE: CONTANGO $200.00 (01-December $155.00). Stock rose 1,122 t to 278,256 t."),
 ("Zinc",ZN,ZN0," STRUCTURE: BACKWARDATION $109.00 (01-December $105.00). Stock rose 175 t to 142,650 t. Zinc remains the strongest metal on this board year to date."),
 ("Lead",PB,PB0," STRUCTURE: CONTANGO $20.00 (01-December $30.00). Stock fell 1,500 t to 242,525 t."),
]
CROSS=(f" CROSS-METAL 02-DECEMBER: mixed - three-month aluminium {(m3/pm-1)*100:+.2f}%, copper {(CU[1]/CU0[1]-1)*100:+.2f}%, lead {(PB[1]/PB0[1]-1)*100:+.2f}%, zinc {(ZN[1]/ZN0[1]-1)*100:+.2f}% and nickel {(NI[1]/NI0[1]-1)*100:+.2f}% (nickel reversed most of Tuesday's gain), with the dollar index near 104.96 (Trading Economics 03-December). The LME euro fixing was 1.0864.")
d['metals_detail']=[{"name":n,"cash":c[0],"m3":c[1],"avg":NAV[n],"src":VER+AVGNOTE+f" {n.upper()} 02-DECEMBER: cash ${c[0]:,.2f}, {chg(c[0],c0[0])} from 01-December; three-month ${c[1]:,.2f}, {chg(c[1],c0[1])}."+txt+f" November cash mean ${NAV[n]:,.2f}; cash sits ${abs(c[0]-NAV[n]):,.2f} "+("above" if c[0]>NAV[n] else "below")+" it."+CROSS,"src_url":W} for (n,c,c0,txt) in MD]

for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1][0]=='01-Dec' and i['hist'][0][0]=='11-Nov'
        i['hist']=i['hist'][1:]+[["02-Dec",CU[0]]]; assert i['hist'][0][0]=='12-Nov' and [v for _,v in i['hist']]==R['CU']
        i['val']="~12,330.00 (3M); 12,296.50 (cash) $/t"; i['ratio']="~12,296.50 $/t cash vs LME 3M 12,330.00 $/t"; i['trend']='up'
        i['src']=("LME official cash settlement, rolled ONE SESSION to the WEDNESDAY 02-DECEMBER-2026 session at $12,296.50 (01-December $12,292.00). 11-November dropped and 02-December appended, so the series is the last fifteen published official cash sessions, 12-November to 02-December - the same window as the LME Board sparklines. Official settlement only, from the Westmetall copper per-metal table. "
                  f"Copper structure for context: a $33.50 contango on 02-December; stock 352,375 t; November official cash mean ${NAV['Copper']:,.2f}.")
d['inputs_summary']=("UPDATE 03-DECEMBER: Copper rolled one session to the Wednesday 02-December LME official cash of $12,296.50 (window 12-November to 02-December). No new carbon, fluoride, silicon or magnesium mark was located on SMM or AL Circle (gaps stay gaps). Energy: Brent about $95 on 03-December after two sessions of gains on US-Iran clashes near Hormuz (Trading Economics). Policy: the EU provisionally agreed to extend CBAM to 417 downstream products, including aluminium goods, from 2028 (AL Circle, 02-December). "+d['inputs_summary'])

tl=0.5*cash; resid=2403-tl; share=tl/2403*100
N1="COMPILED WEDNESDAY 02-DECEMBER-2026 BEFORE THE RING (LME BOARD ROLLED TO THE TUESDAY 01-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)."
X1="COMPILED THURSDAY 03-DECEMBER-2026 BEFORE THE RING (LME BOARD ROLLED TO THE WEDNESDAY 02-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)."
REPL=[(N1,X1),
 ("0.50 times the 01-December official cash of $2,905.00, or $1,452.50, DOWN $12.00 against the 30-November figure used previously",f"0.50 times the 02-December official cash of $2,961.00, or ${tl:,.2f}, UP ${tl-1452.50:,.2f} against the 01-December figure used previously"),
 ("residual market leg of $950.50, so 60.4%",f"residual market leg of ${resid:,.2f}, so {share:.1f}%"),
 ("the 01-December aluminium three-month of $2,818.00 is 14.13%",f"the 02-December aluminium three-month of $2,845.00 is {398.24/m3*100:.2f}%"),
 ("REVIEWED 02-DECEMBER: no newer public disclosure","REVIEWED 03-DECEMBER: no newer public disclosure"),
 ("REVIEWED 02-DECEMBER. NO NEW DATED","REVIEWED 03-DECEMBER. NO NEW DATED")]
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

d['lme_commentary']=("CASH LEADS A REBOUND AND THE PROMPT PREMIUM RE-WIDENS. Wednesday 02-December: cash $2,961.00 (+$56.00), three-month $2,845.00 (+$27.00), backwardation $116.00 (from $87.00) - the forward and the spread moved in the SAME direction - and visible stock 212,050 t, a tenth straight draw and a new series low. "
 "Three-month holds $85.00 above the 2,760.00 low but sits $49.00 below the 2,894 weekly 61.8% and well below 2,994.50. Trading Economics attributes the bounce to bargain buying after a 13-month low, capped by expected supply growth (EGA's restart at 75%, Chinese output seen above a record 46 Mt). Across the board copper and lead edged up, zinc was flat and nickel fell 2.07%. "
 f"Average columns are the completed November means (cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}); three-month sits ${nov_m-m3:,.2f} below its November average. Balance views still diverge: Hindalco (02-December) sees a 0.8 Mt 2026 deficit, while a Trading Economics-cited forecast puts 2027 in an 830 kt surplus.")
d['net_read']=("NET: BEARISH-TO-NEUTRAL ON THE FORWARD; PROMPT SUPPORT RE-FIRMED. Against: three-month at $2,845.00, $165.50 below the 2026 starting official and under the 2,894 weekly 61.8% and its November mean; the dollar at about 104.96, its highest since March 2025, with >90% odds of a Fed hike next week; Q1-2027 Japanese premium offers of $195-220/t, 14-24% below Q4, with buyers pushing lower; supply returning (EGA 75% restored; Chinese output seen above 46 Mt). "
 "Supportive: a $116.00 backwardation, visible stock at a 212,050 t series low after ten draws, a 0.8 Mt 2026 deficit estimate from Hindalco, and Hormuz still closed with fresh tanker attacks keeping Brent near $95-96.")
d['bottom_line']=("BOTTOM LINE: the board rolled to Wednesday 02-December - cash $2,961.00 (+$56.00), three-month $2,845.00 (+$27.00, $85.00 above the 2,760.00 low), a $116.00 backwardation and visible stock at a 212,050 t series low. "
 "Scenario weights hold at 10% bull / 30% base / 60% bear (no pre-registered trigger fired). A settled close back above 2,994.50 would mark a completed C wave; below 2,760 resumes wave (v); above 3,097.50 negates the count; daily invalidation 3,289. Next print Thursday 03-December 13:20 London; US payrolls this week; the Fed decides 9-December; Q1-2027 MJP offers are $195-220/t with talks expected through December.")
c2=d['commercial']
a0=c2.find("FIRST, THE PROMPT PREMIUM KEEPS EASING:"); a1=c2.find("SECOND,",a0); assert a0>=0 and a1>a0
c2=c2[:a0]+"FIRST, THE PROMPT PREMIUM RE-WIDENED: on 02-December cash settled $2,961.00 and three-month $2,845.00, leaving a $116.00 backwardation (from $87.00 on 01-December and $123.00 on 30-November); nearby metal still carries a premium over forward metal, so there is no carry reward for holding stock, and visible LME stock drew for a tenth session to a 212,050 t series low. "+c2[a1:]
a2=c2.find("SECOND, ASIAN PREMIUMS ARE RESETTING LOWER:"); a3=c2.find("THIRD,",a2); assert a2>=0 and a3>a2
c2=c2[:a2]+"SECOND, ASIAN PREMIUMS ARE RESETTING LOWER: the Q4 MJP settled at $255/t (Reuters, 07-October), down 35% from $395/t in Q3; Q1-2027 talks have opened with producer offers of $195-220/t, 14-24% lower, while Japanese buyers push for deeper cuts after spot deals below $150/t and talks are expected to run through December (AL Circle, 03-December). "+c2[a3:]
o="the tariff leg of the US Midwest duty-paid premium is $1,452.50 on 01-December cash, 60.4% of the $2,403/t premium."
assert o in c2; c2=c2.replace(o,f"the tariff leg of the US Midwest duty-paid premium is ${tl:,.2f} on 02-December cash, {share:.1f}% of the $2,403/t premium.")
b0=c2.find("FOURTH, WATCH THE CALENDAR: "); b1=c2.find("; the dollar index near",b0); assert b0>=0 and b1>b0
c2=c2[:b0]+"FOURTH, WATCH THE CALENDAR: three-month at $2,845.00 and cash at $2,961.00 on 02-December; US payrolls this week after strong JOLTS and ISM readings; the Fed decides 9-December with markets pricing a hike at above 90% odds (Trading Economics 03-December); Q1-2027 Japanese premium talks (offers $195-220/t); the EU's 31-December review point on US duties above 15% on steel and aluminium derivatives; and the EU's provisional extension of CBAM to 417 downstream products, including aluminium goods, from 2028 (AL Circle, 02-December)"+c2[b1:]
d['commercial']=c2

OLD="HELD 02-DECEMBER AT 10/30/60: the 01-December official lifted three-month to $2,818.00 (+$12.00), between the 2,760.00 low and the 2,994.50 reversal trigger, so no pre-registered trigger fired; the backwardation narrowed to $87.00. "
NEW="HELD 03-DECEMBER AT 10/30/60: the 02-December official lifted three-month to $2,845.00 (+$27.00), between the 2,760.00 low and the 2,994.50 reversal trigger, so no pre-registered trigger fired; the backwardation widened to $116.00. "
for s in d['outlook']['scenarios']:
    assert s['prob']=={'Bull':'10%','Base':'30%','Bear':'60%'}[s['case']] and s['drivers'].startswith(OLD)
    s['drivers']=NEW+s['drivers'][len(OLD):]
for k in ('bull','base','bear'): d['outlook']['scenario_paths'][k][0]=m3

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('THE CONTANGO RISK'):
        r['risk']+=" UPDATE 03-DECEMBER: the backwardation re-widened to $116.00 on 02-December (from $87.00); $140.50 from a $24.50 contango. Trend held at DOWN."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('THE STOCK DRAWDOWN'):
        r['risk']+=" UPDATE 03-DECEMBER: stock fell 975 t to 212,050 t on 02-December, a tenth straight draw and a new series low. Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE COST FLOOR'):
        r['risk']+=" UPDATE 03-DECEMBER: Brent near $95-96 on 03-December after two straight gains on US-Iran clashes, offset by a 3.3m bbl US crude build (Trading Economics); still lower over the month. Trend held at DOWN pending a sustained move."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('STRAIT OF HORMUZ'):
        r['risk']+=" UPDATE 03-DECEMBER: Straits Daily Brief - closed; 3 transits on 29-November vs 85/day pre-crisis; 65 AIS-visible vessels holding (likely undercount); UKMTO reports an LNG tanker hit by an unknown projectile exiting the strait (02-December); no diplomacy developments in the brief. Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE FEDERAL RESERVE PATH'):
        r['risk']+=" UPDATE 03-DECEMBER: dollar index about 104.96, highest since March 2025; markets put odds of a hike at next week's Fed meeting above 90%, with two more hikes expected next year (Trading Economics). Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('EU CARBON-BORDER COST'):
        r['risk']+=" UPDATE 03-DECEMBER: EU governments and Parliament provisionally agreed to extend CBAM to 417 downstream products, including aluminium goods, from 01-January-2028, lifting covered import value from EUR 111bn to EUR 265bn; formal adoption pending (AL Circle, 02-December). Trend RAISED from FLAT to UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE GULF SUPPLY'):
        r['risk']+=" UPDATE 03-DECEMBER: no newer EGA disclosure than the 75% restart (AL Circle, 01-December); Hindalco (02-December) attributes a 6% fall in ex-China output to Middle East disruption and the Mozal closure. Trend held at FLAT."; hit+=1
assert hit==7,hit
hc=0
for cat in d['outlook']['catalysts']:
    if cat['date']=='Daily, from Wed 02-Dec':
        hc+=1; cat['date']='Daily, from Thu 03-Dec'
        cat['event']=("WEDNESDAY 02-DECEMBER OFFICIAL: cash $2,961.00 (+$56.00); three-month $2,845.00 (+$27.00; $85.00 above the 2,760.00 low); backwardation $116.00; stock a new 212,050 t low. NEXT: Thursday 03-December official (13:20 London) - whether three-month extends toward 2,894 and 2,994.50 (a settled close above it marks a completed C wave) or slips back toward 2,760; whether the backwardation holds above $15.00; above 3,097.50 negates the count; invalidation 3,289. US payrolls this week; the Fed on 9-December.")
    elif cat['date']=='Dec 2026' and cat['event'].startswith('Q1-2027 JAPANESE'):
        hc+=1
        cat['event']=("Q1-2027 JAPANESE (MJP) PREMIUM NEGOTIATIONS UNDER WAY: producers have offered $195-220/t, 14-24% below Q4's $255/t; Japanese buyers are pushing for deeper cuts after spot deals below $150/t, while low Japanese inventories and semiconductor/AI demand support offers; talks are expected to continue through December (AL Circle, 03-December). The chart carries $195-220/t as the pending Q1-27 band until a settlement is publicly reported.")
assert hc==2
d['outlook']['catalysts'].insert(2,{"date":"Thu 29-Jan-2027","impact":"Low","event":"LME CONSULTATION ON BRAND FEES CLOSES: a proposed 70% cut in the one-off brand application fee to $20,000 plus volume-based annual charges (indicatively $0.14/t for primary aluminium), effective July-2027 if adopted (AL Circle, 02-December)."})
d['outlook']['ai_analysis'].insert(0,"THURSDAY 03-DECEMBER ON THE WEDNESDAY 02-DECEMBER OFFICIAL: cash rose $56.00 to $2,961.00 and three-month $27.00 to $2,845.00, re-widening the backwardation to $116.00 - spread and forward moved in the same direction - as visible stock drew to a 212,050 t series low. Q1-2027 MJP offers opened at $195-220/t, 14-24% below Q4, with buyers pushing lower. Hindalco sees a 0.8 Mt 2026 deficit; the EU provisionally extended CBAM to downstream aluminium goods from 2028. The dollar hit about 104.96 ahead of a widely priced Fed hike. Weights hold at 10/30/60.")

# ---- ELLIOTT WAVE ----
st=d['ew']['short_term']; nx=st['now_x']
st['proj']={'bull':[[nx,m3],[0.99997,2994.5],[1.0,3100]],'base':[[nx,m3],[0.99997,2894],[1.0,2950]],'bear':[[nx,m3],[0.99997,2760],[1.0,2700]]}
st['fwd_pivots'][0]['w']=("COUNT HELD 03-DECEMBER: three-month settled 2,845.00 on 02-December (+27.00), the highest settle since the 2,760.00 low of 25-November, after 2,818.00, 2,806.00, 2,835.50 and 2,820.50 - a base above the low inside the 2,700-2,850 objective zone. Cardinal rules intact - wave (ii) at 3,289 below the 3,374 origin, wave (iii) ($294.50) longer than wave (i) ($191), wave (iv) at 3,097.50 clear of the 3,183 wave (i) low. 2,760 remains the CANDIDATE wave (v) end; a settled close above 2,994.50 confirms a completed C wave. A settled close back below 2,760 resumes wave (v) toward 2,750-2,700; above 3,097.50 negates this count.")
lt=d['ew']['long_term']
lt['proj']={'bull':[[lt['now_x'],m3],[0.78,3200],[0.9,3400],[1.0,3550]],'base':[[lt['now_x'],m3],[0.78,2900],[0.9,2980],[1.0,3080]],'bear':[[lt['now_x'],m3],[0.8,2633],[1.0,2550]]}
EWP=("REVIEWED 03-DECEMBER ON THE 02-DECEMBER OFFICIAL - COUNT HELD: three-month settled 2,845.00 (+27.00), the highest settle since the 2,760.00 low and a fifth session above it - consistent with a corrective rebound after a wave (v) low, so the base case is unchanged at about 60%. "
 "BASE CASE: wave (v) - and the C wave from 3,374 - completed near 2,760, with a corrective rebound toward 2,894 then 2,994.50-3,097.50. ALTERNATE (about 40%): the bounce is a minor fourth within an unfinished wave (v); a settled close below 2,760 targets 2,700 and 2,633. INVALIDATION: of the count, a settled close above 3,097.50; of the bearish C-wave count, 3,289. Confidence low. ")
EWL=("REVIEWED 03-DECEMBER: three-month at 2,845.00 sits at the top of the 2,700-2,850 completion zone for the correction of the 2,300-3,855 advance and above 2,750, so the base case (about 65%) holds and the alternate toward the 78.6% retracement near 2,633 stays at about 35%. A weekly close above 2,994.50 would favour a completed correction; a weekly close below 2,750 would raise the alternate; the base case loses preference only on a weekly close above 3,110. Confidence moderate. ")
for k,pfx in (('short_term',EWP),('long_term',EWL)):
    w=d['ew'][k]['writeup']; assert w.startswith('REVIEWED 02-DECEMBER'),k
    d['ew'][k]['writeup']=pfx+w[w.index('REVIEWED 28-NOVEMBER'):]
d['ew']['updated']=RD

M={m['name']:m for m in d['macro']}
M['Brent crude ($/bbl)'].update(value="95.3",day="about $95.26 on 03-December (-0.07%, Trading Economics; stats section shows $95.31); Straits brief shows $95.61 at 23:38 UTC 02-December (timestamps differ)",
 note="REFRESHED THURSDAY 03-DECEMBER-2026 (Trading Economics): Brent near $96 after two straight gains as US-Iran clashes over Hormuz kept a geopolitical risk premium, offset by a 3.3m bbl US crude inventory build (EIA), the largest in nearly two months. SOURCE: "+S_BR)
M['US dollar index (DXY)'].update(value="104.96",day="about 104.96 on 03-December (+0.11%, Trading Economics)",
 note="REFRESHED THURSDAY 03-DECEMBER-2026 (Trading Economics): highest since March 2025 on strong US job openings and ISM data; markets put odds of a Fed hike next week above 90% and expect two more in 2027; softer euro-area inflation trimmed ECB hike bets. SOURCE: "+S_TD)
M['EUR/USD'].update(value='1.08640',day="LME fixing on 02-December, down from 1.09090 on 01-December",note="REFRESHED THURSDAY 03-DECEMBER-2026 to the 02-December LME fixing via Westmetall, the same session as the LME board.")

# ---- PREMIUMS: Q1-2027 pending band -> public producer offers ----
pq=d['premium_quarters']; assert pq[-1]=={'q':'Q1-27','v':None,'range':[190,200]}
pq[-1]={"q":"Q1-27","v":None,"range":[195,220]}
d['premium_settlement_src']=["AL Circle - Japan aluminium premium talks begin with Q1-2027 offers of $195-220/t (03-Dec-2026); Q4-2026 settled $255/t (Reuters, 07-Oct-2026)",S_MJ]
d['premium_outlook']=("UPDATE 03-DECEMBER: Q1-2027 JAPANESE PREMIUM OFFERS ARE OUT. Producers have offered $195-220/t, 14-24% below Q4's $255/t (AL Circle, 03-December); the pending Q1-27 band on the chart is updated from S&P Global's earlier participant-expectation range ($190-200/t) to these offers. Buyers are pushing for deeper cuts, citing spot deals below $150/t and weaker US and European premiums, while low Japanese inventories and semiconductor/AI demand support the offers; talks are expected through December. The band is an offer range, not a settlement. ")+d['premium_outlook']
d['premium_drivers'].append({"t":"Q1-2027 MJP offers $195-220/t; buyers push lower","d":"Producers opened Q1-2027 talks at $195-220/t, 14-24% below Q4's $255/t. Buyers cite spot deals below $150/t and falling US and European premiums; low Japanese inventories and semiconductor/AI demand support offers. Talks expected through December.","src":["AL Circle - Japan aluminium premium talks begin with Q1-2027 offers down up to 24% (03-Dec-2026)",S_MJ]})
d['premium_drivers']=d['premium_drivers'][-4:]

# ---- PRODUCER STATUS ----
for p in d['producer_status']:
    p['asof']=RD
    if p['name'].startswith('China operators'):
        p['update']="UPDATED 03-DECEMBER (Trading Economics aluminium page, 02-December): Chinese output is expected to exceed a record 46 Mt this year despite the 45 Mt government capacity cap; Hindalco (02-December, via AL Circle) puts Chinese quarterly output up about 3% to nearly 11 Mt on Yunnan additions, partly offset by Shandong rationalisation. "+p['update']
        p['src']=[L_TE,S_TE]

C=d['caveats']
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE WEDNESDAY 02-DECEMBER-2026 LME OFFICIAL, the latest published session. THIS THURSDAY 03-DECEMBER RUN IS COMPILED AT ABOUT 02:45 LONDON, BEFORE THE RING; Thursday's official prints at 13:20 London, so Wednesday's official is the correct figure to show - nothing was estimated or taken intraday. The board rolled ONE session this run (01-December forms the previous column). "
 "The Trading Economics aluminium reference (about $2,853.45, +0.76% on 02-December) is a reference, not an official, and is cited in text only.")
C[1]=("SOURCE CHECK THIS RUN (03-DECEMBER): the cache-busted Westmetall ENGLISH AND GERMAN overviews were both fetched and AGREE on the full 02-December session (aluminium cash 2,961.00, three-month 2,845.00, stock 212,050; copper 12,296.50/12,330.00; nickel 15,650.00/15,850.00; zinc 3,711.00/3,602.00; lead 1,856.00/1,876.00; tin 41,900.00/41,900.00; EUR/USD MTLE 1.08640). All five per-metal tables were fetched and show 02-December as their newest row.")
C[2]=("COMPENSATING CHECKS: the aluminium, copper, nickel, zinc and lead per-metal tables' 01-December (and aluminium's 25-November to 30-November) rows match the stored series; aluminium's 02-December stock change (-975 t) reconciles with the stored 01-December stock.")
C[3]=("STOCK CHANGES 02-December: aluminium -975 to 212,050 (ten straight draws, new series low); copper +100 to 352,375; nickel +1,122 to 278,256; zinc +175 to 142,650; lead -1,500 to 242,525; tin 3,475.")
C[4]=(f"THE WHOLE BOARD SITS ON ONE UNIFORM SESSION (02-December) AND NO INTRADAY OR UNOFFICIAL MARK IS USED IN IT. LME AVERAGE COLUMNS are the completed NOVEMBER-2026 official means (the prior month; 21 sessions) - aluminium cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}, stock {nov_s:,} t, spread ${nov_sp:,.2f}; copper ${NAV['Copper']:,.2f}, nickel ${NAV['Nickel']:,.2f}, zinc ${NAV['Zinc']:,.2f}, lead ${NAV['Lead']:,.2f}. The EUR/USD average cell still carries the August mean and is labelled as such. Zinc and lead in the history chart use the DECEMBER month-to-date cash average (two sessions, 01-02 December) as their latest point. "
 "The price chart axis (floor 2,600 / ceiling 3,450) brackets cash 2,961.00 and three-month 2,845.00; the stock chart axis floor of 180,000 t leaves 32,050 t headroom below visible stock of 212,050 t; both are re-checked each run.")
C[5]="SPREAD CONVENTION, STATED EVERY RUN BECAUSE IT IS THE MOST MISREAD FIGURE ON THE PAGE: cash ABOVE three-month is BACKWARDATION; cash BELOW three-month is CONTANGO. Cash $2,961.00 against three-month $2,845.00 is therefore a $116.00 BACKWARDATION, up from $87.00 on 01-December. On 02-December the spread WIDENED while three-month ROSE - the SAME direction (cash led). The dashboard uses the settled officials only."
hit=0
for i,cv in enumerate(C):
    if cv.startswith("MACRO ROWS ARE MIXED-SESSION"):
        C[i]=("MACRO ROWS ARE MIXED-SESSION AND LABELLED: Brent (about $95.26 on Trading Economics 03-December, whose own stats section shows $95.31; $95.61 in the Straits brief at 23:38 UTC 02-December - timestamps differ) and the dollar index (about 104.96) are readings for 03-December; TTF and the US ten-year row are CARRIED from earlier sessions (not re-fetched). Trading Economics prices are contract-for-difference references, not official benchmarks; its aluminium page text says the metal 'traded flat' while its quote shows +0.76%, so only the quoted number is cited. The Straits Daily Brief (03-December) is AI-assisted; its transit figure (29-November) is four days old, its AIS holding count (65) likely undercounts, the IRGC mine claim is its own tally, and the New York Times report of Iran striking ships and US drones is single-source."); hit+=1
    elif cv.startswith("FETCH NOTE"):
        C[i]=("FETCH NOTE 03-DECEMBER (THURSDAY, PRE-RING): no authorised fetch was blocked. Westmetall EN and DE overviews and all five per-metal tables, Trading Economics aluminium/Brent/dollar, AL Circle news (Q1-2027 MJP offers, Hindalco deficit view, EU CBAM extension, LME brand-fee consultation), SMM news (no aluminium or input items dated 02-03 December) and the Straits Daily Brief (03-December) were fetched. Q1-2027 JAPANESE PREMIUM: the pending band now uses the publicly reported producer offers ($195-220/t, AL Circle 03-December), replacing S&P Global's earlier expectation range; producers making the offers were not named. No inputs hist mark other than the Copper roll was appended; no earnings_history back-fill this run."); hit+=1
assert hit==2,hit

d['so_what']={"line":"Aluminium rebounded on 2 December - cash +$56 to $2,961 and three-month +$27 to $2,845 - with the cash premium re-widening to $116 and LME stocks at a new 212,050 t low, while Japan's Q1-2027 premium offers opened 14-24% lower at $195-220/t.",
 "points":[
 "WHAT MOVED: the board rolled to Wednesday 02-December. Cash rose $56.00 to $2,961.00 and three-month $27.00 to $2,845.00, so the backwardation (cash above three-month) widened to $116.00 from $87.00 - spread and forward moved the same way. Visible LME stock fell 975 t to a 212,050 t series low, a tenth straight draw. Copper and lead edged up, zinc was flat and nickel fell about 2%.",
 "WHY: bargain buying after a 13-month low and a still-tight prompt, against a heavy supply backdrop - EGA's Al Taweelah restart is at 75% and Chinese output is seen above a record 46 Mt. The dollar near 104.96, its highest since March 2025, with a Fed hike next week priced at above 90% odds, caps the upside.",
 "48H DEVELOPMENTS: Q1-2027 Japanese premium offers of $195-220/t (Q4 $255/t), with buyers pushing lower after spot deals below $150/t. Hindalco sees a 0.8 Mt global deficit in 2026. The EU provisionally extended CBAM to 417 downstream products, including aluminium goods, from 2028. Hormuz stays closed, with an LNG tanker hit by a projectile on 02-December and Brent near $95-96.",
 "WHAT TO WATCH: Thursday's official against $2,760 (a settle below resumes the decline) and $2,894 / $2,994.50 (a settle above $2,994.50 would mark a low); whether the backwardation holds above $100; US payrolls this week; the Fed on 9-December; the Q1-2027 MJP settlement."]}

d['feed']=([
 {"when":"Wed 02-Dec","impact":"Bullish","text":"02-DECEMBER OFFICIAL: cash $2,961.00 (+$56.00); three-month $2,845.00 (+$27.00); backwardation $116.00 (from $87.00); stock -975 t to a new 212,050 t low."},
 {"when":"Thu 03-Dec","impact":"Bearish","text":"MJP Q1-2027: producer offers $195-220/t, 14-24% below Q4's $255/t; buyers push lower (AL Circle)."},
 {"when":"Wed 02-Dec","impact":"Bullish","text":"HINDALCO: global aluminium deficit seen widening to 0.8 Mt in 2026 on Middle East disruption and Mozal closure (AL Circle)."},
 {"when":"Wed 02-Dec","impact":"Mixed","text":"EU CBAM: provisional deal to extend to 417 downstream products incl. aluminium goods from 2028 (AL Circle)."},
 {"when":"Wed 02-Dec","impact":"Bullish","text":"HORMUZ: closed; LNG tanker hit by projectile exiting the strait (UKMTO via Straits brief); Brent near $95-96."},
]+d['feed'])[:12]

d['news']=[
 {"theme":"LME","horizon":"Immediate","impact":"Bullish","url":W,
  "headline":f"LME ALUMINIUM REBOUNDS AS PROMPT PREMIUM RE-WIDENS. The Wednesday 02-December official put cash at $2,961.00 (+$56.00) and three-month at $2,845.00 (+$27.00), a $116.00 backwardation (from $87.00) - forward and spread moved in the same direction; visible stock fell to a 212,050 t series low after ten straight draws. November's completed official means were cash ${nov_c:,.2f} and three-month ${nov_m:,.2f}."},
 {"theme":"Premiums","horizon":"0-3 months","impact":"Bearish","url":S_MJ,
  "headline":"Q1-2027 JAPANESE PREMIUM OFFERS OPEN 14-24% LOWER (AL Circle, 03-December): producers offered $195-220/t against Q4's $255/t; Japanese buyers are pushing for deeper cuts after spot deals below $150/t and weaker US and European premiums, while low Japanese inventories and semiconductor/AI demand support offers. Talks are expected to continue through December."},
 {"theme":"Balance","horizon":"0-3 months","impact":"Bullish","url":S_HI,
  "headline":"HINDALCO SEES 0.8 Mt GLOBAL DEFICIT IN 2026 (AL Circle, 02-December): quarterly deficit about 0.5 Mt as ex-China output fell 6% to about 8 Mt on Middle East disruption and the Mozal closure, while Chinese output rose about 3% to nearly 11 Mt; restarts and new supply expected to gradually improve the balance."},
 {"theme":"Policy","horizon":"1-5 years","impact":"Mixed","url":S_CB,
  "headline":"EU TO EXTEND CBAM TO 417 DOWNSTREAM PRODUCTS FROM 2028 (AL Circle, 02-December): a provisional agreement between EU governments and Parliament brings aluminium goods into the carbon border levy from 01-January-2028, lifting covered import value from EUR 111bn to EUR 265bn; formal adoption and the full product list are pending."},
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish","url":S_ST,
  "headline":"HORMUZ STILL CLOSED (Straits Daily Brief, 03-December): 3 transits on 29-November vs 85/day pre-crisis; 65 AIS-visible vessels holding (likely undercount); UKMTO reports an LNG tanker hit by an unknown projectile exiting the strait on 02-December; the IRGC claims three tankers struck mines; no diplomacy developments. Brent near $95-96 (Trading Economics, 03-December)."},
 {"theme":"Macro","horizon":"Immediate","impact":"Bearish","url":S_TD,
  "headline":"DOLLAR AT HIGHEST SINCE MARCH 2025 (Trading Economics, 03-December): the index rose to about 104.96 on strong US job openings and ISM data; markets put odds of a Fed hike at next week's meeting above 90%, with two more hikes expected in 2027."},
 {"theme":"Supply","horizon":"0-3 months","impact":"Bearish","url":S_TE,
  "headline":"BARGAIN BUYING MEETS SUPPLY GROWTH (Trading Economics, 02-December): London aluminium rose toward $2,870 after a slide to a 13-month low, but EGA's 75% restoration, the LME's move toward approving deliveries from a new Indonesian smelter and Chinese output seen above a record 46 Mt despite the 45 Mt cap limited gains."},
 {"theme":"LME","horizon":"0-3 months","impact":"Mixed","url":S_LB,
  "headline":"LME PROPOSES 70% CUT IN BRAND APPLICATION FEES (AL Circle, 02-December): one-off fee to $20,000 with volume-based annual charges (indicatively $0.14/t for primary aluminium), new brands exempt for three years; consultation to 29-January-2027, effective July-2027 if adopted."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

d['sources'].insert(0,["Westmetall - LME official prices and stocks, 02-Dec-2026 session (EN and DE overviews agree; all five per-metal tables newest row 02-Dec)",W])
for x in ([L_ST,S_ST],[L_BR,S_BR],[L_TD,S_TD],[L_TE,S_TE],[L_MJ,S_MJ],[L_HI,S_HI],[L_CB,S_CB],[L_LB,S_LB]): d['sources'].append(x)
for x in ([L_ST,S_ST],[L_BR,S_BR],[L_TD,S_TD],[L_MJ,S_MJ],[L_HI,S_HI],[L_CB,S_CB]): d['outlook']['sources'].append(x)

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-12-01',2905.0,2818.0,213025]
ph['rows'][-1]=['2026-12-02',cash,m3,stk]; ph['updated']=RD   # same week (w/c 30-Nov): replace
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok',tl,resid,round(share,1),mh['al'][-1],mh['zn'][-1],mh['pb'][-1])
