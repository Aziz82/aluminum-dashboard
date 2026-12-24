# Daily data refresh - 2026-12-24 (THURSDAY ~02:40 UTC, before the ring). Westmetall EN + DE overviews (cache-busted) BOTH show WEDNESDAY 23-Dec session (identical);
# EN Al per-metal table newest row 23-Dec (2,770.00 / 2,669.00 / 223,925); 22-/21-/18-/17-/16-Dec rows match stored. MTLE 1.06770. Board ROLLED ONE SESSION.
# Same week (w/c 21-Dec) -> price_history current-week row REPLACED. Spread WIDENED (84.5 -> 101.0) while 3M FELL -> OPPOSITE directions.
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-12-24'; assert d['report_date']=='2026-12-23'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"
STR="https://straits.live/briefs/2026-12-24"
TEA="https://tradingeconomics.com/commodity/aluminum"; TEB="https://tradingeconomics.com/commodity/brent-crude-oil"; TDX="https://tradingeconomics.com/united-states/currency"
TTF="https://tradingeconomics.com/commodity/eu-natural-gas"; TNY="https://tradingeconomics.com/united-states/government-bond-yield"
ALBA="https://www.alcircle.com/news/eu-clears-alba-s-proposed-acquisition-of-france-s-largest-aluminium-smelter-122478"
HIN="https://www.alcircle.com/news/hindalco-plans-inr-500-billion-spend-to-boost-primary-aluminium-production-122477"
LOW="https://www.alcircle.com/news/low-lme-stocks-keep-primary-aluminium-price-premium-at-207-t-122475"
MJP="https://www.mining.com/web/marubeni-sees-japan-aluminum-premiums-at-100-250-in-2027/"
def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==2780.0 and B['LME 3-month']['cur']==2695.5
nov_c,nov_m,nov_s,nov_sp=B['LME Cash settlement']['avg'],B['LME 3-month']['avg'],B['LME warehouse stock (t)']['avg'],B['Cash-to-3M spread']['avg']
NAV={m['name']:m['avg'] for m in d['metals_detail']}
pc,pm,ps=2780.0,2695.5,218325
cash,m3,stk=2770.0,2669.0,223925
spr=cash-m3; psp=pc-pm; assert spr==101.0 and psp==84.5 and ps+5600==stk
ytd=(m3/3010.5-1)*100; dpct=(m3/pm-1)*100
CU=(11843.0,11911.0,349800); NI=(14740.0,14950.0,260472); ZN=(3622.0,3587.0,140650); PB=(1872.5,1882.0,222925)
CU0=(11858.0,11910.0,349825); NI0=(14770.0,14970.0,262746); ZN0=(3565.0,3558.0,142075); PB0=(1854.5,1873.0,224875)
assert CU0[2]-25==CU[2] and NI0[2]-2274==NI[2] and ZN0[2]-1425==ZN[2] and PB0[2]-1950==PB[2]
R=d['metals_series']['rows']; assert d['metals_series']['asof']=='2026-12-22'
for k,c0 in (('CU',CU0),('NI',NI0),('ZN',ZN0),('PB',PB0)): assert R[k][-1]==c0[0],k
ZN_MTD=[3707.0]+list(R['ZN']); PB_MTD=[1843.0]+list(R['PB'])   # Dec 01..22 (16 sessions)
assert len(ZN_MTD)==16 and R['ZN'][0]==3711.0

VER=("COMPILED THURSDAY 24-DECEMBER-2026 (ABOUT 02:40 UTC, BEFORE THE LONDON RING). THE BOARD IS THE WEDNESDAY 23-DECEMBER-2026 LME OFFICIAL - THE LATEST PUBLISHED SESSION; any Thursday official prints after this run, and the London Christmas holidays follow (UK bank holidays Friday 25-December and Monday 28-December). It ROLLED ONE SESSION (the Tuesday 22-December official is the PREVIOUS column). "
 "COMPLETENESS CHECKS: (1) the cache-busted Westmetall ENGLISH and GERMAN overviews BOTH show the full 23-December session for all metals with stocks, stock changes and FX (EUR/USD MTLE 1.06770) and agree figure-for-figure; (2) the cache-busted English aluminium per-metal table shows 23-December as its newest row and its 22-, 21-, 18-, 17- and 16-December rows match the stored series; (3) every metal's stock change reconciles with the stored 22-December stocks. "
 "The whole board sits on ONE UNIFORM SESSION (23-December). AVERAGE COLUMNS remain the completed NOVEMBER-2026 official means (21 sessions) - the prior-month average.")
ALT=(f" WEDNESDAY 23-DECEMBER (the board): CASH SETTLED $2,770.00, DOWN $10.00 FROM TUESDAY'S $2,780.00; THREE-MONTH SETTLED $2,669.00, DOWN $26.50 OR {dpct:+.2f}% - EXACTLY MATCHING the 15-December 2026 low of $2,669.00 (a retest, not a new low) and $341.50 below the first-published 2026 three-month official of $3,010.50 (year to date {ytd:+.2f}%). "
 "THE BACKWARDATION RE-WIDENED $16.50 TO $101.00. Spread and flat price moved in OPPOSITE directions this session (spread up, three-month down). "
 "VISIBLE LME STOCK ROSE 5,600 t TO 223,925 t - the largest daily rise since the 15-December delivery inflow. WEEKLY: the third session of w/c 21-December, below the prior week's $2,713.00 close and the $2,750 weekly trigger.")
d['kpi_cards']=[
 {"label":"LME CASH ($/t)","value":"2,770.0","pos":False,"delta":VER+ALT+f" November's official cash mean was ${nov_c:,.2f}; cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it."},
 {"label":"LME 3-MONTH ($/t)","value":"2,669.0","pos":False,"delta":VER+ALT+" ELLIOTT: the $26.50 fall retests the 2,669 low without breaking it - wave (v) of C remains the base case with 2,633 next, then about 2,600; a settle BELOW 2,669 would confirm the next leg, while a hold here keeps the alternate (a completed throw-over) alive. Trading Economics' aluminium reference showed $2,640.90 (-1.78%) for 23-December, near a 15-month low (a reference only, not an official). A settled close back above 2,850 would signal a throw-over; above 3,097.50 negates the count; daily invalidation of the bearish count remains 3,289."},
 {"label":"CASH-TO-3M SPREAD ($/t)","value":"+101.0","pos":False,"delta":VER+" CONVENTION: CASH ABOVE THREE-MONTH IS BACKWARDATION; CASH BELOW THREE-MONTH IS CONTANGO. Cash $2,770.00 against three-month $2,669.00 is a $101.00 BACKWARDATION, up $16.50 from $84.50 on 22-December. Cash fell $10.00 and three-month fell $26.50, so the spread WIDENED while the forward FELL - OPPOSITE directions this session: the prompt held up better than the forward. A fiftieth straight backwardation; a contango beyond $24.50 would reverse the structural signal. AL Circle (23-December) attributes the persistent premium to low LME stocks. The completed November mean spread was a "+f"${nov_sp:,.2f} backwardation."},
 {"label":"LME STOCK (t)","value":"223,925","pos":True,"delta":VER+f" VISIBLE LME ALUMINIUM STOCK ROSE 5,600 t TO 223,925 t ON 23-DECEMBER, 15,250 t above the 208,675 t series low. November's mean stock was {nov_s:,} tonnes; the level is {nov_s-stk:,} t below it."},
]
d['benchmark']=[
 {"name":"LME Cash settlement","cur":cash,"prev":pc,"avg":nov_c,"note":VER+ALT+f" AVERAGE COLUMN = the completed NOVEMBER-2026 official cash mean of ${nov_c:,.2f}; cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it. PREVIOUS COLUMN = the 22-December official."},
 {"name":"LME 3-month","cur":m3,"prev":pm,"avg":nov_m,"note":VER+f" THREE-MONTH SETTLED $2,669.00, DOWN $26.50 FROM THE 22-DECEMBER $2,695.50 - level with the 15-December $2,669.00 2026 low; $341.50 below the 02-January three-month official (year-to-date {ytd:+.2f}%). AVERAGE COLUMN = the completed NOVEMBER-2026 official three-month mean of ${nov_m:,.2f}; three-month sits ${abs(nov_m-m3):,.2f} below it."},
 {"name":"LME warehouse stock (t)","cur":stk,"prev":ps,"avg":nov_s,"note":VER+f" STOCK UP 5,600 t TO 223,925 t on 23-December, 15,250 t above the 208,675 t series low. AVERAGE COLUMN = the November-2026 mean of {nov_s:,} tonnes; level {nov_s-stk:,} tonnes below it."},
 {"name":"Cash-to-3M spread","cur":spr,"prev":psp,"avg":nov_sp,"note":VER+f" A $101.00 BACKWARDATION, UP $16.50 FROM $84.50 ON 22-DECEMBER. CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. AVERAGE COLUMN = the November-2026 mean spread of ${nov_sp:,.2f}. On 23-December cash fell $10.00 and three-month fell $26.50 - spread and forward moved in OPPOSITE directions. REVERSAL CONDITION (a BACKWARDATION BEYOND $15.00 on a settled official): held every session since 30-October - latest $193.00, $84.50 and $101.00."},
 {"name":"EUR/USD LME fixing","cur":1.0677,"prev":1.0691,"avg":1.1465,"note":VER+" THE LME EURO FIXING WAS 1.06770 ON 23-DECEMBER (22-December 1.06910) - a slightly firmer dollar on the fixing. PREVIOUS COLUMN = the 22-December fixing. AVERAGE CAVEAT: this cell still carries the AUGUST-2026 mean (1.1465) because a full later-month fixing series was not available from the public source; it is labelled rather than estimated."},
]
d['outlook']['forward_path']=[
 {"tenor":"Cash (23-Dec official)","price":"2,770.0","basis":"THE WEDNESDAY 23-DECEMBER-2026 OFFICIAL CASH SETTLEMENT OF $2,770.00, DOWN $10.00 (22-December $2,780.00). UK bank holidays 25- and 28-December."},
 {"tenor":"3-month (23-Dec official)","price":"2,669.0","basis":"THE 23-DECEMBER-2026 OFFICIAL THREE-MONTH OF $2,669.00, DOWN $26.50; level with the $2,669.00 2026 low; next wave target 2,633."},
 {"tenor":"Cash-to-3M structure","price":"+101.0 (BACKWARDATION)","basis":"A $101.00 BACKWARDATION, re-widened from $84.50; spread up while three-month fell - opposite directions."},
 {"tenor":"Visible LME stock","price":"223,925 t","basis":f"UP 5,600 t on 23-December; November mean {nov_s:,} t."},
]
d['outlook']['curve_note']=("THE PROMPT PREMIUM STABILISED. On the 23-December official cash $2,770.00 sits $101.00 ABOVE three-month $2,669.00, a BACKWARDATION up from $84.50 on 22-December, the seventh session under LME Notice 26/298 (halved lending premium, backwardation cap and deferred-delivery fee). "
 "CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. Recent sequence: $212.00, $193.00, $84.50 and now $101.00. "
 "READ: cash fell $10.00 and the forward $26.50 - SPREAD AND FLAT PRICE MOVED IN OPPOSITE DIRECTIONS, the prompt holding up while the forward retested its low, even as visible stock rose 5,600 t. Spreads topped $400/t in November, the highest since 1988; European Aluminium's 17-December letter asks the LME to assess whether market concentration is driving them. Tuesday's collapse was not followed through: the squeeze is easing, not over. "
 f"The completed November mean spread was ${nov_sp:,.2f}; a contango beyond $24.50 would be the bearish structural confirmation.")
assert d['chart_price_axis']==[2500,3450] and d['chart_stock_axis']==[180000,255000]
ls=d['lme_series']; assert ls[-1][0]=='22-Dec' and len(ls)==15
d['lme_series']=ls[1:]+[["23-Dec",cash,m3,stk]]
assert all(180000<r[3]<255000 and 2500<r[1]<3450 and 2500<r[2]<3450 for r in d['lme_series'])
d['metals_board']=[
 {"name":"Aluminium","price":m3,"day":round(dpct,2),"ytd":round(ytd,2)},
 {"name":"Copper","price":CU[1],"day":round((CU[1]/CU0[1]-1)*100,2),"ytd":round((CU[1]/12511-1)*100,2)},
 {"name":"Nickel","price":NI[1],"day":round((NI[1]/NI0[1]-1)*100,2),"ytd":round((NI[1]/16915-1)*100,2)},
 {"name":"Zinc","price":ZN[1],"day":round((ZN[1]/ZN0[1]-1)*100,2),"ytd":round((ZN[1]/3130.5-1)*100,2)},
 {"name":"Lead","price":PB[1],"day":round((PB[1]/PB0[1]-1)*100,2),"ytd":round((PB[1]/2008-1)*100,2)}]
mh=d['metals_history']; assert mh['labels'][-1]=='now'
mh['al'][-1]=round(mh['al'][-1]*m3/pm,1); mh['cu'][-1]=round(mh['cu'][-1]*CU[1]/CU0[1],1); mh['ni'][-1]=round(mh['ni'][-1]*NI[1]/NI0[1],1)
mh['zn'][-1]=round(mh['zn'][-1]*((sum(ZN_MTD)+ZN[0])/17)/(sum(ZN_MTD)/16),1); mh['pb'][-1]=round(mh['pb'][-1]*((sum(PB_MTD)+PB[0])/17)/(sum(PB_MTD)/16),1)
ms=d['metals_series']
for k,c in (('CU',CU),('NI',NI),('ZN',ZN),('PB',PB)): R[k]=R[k][1:]+[c[0]]; assert len(R[k])==15
ms['asof']='2026-12-23'
ms['basis']=("Last fifteen PUBLISHED LME official cash sessions per metal, ending WEDNESDAY 23-DECEMBER-2026 (the latest published session). THE WINDOW ROLLED ONE SESSION on the 24-December run: 02-December dropped and 23-December appended, so the window is 03-December to 23-December. The 23-December points were read from the cache-busted Westmetall English and German overviews (identical full sessions with stocks and FX).")
ms['src']=["Westmetall - LME official cash settlements, English and German overviews (23-December-2026 session)",W]
AVGNOTE=" AVERAGE COLUMN: the completed NOVEMBER-2026 mean of official cash (21 sessions) - the prior-month average for December."
def chg(a,b): return "unchanged" if a==b else f"{'up' if a>b else 'down'} ${abs(a-b):,.2f} or {abs(a/b-1)*100:.2f}%"
def struct(c):
    s=c[0]-c[1]
    return f"a ${abs(s):,.2f} "+("BACKWARDATION" if s>0 else "CONTANGO")
MD=[
 ("Copper",CU,CU0,f" STRUCTURE: {struct(CU)} (22-December a $52.00 contango). Stock fell 25 t to 349,800 t."),
 ("Nickel",NI,NI0,f" STRUCTURE: {struct(NI)} (22-December a $200.00 contango). Stock fell 2,274 t to 260,472 t."),
 ("Zinc",ZN,ZN0,f" STRUCTURE: {struct(ZN)} (22-December $7.00). Stock fell 1,425 t to 140,650 t."),
 ("Lead",PB,PB0,f" STRUCTURE: {struct(PB)} (22-December an $18.50 contango). Stock fell 1,950 t to 222,925 t."),
]
CROSS=(f" CROSS-METAL 23-DECEMBER: three-month moves - aluminium {dpct:+.2f}%, copper {(CU[1]/CU0[1]-1)*100:+.2f}%, nickel {(NI[1]/NI0[1]-1)*100:+.2f}%, zinc {(ZN[1]/ZN0[1]-1)*100:+.2f}% and lead {(PB[1]/PB0[1]-1)*100:+.2f}%; aluminium was the weakest and the only metal whose LME stock rose materially (+5,600 t); the LME euro fixing was 1.0677 (from 1.0691).")
d['metals_detail']=[{"name":n,"cash":c[0],"m3":c[1],"avg":NAV[n],"src":VER+AVGNOTE+f" {n.upper()} 23-DECEMBER: cash ${c[0]:,.2f}, {chg(c[0],c0[0])} from 22-December; three-month ${c[1]:,.2f}, {chg(c[1],c0[1])}."+txt+f" November cash mean ${NAV[n]:,.2f}; cash sits ${abs(c[0]-NAV[n]):,.2f} "+("above" if c[0]>NAV[n] else "below")+" it."+CROSS,"src_url":W} for (n,c,c0,txt) in MD]

for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1]==['22-Dec',11858.0] and i['hist'][0][0]=='02-Dec'
        i['hist']=i['hist'][1:]+[["23-Dec",CU[0]]]; assert [v for _,v in i['hist']]==R['CU']
        i['val']="~11,911.00 (3M); 11,843.00 (cash) $/t"; i['ratio']="~11,843.00 $/t cash vs LME 3M 11,911.00 $/t"; i['trend']='flat'
        i['src']=("LME official cash settlement, rolled ONE SESSION to the WEDNESDAY 23-DECEMBER-2026 session at $11,843.00 (22-December $11,858.00). 02-December dropped and 23-December appended, so the series is the last fifteen published official cash sessions, 03-December to 23-December - the same window as the LME Board sparklines. Official settlement only, from Westmetall. "
                  f"Copper structure for context: {struct(CU)} on 23-December; stock 349,800 t; November official cash mean ${NAV['Copper']:,.2f}.")
isum=d['inputs_summary']; assert isum.startswith("UPDATE 23-DECEMBER: ")
d['inputs_summary']=("UPDATE 24-DECEMBER: Copper rolled one session to the Wednesday 23-December LME official cash of $11,843.00 (window 03-December to 23-December). No new carbon, fluoride, silicon or magnesium mark was located (gaps stay gaps). "+isum.split("gaps stay gaps). ",1)[1])

tl=0.5*cash; resid=2403-tl; share=tl/2403*100
ALR=f"{404/m3*100:.2f}%"
REPL=[
 ("COMPILED WEDNESDAY 23-DECEMBER-2026 (LME BOARD ROLLED TO THE TUESDAY 22-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)",
  "COMPILED THURSDAY 24-DECEMBER-2026 (LME BOARD ROLLED TO THE WEDNESDAY 23-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)"),
 ("0.50 times the 22-December official cash of $2,780.00, or $1,390.00, DOWN $57.50 against the 21-December figure used previously",f"0.50 times the 23-December official cash of $2,770.00, or ${tl:,.2f}, DOWN ${1390.00-tl:,.2f} against the 22-December figure used previously"),
 ("residual market leg of $1,013.00, so 57.8%",f"residual market leg of ${resid:,.2f}, so {share:.1f}%"),
 ("against the 22-December aluminium three-month of $2,695.50 is 14.99%",f"against the 23-December aluminium three-month of $2,669.00 is {ALR}"),
 ("the tariff leg of the US Midwest duty-paid premium is $1,390.00 on 22-December cash, 57.8% of",f"the tariff leg of the US Midwest duty-paid premium is ${tl:,.2f} on 23-December cash, {share:.1f}% of"),
 ("three-month at $2,695.50 and cash at $2,780.00 on 22-December;","three-month at $2,669.00 and cash at $2,770.00 on 23-December;"),
]
cnt={}
def f(s):
    for a,b in REPL:
        if a in s: cnt[a[:30]]=cnt.get(a[:30],0)+s.count(a); s=s.replace(a,b)
    return s
for k in list(d.keys()):
    if k in ('report_date','ew','sources','kpi_cards','benchmark','metals_detail','news','feed'): continue
    d[k]=walk(d[k],f)
print(cnt); assert len(cnt)==6,cnt

c2=d['commercial']
a0=c2.find("FIRST, THE PROMPT PREMIUM COLLAPSED"); a1=c2.find("SECOND,",a0); assert a0>=0 and a1>a0
c2=c2[:a0]+"FIRST, THE FORWARD RETESTED ITS LOW WHILE STOCK ROSE: on Wednesday 23-December three-month fell $26.50 to $2,669.00 - exactly the 15-December 2026 low - and cash eased $10.00 to $2,770.00, so the backwardation re-widened to $101.00 from $84.50 (spread and forward in opposite directions). Visible LME stock rose 5,600 t to 223,925 t, the largest daily rise since mid-December. Trading Economics' reference (not an official) slipped to about $2,641 later on 23-December. "+c2[a1:]
d['commercial']=c2

d['lme_commentary']=("FORWARD RETESTS THE LOW; PROMPT STEADIES. Wednesday 23-December: cash $2,770.00 (-$10.00), three-month $2,669.00 (-$26.50, level with the 15-December 2026 low); backwardation $101.00 (from $84.50) - spread and flat price moved in OPPOSITE directions; visible stock 223,925 t (+5,600 t). "
 "Aluminium was the weakest base metal on three-month (copper +0.01%, nickel -0.13%, zinc +0.81%, lead +0.48%); the LME euro fixing was 1.0677. Trading Economics' aluminium reference showed $2,640.90 (-1.78%) for 23-December, near a 15-month low on Indonesian capacity and resumed Gulf exports despite record-low sanctioned-warehouse stocks - a reference, not an official. "
 f"Average columns are the completed November means (cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}); three-month sits ${nov_m-m3:,.2f} below its November average. Alumina near $404/t puts the alumina-to-metal ratio near {ALR}.")
d['net_read']=("NET: BEARISH ON THE FORWARD; THE PROMPT PREMIUM IS EASING BUT NOT GONE. Against: three-month at $2,669.00, level with the 2026 low and $341.50 below the 2026 starting official; visible stock up 5,600 t; 2027 balance forecasts leaning to surplus (SMM ~2 Mt, ING ~0.6 Mt, S&P and Trading Economics 0.27 Mt); Indonesian supply ramping and Gulf exports resuming, with Hindalco outlining INR 500bn of Indian investment including primary capacity; a dollar index near 106.2 with about 85% odds of a January Fed hike after a 3.8% PCE print; Q1 MJP offers of $195-220/t unsettled with buyers pushing lower. "
 "Supportive: a $101.00 backwardation, visible stock still near series lows, alumina above $400/t, Brent near $90 with Hormuz restricted and further vessel strikes reported.")
d['bottom_line']=("BOTTOM LINE: the board rolled to Wednesday 23-December - cash $2,770.00 (-$10.00), three-month $2,669.00 (-$26.50, a retest of the 2026 low), the backwardation re-widened to $101.00 and stock rose 5,600 t to 223,925 t. "
 "Weights held at 10% bull / 25% base / 65% bear: wave (v) of C still targets 2,633 then about 2,600 - a settle below 2,669 confirms; a settled close back above 2,850 would mark a throw-over and above 3,097.50 negates the count. Watch thin holiday liquidity (UK bank holidays 25- and 28-December), whether the low holds, and the Q1-2027 MJP settlement (offers $195-220/t).")

NEW="HELD 24-DECEMBER (ON THE WEDNESDAY 23-DECEMBER OFFICIAL) AT 10/25/65: three-month fell $26.50 to $2,669.00 - level with the 2026 low but not below it - while the backwardation re-widened to $101.00 and stock rose 5,600 t; weights stand until 2,633 prints or a settled reversal above 2,850. "
for s in d['outlook']['scenarios']:
    assert s['drivers'].startswith("HELD 23-DECEMBER"); s['drivers']=NEW+s['drivers']
for k in ('bull','base','bear'): d['outlook']['scenario_paths'][k][0]=m3

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('THE CONTANGO RISK'):
        r['risk']+=" UPDATE 24-DECEMBER: the 23-December official backwardation RE-WIDENED to $101.00 from $84.50 - $125.50 from a $24.50 contango. Trend moved back to FLAT (Tuesday's collapse was not extended)."; r['trend']='flat'; hit+=1
    elif r['risk'].startswith('THE STOCK DRAWDOWN'):
        r['risk']+=" UPDATE 24-DECEMBER: stock ROSE 5,600 t to 223,925 t on 23-December - 15,250 t off the 208,675 t low. Trend moved to DOWN (drawdown risk easing)."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('THE EX-CHINA RESTART PIPELINE'):
        r['risk']+=" UPDATE 24-DECEMBER: Hindalco outlined INR 500bn of Indian investment over three years, including primary aluminium, saying it can double brownfield capacity (tonnage not disclosed; AL Circle, 23-December); the EU cleared Alba's acquisition of the 300,000 t/yr Aluminium Dunkerque smelter under the Foreign Subsidies Regulation (AL Circle, 23-December). Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('STRAIT OF HORMUZ'):
        r['risk']+=" UPDATE 24-DECEMBER: status 'restricted'; a vessel struck in the Gulf of Oman on 22-December (13 rescued) and Qatar's LNG carrier Al Shamal struck in the Arabian Gulf; Iranian claims of tankers ablaze are unverified (Straits Daily Brief, 24-December). Brent fell more than 3% on 23-December after the US President signalled no immediate military action against Iran (Trading Economics). Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE FEDERAL RESERVE PATH'):
        r['risk']+=" UPDATE 24-DECEMBER: November PCE inflation printed 3.8% headline and 3.4% core (a three-year high); markets price about an 85% chance of a January hike; the dollar index holds near 106.2 and the US ten-year yield near 5.02% (Trading Economics). Trend held at UP."; r['trend']='up'; hit+=1
assert hit==5,hit
hc=0
for cat in d['outlook']['catalysts']:
    if cat['date']=='Daily, from Wed 23-Dec':
        hc+=1; cat['date']='Daily, from Thu 24-Dec'
        cat['event']=("WEDNESDAY 23-DECEMBER OFFICIAL: cash $2,770.00 (-$10.00); three-month $2,669.00 (-$26.50, level with the 2026 low); backwardation $101.00 (re-widened from $84.50; opposite direction to the forward); stock 223,925 t (+5,600 t). NEXT: the next published official (UK bank holidays Friday 25- and Monday 28-December; thin holiday trade) - a settle below 2,669 opens 2,633 then about 2,600; a settle back above 2,850 would signal a throw-over; above 3,097.50 negates the count; invalidation 3,289.")
    elif cat['date']=='Dec 2026' and cat['event'].startswith('Q1-2027 JAPANESE'):
        cat['event']+=" UPDATE 24-DECEMBER: still no settlement found on an extended search (offers $195-220/t; Marubeni targets $100-200/t; buyers cite spot below $150/t)."
assert hc==1,hc
d['outlook']['ai_analysis'].insert(0,"THURSDAY 24-DECEMBER ON THE WEDNESDAY 23-DECEMBER OFFICIAL: three-month fell $26.50 to $2,669.00, exactly retesting the 15-December 2026 low, while cash eased only $10.00 to $2,770.00, re-widening the backwardation to $101.00 - spread and forward in opposite directions; visible stock rose 5,600 t to 223,925 t. The prompt squeeze is easing but not finished, while the forward is pressed by supply (Indonesia, Gulf restarts, Hindalco's INR 500bn plan) and a hawkish dollar after a 3.8% PCE print. Brent eased toward $90 as Washington signalled no immediate military action against Iran, though Hormuz stays restricted. Daily weights held at 10/25/65; Q1-2027 MJP still unsettled.")

st=d['ew']['short_term']; nx=st['now_x']
st['proj']={'bull':[[nx,m3],[0.99997,2850],[1.0,2994.5]],'base':[[nx,m3],[0.99997,2633],[1.0,2600]],'bear':[[nx,m3],[0.99997,2600],[1.0,2500]]}
st['fwd_pivots'][0]['w']=("UPDATED 24-DECEMBER: three-month settled 2,669.00 on 23-December (-26.50), a third lower close after the three-session bounce, retesting but not breaking the 2,669.00 low - still inside wave (v) of C, not a confirmed low. Cardinal rules intact - wave (ii) at 3,289 below the 3,374 origin, wave (iii) ($294.50) longer than wave (i) ($191), wave (iv) at 3,097.50 clear of the 3,183 wave (i) low. Next targets 2,633 then about 2,600. A settled close back above 2,850 would mark the extension as a throw-over; above 3,097.50 negates this count.")
lt=d['ew']['long_term']
lt['proj']={'bull':[[lt['now_x'],m3],[0.78,3150],[0.9,3350],[1.0,3500]],'base':[[lt['now_x'],m3],[0.78,2633],[0.9,2850],[1.0,3000]],'bear':[[lt['now_x'],m3],[0.8,2600],[1.0,2500]]}
EWP=("REVIEWED 24-DECEMBER ON THE WEDNESDAY 23-DECEMBER OFFICIAL: three-month settled 2,669.00 (-26.50), a third lower close after the $44 bounce and an exact retest of the 2,669.00 low - consistent with the extending wave (v) of C; the count is NOT re-labelled and 2,669 is not treated as a confirmed pivot. BASE CASE (about 70%): wave (v) completes in the 2,633-2,600 zone (the weekly 78.6% area); a settle below 2,669 would confirm the next leg. ALTERNATE (about 30%): a double bottom at 2,669 ends a throw-over, needing a settled close back above 2,850 to confirm. "
 "INVALIDATION: of the count, a settled close above 3,097.50; of the bearish C-wave count, 3,289. The backwardation's re-widening to $101.00 is a prompt-spread effect and does not alter the three-month count; thin holiday liquidity lowers the signal value of any single print. Confidence moderate. ")
EWL=("REVIEWED 24-DECEMBER: the week w/c 21-December is trading at 2,669.00 after three sessions, level with the 2026 low and below the prior week's 2,713.00 close and the 2,750 weekly trigger, so the preferred weekly count stands: the correction of the 2,300-3,855 advance extending toward the 78.6% retracement near 2,633 (about 60%), with the shallower 2,700-2,850 completion zone the secondary case (about 40%) now needing a quick recovery. No historical pivot is re-labelled. A weekly close above 2,994.50 would favour a completed correction; a weekly close above 3,110 negates the deeper path. Confidence moderate-to-low. ")
for k,pfx in (('short_term',EWP),('long_term',EWL)):
    w=d['ew'][k]['writeup']; assert w.startswith('REVIEWED 23-DECEMBER')
    d['ew'][k]['writeup']=pfx+w[w.index('REVIEWED 19-DECEMBER'):]
d['ew']['updated']=RD

M={m['name']:m for m in d['macro']}
M['EUR/USD'].update(value='1.06770',day="LME fixing on 23-December, down from 1.06910 on 22-December",note="REFRESHED 24-DECEMBER to the 23-December LME fixing via Westmetall, the same session as the LME board.")
M['Brent crude ($/bbl)'].update(value='90.45',day="about $90.45 on 24-December (-0.22%, Trading Economics; its stats section shows $90.42 / -0.25%) after a fall of more than 3% on 23-December; Straits Daily Brief $90.49 (-3.54% over 24h) at 23:22 UTC - marks differ by timing and are not averaged",
  note="REFRESHED THURSDAY 24-DECEMBER-2026 (Trading Economics): Brent fell more than 3% after the US President signalled no immediate military action against Iran, and the EIA reported an unexpected 0.8 mb US crude build; tanker attacks near Basra and elsewhere keep risk elevated; Brent is up about 50% on the year. SOURCE: "+TEB+" ; "+STR)
M['US dollar index (DXY)'].update(value='106.18',day="about 106.18 on 24-December (-0.16%; +2.43% on the month, +8.38% on the year, Trading Economics)",
  note="REFRESHED THURSDAY 24-DECEMBER-2026 (Trading Economics): the dollar holds near its highest since February 2025 after November PCE inflation of 3.8% (core 3.4%, a three-year high); markets price about an 85% chance of a January Fed hike and two more in early 2027. The US-China trade truce was extended six months to 10-July-2027. A firm dollar weighs on dollar-priced metals. SOURCE: "+TDX)
M['European gas TTF (EUR/MWh)'].update(value='66.6',day="about EUR 66.4-66.6/MWh on 24-December per Trading Economics (page sections differ: EUR 66.63 +0.19% vs EUR 66.37 -0.21%); near a four-month low",
  note="REFRESHED THURSDAY 24-DECEMBER-2026 (Trading Economics): record LNG arrivals, mainly from the US, and mild late-December forecasts offset record-low EU storage of 55.2% on 22-December (Germany near 44%); Gulf gas exports recovering toward pre-war levels. SOURCE: "+TTF)
M['US 10-year Treasury yield (%)'].update(value='5.02',day="about 5.02% on 24-December, essentially flat (Trading Economics); about 0.9 points above a year earlier",
  note="REFRESHED THURSDAY 24-DECEMBER-2026 (Trading Economics): yields held near 5% as November PCE (3.8% headline, 3.4% core) and unrevised 4.3% GDP growth kept bets on restrictive Fed policy; about 85% odds of a January 25bp hike and 61% of a further March increase. SOURCE: "+TNY)

C=d['caveats']
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE WEDNESDAY 23-DECEMBER-2026 LME OFFICIAL, the latest published at about 02:40 UTC on Thursday 24-December (any Thursday official prints after the run; UK bank holidays fall on 25- and 28-December). Nothing was estimated or taken intraday; 22-December forms the previous column. "
 "Reference marks seen in the press (Trading Economics aluminium $2,640.90 for 23-December) are not officials and are not used in the board.")
C[1]=("SOURCE CHECK (24-DECEMBER): the cache-busted Westmetall ENGLISH and GERMAN overviews both show the full 23-December session and agree figure-for-figure (aluminium 2,770.00/2,669.00/223,925 (+5,600); copper 11,843.00/11,911.00/349,800 (-25); nickel 14,740.00/14,950.00/260,472 (-2,274); zinc 3,622.00/3,587.00/140,650 (-1,425); lead 1,872.50/1,882.00/222,925 (-1,950); tin 41,600.00/41,650.00/3,170 (-30); EUR/USD MTLE 1.06770). The English aluminium per-metal table shows 23-December as its newest row. The copper, nickel, zinc and lead per-metal tables were not re-fetched; both overviews carry their full session with stock changes.")
C[2]=("COMPENSATING CHECKS: the aluminium per-metal table's 22-, 21-, 18-, 17- and 16-December rows match the stored series; every metal's 23-December stock change reconciles with the stored 22-December stock; the EN and DE overviews agree with each other and with the English table.")
C[3]=("STOCK CHANGES 23-December: aluminium +5,600 to 223,925; copper -25 to 349,800; nickel -2,274 to 260,472; zinc -1,425 to 140,650; lead -1,950 to 222,925; tin -30 to 3,170.")
C[4]=(f"THE WHOLE BOARD SITS ON ONE UNIFORM SESSION (23-December) AND NO INTRADAY OR UNOFFICIAL MARK IS USED IN IT. LME AVERAGE COLUMNS are the completed NOVEMBER-2026 official means - aluminium cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}, stock {nov_s:,} t, spread ${nov_sp:,.2f}; copper ${NAV['Copper']:,.2f}, nickel ${NAV['Nickel']:,.2f}, zinc ${NAV['Zinc']:,.2f}, lead ${NAV['Lead']:,.2f}. The EUR/USD average cell still carries the August mean and is labelled as such. Zinc and lead in the history chart use the DECEMBER month-to-date cash average (seventeen sessions, 01-23 December) as their latest point. "
 "The price chart axis (floor 2,500 / ceiling 3,450) brackets cash 2,770.00 and three-month 2,669.00 with $169 headroom above the floor; the stock chart axis floor of 180,000 t leaves 43,925 t headroom below visible stock; both are re-checked each run.")
C[5]="SPREAD CONVENTION, STATED EVERY RUN BECAUSE IT IS THE MOST MISREAD FIGURE ON THE PAGE: cash ABOVE three-month is BACKWARDATION; cash BELOW three-month is CONTANGO. Cash $2,770.00 against three-month $2,669.00 is therefore a $101.00 BACKWARDATION, up from $84.50 on 22-December. On 23-December the spread and three-month moved in OPPOSITE directions (spread up, three-month down). The dashboard uses the settled officials only."
hit=0
for i,cv in enumerate(C):
    if cv.startswith("FETCH NOTE"):
        C[i]=("FETCH NOTE 24-DECEMBER (THURSDAY): no fetch was blocked. All authorised fetches succeeded: Westmetall EN and DE overviews and the English aluminium per-metal table, the Straits Daily Brief (24-December), AL Circle news (incl. the Alba-Dunkerque, Hindalco and LME-premium articles), the SMM news front page (no dated aluminium price headline), Trading Economics (aluminium, Brent, TTF, dollar index, US ten-year). The Q1-2027 MJP status was checked by an extended WebSearch (no settlement - Q1 stays PENDING); the Section 232 50% rate was re-checked by WebSearch (no change found). Copper 23-December point appended to inputs[].hist; no other input mark appended (none newly published). Iranian claims of tankers ablaze and the reported disabling of the M/V Ken G are unverified. AL Circle's $207/t spread figure (21-December) differs from the official cash-minus-three-month and is not used in the board."); hit+=1
    elif cv.startswith("MACRO UPDATE 23-DECEMBER"):
        C[i]=("MACRO UPDATE 24-DECEMBER: Brent ($90.45), the dollar index (106.18), TTF (EUR 66.6, page sections differ) and the US ten-year yield (5.02%) were all refreshed from Trading Economics on 24-December; EUR/USD moved to the 23-December LME fixing (1.06770). "+cv.split("the US ten-year row keeps its labelled date. ",1)[1]); hit+=1
assert hit==2,hit

d['so_what']={"line":"Aluminium's three-month price has slid back to its 2026 low of $2,669 as LME stocks jumped 5,600 t, while the cash premium steadied at $101 - a still-tight prompt over a heavy forward, with supply growth and a hawkish dollar in control into the Christmas break.",
 "points":[
 "WHAT MOVED: the board rolled to Wednesday 23-December. Three-month fell $26.50 to $2,669.00 (YTD about -11.3%), exactly retesting the 15-December low, while cash eased only $10.00 to $2,770.00 - so the backwardation (cash above three-month) re-widened to $101.00 from $84.50: spread and forward moved in OPPOSITE directions. Visible LME stock rose 5,600 t to 223,925 t. Aluminium was the weakest base metal; zinc rose 0.8%.",
 "WHY: supply keeps pressing the forward - Indonesian capacity and resumed Gulf exports, plus Hindalco's INR 500bn Indian investment plan - while November PCE inflation of 3.8% keeps about 85% odds on a January Fed hike and the dollar index near 106.2. The prompt squeeze is easing but has not unwound fully.",
 "48H DEVELOPMENTS: the EU cleared Alba's acquisition of the 300,000 t/yr Aluminium Dunkerque smelter under its foreign-subsidies rules; further vessel strikes in the Gulf of Oman and Arabian Gulf with Hormuz still restricted, yet Brent fell over 3% to about $90 after Washington signalled no immediate military action against Iran. Q1-2027 Japanese premium still unsettled (offers $195-220/t).",
 "WHAT TO WATCH: whether $2,669 holds - a settle below opens about $2,633-2,600, back above $2,850 would signal a false break; thin holiday trade with UK bank holidays on 25- and 28-December; any Q1 MJP settlement."]}

d['feed']=([
 {"when":"Wed 23-Dec","impact":"Bearish","text":"23-DECEMBER OFFICIAL: three-month $2,669.00 (-$26.50, retests 2026 low); cash $2,770.00 (-$10.00); backwardation $101.00; stock +5,600 t to 223,925 t."},
 {"when":"Wed 23-Dec","impact":"Mixed","text":"EU clears Alba's acquisition of the 300 kt/yr Aluminium Dunkerque smelter under the Foreign Subsidies Regulation (AL Circle)."},
 {"when":"Wed 23-Dec","impact":"Bearish","text":"Hindalco plans INR 500bn of Indian investment over three years, including primary aluminium (AL Circle)."},
 {"when":"Thu 24-Dec","impact":"Bearish (energy)","text":"Brent down 3%+ to ~$90 after US signals no immediate military action on Iran; Hormuz still restricted (Trading Economics, Straits brief)."},
]+d['feed'])[:12]
d['news']=[
 {"theme":"LME","horizon":"Immediate","impact":"Bearish","url":W,
  "headline":"LME ALUMINIUM RETESTS ITS 2026 LOW AS STOCKS RISE. The Wednesday 23-December official put three-month at $2,669.00 (-$26.50), exactly the 15-December 2026 low, and cash at $2,770.00 (-$10.00), re-widening the backwardation to $101.00 from $84.50; visible stock rose 5,600 t to 223,925 t. Trading Economics' reference (not an official) slipped to $2,640.90 (-1.78%), near a 15-month low."},
 {"theme":"M&A / Europe","horizon":"0-6 months","impact":"Mixed","url":ALBA,
  "headline":"EU CLEARS ALBA'S ACQUISITION OF ALUMINIUM DUNKERQUE (AL Circle, 23-December): the European Commission cleared Aluminium Bahrain's USD 2.2bn purchase of the roughly 300,000 t/yr Dunkirk smelter - the EU's largest - under the Foreign Subsidies Regulation without an in-depth probe (merger clearance came on 26-May). Completion still needs French investment approval; Bpifrance plans a EUR 100m, 6% stake."},
 {"theme":"Supply / India","horizon":"1-3 years","impact":"Bearish","url":HIN,
  "headline":"HINDALCO PLANS INR 500BN SPEND (AL Circle, 23-December): the company outlined INR 500bn of Indian investment over three years across upstream and downstream, including primary aluminium, saying it can double brownfield capacity (no tonnage given), funded internally on an assumed LME range of $2,600-2,800/t."},
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish (logistics)","url":STR,
  "headline":"HORMUZ STILL RESTRICTED (Straits Daily Brief, 24-December): a vessel struck in the Gulf of Oman on 22-December (13 rescued) and Qatar's LNG carrier Al Shamal struck in the Arabian Gulf; Iranian claims of multiple tankers ablaze are unverified. Brent fell more than 3% to about $90 on 23-December after the US President signalled no immediate military action against Iran (Trading Economics)."},
 {"theme":"Macro","horizon":"0-3 months","impact":"Bearish","url":TDX,
  "headline":"HOT PCE KEEPS JANUARY HIKE IN PLAY (Trading Economics, 24-December): November PCE inflation printed 3.8% (core 3.4%, a three-year high); markets price about an 85% chance of a January Fed hike, with the dollar index near 106.2 and the US ten-year yield near 5.02% - a headwind for dollar-priced metals. The US-China trade truce was extended to 10-July-2027."},
 {"theme":"LME / Stocks","horizon":"Near-term","impact":"Bullish (prompt)","url":LOW,
  "headline":"LOW LME STOCKS SUSTAIN THE CASH PREMIUM (AL Circle, 23-December): registered LME aluminium stocks near a 36-year low kept the cash-to-three-month premium elevated (AL Circle cites $207/t on 21-December, against a $400+/t November peak)."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

ps_=d['producer_status']; idx=[i for i,p in enumerate(ps_) if p['name'].startswith('Aluminium Bahrain')]; assert len(idx)==1
p=ps_[idx[0]]
p['update']=("UPDATED 24-DECEMBER (AL Circle, 23-December): the European Commission cleared Alba's proposed USD 2.2bn acquisition of Aluminium Dunkerque (about 300,000 t/yr, the EU's largest smelter) under the Foreign Subsidies Regulation without an in-depth investigation, as disclosed to Bahrain Bourse on 22-December; completion still requires French state investment approval and no closing date was given. "+p['update'])
p['src']=["AL Circle - EU clears Alba's proposed acquisition of France's largest aluminium smelter (23-Dec-2026)",ALBA]
for p in d['producer_status']: p['asof']=RD

d['sources'][:0]=[
 ["Westmetall - LME official prices and stocks, 23-Dec-2026 session (EN and DE overviews agree; English aluminium per-metal table newest row 23-Dec; MTLE 1.06770), fetched 24-Dec",W],
 ["AL Circle - EU clears Alba's proposed acquisition of France's largest aluminium smelter (23-Dec-2026)",ALBA],
 ["AL Circle - Hindalco plans INR 500 billion spend to boost primary aluminium production (23-Dec-2026)",HIN],
 ["AL Circle - Low LME stocks keep primary aluminium price premium at $207/t (23-Dec-2026)",LOW],
 ["Straits Daily Brief - Hormuz status, 24-Dec-2026",STR],
 ["Trading Economics - aluminium reference, 23-Dec-2026 ($2,640.90, -1.78%)",TEA],
 ["Trading Economics - Brent crude, 24-Dec-2026 ($90.45)",TEB],
 ["Trading Economics - US dollar index, 24-Dec-2026 (about 106.18)",TDX],
 ["Trading Economics - EU natural gas TTF, 24-Dec-2026 (about EUR 66.6/MWh)",TTF],
 ["Trading Economics - US 10-year Treasury yield, 24-Dec-2026 (about 5.02%)",TNY],
 ["MINING.COM / Reuters - Q1-2027 Japan premium offers $195-220/t; Marubeni view (no settlement as of 24-Dec)",MJP]]
for x in (["AL Circle - EU clears Alba-Dunkerque acquisition (23-Dec-2026)",ALBA],["AL Circle - Hindalco INR 500bn plan (23-Dec-2026)",HIN],["Straits Daily Brief - Hormuz, 24-Dec-2026",STR]): d['outlook']['sources'].append(x)

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-12-22',2780.0,2695.5,218325]
ph['rows'][-1]=['2026-12-23',cash,m3,stk]; ph['updated']=RD
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok',tl,resid,round(share,1),ALR,mh['al'][-1],mh['zn'][-1],mh['pb'][-1],[struct(x) for x in (CU,NI,ZN,PB)])
