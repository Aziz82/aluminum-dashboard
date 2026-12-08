# Daily data refresh - 2026-12-08 (TUESDAY, ~02:40 UTC; before Tuesday's ring). Board ROLLED ONE SESSION to the MONDAY 07-Dec LME official.
# Cache-busted EN + DE overviews agree on 07-Dec (Al cash 2,960.50 / 3M 2,816.50 / stock 211,350; MTLE 1.08640); Al/Cu/Ni/Zn/Pb per-metal tables
# all show 07-Dec as newest row with 04-Dec rows matching stored values. Spread NARROWED 155.50 -> 144.00 while three-month FELL (-25.50) -> SAME direction.
# No EW trigger (2,760 < 2,816.50 < 2,994.50). New week (w/c 07-Dec) -> price_history row appended.
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-12-08'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"
S_ST="https://straits.live/briefs/2026-12-08"; L_ST="Straits Daily Brief - Strait of Hormuz, 08-Dec-2026 (effectively closed; 3 transits on 29-Nov per IMF PortWatch vs 85/day pre-crisis; 123 AIS-visible vessels holding at 00:00 UTC (a floor); LNG tanker ablaze after a projectile strike off Oman (gCaptain/Anadolu); UKMTO projectile strike on a tanker off Khor Fakkan; IRGC claim of mine strikes on four tankers unconfirmed; Iran renews offer to reopen within two days if US meets conditions - not accepted; AI-assisted)"
S_BR="https://tradingeconomics.com/commodity/brent-crude-oil"; L_BR="Trading Economics - Brent about $89.47/bbl on 08-Dec-2026 (-0.47%; a third straight daily fall); Middle East flows near 80% of pre-war in November; Saudi cut Asian OSPs; IEA/Goldman/JPMorgan/Macquarie flag a possible 2027 surplus"
S_TD="https://tradingeconomics.com/united-states/currency"; L_TD="Trading Economics - Dollar index about 104.73 on 08-Dec-2026 (+0.05%); a 25 bp Fed hike this week priced at about 95%; US CPI due Thursday"
S_TE="https://tradingeconomics.com/commodity/aluminum"; L_TE="Trading Economics - Aluminum about $2,796.25/t on 07-Dec-2026 (-1.92%; CFD reference, not an official); EGA Al Taweelah smelter 75% restored, full capacity expected Q1-2027; LME moving to approve deliveries from a major new Indonesian smelter; China output on track above a record 46 Mt"
S_EGA="https://www.alcircle.com/news/ega-restores-al-taweelah-alumina-refinery-to-full-production-backed-by-4-9mt-guinea-bauxite-deal-122254"; L_EGA="AL Circle (07-Dec-2026) - EGA restores the Al Taweelah alumina refinery to full production (about 50% in early July, about 70% early September, full in early December; 2.4 Mt in 2025); CBG Guinea bauxite agreement renewed at up to 4.9 Mt/yr to 2044"
S_NA="https://www.alcircle.com/news/nalco-sees-middle-east-alumina-demand-rebound-as-prices-rise-to-400-per-tonne-122263"; L_NA="AL Circle (07-Dec-2026) - NALCO: Middle East alumina demand rebounding as Gulf smelters ramp up; spot tender prices about $400/t in November, at least $80/t above Q1; Middle East alumina now routed outside Hormuz"
S_RT="https://www.alcircle.com/news/rio-tinto-links-gladstone-aluminium-operations-to-1-1-gw-solar-project-under-long-term-renewable-energy-deal-122255"; L_RT="AL Circle (07-Dec-2026) - Rio Tinto signs a 25-year PPA for the planned 1.1 GW Upper Calliope solar farm to supply its Gladstone alumina and aluminium operations; financial close early 2027, operations 2029"
S_MJ="https://rallies.ai/news/global-aluminium-producers-seek-q1-premiums-of-195-220t-from-japan-buyers-01a79259a3d4704a"; L_MJ="Reuters via rallies.ai - Global aluminium producers seek Q1-2027 premiums of $195-220/t from Japan buyers; buyers cite spot deals below $150/t; no settlement found by 08-Dec extended search"

def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==2997.5 and B['LME 3-month']['cur']==2842.0
nov_c,nov_m,nov_s,nov_sp=B['LME Cash settlement']['avg'],B['LME 3-month']['avg'],B['LME warehouse stock (t)']['avg'],B['Cash-to-3M spread']['avg']
NAV={m['name']:m['avg'] for m in d['metals_detail']}
pc,pm,ps=2997.5,2842.0,211600
cash,m3,stk=2960.5,2816.5,211350
spr=cash-m3; psp=pc-pm; assert spr==144.0 and psp==155.5 and ps-250==stk
ytd=(m3/3010.5-1)*100
CU=(12075.5,12145.0,340650); NI=(15270.0,15490.0,278010); ZN=(3506.0,3510.0,142525); PB=(1857.0,1881.0,240100)
CU0=(12106.5,12175.0,343825); NI0=(15430.0,15620.0,278010); ZN0=(3538.5,3541.5,142100); PB0=(1860.0,1887.0,241375)
R=d['metals_series']['rows']; assert d['metals_series']['asof']=='2026-12-04'
for k,c0 in (('CU',CU0),('NI',NI0),('ZN',ZN0),('PB',PB0)): assert R[k][-1]==c0[0],k

VER=("COMPILED TUESDAY 08-DECEMBER-2026 ABOUT 02:40 LONDON, BEFORE TUESDAY'S RING. THE BOARD IS THE MONDAY 07-DECEMBER-2026 LME OFFICIAL - THE LATEST PUBLISHED SESSION; it ROLLED ONE SESSION this run (the Friday 04-December official is the PREVIOUS column). Tuesday's official prints at 13:20 London. "
 "COMPLETENESS CHECKS: (1) the cache-busted Westmetall ENGLISH AND GERMAN overviews were BOTH fetched and AGREE on the full 07-December official for all metals with stocks and FX (EUR/USD MTLE 1.08640); (2) the aluminium, copper, nickel, zinc and lead per-metal daily tables all show 07-December as their newest row and their 04-December rows match the stored values; (3) aluminium stock reconciles (-250 t). "
 "The whole board sits on ONE UNIFORM SESSION (07-December). AVERAGE COLUMNS remain the completed NOVEMBER-2026 official means (21 sessions, 02- to 30-November) - the prior-month average.")
ALT=(f" MONDAY 07-DECEMBER (the board): CASH SETTLED $2,960.50, DOWN $37.00 FROM FRIDAY'S $2,997.50; THREE-MONTH SETTLED $2,816.50, DOWN $25.50 OR {(m3/pm-1)*100:.2f}% FROM $2,842.00 - $56.50 above the 2,760.00 low and $77.50 below the 2,894 weekly 61.8%; $194.00 BELOW the first-published 2026 three-month official of $3,010.50 (year to date {ytd:+.2f}%). "
 "THE BACKWARDATION NARROWED $11.50 TO $144.00 - a thirty-eighth straight backwardation and the twenty-seventh above $15.00. Three-month FELL and the spread NARROWED - the SAME direction (cash led the fall). "
 "VISIBLE LME STOCK FELL 250 t TO 211,350 t - thirteen straight draws and a NEW SERIES LOW. The Trading Economics aluminium reference showed about $2,796.25 (-1.92%) on 07-December - a CFD reference, cited in text only.")
d['kpi_cards']=[
 {"label":"LME CASH ($/t)","value":"2,960.5","pos":False,"delta":VER+ALT+f" November's official cash mean was ${nov_c:,.2f}; cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it."},
 {"label":"LME 3-MONTH ($/t)","value":"2,816.5","pos":False,"delta":VER+ALT+" ELLIOTT: three-month eased to 2,816.50, an eighth session holding above the 2,760.00 settlement of 25-November; no rule break and no trigger - the low is a CANDIDATE wave (v) end but is not promoted to a confirmed pivot until a settled close back above 2,994.50 (completed C wave). A settled close below 2,760 resumes wave (v); above 3,097.50 negates the count; daily invalidation of the bearish count remains 3,289."},
 {"label":"CASH-TO-3M SPREAD ($/t)","value":"+144.0","pos":True,"delta":VER+f" CONVENTION: CASH ABOVE THREE-MONTH IS BACKWARDATION; CASH BELOW THREE-MONTH IS CONTANGO. Cash $2,960.50 against three-month $2,816.50 is a $144.00 BACKWARDATION, down $11.50 from $155.50 on 04-December. THREE-MONTH FELL AND THE SPREAD NARROWED (SAME DIRECTION). It stays above the published $15.00 reversal condition for a twenty-seventh session and is a thirty-eighth straight backwardation; a contango beyond $24.50 would reverse the structural signal. The completed November mean spread was a ${nov_sp:,.2f} backwardation."},
 {"label":"LME STOCK (t)","value":"211,350","pos":True,"delta":VER+f" VISIBLE LME ALUMINIUM STOCK FELL 250 t TO 211,350 t ON 07-DECEMBER - thirteen straight draws and a NEW SERIES LOW. November's mean stock was {nov_s:,} tonnes; the level is {nov_s-stk:,} t below it."},
]
d['benchmark']=[
 {"name":"LME Cash settlement","cur":cash,"prev":pc,"avg":nov_c,"note":VER+ALT+f" AVERAGE COLUMN = the completed NOVEMBER-2026 official cash mean of ${nov_c:,.2f} (21 sessions); cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it. PREVIOUS COLUMN = the 04-December official."},
 {"name":"LME 3-month","cur":m3,"prev":pm,"avg":nov_m,"note":VER+f" THREE-MONTH SETTLED $2,816.50, DOWN $25.50 FROM THE 04-DECEMBER $2,842.00 - $56.50 above the 2,760.00 low, $77.50 BELOW the 2,894 weekly 61.8% and $178.00 BELOW 2,994.50; $194.00 BELOW the 02-January three-month official (year-to-date {ytd:+.2f}%). AVERAGE COLUMN = the completed NOVEMBER-2026 official three-month mean of ${nov_m:,.2f}; three-month sits ${abs(nov_m-m3):,.2f} "+("below" if m3<nov_m else "above")+" it."},
 {"name":"LME warehouse stock (t)","cur":stk,"prev":ps,"avg":nov_s,"note":VER+f" STOCK DOWN 250 t TO 211,350 t on 07-December - thirteen straight draws and a NEW SERIES LOW. AVERAGE COLUMN = the November-2026 mean of {nov_s:,} tonnes; level {nov_s-stk:,} tonnes below it."},
 {"name":"Cash-to-3M spread","cur":spr,"prev":psp,"avg":nov_sp,"note":VER+f" A $144.00 BACKWARDATION, DOWN $11.50 FROM $155.50 ON 04-DECEMBER. CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. AVERAGE COLUMN = the November-2026 mean spread of ${nov_sp:,.2f}. On 07-December cash fell $37.00 and three-month $25.50, so the spread NARROWED in the SAME direction as the forward. REVERSAL CONDITION (a BACKWARDATION BEYOND $15.00 on a settled official): confirmed 23-October, lost 27-October, regained 28-October, lost 29-October, regained 30-October, held every session since - latest $103.00, $155.50 and $144.00."},
 {"name":"EUR/USD LME fixing","cur":1.0864,"prev":1.0803,"avg":1.1465,"note":VER+" THE LME EURO FIXING WAS 1.08640 ON 07-DECEMBER (04-December 1.08030); the dollar index held about 104.73 on 08-December ahead of an expected Fed hike this week (Trading Economics). PREVIOUS COLUMN = the 04-December fixing. AVERAGE CAVEAT: this cell still carries the AUGUST-2026 mean (1.1465) because a full later-month fixing series was not available from the public source; it is labelled rather than estimated."},
]
d['outlook']['forward_path']=[
 {"tenor":"Cash (07-Dec official)","price":"2,960.5","basis":"THE MONDAY 07-DECEMBER-2026 OFFICIAL CASH SETTLEMENT OF $2,960.50, DOWN $37.00 (04-December $2,997.50). Next print Tuesday 08-December 13:20 London."},
 {"tenor":"3-month (07-Dec official)","price":"2,816.5","basis":"THE 07-DECEMBER-2026 OFFICIAL THREE-MONTH OF $2,816.50, DOWN $25.50 - $56.50 above the 2,760.00 low and $77.50 below 2,894."},
 {"tenor":"Cash-to-3M structure","price":"+144.0 (BACKWARDATION)","basis":"A $144.00 BACKWARDATION, narrowed from $155.50; cash led a fall in which the forward and the spread moved the same way on 07-December."},
 {"tenor":"Visible LME stock","price":"211,350 t","basis":f"DOWN 250 t on 07-December, thirteen straight draws and a new series low; November mean {nov_s:,} t."},
]
d['outlook']['curve_note']=("THE PROMPT PREMIUM EASED BUT STAYS WIDE. On the 07-December official cash $2,960.50 sits $144.00 ABOVE three-month $2,816.50, a BACKWARDATION narrowed from $155.50 on 04-December (the LME cut its aluminium Tom-Next lending threshold from 50% to 30% on 25-November). "
 "CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. Since 30-October every session has been a backwardation above $15.00; the recent sequence read $87.00, $116.00, $103.00, $155.50 and now $144.00. "
 f"READ: cash fell $37.00 and the forward $25.50 - the spread and the three-month moved in the SAME direction - while visible stock drew for a thirteenth session to a 211,350 t series low. The completed November mean spread was ${nov_sp:,.2f}; a contango beyond $24.50 would be the bearish structural confirmation.")
assert d['chart_price_axis']==[2600,3450] and d['chart_stock_axis']==[180000,255000]
ls=d['lme_series']; assert ls[-1][0]=='04-Dec' and len(ls)==15
d['lme_series']=ls[1:]+[["07-Dec",cash,m3,stk]]
assert all(180000<r[3]<255000 and 2600<r[1]<3450 and 2600<r[2]<3450 for r in d['lme_series'])
d['metals_board']=[
 {"name":"Aluminium","price":m3,"day":round((m3/pm-1)*100,2),"ytd":round(ytd,2)},
 {"name":"Copper","price":CU[1],"day":round((CU[1]/CU0[1]-1)*100,2),"ytd":round((CU[1]/12511-1)*100,2)},
 {"name":"Nickel","price":NI[1],"day":round((NI[1]/NI0[1]-1)*100,2),"ytd":round((NI[1]/16915-1)*100,2)},
 {"name":"Zinc","price":ZN[1],"day":round((ZN[1]/ZN0[1]-1)*100,2),"ytd":round((ZN[1]/3130.5-1)*100,2)},
 {"name":"Lead","price":PB[1],"day":round((PB[1]/PB0[1]-1)*100,2),"ytd":round((PB[1]/2008-1)*100,2)}]
mh=d['metals_history']; assert mh['labels'][-1]=='now'
mh['al'][-1]=round(mh['al'][-1]*m3/pm,1); mh['cu'][-1]=round(mh['cu'][-1]*CU[1]/CU0[1],1); mh['ni'][-1]=round(mh['ni'][-1]*NI[1]/NI0[1],1)
ZN4=[3707.0,3711.0,3525.5,3538.5]; PB4=[1843.0,1856.0,1837.5,1860.0]   # Dec MTD 4 -> 5 sessions
mh['zn'][-1]=round(mh['zn'][-1]*((sum(ZN4)+ZN[0])/5)/(sum(ZN4)/4),1); mh['pb'][-1]=round(mh['pb'][-1]*((sum(PB4)+PB[0])/5)/(sum(PB4)/4),1)
ms=d['metals_series']
for k,c in (('CU',CU),('NI',NI),('ZN',ZN),('PB',PB)): R[k]=R[k][1:]+[c[0]]; assert len(R[k])==15
ms['asof']='2026-12-07'
ms['basis']=("Last fifteen PUBLISHED LME official cash sessions per metal, ending MONDAY 07-DECEMBER-2026 (the latest published session). THE WINDOW ROLLED ONE SESSION THIS RUN: 16-November dropped and 07-December appended, so the window is 17-November to 07-December. The 07-December points were read directly from the Westmetall copper, nickel, zinc and lead per-metal tables on 08-December, whose 04-December rows match the stored series.")
ms['src']=["Westmetall - LME official cash settlements, per-metal tables and English/German overviews (07-December-2026 session)",W]
AVGNOTE=" AVERAGE COLUMN: the completed NOVEMBER-2026 mean of official cash (21 sessions, 02- to 30-November, from the Westmetall per-metal table) - the prior-month average for December. No reference or contract-for-difference mark is used in this panel."
def chg(a,b): return "unchanged" if a==b else f"{'up' if a>b else 'down'} ${abs(a-b):,.2f} or {abs(a/b-1)*100:.2f}%"
MD=[
 ("Copper",CU,CU0," STRUCTURE: a $69.50 CONTANGO (04-December a $68.50 contango). Stock fell 3,175 t to 340,650 t."),
 ("Nickel",NI,NI0," STRUCTURE: CONTANGO $220.00 (04-December $190.00). Stock unchanged at 278,010 t."),
 ("Zinc",ZN,ZN0," STRUCTURE: a $4.00 CONTANGO (04-December a $3.00 contango). Stock rose 425 t to 142,525 t. Zinc remains the strongest metal on this board year to date."),
 ("Lead",PB,PB0," STRUCTURE: CONTANGO $24.00 (04-December $27.00). Stock fell 1,275 t to 240,100 t."),
]
CROSS=(f" CROSS-METAL 07-DECEMBER: broadly lower - three-month aluminium {(m3/pm-1)*100:+.2f}%, copper {(CU[1]/CU0[1]-1)*100:+.2f}%, nickel {(NI[1]/NI0[1]-1)*100:+.2f}%, zinc {(ZN[1]/ZN0[1]-1)*100:+.2f}% and lead {(PB[1]/PB0[1]-1)*100:+.2f}%, with the dollar index near 104.7 ahead of an expected Fed hike this week (Trading Economics). The LME euro fixing was 1.0864.")
d['metals_detail']=[{"name":n,"cash":c[0],"m3":c[1],"avg":NAV[n],"src":VER+AVGNOTE+f" {n.upper()} 07-DECEMBER: cash ${c[0]:,.2f}, {chg(c[0],c0[0])} from 04-December; three-month ${c[1]:,.2f}, {chg(c[1],c0[1])}."+txt+f" November cash mean ${NAV[n]:,.2f}; cash sits ${abs(c[0]-NAV[n]):,.2f} "+("above" if c[0]>NAV[n] else "below")+" it."+CROSS,"src_url":W} for (n,c,c0,txt) in MD]

for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1][0]=='04-Dec' and i['hist'][0][0]=='16-Nov'
        i['hist']=i['hist'][1:]+[["07-Dec",CU[0]]]; assert i['hist'][0][0]=='17-Nov' and [v for _,v in i['hist']]==R['CU']
        i['val']="~12,145.00 (3M); 12,075.50 (cash) $/t"; i['ratio']="~12,075.50 $/t cash vs LME 3M 12,145.00 $/t"; i['trend']='down'
        i['src']=("LME official cash settlement, rolled ONE SESSION to the MONDAY 07-DECEMBER-2026 session at $12,075.50 (04-December $12,106.50). 16-November dropped and 07-December appended, so the series is the last fifteen published official cash sessions, 17-November to 07-December - the same window as the LME Board sparklines. Official settlement only, from the Westmetall copper per-metal table. "
                  f"Copper structure for context: a $69.50 contango on 07-December; stock 340,650 t; November official cash mean ${NAV['Copper']:,.2f}.")
d['inputs_summary']=("UPDATE 08-DECEMBER: Copper rolled one session to the Monday 07-December LME official cash of $12,075.50 (window 17-November to 07-December). No new carbon, fluoride, silicon or magnesium mark was located on SMM or AL Circle (gaps stay gaps). Alumina: NALCO reports spot tender prices near $400/t in November with Middle East demand rebounding (AL Circle, 07-December); EGA's Al Taweelah refinery is back at full production. Energy: Brent eased to about $89.5 on 08-December, a third daily fall (Trading Economics). "+d['inputs_summary'])

tl=0.5*cash; resid=2403-tl; share=tl/2403*100
N1="COMPILED MONDAY 07-DECEMBER-2026 BEFORE THE MONDAY RING (LME BOARD CARRIED ON THE FRIDAY 04-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)."
X1="COMPILED TUESDAY 08-DECEMBER-2026 BEFORE THE TUESDAY RING (LME BOARD ROLLED TO THE MONDAY 07-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)."
ALR=f"{404/m3*100:.2f}%"
REPL=[(N1,X1),
 ("0.50 times the 04-December official cash of $2,997.50, or $1,498.75, UP $43.50 against the 03-December figure used previously",f"0.50 times the 07-December official cash of $2,960.50, or ${tl:,.2f}, DOWN ${1498.75-tl:,.2f} against the 04-December figure used previously"),
 ("residual market leg of $904.25, so 62.4%",f"residual market leg of ${resid:,.2f}, so {share:.1f}%"),
 ("against the 04-December aluminium three-month of $2,842.00 is 14.22%",f"against the 07-December aluminium three-month of $2,816.50 is {ALR}"),
 ("REVIEWED 07-DECEMBER: no newer public disclosure","REVIEWED 08-DECEMBER: no newer public disclosure"),
 ("REVIEWED 07-DECEMBER. NO NEW DATED","REVIEWED 08-DECEMBER. NO NEW DATED")]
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

d['lme_commentary']=("CASH-LED DIP; PROMPT PREMIUM STAYS WIDE AS STOCKS KEEP DRAWING. Monday 07-December: cash $2,960.50 (-$37.00), three-month $2,816.50 (-$25.50), backwardation $144.00 (from $155.50) - the forward and the spread moved in the SAME direction - and visible stock 211,350 t, a thirteenth straight draw and a new series low. "
 "Three-month gave back most of Friday's gain and sits $56.50 above the 2,760.00 low, below the 2,894 weekly 61.8% and well below 2,994.50. Base metals fell across the board; the dollar index held near 104.7 ahead of an expected 25 bp Fed hike this week (about 95% priced). "
 f"Average columns are the completed November means (cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}); three-month sits ${nov_m-m3:,.2f} below its November average. Upstream, LME alumina at $404/t (01-December) puts the alumina-to-metal ratio at about {ALR}; NALCO reports spot tenders near $400/t and EGA's Al Taweelah refinery is back at full production.")
d['net_read']=("NET: BEARISH-TO-NEUTRAL ON THE FORWARD; PROMPT SUPPORT INTACT. Against: three-month at $2,816.50, $194.00 below the 2026 starting official and under the 2,894 weekly 61.8% and its November mean; the dollar near 104.7 with a Fed hike about 95% priced this week; Q1-2027 Japanese premium offers of $195-220/t, 14-24% below Q4, with buyers citing spot below $150; Gulf supply returning (EGA smelter 75% restored, its alumina refinery now at full production; Chinese output seen above 46 Mt); Brent down three sessions to about $89.5. "
 "Supportive: a $144.00 backwardation, visible stock at a 211,350 t series low after thirteen draws, LME alumina above $400/t lifting smelter costs, and Hormuz still closed with new tanker strikes reported.")
d['bottom_line']=("BOTTOM LINE: the board rolled to Monday 07-December - cash $2,960.50 (-$37.00), three-month $2,816.50 (-$25.50, $56.50 above the 2,760.00 low), a $144.00 backwardation and visible stock at a 211,350 t series low. "
 "Scenario weights hold at 10% bull / 30% base / 60% bear (no pre-registered trigger fired). A settled close back above 2,994.50 would mark a completed C wave; below 2,760 resumes wave (v); above 3,097.50 negates the count; daily invalidation 3,289. Next print Tuesday 08-December 13:20 London; the Fed decides 9-December (a 25 bp hike about 95% priced); US CPI Thursday; Q1-2027 MJP offers are $195-220/t with no settlement yet.")
c2=d['commercial']
a0=c2.find("FIRST, THE PROMPT PREMIUM RE-WIDENED:"); a1=c2.find("SECOND,",a0); assert a0>=0 and a1>a0
c2=c2[:a0]+"FIRST, THE PROMPT PREMIUM EASED BUT STAYS WIDE: on 07-December cash settled $2,960.50 and three-month $2,816.50, leaving a $144.00 backwardation (from $155.50 on 04-December and $103.00 on 03-December); nearby metal carries a large premium over forward metal, so there is no carry reward for holding stock, and visible LME stock drew for a thirteenth session to a 211,350 t series low. "+c2[a1:]
o="the tariff leg of the US Midwest duty-paid premium is $1,498.75 on 04-December cash, 62.4% of the $2,403/t premium."
assert o in c2; c2=c2.replace(o,f"the tariff leg of the US Midwest duty-paid premium is ${tl:,.2f} on 07-December cash, {share:.1f}% of the $2,403/t premium.")
b0=c2.find("FOURTH, WATCH THE CALENDAR: "); b1=c2.find("; the dollar index near",b0); assert b0>=0 and b1>b0
c2=c2[:b0]+"FOURTH, WATCH THE CALENDAR: three-month at $2,816.50 and cash at $2,960.50 on 07-December; the Fed decides 9-December with a 25 bp hike about 95% priced and US CPI follows on Thursday (Trading Economics 08-December); Q1-2027 Japanese premium talks (offers $195-220/t, no settlement); the EU's 31-December review point on US duties above 15% on steel and aluminium derivatives; and the EU's provisional extension of CBAM to 417 downstream products, including aluminium goods, from 2028 (AL Circle, 02-December)"+c2[b1:]
d['commercial']=c2

OLD="HELD 05-DECEMBER AT 10/30/60: the 04-December official lifted three-month to $2,842.00 (+$34.50), still between the 2,760.00 low and the 2,994.50 reversal trigger, so no pre-registered trigger fired; the backwardation widened to $155.50. "
NEW="HELD 08-DECEMBER AT 10/30/60: the 07-December official eased three-month to $2,816.50 (-$25.50), still between the 2,760.00 low and the 2,994.50 reversal trigger, so no pre-registered trigger fired; the backwardation narrowed to $144.00. "
for s in d['outlook']['scenarios']:
    assert s['prob']=={'Bull':'10%','Base':'30%','Bear':'60%'}[s['case']] and s['drivers'].startswith(OLD)
    s['drivers']=NEW+s['drivers'][len(OLD):]
for k in ('bull','base','bear'): d['outlook']['scenario_paths'][k][0]=m3

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('THE CONTANGO RISK'):
        r['risk']+=" UPDATE 08-DECEMBER: the backwardation narrowed to $144.00 on 07-December (from $155.50); $168.50 from a $24.50 contango. Trend held at DOWN."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('THE STOCK DRAWDOWN'):
        r['risk']+=" UPDATE 08-DECEMBER: stock fell 250 t to 211,350 t on 07-December, a thirteenth straight draw and a new series low. Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE COST FLOOR'):
        r['risk']+=" UPDATE 08-DECEMBER: Brent fell for a third session to about $89.5 on 08-December as Middle East flows held near 80% of pre-war levels and Saudi Arabia cut Asian prices (Trading Economics); alumina stays near $400/t (NALCO spot tenders, AL Circle 07-December). Trend held at DOWN."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('STRAIT OF HORMUZ'):
        r['risk']+=" UPDATE 08-DECEMBER: Straits Daily Brief - still effectively CLOSED; 123 AIS-visible vessels holding (a floor); an LNG tanker reported ablaze after a projectile strike off Oman (gCaptain/Anadolu); UKMTO reported a projectile strike on a tanker off Khor Fakkan; the IRGC claims mine strikes on four tankers (unconfirmed); Iran renewed an offer to reopen within two days if US conditions are met - not accepted. Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE FEDERAL RESERVE PATH'):
        r['risk']+=" UPDATE 08-DECEMBER: markets price about 95% odds of a 25 bp Fed hike on 9-December, with a small chance of 50 bp; US CPI is due Thursday; the dollar index holds about 104.73 (Trading Economics). Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE GULF SUPPLY PICTURE'):
        r['risk']+=" UPDATE 08-DECEMBER: EGA's Al Taweelah alumina refinery has returned to full production (about 50% in July, 70% in September) and its CBG Guinea bauxite deal was renewed at up to 4.9 Mt/yr to 2044 (AL Circle, 07-December); smelter restoration stays at 75% with full capacity targeted Q1-2027. Trend held at FLAT."; r['trend']='flat'; hit+=1
assert hit==6,hit
hc=0
for cat in d['outlook']['catalysts']:
    if cat['date']=='Daily, from Mon 07-Dec':
        hc+=1; cat['date']='Daily, from Tue 08-Dec'
        cat['event']=("MONDAY 07-DECEMBER OFFICIAL: cash $2,960.50 (-$37.00); three-month $2,816.50 (-$25.50; $56.50 above the 2,760.00 low); backwardation $144.00; stock a new 211,350 t low. NEXT: Tuesday 08-December official (13:20 London) - whether three-month holds above 2,760 (a settled close below resumes wave (v)) or recovers toward 2,894 and 2,994.50 (a settled close above it marks a completed C wave); whether the backwardation holds above $15.00; above 3,097.50 negates the count; invalidation 3,289. The Fed on 9-December (25 bp hike about 95% priced); US CPI Thursday 10-December.")
assert hc==1
d['outlook']['ai_analysis'].insert(0,"TUESDAY 08-DECEMBER ON THE MONDAY 07-DECEMBER OFFICIAL: cash fell $37.00 to $2,960.50 and three-month $25.50 to $2,816.50, narrowing the backwardation to $144.00 - spread and forward moved the same way - while visible stock drew for a thirteenth session to a 211,350 t series low. Base metals fell across the board ahead of a Fed hike priced at about 95% for 9-December. Gulf supply keeps normalising (EGA's alumina refinery back at full rate) while Hormuz incidents continue. Weights hold at 10/30/60.")

# ---- ELLIOTT WAVE ----
st=d['ew']['short_term']; nx=st['now_x']
st['proj']={'bull':[[nx,m3],[0.99997,2994.5],[1.0,3100]],'base':[[nx,m3],[0.99997,2894],[1.0,2950]],'bear':[[nx,m3],[0.99997,2760],[1.0,2700]]}
st['fwd_pivots'][0]['w']=("COUNT HELD 08-DECEMBER: three-month settled 2,816.50 on 07-December (-25.50), an eighth settle above the 2,760.00 low of 25-November (sequence 2,820.50, 2,835.50, 2,806.00, 2,818.00, 2,845.00, 2,807.50, 2,842.00, 2,816.50) - a sideways, overlapping base inside the 2,700-2,850 objective zone, capped repeatedly near 2,845. Cardinal rules intact - wave (ii) at 3,289 below the 3,374 origin, wave (iii) ($294.50) longer than wave (i) ($191), wave (iv) at 3,097.50 clear of the 3,183 wave (i) low. 2,760 remains the CANDIDATE wave (v) end; a settled close above 2,994.50 confirms a completed C wave. A settled close back below 2,760 resumes wave (v) toward 2,750-2,700; above 3,097.50 negates this count.")
lt=d['ew']['long_term']
lt['proj']={'bull':[[lt['now_x'],m3],[0.78,3200],[0.9,3400],[1.0,3550]],'base':[[lt['now_x'],m3],[0.78,2900],[0.9,2980],[1.0,3080]],'bear':[[lt['now_x'],m3],[0.8,2633],[1.0,2550]]}
EWP=("REVIEWED 08-DECEMBER ON THE 07-DECEMBER OFFICIAL - COUNT HELD: three-month settled 2,816.50 (-25.50), an eighth session above the 2,760.00 low and a third failure in the 2,842-2,850 area - a sideways, overlapping range that fits a corrective base after a wave (v) low, while the repeated cap keeps the alternate alive. "
 "BASE CASE (about 60%): wave (v) - and the C wave from 3,374 - completed near 2,760, with a corrective rebound toward 2,894 then 2,994.50-3,097.50; a settled close above 2,850 would be the first sign of it. ALTERNATE (about 40%): the range is a minor fourth within an unfinished wave (v); a settled close below 2,760 targets 2,700 and 2,633. INVALIDATION: of the count, a settled close above 3,097.50; of the bearish C-wave count, 3,289. Confidence low. ")
EWL=("REVIEWED 08-DECEMBER: the week w/c 07-December opened at 2,816.50 on the Monday official, still inside the 2,700-2,850 completion zone for the correction of the 2,300-3,855 advance and above 2,750; the last completed weekly close was 2,842.00 (04-December). The base case (about 65%) holds and the alternate toward the 78.6% retracement near 2,633 stays at about 35%. A weekly close above 2,994.50 would favour a completed correction; a weekly close below 2,750 would raise the alternate; the base case loses preference only on a weekly close above 3,110. Confidence moderate. ")
for k,pfx in (('short_term',EWP),('long_term',EWL)):
    w=d['ew'][k]['writeup']; assert w.startswith('REVIEWED 07-DECEMBER'),k
    d['ew'][k]['writeup']=pfx+w[w.index('REVIEWED 05-DECEMBER'):]
d['ew']['updated']=RD

M={m['name']:m for m in d['macro']}
M['Brent crude ($/bbl)'].update(value="89.5",day="about $89.47 on 08-December (-0.47%, Trading Economics; page figures range 89.47-89.57), a third straight daily fall",
 note="REFRESHED TUESDAY 08-DECEMBER-2026 (Trading Economics): Brent fell for a third session as Middle East flows held near 80% of pre-war levels in November, Saudi Arabia cut Asian selling prices to multi-decade lows, and the IEA, Goldman Sachs, JPMorgan and Macquarie flagged a possible surplus next year; reported tanker mine strikes in Hormuz limit the downside. SOURCE: "+S_BR)
M['US dollar index (DXY)'].update(value="104.73",day="about 104.73 on 08-December (+0.05%, Trading Economics)",
 note="REFRESHED TUESDAY 08-DECEMBER-2026 (Trading Economics): the dollar firmed ahead of a Fed decision on 9-December where a 25 bp hike is about 95% priced (small chance of 50 bp); November payrolls unexpectedly fell 6,000; US CPI due Thursday. SOURCE: "+S_TD)
M['EUR/USD'].update(value='1.08640',day="LME fixing on 07-December, up from 1.08030 on 04-December",note="REFRESHED TUESDAY 08-DECEMBER-2026 to the 07-December LME fixing via Westmetall, the same session as the LME board.")

for p in d['producer_status']:
    p['asof']=RD
    if p['name'].startswith('EGA'):
        p['update']=("UPDATED 08-DECEMBER (AL Circle, 07-December): EGA's Al Taweelah ALUMINA REFINERY is back at FULL PRODUCTION (about 50% of installed capacity in early July, about 70% in early September; 2.4 Mt in 2025, 46% of EGA's alumina needs), and EGA renewed its CBG Guinea bauxite supply agreement at up to 4.9 Mt/yr to 2044 (first shipment about 66,000 t in October). Smelter restoration remains 75% with full capacity targeted Q1-2027. "+p['update'])
        p['src']=[L_EGA,S_EGA]
    if p['name'].startswith('China operators'):
        p['src']=[L_TE,S_TE]

C=d['caveats']
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE MONDAY 07-DECEMBER-2026 LME OFFICIAL, the latest published session. THIS TUESDAY 08-DECEMBER RUN IS COMPILED AT ABOUT 02:40 LONDON, BEFORE TODAY'S RING (Tuesday's official prints at 13:20 London), so Monday's official is the latest published figure - nothing was estimated or taken intraday. The board rolled ONE session this run (04-December forms the previous column). "
 "The Trading Economics aluminium reference (about $2,796.25, -1.92% on 07-December) is a reference, not an official, and is cited in text only.")
C[1]=("SOURCE CHECK THIS RUN (08-DECEMBER): the cache-busted Westmetall ENGLISH AND GERMAN overviews were both fetched and AGREE on the full 07-December session (aluminium cash 2,960.50, three-month 2,816.50, stock 211,350; copper 12,075.50/12,145.00; nickel 15,270.00/15,490.00; zinc 3,506.00/3,510.00; lead 1,857.00/1,881.00; tin 41,100.00/40,950.00; EUR/USD MTLE 1.08640). All five per-metal tables were fetched and show 07-December as their newest row.")
C[2]=("COMPENSATING CHECKS: the aluminium, copper, nickel, zinc and lead per-metal tables' 04-December (and aluminium's 30-November to 03-December) rows match the stored series; aluminium's 07-December stock change (-250 t) reconciles with the stored 04-December stock.")
C[3]=("STOCK CHANGES 07-December: aluminium -250 to 211,350 (thirteen straight draws, new series low); copper -3,175 to 340,650; nickel unchanged at 278,010; zinc +425 to 142,525; lead -1,275 to 240,100; tin -50 to 3,405.")
C[4]=(f"THE WHOLE BOARD SITS ON ONE UNIFORM SESSION (07-December) AND NO INTRADAY OR UNOFFICIAL MARK IS USED IN IT. LME AVERAGE COLUMNS are the completed NOVEMBER-2026 official means (the prior month; 21 sessions) - aluminium cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}, stock {nov_s:,} t, spread ${nov_sp:,.2f}; copper ${NAV['Copper']:,.2f}, nickel ${NAV['Nickel']:,.2f}, zinc ${NAV['Zinc']:,.2f}, lead ${NAV['Lead']:,.2f}. The EUR/USD average cell still carries the August mean and is labelled as such. Zinc and lead in the history chart use the DECEMBER month-to-date cash average (five sessions, 01-07 December) as their latest point. "
 "The price chart axis (floor 2,600 / ceiling 3,450) brackets cash 2,960.50 and three-month 2,816.50; the stock chart axis floor of 180,000 t leaves 31,350 t headroom below visible stock of 211,350 t; both are re-checked each run.")
C[5]="SPREAD CONVENTION, STATED EVERY RUN BECAUSE IT IS THE MOST MISREAD FIGURE ON THE PAGE: cash ABOVE three-month is BACKWARDATION; cash BELOW three-month is CONTANGO. Cash $2,960.50 against three-month $2,816.50 is therefore a $144.00 BACKWARDATION, down from $155.50 on 04-December. On 07-December the spread NARROWED while three-month FELL - the SAME direction (cash led). The dashboard uses the settled officials only."
hit=0
for i,cv in enumerate(C):
    if cv.startswith("MACRO ROWS ARE MIXED-SESSION"):
        C[i]=("MACRO ROWS ARE MIXED-SESSION AND LABELLED: Brent (about $89.47 on Trading Economics for 08-December; the page's own figures range 89.47-89.57) and the dollar index (about 104.73, 08-December) are early-session readings; TTF and the US ten-year row are CARRIED from earlier sessions (not re-fetched). Trading Economics prices are contract-for-difference references, not official benchmarks. The Straits Daily Brief (08-December) is AI-assisted; its Brent figures conflict internally ($89.37 vs $89.57; -2.24% vs -3.1%) so none is used as a figure here; its transit figure (29-November) is nine days old, its AIS holding count (123) is a floor, and the IRGC claim of mine strikes on four tankers is unconfirmed by any maritime authority."); hit+=1
    elif cv.startswith("FETCH NOTE"):
        C[i]=("FETCH NOTE 08-DECEMBER (TUESDAY, PRE-RING): no authorised fetch was blocked; mining.com was not attempted (blocked on prior runs; AL Circle covered the same ground). Westmetall EN and DE overviews and all five per-metal tables, Trading Economics aluminium/Brent/dollar, AL Circle news (items dated 07-December: EGA alumina refinery at full production, NALCO alumina demand, Rio Tinto Gladstone solar PPA), SMM news (no new aluminium items dated 07-08 December) and the Straits Daily Brief (08-December) were fetched. Q1-2027 JAPANESE PREMIUM: a fresh extended web search found NO settlement; producer offers remain $195-220/t against buyer reports of spot deals below $150/t, so the offer band is carried as pending. Only the Copper hist roll was appended to inputs; no earnings_history back-fill this run."); hit+=1
assert hit==2,hit

d['so_what']={"line":"Aluminium eased on Monday 7 December - cash -$37 to $2,960.50 and three-month -$25.50 to $2,816.50 - but the cash premium over three-month stays wide at $144 and LME stocks fell for a thirteenth day to a new 211,350 t low, ahead of an expected Fed hike on 9 December.",
 "points":[
 "WHAT MOVED: the board rolled to Monday 07-December. Cash fell $37.00 to $2,960.50 and three-month $25.50 to $2,816.50, so the backwardation (cash above three-month) narrowed to $144.00 from $155.50 - spread and forward moved the same way. Visible LME stock fell 250 t to a 211,350 t series low; copper, nickel, zinc and lead also fell.",
 "WHY: the dollar is firm near 104.7 ahead of a 25 bp Fed hike priced at about 95% for 9-December, and Gulf supply keeps normalising - EGA's Al Taweelah alumina refinery is back at full production and its smelter is 75% restored. Nearby tightness (thirteen straight stock draws) still holds the prompt premium up.",
 "48H DEVELOPMENTS: Hormuz stays effectively closed, with an LNG tanker reported ablaze off Oman and a projectile strike off Khor Fakkan; Brent nonetheless fell a third session to about $89.5 on surplus warnings. NALCO reports alumina spot tenders near $400/t on rebounding Middle East demand. Q1-2027 Japanese premium offers remain $195-220/t (Q4 $255/t) with no settlement.",
 "WHAT TO WATCH: Tuesday's official against $2,760 (a settle below resumes the decline) and $2,850-2,894 / $2,994.50 (a settle above $2,994.50 would mark a low); the Fed on 9-December and US CPI on 10-December; whether the backwardation holds; the Q1-2027 MJP settlement."]}

d['feed']=([
 {"when":"Mon 07-Dec","impact":"Bearish","text":"07-DECEMBER OFFICIAL: cash $2,960.50 (-$37.00); three-month $2,816.50 (-$25.50); backwardation $144.00 (from $155.50); stock -250 t to a new 211,350 t low."},
 {"when":"Mon 07-Dec","impact":"Bearish","text":"EGA: Al Taweelah alumina refinery back at full production; CBG Guinea bauxite deal renewed at up to 4.9 Mt/yr to 2044 (AL Circle)."},
 {"when":"Mon 07-Dec","impact":"Bullish (cost)","text":"ALUMINA: NALCO says Middle East demand rebounding, spot tenders about $400/t in November (AL Circle)."},
 {"when":"Tue 08-Dec","impact":"Bullish","text":"HORMUZ: still closed; LNG tanker ablaze after projectile strike off Oman; UKMTO strike off Khor Fakkan; 123 vessels holding (Straits brief)."},
 {"when":"Tue 08-Dec","impact":"Bearish","text":"MACRO: dollar index about 104.73; 25 bp Fed hike about 95% priced for 9-Dec; Brent about $89.5, third daily fall (Trading Economics)."},
]+d['feed'])[:12]

d['news']=[
 {"theme":"LME","horizon":"Immediate","impact":"Bearish","url":W,
  "headline":f"LME ALUMINIUM EASES; PROMPT PREMIUM STAYS WIDE. The Monday 07-December official put cash at $2,960.50 (-$37.00) and three-month at $2,816.50 (-$25.50), a $144.00 backwardation (from $155.50) - forward and spread moved in the same direction; visible stock fell to a 211,350 t series low after thirteen straight draws. Copper, nickel, zinc and lead all fell. November's completed official means were cash ${nov_c:,.2f} and three-month ${nov_m:,.2f}."},
 {"theme":"Supply","horizon":"0-3 months","impact":"Bearish","url":S_EGA,
  "headline":"EGA RESTORES AL TAWEELAH ALUMINA REFINERY TO FULL PRODUCTION (AL Circle, 07-December): the refinery, shut on 28-March, resumed at about 50% in early July and 70% in early September and reached full capacity in early December (2.4 Mt output in 2025). EGA also renewed its CBG Guinea bauxite agreement at up to 4.9 Mt a year to 2044. Smelter restoration stands at 75%, with full capacity expected in Q1-2027."},
 {"theme":"Alumina","horizon":"0-3 months","impact":"Bullish (cost)","url":S_NA,
  "headline":"NALCO SEES MIDDLE EAST ALUMINA DEMAND REBOUND (AL Circle, 07-December): spot tender prices reached about $400/t in November, at least $80/t above Q1, as Gulf smelters ramp up; Middle East cargoes now route outside the Strait of Hormuz. The region takes 60-70% of NALCO's alumina exports, targeted at about 1.3 Mt in 2026-27."},
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish","url":S_ST,
  "headline":"HORMUZ: LNG TANKER ABLAZE, NEW STRIKE OFF KHOR FAKKAN (Straits Daily Brief, 08-December): the strait remains effectively closed - 3 transits on 29-November vs 85 a day pre-crisis - with 123 AIS-visible vessels holding (a floor). An LNG tanker was reported ablaze after a projectile strike off Oman (gCaptain, Anadolu) and UKMTO reported a projectile strike on a tanker off Khor Fakkan; the IRGC claims mine strikes on four tankers (unconfirmed). Iran renewed an offer to reopen within two days if US conditions are met; Washington has not accepted."},
 {"theme":"Macro","horizon":"Immediate","impact":"Bearish","url":S_TD,
  "headline":"DOLLAR FIRM AHEAD OF EXPECTED FED HIKE (Trading Economics, 08-December): the dollar index held about 104.73 as markets price about 95% odds of a 25 bp hike on 9-December, with a small chance of 50 bp; November's unexpected 6,000 payroll loss has trimmed 2027 hike expectations. US CPI is due Thursday. Brent fell a third session to about $89.5 on surplus warnings."},
 {"theme":"Energy","horizon":"Structural","impact":"Mixed","url":S_RT,
  "headline":"RIO TINTO SIGNS 1.1 GW SOLAR PPA FOR GLADSTONE (AL Circle, 07-December): a 25-year agreement with European Energy for the planned Upper Calliope solar farm in Queensland to supply Rio Tinto's Gladstone alumina refineries and aluminium smelters; financial close is expected in early 2027 and operations in 2029, subject to permitting and grid connection."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

d['sources'].insert(0,["Westmetall - LME official prices and stocks, 07-Dec-2026 session (EN and DE overviews agree; all five per-metal tables newest row 07-Dec)",W])
for x in ([L_ST,S_ST],[L_BR,S_BR],[L_TD,S_TD],[L_TE,S_TE],[L_EGA,S_EGA],[L_NA,S_NA],[L_RT,S_RT],[L_MJ,S_MJ]): d['sources'].append(x)
for x in ([L_ST,S_ST],[L_TD,S_TD],[L_EGA,S_EGA],[L_MJ,S_MJ]): d['outlook']['sources'].append(x)

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-12-04',2997.5,2842.0,211600]
ph['rows'].append(['2026-12-07',cash,m3,stk]); ph['updated']=RD   # new week w/c 07-Dec: append
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok',tl,resid,round(share,1),ALR,mh['al'][-1],mh['zn'][-1],mh['pb'][-1])
