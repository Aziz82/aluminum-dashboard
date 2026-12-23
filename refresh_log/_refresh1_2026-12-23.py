# Daily data refresh - 2026-12-23 (WEDNESDAY ~05:40 UTC, before the ring). Westmetall EN + DE overviews (cache-busted) BOTH show TUESDAY 22-Dec session (identical);
# EN Al per-metal table newest row 22-Dec (2,780.00 / 2,695.50 / 218,325); 21-/18-/17-/16-/15-/14-/11-Dec rows match stored. MTLE 1.06910. Board ROLLED ONE SESSION.
# Same week (w/c 21-Dec) -> price_history current-week row REPLACED. Spread COLLAPSED (193.0 -> 84.5) while 3M FELL -> SAME direction (both down).
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-12-23'; assert d['report_date']=='2026-12-22'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"
STR="https://straits.live/briefs/2026-12-23"
TEA="https://tradingeconomics.com/commodity/aluminum"; TEB="https://tradingeconomics.com/commodity/brent-crude-oil"; TDX="https://tradingeconomics.com/united-states/currency"
ALM="https://www.alcircle.com/news/alamtri-minerals-targets-500kt-of-aluminium-production-from-north-kalimantan-smelter-in-2027-122460"
VED="https://www.alcircle.com/news/vedantas-alumina-refinery-has-only-two-days-of-bauxite-inventory-remaining-in-talks-to-resolve-supply-constraint-122406"
CNA="https://www.alcircle.com/news/chinas-alumina-imports-cross-3-4mt-as-australia-and-indonesia-feed-the-largest-aluminium-market-122461"
MJP="https://www.mining.com/web/marubeni-sees-japan-aluminum-premiums-at-100-250-in-2027/"
def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==2895.0 and B['LME 3-month']['cur']==2702.0
nov_c,nov_m,nov_s,nov_sp=B['LME Cash settlement']['avg'],B['LME 3-month']['avg'],B['LME warehouse stock (t)']['avg'],B['Cash-to-3M spread']['avg']
NAV={m['name']:m['avg'] for m in d['metals_detail']}
pc,pm,ps=2895.0,2702.0,218700
cash,m3,stk=2780.0,2695.5,218325
spr=cash-m3; psp=pc-pm; assert spr==84.5 and psp==193.0 and ps-375==stk
ytd=(m3/3010.5-1)*100; dpct=(m3/pm-1)*100
CU=(11858.0,11910.0,349825); NI=(14770.0,14970.0,262746); ZN=(3565.0,3558.0,142075); PB=(1854.5,1873.0,224875)
CU0=(11961.0,12031.0,349525); NI0=(14900.0,15090.0,265722); ZN0=(3550.5,3541.0,144325); PB0=(1851.5,1874.0,226750)
R=d['metals_series']['rows']; assert d['metals_series']['asof']=='2026-12-21'
for k,c0 in (('CU',CU0),('NI',NI0),('ZN',ZN0),('PB',PB0)): assert R[k][-1]==c0[0],k
ZN15=list(R['ZN']); PB15=list(R['PB'])   # Dec 01..21 (15 sessions)
assert ZN15[0]==3707.0 and PB15[0]==1843.0 and len(ZN15)==15

VER=("COMPILED WEDNESDAY 23-DECEMBER-2026 (ABOUT 05:40 UTC, BEFORE THE LONDON RING). THE BOARD IS THE TUESDAY 22-DECEMBER-2026 LME OFFICIAL - THE LATEST PUBLISHED SESSION; Wednesday's official prints at 13:20 London, after this run. It ROLLED ONE SESSION (the Monday 21-December official is the PREVIOUS column). "
 "COMPLETENESS CHECKS: (1) the cache-busted Westmetall ENGLISH and GERMAN overviews BOTH show the full 22-December session for all metals with stocks, stock changes and FX (EUR/USD MTLE 1.06910) and agree figure-for-figure; (2) the cache-busted English aluminium per-metal table shows 22-December as its newest row and its 21-, 18-, 17-, 16-, 15-, 14- and 11-December rows match the stored series; (3) aluminium stock reconciles (-375 t). "
 "The whole board sits on ONE UNIFORM SESSION (22-December). AVERAGE COLUMNS remain the completed NOVEMBER-2026 official means (21 sessions) - the prior-month average.")
ALT=(f" TUESDAY 22-DECEMBER (the board): CASH SETTLED $2,780.00, DOWN $115.00 FROM MONDAY'S $2,895.00; THREE-MONTH SETTLED $2,695.50, DOWN $6.50 OR {dpct:+.2f}% - $26.50 above the 15-December 2026 low of $2,669.00 and $315.00 below the first-published 2026 three-month official of $3,010.50 (year to date {ytd:+.2f}%). "
 "THE BACKWARDATION COLLAPSED $108.50 TO $84.50 - the narrowest since the 14-December expiry fortnight began. Spread and flat price moved in the SAME direction this session (both down). "
 "VISIBLE LME STOCK FELL 375 t TO 218,325 t. WEEKLY: the second session of w/c 21-December, still below the prior week's $2,713.00 close and the $2,750 weekly trigger.")
d['kpi_cards']=[
 {"label":"LME CASH ($/t)","value":"2,780.0","pos":False,"delta":VER+ALT+f" November's official cash mean was ${nov_c:,.2f}; cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it."},
 {"label":"LME 3-MONTH ($/t)","value":"2,695.5","pos":False,"delta":VER+ALT+" ELLIOTT: the $6.50 dip keeps the short-term count unchanged - wave (v) of C is still the base case with 2,633 next, then about 2,600; the 2,669 low is NOT a confirmed pivot. Trading Economics' aluminium reference showed $2,688.75 (-0.99%) for 22-December, describing aluminium as on course to end the year below $2,700 and testing a 15-month low (a reference only, not an official). A settled close back above 2,850 would signal a throw-over; above 3,097.50 negates the count; daily invalidation of the bearish count remains 3,289."},
 {"label":"CASH-TO-3M SPREAD ($/t)","value":"+84.5","pos":False,"delta":VER+" CONVENTION: CASH ABOVE THREE-MONTH IS BACKWARDATION; CASH BELOW THREE-MONTH IS CONTANGO. Cash $2,780.00 against three-month $2,695.50 is an $84.50 BACKWARDATION, down $108.50 from $193.00 on 21-December. Cash FELL $115.00 and three-month FELL $6.50, so the spread narrowed with the forward - SAME direction this session, but the move was overwhelmingly a prompt-leg collapse. A forty-ninth straight backwardation; a contango beyond $24.50 would reverse the structural signal. European Aluminium has asked the LME (letter of 17-December) to assess whether market concentration is driving the backwardation. The completed November mean spread was a "+f"${nov_sp:,.2f} backwardation."},
 {"label":"LME STOCK (t)","value":"218,325","pos":False,"delta":VER+f" VISIBLE LME ALUMINIUM STOCK FELL 375 t TO 218,325 t ON 22-DECEMBER, 9,650 t above the 208,675 t series low. November's mean stock was {nov_s:,} tonnes; the level is {nov_s-stk:,} t below it."},
]
d['benchmark']=[
 {"name":"LME Cash settlement","cur":cash,"prev":pc,"avg":nov_c,"note":VER+ALT+f" AVERAGE COLUMN = the completed NOVEMBER-2026 official cash mean of ${nov_c:,.2f}; cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it. PREVIOUS COLUMN = the 21-December official."},
 {"name":"LME 3-month","cur":m3,"prev":pm,"avg":nov_m,"note":VER+f" THREE-MONTH SETTLED $2,695.50, DOWN $6.50 FROM THE 21-DECEMBER $2,702.00 - $26.50 above the $2,669.00 2026 low; $315.00 below the 02-January three-month official (year-to-date {ytd:+.2f}%). AVERAGE COLUMN = the completed NOVEMBER-2026 official three-month mean of ${nov_m:,.2f}; three-month sits ${abs(nov_m-m3):,.2f} below it."},
 {"name":"LME warehouse stock (t)","cur":stk,"prev":ps,"avg":nov_s,"note":VER+f" STOCK DOWN 375 t TO 218,325 t on 22-December, 9,650 t off the 208,675 t series low. AVERAGE COLUMN = the November-2026 mean of {nov_s:,} tonnes; level {nov_s-stk:,} tonnes below it."},
 {"name":"Cash-to-3M spread","cur":spr,"prev":psp,"avg":nov_sp,"note":VER+f" AN $84.50 BACKWARDATION, DOWN $108.50 FROM $193.00 ON 21-DECEMBER. CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. AVERAGE COLUMN = the November-2026 mean spread of ${nov_sp:,.2f}. On 22-December cash fell $115.00 and three-month fell $6.50 - spread and forward moved in the SAME direction. REVERSAL CONDITION (a BACKWARDATION BEYOND $15.00 on a settled official): held every session since 30-October - latest $212.00, $193.00 and $84.50, the margin now much thinner."},
 {"name":"EUR/USD LME fixing","cur":1.0691,"prev":1.071,"avg":1.1465,"note":VER+" THE LME EURO FIXING WAS 1.06910 ON 22-DECEMBER (21-December 1.07100) - a slightly firmer dollar on the fixing. PREVIOUS COLUMN = the 21-December fixing. AVERAGE CAVEAT: this cell still carries the AUGUST-2026 mean (1.1465) because a full later-month fixing series was not available from the public source; it is labelled rather than estimated."},
]
d['outlook']['forward_path']=[
 {"tenor":"Cash (22-Dec official)","price":"2,780.0","basis":"THE TUESDAY 22-DECEMBER-2026 OFFICIAL CASH SETTLEMENT OF $2,780.00, DOWN $115.00 (21-December $2,895.00). Next print Wednesday 23-December 13:20 London."},
 {"tenor":"3-month (22-Dec official)","price":"2,695.5","basis":"THE 22-DECEMBER-2026 OFFICIAL THREE-MONTH OF $2,695.50, DOWN $6.50; $26.50 above the $2,669.00 2026 low; next wave target 2,633."},
 {"tenor":"Cash-to-3M structure","price":"+84.5 (BACKWARDATION)","basis":"An $84.50 BACKWARDATION, collapsed from $193.00; cash and three-month both down - same direction, driven by the prompt leg."},
 {"tenor":"Visible LME stock","price":"218,325 t","basis":f"DOWN 375 t on 22-December; November mean {nov_s:,} t."},
]
d['outlook']['curve_note']=("THE PROMPT PREMIUM COLLAPSED. On the 22-December official cash $2,780.00 sits $84.50 ABOVE three-month $2,695.50, a BACKWARDATION down from $193.00 on 21-December, the sixth session under LME Notice 26/298 (halved lending premium, backwardation cap and deferred-delivery fee). "
 "CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. Recent sequence: $166.50, $212.00, $193.00 and now $84.50. "
 "READ: cash fell $115.00 and the forward only $6.50 - SPREAD AND FLAT PRICE MOVED IN THE SAME DIRECTION, but almost all of the move was in the prompt leg, while visible stock dipped 375 t. Spreads topped $400/t in November, the highest since 1988; European Aluminium's 17-December letter asks the LME to assess whether market concentration is driving them. One session does not make a trend; a second settle under $100 would confirm the squeeze is unwinding. "
 f"The completed November mean spread was ${nov_sp:,.2f}; a contango beyond $24.50 would be the bearish structural confirmation.")
assert d['chart_price_axis']==[2500,3450] and d['chart_stock_axis']==[180000,255000]
ls=d['lme_series']; assert ls[-1][0]=='21-Dec' and len(ls)==15
d['lme_series']=ls[1:]+[["22-Dec",cash,m3,stk]]
assert all(180000<r[3]<255000 and 2500<r[1]<3450 and 2500<r[2]<3450 for r in d['lme_series'])
d['metals_board']=[
 {"name":"Aluminium","price":m3,"day":round(dpct,2),"ytd":round(ytd,2)},
 {"name":"Copper","price":CU[1],"day":round((CU[1]/CU0[1]-1)*100,2),"ytd":round((CU[1]/12511-1)*100,2)},
 {"name":"Nickel","price":NI[1],"day":round((NI[1]/NI0[1]-1)*100,2),"ytd":round((NI[1]/16915-1)*100,2)},
 {"name":"Zinc","price":ZN[1],"day":round((ZN[1]/ZN0[1]-1)*100,2),"ytd":round((ZN[1]/3130.5-1)*100,2)},
 {"name":"Lead","price":PB[1],"day":round((PB[1]/PB0[1]-1)*100,2),"ytd":round((PB[1]/2008-1)*100,2)}]
mh=d['metals_history']; assert mh['labels'][-1]=='now'
mh['al'][-1]=round(mh['al'][-1]*m3/pm,1); mh['cu'][-1]=round(mh['cu'][-1]*CU[1]/CU0[1],1); mh['ni'][-1]=round(mh['ni'][-1]*NI[1]/NI0[1],1)
mh['zn'][-1]=round(mh['zn'][-1]*((sum(ZN15)+ZN[0])/16)/(sum(ZN15)/15),1); mh['pb'][-1]=round(mh['pb'][-1]*((sum(PB15)+PB[0])/16)/(sum(PB15)/15),1)
ms=d['metals_series']
for k,c in (('CU',CU),('NI',NI),('ZN',ZN),('PB',PB)): R[k]=R[k][1:]+[c[0]]; assert len(R[k])==15
ms['asof']='2026-12-22'
ms['basis']=("Last fifteen PUBLISHED LME official cash sessions per metal, ending TUESDAY 22-DECEMBER-2026 (the latest published session). THE WINDOW ROLLED ONE SESSION on the 23-December run: 01-December dropped and 22-December appended, so the window is 02-December to 22-December. The 22-December points were read from the cache-busted Westmetall English and German overviews (identical full sessions with stocks and FX).")
ms['src']=["Westmetall - LME official cash settlements, English and German overviews (22-December-2026 session)",W]
AVGNOTE=" AVERAGE COLUMN: the completed NOVEMBER-2026 mean of official cash (21 sessions) - the prior-month average for December."
def chg(a,b): return "unchanged" if a==b else f"{'up' if a>b else 'down'} ${abs(a-b):,.2f} or {abs(a/b-1)*100:.2f}%"
MD=[
 ("Copper",CU,CU0," STRUCTURE: a $52.00 CONTANGO (21-December a $70.00 contango). Stock rose 300 t to 349,825 t."),
 ("Nickel",NI,NI0," STRUCTURE: CONTANGO $200.00 (21-December $190.00). Stock fell 2,976 t to 262,746 t."),
 ("Zinc",ZN,ZN0," STRUCTURE: a $7.00 BACKWARDATION (21-December $9.50). Stock fell 2,250 t to 142,075 t."),
 ("Lead",PB,PB0," STRUCTURE: CONTANGO $18.50 (21-December $22.50). Stock fell 1,875 t to 224,875 t."),
]
CROSS=(f" CROSS-METAL 22-DECEMBER: three-month moves - aluminium {dpct:+.2f}%, copper {(CU[1]/CU0[1]-1)*100:+.2f}%, nickel {(NI[1]/NI0[1]-1)*100:+.2f}%, zinc {(ZN[1]/ZN0[1]-1)*100:+.2f}% and lead {(PB[1]/PB0[1]-1)*100:+.2f}%; zinc was the only riser; the LME euro fixing was 1.0691 (from 1.0710).")
d['metals_detail']=[{"name":n,"cash":c[0],"m3":c[1],"avg":NAV[n],"src":VER+AVGNOTE+f" {n.upper()} 22-DECEMBER: cash ${c[0]:,.2f}, {chg(c[0],c0[0])} from 21-December; three-month ${c[1]:,.2f}, {chg(c[1],c0[1])}."+txt+f" November cash mean ${NAV[n]:,.2f}; cash sits ${abs(c[0]-NAV[n]):,.2f} "+("above" if c[0]>NAV[n] else "below")+" it."+CROSS,"src_url":W} for (n,c,c0,txt) in MD]

for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1]==['21-Dec',11961.0] and i['hist'][0][0]=='01-Dec'
        i['hist']=i['hist'][1:]+[["22-Dec",CU[0]]]; assert [v for _,v in i['hist']]==R['CU']
        i['val']="~11,910.00 (3M); 11,858.00 (cash) $/t"; i['ratio']="~11,858.00 $/t cash vs LME 3M 11,910.00 $/t"; i['trend']='flat'
        i['src']=("LME official cash settlement, rolled ONE SESSION to the TUESDAY 22-DECEMBER-2026 session at $11,858.00 (21-December $11,961.00). 01-December dropped and 22-December appended, so the series is the last fifteen published official cash sessions, 02-December to 22-December - the same window as the LME Board sparklines. Official settlement only, from Westmetall. "
                  f"Copper structure for context: a $52.00 contango on 22-December; stock 349,825 t; November official cash mean ${NAV['Copper']:,.2f}.")
isum=d['inputs_summary']; assert isum.startswith("UPDATE 22-DECEMBER: ")
d['inputs_summary']=("UPDATE 23-DECEMBER: Copper rolled one session to the Tuesday 22-December LME official cash of $11,858.00 (window 02-December to 22-December). No new carbon, fluoride, silicon or magnesium mark was located (gaps stay gaps). "+isum.split("gaps stay gaps). ",1)[1])

tl=0.5*cash; resid=2403-tl; share=tl/2403*100
ALR=f"{404/m3*100:.2f}%"
REPL=[
 ("COMPILED TUESDAY 22-DECEMBER-2026 (LME BOARD ROLLED TO THE MONDAY 21-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)",
  "COMPILED WEDNESDAY 23-DECEMBER-2026 (LME BOARD ROLLED TO THE TUESDAY 22-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)"),
 ("0.50 times the 21-December official cash of $2,895.00, or $1,447.50, DOWN $15.00 against the 18-December figure used previously",f"0.50 times the 22-December official cash of $2,780.00, or ${tl:,.2f}, DOWN ${1447.50-tl:,.2f} against the 21-December figure used previously"),
 ("residual market leg of $955.50, so 60.2%",f"residual market leg of ${resid:,.2f}, so {share:.1f}%"),
 ("against the 21-December aluminium three-month of $2,702.00 is 14.95%",f"against the 22-December aluminium three-month of $2,695.50 is {ALR}"),
 ("the tariff leg of the US Midwest duty-paid premium is $1,447.50 on 21-December cash, 60.2% of",f"the tariff leg of the US Midwest duty-paid premium is ${tl:,.2f} on 22-December cash, {share:.1f}% of"),
 ("three-month at $2,702.00 and cash at $2,895.00 on 21-December;","three-month at $2,695.50 and cash at $2,780.00 on 22-December;"),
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
a0=c2.find("FIRST, THE NEW WEEK OPENED LOWER AND THE PROMPT PREMIUM EASED"); a1=c2.find("SECOND,",a0); assert a0>=0 and a1>a0
c2=c2[:a0]+"FIRST, THE PROMPT PREMIUM COLLAPSED: on Tuesday 22-December cash settled $2,780.00 (-$115.00) while three-month eased only $6.50 to $2,695.50 ($26.50 off the $2,669.00 2026 low), cutting the backwardation to $84.50 from $193.00 - the sharpest one-session narrowing of the post-expiry period, under the LME's halved limits (Notice 26/298) and a week after European Aluminium asked the LME to assess the role of market concentration. Visible LME stock dipped 375 t to 218,325 t. "+c2[a1:]
d['commercial']=c2

d['lme_commentary']=("PROMPT SQUEEZE UNWINDS; FORWARD DRIFTS TOWARD THE LOW. Tuesday 22-December: cash $2,780.00 (-$115.00), three-month $2,695.50 (-$6.50, $26.50 above the $2,669.00 2026 low); backwardation $84.50 (from $193.00) - spread and flat price moved in the SAME direction, but the prompt leg did almost all the work; visible stock 218,325 t (-375 t). "
 "Most of the complex eased on three-month (copper -1.00%, nickel -0.80%, lead -0.05%) with zinc the exception (+0.48%); the LME euro fixing was 1.0691. Trading Economics' aluminium reference showed $2,688.75 (-0.99%) for 22-December, describing the metal as on course to end the year below $2,700 and testing a 15-month low on Indonesian capacity and resumed Gulf exports despite historic warehouse tightness - a reference, not an official. "
 f"Average columns are the completed November means (cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}); three-month sits ${nov_m-m3:,.2f} below its November average. Alumina near $404/t puts the alumina-to-metal ratio near {ALR}.")
d['net_read']=("NET: BEARISH ON THE FORWARD; THE PROMPT PREMIUM IS NOW UNWINDING. Against: three-month at $2,695.50, only $26.50 off a fresh 2026 low and $315.00 below the 2026 starting official; the backwardation collapsing to $84.50 removes the main supportive signal; 2027 balance forecasts leaning to surplus (SMM ~2 Mt, ING ~0.6 Mt, S&P and Trading Economics 0.27 Mt); Indonesian supply ramping (Alamtri targets 500 kt in 2027) and Gulf exports resuming; a dollar index near 106.2 with a January Fed hike priced; Q1 MJP offers of $195-220/t unsettled with buyers pushing lower. "
 "Supportive: an $84.50 backwardation is still positive, visible stock near series lows, alumina above $400/t with Vedanta's Lanjigarh refinery short of bauxite, Brent near $93 on renewed Hormuz strikes, and the strait still restricted.")
d['bottom_line']=("BOTTOM LINE: the board rolled to Tuesday 22-December - cash $2,780.00 (-$115.00), three-month $2,695.50 (-$6.50), the backwardation collapsed to $84.50 from $193.00 and stock fell 375 t to 218,325 t. "
 "Weights held at 10% bull / 25% base / 65% bear: wave (v) of C still targets 2,633 then about 2,600; a settled close back above 2,850 would mark a throw-over and above 3,097.50 negates the count. Watch whether the spread holds under $100 on Wednesday's official, US PCE data, thin holiday liquidity into the year-end, and the Q1-2027 MJP settlement (offers $195-220/t).")

NEW="HELD 23-DECEMBER (ON THE TUESDAY 22-DECEMBER OFFICIAL) AT 10/25/65: three-month fell $6.50 to $2,695.50 - $26.50 above the $2,669.00 low, no new low and no reversal - while the backwardation collapsed to $84.50, removing much of the prompt support; weights stand until 2,633 prints or a settled reversal above 2,850. "
for s in d['outlook']['scenarios']:
    assert s['drivers'].startswith("HELD 22-DECEMBER"); s['drivers']=NEW+s['drivers']
for k in ('bull','base','bear'): d['outlook']['scenario_paths'][k][0]=m3

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('THE CONTANGO RISK'):
        r['risk']+=" UPDATE 23-DECEMBER: the 22-December official backwardation COLLAPSED to $84.50 from $193.00 - now $109.00 from a $24.50 contango, the closest since the squeeze began. Trend moved to UP (the risk of a flip to contango is rising)."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE STOCK DRAWDOWN'):
        r['risk']+=" UPDATE 23-DECEMBER: stock FELL 375 t to 218,325 t on 22-December - 9,650 t off the 208,675 t low. Trend held at FLAT."; r['trend']='flat'; hit+=1
    elif r['risk'].startswith('THE EX-CHINA RESTART PIPELINE'):
        r['risk']+=" UPDATE 23-DECEMBER: Alamtri's North Kalimantan smelter (Indonesia) targets 500,000 t in 2027 from about 370,000 t expected in 2026, with 88-90% of sales overseas (AL Circle, 22-December); Trading Economics again cites Indonesian capacity and resumed Gulf exports. Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('STRAIT OF HORMUZ'):
        r['risk']+=" UPDATE 23-DECEMBER: status 'restricted'; UKMTO reported a tanker struck by projectiles off Khor Fakkan (21-December) and reports describe an LNG carrier and a cargo ship attacked in the same area (22-December); IRGC claims four tankers on fire from mine strikes are unverified; the Straits brief notes a UN-cited report of 'clear progress' on a Hormuz mechanism not carried by major wires (Straits Daily Brief, 23-December). Brent jumped almost 4% on 22-December (Trading Economics). Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE FEDERAL RESERVE PATH'):
        r['risk']+=" UPDATE 23-DECEMBER: the dollar index holds near 106.15, close to a 21-month high, ahead of November PCE data; markets price a high chance of a January Fed hike and at least one more by June (Trading Economics). Trend held at UP."; r['trend']='up'; hit+=1
assert hit==5,hit
hc=0
for cat in d['outlook']['catalysts']:
    if cat['date']=='Daily, from Tue 22-Dec':
        hc+=1; cat['date']='Daily, from Wed 23-Dec'
        cat['event']=("TUESDAY 22-DECEMBER OFFICIAL: cash $2,780.00 (-$115.00); three-month $2,695.50 (-$6.50); backwardation $84.50 (collapsed from $193.00; same direction as the forward); stock 218,325 t (-375 t). NEXT: Wednesday 23-December official (13:20 London; thin pre-holiday trade) - a settle below 2,669 opens 2,633 then about 2,600; a settle back above 2,850 would signal a throw-over; above 3,097.50 negates the count; invalidation 3,289. A second spread settle under $100 would confirm the prompt squeeze is unwinding.")
    elif cat['date']=='Dec 2026' and cat['event'].startswith('Q1-2027 JAPANESE'):
        cat['event']+=" UPDATE 23-DECEMBER: still no settlement found on an extended search (offers $195-220/t; Marubeni targets $100-200/t; buyers cite spot below $150/t)."
assert hc==1,hc
d['outlook']['ai_analysis'].insert(0,"WEDNESDAY 23-DECEMBER ON THE TUESDAY 22-DECEMBER OFFICIAL: cash plunged $115.00 to $2,780.00 while three-month eased $6.50 to $2,695.50, collapsing the backwardation to $84.50 from $193.00 - spread and forward in the same direction but driven by the prompt leg; visible stock fell 375 t to 218,325 t. The prompt squeeze that kept spreads above $150 for most of December is unwinding, which removes a key support for the flat price. Supply-side news stays heavy (Alamtri targets 500 kt in Indonesia for 2027) while Vedanta's 5 Mt Lanjigarh alumina refinery reports only days of bauxite cover. Hormuz attacks continued; Brent near $93; dollar index near 106.15. Daily weights held at 10/25/65; Q1-2027 MJP still unsettled.")

st=d['ew']['short_term']; nx=st['now_x']
st['proj']={'bull':[[nx,m3],[0.99997,2850],[1.0,2994.5]],'base':[[nx,m3],[0.99997,2633],[1.0,2600]],'bear':[[nx,m3],[0.99997,2600],[1.0,2500]]}
st['fwd_pivots'][0]['w']=("UPDATED 23-DECEMBER: three-month settled 2,695.50 on 22-December (-6.50), a second lower close after the three-session bounce off the 2,669.00 low - still inside wave (v) of C, not a confirmed low. Cardinal rules intact - wave (ii) at 3,289 below the 3,374 origin, wave (iii) ($294.50) longer than wave (i) ($191), wave (iv) at 3,097.50 clear of the 3,183 wave (i) low. Next targets 2,633 then about 2,600. A settled close back above 2,850 would mark the extension as a throw-over; above 3,097.50 negates this count.")
lt=d['ew']['long_term']
lt['proj']={'bull':[[lt['now_x'],m3],[0.78,3150],[0.9,3350],[1.0,3500]],'base':[[lt['now_x'],m3],[0.78,2633],[0.9,2850],[1.0,3000]],'bear':[[lt['now_x'],m3],[0.8,2600],[1.0,2500]]}
EWP=("REVIEWED 23-DECEMBER ON THE TUESDAY 22-DECEMBER OFFICIAL: three-month settled 2,695.50 (-6.50), a second lower close after the $44 bounce off the 2,669.00 low - consistent with the extending wave (v) of C; the count is NOT re-labelled and 2,669 is not treated as a confirmed pivot. BASE CASE (about 70%): wave (v) completes in the 2,633-2,600 zone (the weekly 78.6% area); a settle below 2,669 would confirm the next leg. ALTERNATE (about 30%): the 2,669 low already ended a throw-over, needing a settled close back above 2,850 to confirm. "
 "INVALIDATION: of the count, a settled close above 3,097.50; of the bearish C-wave count, 3,289. Cash's $115.00 fall and the backwardation's collapse to $84.50 are prompt-spread effects and do not alter the three-month count, though the loss of prompt support modestly favours the base case. Confidence moderate. ")
EWL=("REVIEWED 23-DECEMBER: the week w/c 21-December is trading at 2,695.50 after two sessions, below the prior week's 2,713.00 close and the 2,750 weekly trigger, so the preferred weekly count stands: the correction of the 2,300-3,855 advance extending toward the 78.6% retracement near 2,633 (about 60%), with the shallower 2,700-2,850 completion zone the secondary case (about 40%). No historical pivot is re-labelled. A weekly close above 2,994.50 would favour a completed correction; a weekly close above 3,110 negates the deeper path. Confidence moderate-to-low. ")
for k,pfx in (('short_term',EWP),('long_term',EWL)):
    w=d['ew'][k]['writeup']; assert w.startswith('REVIEWED 22-DECEMBER')
    d['ew'][k]['writeup']=pfx+w[w.index('REVIEWED 19-DECEMBER'):]
d['ew']['updated']=RD

M={m['name']:m for m in d['macro']}
M['EUR/USD'].update(value='1.06910',day="LME fixing on 22-December, down from 1.07100 on 21-December",note="REFRESHED 23-DECEMBER to the 22-December LME fixing via Westmetall, the same session as the LME board.")
M['Brent crude ($/bbl)'].update(value='93.17',day="about $93.17 on 23-December (-0.77%, Trading Economics; its stats section shows $93.27 / -0.67%) after an almost 4% jump on 22-December; Straits Daily Brief $93.28-93.80 late 23-December UTC - marks differ by timing and are not averaged",
  note="REFRESHED WEDNESDAY 23-DECEMBER-2026 (Trading Economics): Brent eased after a near-4% jump on escalating attacks on commercial vessels (IRGC claims of four tankers on fire in Hormuz; strikes near the UAE and in Iraqi waters); higher Gulf loadings, 2027 surplus expectations and an API-reported 2.5 mb US crude build capped gains. SOURCE: "+TEB+" ; "+STR)
M['US dollar index (DXY)'].update(value='106.15',day="about 106.15 on 23-December (+0.03%; +2.25% on the month, +8.38% on the year, Trading Economics)",
  note="REFRESHED WEDNESDAY 23-DECEMBER-2026 (Trading Economics): the dollar holds near a 21-month high ahead of November PCE inflation data, with markets pricing a high chance of a January Fed hike and at least one more by June. A firm dollar weighs on dollar-priced metals. SOURCE: "+TDX)

C=d['caveats']
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE TUESDAY 22-DECEMBER-2026 LME OFFICIAL, the latest published at about 05:40 UTC on Wednesday 23-December (Wednesday's official prints at 13:20 London, after the run). Nothing was estimated or taken intraday; 21-December forms the previous column. "
 "Reference marks seen in the press (Trading Economics aluminium $2,688.75 for 22-December) are not officials and are not used in the board.")
C[1]=("SOURCE CHECK (23-DECEMBER): the cache-busted Westmetall ENGLISH and GERMAN overviews both show the full 22-December session and agree figure-for-figure (aluminium 2,780.00/2,695.50/218,325 (-375); copper 11,858.00/11,910.00/349,825 (+300); nickel 14,770.00/14,970.00/262,746 (-2,976); zinc 3,565.00/3,558.00/142,075 (-2,250); lead 1,854.50/1,873.00/224,875 (-1,875); tin 41,425.00/41,255.00/3,200 (-140); EUR/USD MTLE 1.06910). The English aluminium per-metal table shows 22-December as its newest row. The copper, nickel, zinc and lead per-metal tables were not re-fetched; both overviews carry their full session with stock changes.")
C[2]=("COMPENSATING CHECKS: the aluminium per-metal table's 21-, 18-, 17-, 16-, 15-, 14- and 11-December rows match the stored series; aluminium's 22-December stock change (-375 t) reconciles with the stored 21-December stock; the EN and DE overviews agree with each other and with the English table.")
C[3]=("STOCK CHANGES 22-December: aluminium -375 to 218,325; copper +300 to 349,825; nickel -2,976 to 262,746; zinc -2,250 to 142,075; lead -1,875 to 224,875; tin -140 to 3,200.")
C[4]=(f"THE WHOLE BOARD SITS ON ONE UNIFORM SESSION (22-December) AND NO INTRADAY OR UNOFFICIAL MARK IS USED IN IT. LME AVERAGE COLUMNS are the completed NOVEMBER-2026 official means - aluminium cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}, stock {nov_s:,} t, spread ${nov_sp:,.2f}; copper ${NAV['Copper']:,.2f}, nickel ${NAV['Nickel']:,.2f}, zinc ${NAV['Zinc']:,.2f}, lead ${NAV['Lead']:,.2f}. The EUR/USD average cell still carries the August mean and is labelled as such. Zinc and lead in the history chart use the DECEMBER month-to-date cash average (sixteen sessions, 01-22 December) as their latest point. "
 "The price chart axis (floor 2,500 / ceiling 3,450) brackets cash 2,780.00 and three-month 2,695.50 with $195 headroom above the floor; the stock chart axis floor of 180,000 t leaves 38,325 t headroom below visible stock; both are re-checked each run.")
C[5]="SPREAD CONVENTION, STATED EVERY RUN BECAUSE IT IS THE MOST MISREAD FIGURE ON THE PAGE: cash ABOVE three-month is BACKWARDATION; cash BELOW three-month is CONTANGO. Cash $2,780.00 against three-month $2,695.50 is therefore an $84.50 BACKWARDATION, down from $193.00 on 21-December. On 22-December the spread and three-month moved in the SAME direction (both down). The dashboard uses the settled officials only."
hit=0
for i,cv in enumerate(C):
    if cv.startswith("FETCH NOTE"):
        C[i]=("FETCH NOTE 23-DECEMBER (WEDNESDAY): one non-authorised fetch failed (a Business Recorder MJP article returned HTTP 403; not retried, the information was covered by other search results). All authorised fetches succeeded: Westmetall EN and DE overviews and the English aluminium per-metal table, the Straits Daily Brief (23-December), AL Circle news (incl. Alamtri and Vedanta Lanjigarh articles), Trading Economics (aluminium, Brent, dollar index); the SMM news front page carried no dated aluminium headline this run. The Q1-2027 MJP status was checked by an extended WebSearch (no settlement - Q1 stays PENDING). Copper 22-December point appended to inputs[].hist; no other input mark appended (none newly published). IRGC claims of tanker fires and the UN-cited Hormuz 'progress' report are unverified."); hit+=1
    elif cv.startswith("MACRO UPDATE 22-DECEMBER"):
        C[i]=("MACRO UPDATE 23-DECEMBER: Brent ($93.17, Trading Economics 23-December) and the dollar index (106.15, 23-December) were refreshed this run; EUR/USD moved to the 22-December LME fixing (1.06910); TTF stays on the 18-December close (EUR 68.5) and the US ten-year row keeps its labelled date. "+cv.split("the US ten-year row keeps its labelled date. ",1)[1]); hit+=1
assert hit==2,hit

d['so_what']={"line":"Aluminium's prompt squeeze is unwinding - the cash premium over three-month collapsed from $193 to $85 in one session - while the forward sits just $26.50 above its 2026 low at $2,695.50, leaving supply growth and a strong dollar firmly in control into year-end.",
 "points":[
 "WHAT MOVED: the board rolled to Tuesday 22-December. Cash fell $115.00 to $2,780.00 but three-month only $6.50 to $2,695.50 (YTD about -10.5%), so the backwardation (cash above three-month) collapsed to $84.50 from $193.00 - spread and forward moved in the SAME direction, driven by the prompt leg. Visible LME stock fell 375 t to 218,325 t. Copper (-1.0%) and nickel (-0.8%) also eased; zinc rose 0.5%.",
 "WHY: the extreme December tightness at the front of the curve is easing (it was already under LME limits and a European Aluminium challenge), while the outlook is dominated by supply - Indonesian capacity (Alamtri targets 500,000 t in 2027) and resumed Gulf exports - and a dollar index near 106.2, close to a 21-month high with a January Fed hike priced.",
 "48H DEVELOPMENTS: more vessel attacks near Hormuz (UKMTO: tanker struck off Khor Fakkan; LNG carrier and cargo ship reported hit); Brent jumped almost 4% before easing to about $93. India's 5 Mt Lanjigarh alumina refinery reported only days of bauxite cover amid a state-supplier dispute - an alumina-side risk. Q1-2027 Japanese premium still unsettled (offers $195-220/t).",
 "WHAT TO WATCH: Wednesday's official - whether the spread holds under $100; a three-month settle below $2,669 opens about $2,633-2,600, back above $2,850 would signal a false break; US PCE data; thin holiday liquidity; a Q1 MJP settlement."]}

d['feed']=([
 {"when":"Tue 22-Dec","impact":"Bearish","text":"22-DECEMBER OFFICIAL: cash $2,780.00 (-$115.00); three-month $2,695.50 (-$6.50); backwardation collapsed to $84.50; stock -375 t to 218,325 t."},
 {"when":"Tue 22-Dec","impact":"Bearish","text":"Alamtri targets 500 kt of aluminium from its North Kalimantan smelter in 2027 (AL Circle)."},
 {"when":"Wed 23-Dec","impact":"Bullish (logistics)","text":"HORMUZ: more vessel strikes near Khor Fakkan; Brent jumped ~4% then eased to ~$93 (Straits brief, Trading Economics)."},
]+d['feed'])[:12]
d['news']=[
 {"theme":"LME","horizon":"Immediate","impact":"Bearish","url":W,
  "headline":"LME ALUMINIUM PROMPT SQUEEZE UNWINDS. The Tuesday 22-December official put cash at $2,780.00 (-$115.00) and three-month at $2,695.50 (-$6.50, $26.50 above the 15-December $2,669.00 2026 low), collapsing the backwardation to $84.50 from $193.00; visible stock fell 375 t to 218,325 t. Trading Economics' reference (not an official) described aluminium as on course to end the year below $2,700, testing a 15-month low."},
 {"theme":"Supply / Indonesia","horizon":"0-12 months","impact":"Bearish","url":ALM,
  "headline":"ALAMTRI TARGETS 500 KT FROM NORTH KALIMANTAN IN 2027 (AL Circle, 22-December): PT Kalimantan Aluminium Industry, which began commissioning in December 2025 and commercial sales in July 2026, expects about 370,000 t in 2026 (74% of capacity) and 500,000 t in 2027; 88-90% of sales go overseas, priced on LME plus premium, and it plans to seek LME registration in 2027."},
 {"theme":"Alumina / India","horizon":"Near-term","impact":"Bullish (alumina)","url":VED,
  "headline":"VEDANTA'S LANJIGARH REFINERY SHORT OF BAUXITE (AL Circle, 18-December): the 5 Mt/yr Odisha refinery told India's Supreme Court on 14-December it had only 1-2 days of bauxite inventory after Odisha Mining Corporation shipments fell about 78% in early December amid a price dispute; the company is negotiating fresh supply at prevailing rates and the case was adjourned to early January."},
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish (logistics)","url":STR,
  "headline":"MORE STRIKES NEAR HORMUZ (Straits Daily Brief, 23-December): UKMTO reported a tanker struck by projectiles off Khor Fakkan on 21-December, with reports of an LNG carrier and a cargo ship attacked in the same area on 22-December; IRGC claims of four tankers on fire are unverified. UKMTO verified at least 174 transits on 10-16 December, about 80% below pre-war. Brent jumped almost 4% on 22-December before easing to about $93 (Trading Economics)."},
 {"theme":"Macro","horizon":"0-3 months","impact":"Bearish","url":TDX,
  "headline":"DOLLAR HOLDS NEAR 21-MONTH HIGH AHEAD OF PCE (Trading Economics, 23-December): the dollar index sits about 106.15, up about 8.4% on the year, as markets price a high chance of a January Fed hike and at least one more by June - a headwind for dollar-priced metals."},
 {"theme":"Alumina / China","horizon":"Near-term","impact":"Mixed","url":CNA,
  "headline":"CHINA'S ALUMINA IMPORTS CROSS 3.4 MT (AL Circle, 22-December), fed mainly by Australia and Indonesia - imported alumina continues to supply the world's largest aluminium market."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

# producer_status: replace the stable, secured Bell Bay row with the newly constrained Lanjigarh refinery (keeps 10 rows)
ps_=d['producer_status']; idx=[i for i,p in enumerate(ps_) if p['name'].startswith('Rio Tinto (RIO) - Bell Bay')]; assert len(idx)==1
ps_[idx[0]]={"name":"Vedanta (VEDL) - Lanjigarh alumina refinery, India","status":"CONSTRAINED - BAUXITE SUPPLY DISRUPTED; ONLY 1-2 DAYS OF INVENTORY REPORTED TO INDIA'S SUPREME COURT ON 14-DECEMBER; TALKS WITH THE ODISHA GOVERNMENT FOR FRESH SUPPLY AT PREVAILING RATES",
 "impact":"Alumina supply risk at a 5 Mt/yr refinery (Vedanta's only one); a prolonged shortfall would tighten Indian alumina and could feed through to smelter feed availability",
 "update":"ADDED 23-DECEMBER (AL Circle, 18-December): Odisha Mining Corporation's average daily bauxite shipments fell about 78% to 2,303 t/day on 02-07 December from 10,303 t/day, in a dispute over the 2004 supply agreement (OMC demands about INR 35.39bn principal; Vedanta contests). The Orissa High Court dismissed Vedanta's petition on 01-October; on 17-December Vedanta did not seek interim relief, citing talks with the state, and the Supreme Court adjourned the case to the first week of January. No later public update located as of 23-December. (Replaces the Bell Bay row, whose power and support is secured to 2031.)",
 "src":["AL Circle - Vedanta's alumina refinery has only two days of bauxite inventory remaining (18-Dec-2026)",VED],"asof":RD}
for p in d['producer_status']: p['asof']=RD

d['sources'][:0]=[
 ["Westmetall - LME official prices and stocks, 22-Dec-2026 session (EN and DE overviews agree; English aluminium per-metal table newest row 22-Dec; MTLE 1.06910), fetched 23-Dec",W],
 ["AL Circle - Alamtri Minerals targets 500kt of aluminium production from North Kalimantan smelter in 2027 (22-Dec-2026)",ALM],
 ["AL Circle - Vedanta's alumina refinery has only two days of bauxite inventory remaining (18-Dec-2026)",VED],
 ["AL Circle - China's alumina imports cross 3.4Mt (22-Dec-2026)",CNA],
 ["Straits Daily Brief - Hormuz status, 23-Dec-2026",STR],
 ["Trading Economics - aluminium reference, 22-Dec-2026 ($2,688.75, -0.99%)",TEA],
 ["Trading Economics - Brent crude, 23-Dec-2026 ($93.17)",TEB],
 ["Trading Economics - US dollar index, 23-Dec-2026 (about 106.15)",TDX],
 ["MINING.COM / Reuters - Q1-2027 Japan premium offers $195-220/t; Marubeni view (no settlement as of 23-Dec)",MJP]]
for x in (["AL Circle - Alamtri North Kalimantan 2027 target (22-Dec-2026)",ALM],["AL Circle - Vedanta Lanjigarh bauxite shortfall (18-Dec-2026)",VED],["Straits Daily Brief - Hormuz, 23-Dec-2026",STR]): d['outlook']['sources'].append(x)

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-12-21',2895.0,2702.0,218700]
ph['rows'][-1]=['2026-12-22',cash,m3,stk]; ph['updated']=RD
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok',tl,resid,round(share,1),ALR,mh['al'][-1],mh['zn'][-1],mh['pb'][-1])
