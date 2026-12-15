# Re-run 2026-12-15 ~08:15 UTC (owner asked "updated?" in-session). Westmetall has now published MONDAY 14-Dec:
# EN Al per-metal table newest row 14-Dec (3,071.00 / 2,714.50 / 208,675) and DE overview session 14-Dec agree; MTLE 1.07580.
# Board ROLLED ONE SESSION to 14-Dec. New week (w/c 14-Dec) -> price_history row APPENDED. Spread and 3M moved in OPPOSITE directions.
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-12-15'; assert d['report_date']==RD
W="https://www.westmetall.com/en/markdaten.php"; WD="https://www.westmetall.com/de/markdaten.php"
def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==2975.0 and B['LME 3-month']['cur']==2757.0
nov_c,nov_m,nov_s,nov_sp=B['LME Cash settlement']['avg'],B['LME 3-month']['avg'],B['LME warehouse stock (t)']['avg'],B['Cash-to-3M spread']['avg']
NAV={m['name']:m['avg'] for m in d['metals_detail']}
pc,pm,ps=2975.0,2757.0,209425
cash,m3,stk=3071.0,2714.5,208675
spr=cash-m3; psp=pc-pm; assert spr==356.5 and psp==218.0 and ps-750==stk
ytd=(m3/3010.5-1)*100
CU=(11696.0,11758.0,334325); NI=(14940.0,15150.0,281328); ZN=(3421.5,3413.0,147500); PB=(1850.0,1880.0,234000)
CU0=(12007.0,12055.5,332850); NI0=(15025.0,15230.0,281340); ZN0=(3495.0,3470.0,147575); PB0=(1872.5,1886.0,234625)
R=d['metals_series']['rows']; assert d['metals_series']['asof']=='2026-12-11'
for k,c0 in (('CU',CU0),('NI',NI0),('ZN',ZN0),('PB',PB0)): assert R[k][-1]==c0[0],k
ZN9=R['ZN'][-9:]; PB9=R['PB'][-9:]   # Dec 01..11 (9 sessions)

VER=("COMPILED TUESDAY 15-DECEMBER-2026 (RE-RUN ABOUT 08:15 UTC). THE BOARD IS THE MONDAY 14-DECEMBER-2026 LME OFFICIAL - THE LATEST PUBLISHED SESSION; Tuesday's official prints at 13:20 London. It ROLLED ONE SESSION on this re-run (the Friday 11-December official is the PREVIOUS column); the 05:35 UTC run had carried 11-December because the 14-December session was not yet on the public pages. "
 "COMPLETENESS CHECKS: (1) the cache-busted Westmetall ENGLISH aluminium per-metal table shows 14-December as its newest row (11- and 10-December rows match the stored series); (2) the cache-busted GERMAN overview shows the full 14-December session for all metals with stocks, stock changes and FX (EUR/USD MTLE 1.07580) and matches the English aluminium row; (3) aluminium stock reconciles (-750 t). "
 "The whole board sits on ONE UNIFORM SESSION (14-December). AVERAGE COLUMNS remain the completed NOVEMBER-2026 official means (21 sessions) - the prior-month average.")
ALT=(f" MONDAY 14-DECEMBER (the board): CASH SETTLED $3,071.00, UP $96.00 FROM FRIDAY'S $2,975.00; THREE-MONTH SETTLED $2,714.50, DOWN $42.50 OR {(m3/pm-1)*100:.2f}% FROM $2,757.00 - a NEW 2026 LOW on this series, $45.50 below the 2,760.00 low of 25-November, $14.50 above the 2,700 wave target and $296.00 below the first-published 2026 three-month official of $3,010.50 (year to date {ytd:+.2f}%). "
 "THE BACKWARDATION WIDENED $138.50 TO $356.50 - the widest settled spread since the late-November squeeze (AL Circle reported $405 on 23-November). SPREAD AND FLAT PRICE MOVED IN OPPOSITE DIRECTIONS: cash rose while three-month fell - nearby squeeze into the 16-December December-prompt expiry against a weakening forward. "
 "VISIBLE LME STOCK FELL 750 t TO 208,675 t - a NEW SERIES LOW.")
d['kpi_cards']=[
 {"label":"LME CASH ($/t)","value":"3,071.0","pos":True,"delta":VER+ALT+f" November's official cash mean was ${nov_c:,.2f}; cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it."},
 {"label":"LME 3-MONTH ($/t)","value":"2,714.5","pos":False,"delta":VER+ALT+" ELLIOTT: the settle extends wave (v) of C as the base case expected - $14.50 above the first target of 2,700; next 2,633 (weekly 78.6% zone). The throw-over alternate (needing a settle back above 2,850) loses weight. Above 3,097.50 negates the count; daily invalidation of the bearish count remains 3,289. The WEEKLY trigger (a weekly close below 2,750) is now in play for Friday 18-December."},
 {"label":"CASH-TO-3M SPREAD ($/t)","value":"+356.5","pos":True,"delta":VER+" CONVENTION: CASH ABOVE THREE-MONTH IS BACKWARDATION; CASH BELOW THREE-MONTH IS CONTANGO. Cash $3,071.00 against three-month $2,714.50 is a $356.50 BACKWARDATION, up $138.50 from $218.00 on 11-December. Cash ROSE $96.00 while three-month FELL $42.50, so the spread widened in the OPPOSITE direction to the forward price - a classic expiry squeeze (the December prompt traded up to $300/t over January on 14-December per Bloomberg via Wisevoter, and the LME is reported to have halved its lending premiums and backwardation cap). A forty-third straight backwardation; a contango beyond $24.50 would reverse the structural signal. The completed November mean spread was a "+f"${nov_sp:,.2f} backwardation."},
 {"label":"LME STOCK (t)","value":"208,675","pos":False,"delta":VER+f" VISIBLE LME ALUMINIUM STOCK FELL 750 t TO 208,675 t ON 14-DECEMBER - a NEW SERIES LOW, below Friday's 209,425 t. November's mean stock was {nov_s:,} tonnes; the level is {nov_s-stk:,} t below it."},
]
d['benchmark']=[
 {"name":"LME Cash settlement","cur":cash,"prev":pc,"avg":nov_c,"note":VER+ALT+f" AVERAGE COLUMN = the completed NOVEMBER-2026 official cash mean of ${nov_c:,.2f}; cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it. PREVIOUS COLUMN = the 11-December official."},
 {"name":"LME 3-month","cur":m3,"prev":pm,"avg":nov_m,"note":VER+f" THREE-MONTH SETTLED $2,714.50, DOWN $42.50 FROM THE 11-DECEMBER $2,757.00 - a new 2026 low, $45.50 below the 2,760.00 low of 25-November and $14.50 above 2,700; $296.00 below the 02-January three-month official (year-to-date {ytd:+.2f}%). AVERAGE COLUMN = the completed NOVEMBER-2026 official three-month mean of ${nov_m:,.2f}; three-month sits ${abs(nov_m-m3):,.2f} below it."},
 {"name":"LME warehouse stock (t)","cur":stk,"prev":ps,"avg":nov_s,"note":VER+f" STOCK DOWN 750 t TO 208,675 t on 14-December - a new series low. AVERAGE COLUMN = the November-2026 mean of {nov_s:,} tonnes; level {nov_s-stk:,} tonnes below it."},
 {"name":"Cash-to-3M spread","cur":spr,"prev":psp,"avg":nov_sp,"note":VER+f" A $356.50 BACKWARDATION, UP $138.50 FROM $218.00 ON 11-DECEMBER. CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. AVERAGE COLUMN = the November-2026 mean spread of ${nov_sp:,.2f}. On 14-December cash rose $96.00 while three-month fell $42.50 - the spread and the forward price moved in OPPOSITE directions. REVERSAL CONDITION (a BACKWARDATION BEYOND $15.00 on a settled official): held every session since 30-October - latest $268.00, $218.00 and $356.50."},
 {"name":"EUR/USD LME fixing","cur":1.0758,"prev":1.0828,"avg":1.1465,"note":VER+" THE LME EURO FIXING WAS 1.07580 ON 14-DECEMBER (11-December 1.08280) - a firmer dollar. PREVIOUS COLUMN = the 11-December fixing. AVERAGE CAVEAT: this cell still carries the AUGUST-2026 mean (1.1465) because a full later-month fixing series was not available from the public source; it is labelled rather than estimated."},
]
d['outlook']['forward_path']=[
 {"tenor":"Cash (14-Dec official)","price":"3,071.0","basis":"THE MONDAY 14-DECEMBER-2026 OFFICIAL CASH SETTLEMENT OF $3,071.00, UP $96.00 (11-December $2,975.00). Next print Tuesday 15-December 13:20 London."},
 {"tenor":"3-month (14-Dec official)","price":"2,714.5","basis":"THE 14-DECEMBER-2026 OFFICIAL THREE-MONTH OF $2,714.50, DOWN $42.50 - a new 2026 low, $14.50 above the 2,700 wave target."},
 {"tenor":"Cash-to-3M structure","price":"+356.5 (BACKWARDATION)","basis":"A $356.50 BACKWARDATION, widened from $218.00; cash up and three-month down - opposite directions, ahead of the 16-December December-prompt expiry."},
 {"tenor":"Visible LME stock","price":"208,675 t","basis":f"DOWN 750 t on 14-December to a new series low; November mean {nov_s:,} t."},
]
d['outlook']['curve_note']=("THE PROMPT SQUEEZE RE-INTENSIFIED INTO EXPIRY. On the 14-December official cash $3,071.00 sits $356.50 ABOVE three-month $2,714.50, a BACKWARDATION widened from $218.00 on 11-December, even as the LME is reported to have halved lending premiums and its backwardation cap (The Private Banker, 14-December) after cutting the lending threshold to 30%. "
 "CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. Recent sequence: $169.00, $268.00, $218.00 and now $356.50. "
 f"READ: cash rose while the forward fell to a new 2026 low - SPREAD AND FLAT PRICE IN OPPOSITE DIRECTIONS - consistent with short-covering into the 16-December December prompt (December traded up to $300/t over January per Bloomberg via Wisevoter) against a forward priced for a 2027 surplus. The completed November mean spread was ${nov_sp:,.2f}; a contango beyond $24.50 would be the bearish structural confirmation.")
assert d['chart_price_axis']==[2600,3450] and d['chart_stock_axis']==[180000,255000]
ls=d['lme_series']; assert ls[-1][0]=='11-Dec' and len(ls)==15
d['lme_series']=ls[1:]+[["14-Dec",cash,m3,stk]]
assert all(180000<r[3]<255000 and 2600<r[1]<3450 and 2600<r[2]<3450 for r in d['lme_series'])
d['metals_board']=[
 {"name":"Aluminium","price":m3,"day":round((m3/pm-1)*100,2),"ytd":round(ytd,2)},
 {"name":"Copper","price":CU[1],"day":round((CU[1]/CU0[1]-1)*100,2),"ytd":round((CU[1]/12511-1)*100,2)},
 {"name":"Nickel","price":NI[1],"day":round((NI[1]/NI0[1]-1)*100,2),"ytd":round((NI[1]/16915-1)*100,2)},
 {"name":"Zinc","price":ZN[1],"day":round((ZN[1]/ZN0[1]-1)*100,2),"ytd":round((ZN[1]/3130.5-1)*100,2)},
 {"name":"Lead","price":PB[1],"day":round((PB[1]/PB0[1]-1)*100,2),"ytd":round((PB[1]/2008-1)*100,2)}]
mh=d['metals_history']; assert mh['labels'][-1]=='now'
mh['al'][-1]=round(mh['al'][-1]*m3/pm,1); mh['cu'][-1]=round(mh['cu'][-1]*CU[1]/CU0[1],1); mh['ni'][-1]=round(mh['ni'][-1]*NI[1]/NI0[1],1)
mh['zn'][-1]=round(mh['zn'][-1]*((sum(ZN9)+ZN[0])/10)/(sum(ZN9)/9),1); mh['pb'][-1]=round(mh['pb'][-1]*((sum(PB9)+PB[0])/10)/(sum(PB9)/9),1)
ms=d['metals_series']
for k,c in (('CU',CU),('NI',NI),('ZN',ZN),('PB',PB)): R[k]=R[k][1:]+[c[0]]; assert len(R[k])==15
ms['asof']='2026-12-14'
ms['basis']=("Last fifteen PUBLISHED LME official cash sessions per metal, ending MONDAY 14-DECEMBER-2026 (the latest published session). THE WINDOW ROLLED ONE SESSION on the 15-December re-run: 23-November dropped and 14-December appended, so the window is 24-November to 14-December. The 14-December points were read from the cache-busted Westmetall German overview (full session with stocks and FX), cross-checked against the English aluminium per-metal table.")
ms['src']=["Westmetall - LME official cash settlements, German overview and English per-metal tables (14-December-2026 session)",WD]
AVGNOTE=" AVERAGE COLUMN: the completed NOVEMBER-2026 mean of official cash (21 sessions) - the prior-month average for December."
def chg(a,b): return "unchanged" if a==b else f"{'up' if a>b else 'down'} ${abs(a-b):,.2f} or {abs(a/b-1)*100:.2f}%"
MD=[
 ("Copper",CU,CU0," STRUCTURE: a $62.00 CONTANGO (11-December a $48.50 contango). Stock rose 1,475 t to 334,325 t."),
 ("Nickel",NI,NI0," STRUCTURE: CONTANGO $210.00 (11-December $205.00). Stock fell 12 t to 281,328 t."),
 ("Zinc",ZN,ZN0," STRUCTURE: an $8.50 BACKWARDATION (11-December a $25.00 backwardation). Stock fell 75 t to 147,500 t."),
 ("Lead",PB,PB0," STRUCTURE: CONTANGO $30.00 (11-December $13.50). Stock fell 625 t to 234,000 t."),
]
CROSS=(f" CROSS-METAL 14-DECEMBER: weaker again across the board on three-month - aluminium {(m3/pm-1)*100:+.2f}%, copper {(CU[1]/CU0[1]-1)*100:+.2f}%, nickel {(NI[1]/NI0[1]-1)*100:+.2f}%, zinc {(ZN[1]/ZN0[1]-1)*100:+.2f}% and lead {(PB[1]/PB0[1]-1)*100:+.2f}%; the LME euro fixing fell to 1.0758 (from 1.0828), a firmer dollar.")
d['metals_detail']=[{"name":n,"cash":c[0],"m3":c[1],"avg":NAV[n],"src":VER+AVGNOTE+f" {n.upper()} 14-DECEMBER: cash ${c[0]:,.2f}, {chg(c[0],c0[0])} from 11-December; three-month ${c[1]:,.2f}, {chg(c[1],c0[1])}."+txt+f" November cash mean ${NAV[n]:,.2f}; cash sits ${abs(c[0]-NAV[n]):,.2f} "+("above" if c[0]>NAV[n] else "below")+" it."+CROSS,"src_url":WD} for (n,c,c0,txt) in MD]

for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1][0]=='11-Dec' and i['hist'][0][0]=='23-Nov'
        i['hist']=i['hist'][1:]+[["14-Dec",CU[0]]]; assert [v for _,v in i['hist']]==R['CU']
        i['val']="~11,758.00 (3M); 11,696.00 (cash) $/t"; i['ratio']="~11,696.00 $/t cash vs LME 3M 11,758.00 $/t"; i['trend']='down'
        i['src']=("LME official cash settlement, rolled ONE SESSION to the MONDAY 14-DECEMBER-2026 session at $11,696.00 (11-December $12,007.00). 23-November dropped and 14-December appended, so the series is the last fifteen published official cash sessions, 24-November to 14-December - the same window as the LME Board sparklines. Official settlement only, from Westmetall. "
                  f"Copper structure for context: a $62.00 contango on 14-December; stock 334,325 t; November official cash mean ${NAV['Copper']:,.2f}.")
d['inputs_summary']=("UPDATE 15-DECEMBER (RE-RUN): Copper rolled one session to the Monday 14-December LME official cash of $11,696.00 (window 24-November to 14-December). No new carbon, fluoride, silicon or magnesium mark was located (gaps stay gaps). "+d['inputs_summary'])

tl=0.5*cash; resid=2403-tl; share=tl/2403*100
ALR=f"{404/m3*100:.2f}%"
REPL=[
 ("COMPILED TUESDAY 15-DECEMBER-2026 (LME BOARD CARRIED ON THE FRIDAY 11-DECEMBER OFFICIAL - MONDAY 14-DECEMBER'S OFFICIAL WAS NOT YET PUBLICLY AVAILABLE; AVERAGES = COMPLETED NOVEMBER MEANS).",
  "COMPILED TUESDAY 15-DECEMBER-2026, RE-RUN (LME BOARD ROLLED TO THE MONDAY 14-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)."),
 ("0.50 times the 11-December official cash of $2,975.00, or $1,487.50, DOWN $52.50 against the 10-December figure used previously",f"0.50 times the 14-December official cash of $3,071.00, or ${tl:,.2f}, UP ${tl-1487.5:,.2f} against the 11-December figure used previously"),
 ("residual market leg of $915.50, so 61.9%",f"residual market leg of ${resid:,.2f}, so {share:.1f}%"),
 ("against the 11-December aluminium three-month of $2,757.00 is 14.65%",f"against the 14-December aluminium three-month of $2,714.50 is {ALR}"),
 ("the tariff leg of the US Midwest duty-paid premium is $1,487.50 on 11-December cash, 61.9% of",f"the tariff leg of the US Midwest duty-paid premium is ${tl:,.2f} on 14-December cash, {share:.1f}% of"),
]
cnt={}
def f(s):
    for a,b in REPL:
        if a in s: cnt[a[:30]]=cnt.get(a[:30],0)+s.count(a); s=s.replace(a,b)
    return s
for k in list(d.keys()):
    if k in ('report_date','ew','sources','kpi_cards','benchmark','metals_detail','news','feed'): continue
    d[k]=walk(d[k],f)
print(cnt); assert len(cnt)==5,cnt

c2=d['commercial']
a0=c2.find("FIRST, THE PROMPT PREMIUM"); a1=c2.find("SECOND,",a0); assert a0>=0 and a1>a0
c2=c2[:a0]+"FIRST, THE PROMPT SQUEEZE RE-INTENSIFIED WHILE THE FORWARD FELL AGAIN: on 14-December cash settled $3,071.00 (+$96.00) and three-month $2,714.50 (-$42.50, a 2026 low), a $356.50 backwardation (from $218.00) - spread and forward moving in opposite directions into the 16-December December-prompt expiry. Nearby metal carries a very large premium over forward metal, so there is no carry reward for holding stock; visible LME stock fell to a 208,675 t series low, overwhelmingly Russian-origin. "+c2[a1:]
d['commercial']=c2

d['lme_commentary']=("SQUEEZE AT THE FRONT, WEAKNESS AT THE BACK. Monday 14-December: cash $3,071.00 (+$96.00), three-month $2,714.50 (-$42.50, a new 2026 low, $14.50 above the 2,700 target); backwardation $356.50 (from $218.00) - SPREAD AND FLAT PRICE MOVED IN OPPOSITE DIRECTIONS; visible stock 208,675 t (-750 t), a new series low. "
 "The December prompt expires 16-December and traded up to $300/t over January (Bloomberg via Wisevoter); the LME is reported to have halved lending premiums and its backwardation cap in a third intervention (LME notice not located). Base metals fell again on three-month (copper -2.47%, nickel -0.53%, zinc -1.64%, lead -0.32%) and the LME euro fixing slipped to 1.0758. "
 f"Average columns are the completed November means (cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}); three-month sits ${nov_m-m3:,.2f} below its November average. Alumina near $404/t puts the alumina-to-metal ratio near {ALR}.")
d['net_read']=("NET: BEARISH ON THE FORWARD; PROMPT SQUEEZE PEAKING INTO EXPIRY. Against: three-month at $2,714.50, a fresh 2026 low and $296 below the 2026 starting official; a firm dollar; 2027 balance forecasts leaning to surplus (SMM ~2 Mt, ING ~0.6 Mt, S&P 0.27 Mt); Indonesian and Gulf supply returning; CIF Japan spot at $130/t and Q1 MJP offers of $195-220/t unsettled. "
 "Supportive: a $356.50 backwardation, visible stock at a 208,675 t series low (overwhelmingly Russian-origin), alumina above $400/t, high European power costs, and Hormuz still closed. The reported LME rule easing and the 16-December expiry could compress the spread quickly.")
d['bottom_line']=("BOTTOM LINE: the board rolled to Monday 14-December - cash $3,071.00 (+$96.00), three-month $2,714.50 (-$42.50, a new 2026 low), a $356.50 backwardation and visible stock at a 208,675 t series low. "
 "Weights held at 10% bull / 25% base / 65% bear: wave (v) of C is extending as the base case expected, $14.50 above the 2,700 target, with 2,633 next. A settled close back above 2,850 would mark a throw-over; above 3,097.50 negates the count. Watch the 16-December December-prompt expiry (spread risk), Friday's weekly close versus 2,750, and the Q1-2027 MJP settlement (offers $195-220/t).")

NEW="HELD 15-DECEMBER (RE-RUN, ON THE 14-DECEMBER OFFICIAL) AT 10/25/65: three-month settled $2,714.50 (-$42.50), extending below Friday's 2026 low and confirming the bear-leaning weights set on 12-December; it has not yet reached the 2,700 target, so no further shift. Cash rose to $3,071.00 on an expiry squeeze (backwardation $356.50), a prompt effect rather than a change in the forward outlook. "
for s in d['outlook']['scenarios']:
    assert s['drivers'].startswith("HELD 15-DECEMBER AT 10/25/65"); s['drivers']=NEW+s['drivers']
for k in ('bull','base','bear'): d['outlook']['scenario_paths'][k][0]=m3

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('THE CONTANGO RISK'):
        r['risk']+=" UPDATE 15-DECEMBER (RE-RUN): the 14-December official backwardation WIDENED to $356.50 (cash $3,071.00 vs three-month $2,714.50) - $381 from a $24.50 contango. Trend held at DOWN."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('THE STOCK DRAWDOWN'):
        r['risk']+=" UPDATE 15-DECEMBER: stock fell 750 t to 208,675 t on 14-December, another series low. Trend held at UP."; r['trend']='up'; hit+=1
assert hit==2,hit
hc=0
for cat in d['outlook']['catalysts']:
    if cat['date']=='Daily, from Mon 14-Dec':
        hc+=1; cat['date']='Daily, from Tue 15-Dec'
        cat['event']=("MONDAY 14-DECEMBER OFFICIAL: cash $3,071.00 (+$96.00); three-month $2,714.50 (-$42.50, a new 2026 low, $14.50 above the 2,700 target); backwardation $356.50 (widened, opposite to the forward); stock 208,675 t (-750 t, series low). NEXT: Tuesday 15-December official (13:20 London) - a settle below 2,700 points to 2,633; a settle back above 2,850 would signal a throw-over; above 3,097.50 negates the count; invalidation 3,289. Friday 18-December weekly close versus the 2,750 weekly trigger.")
assert hc==1,hc
d['outlook']['ai_analysis'].insert(0,"TUESDAY 15-DECEMBER RE-RUN ON THE MONDAY 14-DECEMBER OFFICIAL: three-month fell $42.50 to $2,714.50, a fresh 2026 low, while cash jumped $96.00 to $3,071.00 - the backwardation widened to $356.50 as shorts covered into the 16-December December-prompt expiry, even after the LME's reported third easing of its lending rules. Visible stock made another series low at 208,675 t. All base metals fell on three-month. Wave (v) of C is extending toward 2,700/2,633; weights held at 10/25/65.")

st=d['ew']['short_term']; nx=st['now_x']
st['proj']={'bull':[[nx,m3],[0.99997,2850],[1.0,2994.5]],'base':[[nx,m3],[0.99997,2700],[1.0,2633]],'bear':[[nx,m3],[0.99997,2633],[1.0,2550]]}
st['fwd_pivots'][0]['w']=("UPDATED 15-DECEMBER: three-month settled 2,714.50 on 14-December (-42.50), extending below the 2,757.00 settle that first undercut the 2,760.00 low - wave (v) of C is extending as the base case required, and the throw-over alternate weakens. Cardinal rules intact - wave (ii) at 3,289 below the 3,374 origin, wave (iii) ($294.50) longer than wave (i) ($191), wave (iv) at 3,097.50 clear of the 3,183 wave (i) low. Targets 2,700 then 2,633. A settled close back above 2,850 would still mark the extension as a throw-over; above 3,097.50 negates this count.")
lt=d['ew']['long_term']
lt['proj']={'bull':[[lt['now_x'],m3],[0.78,3150],[0.9,3350],[1.0,3500]],'base':[[lt['now_x'],m3],[0.78,2850],[0.9,2950],[1.0,3050]],'bear':[[lt['now_x'],m3],[0.8,2633],[1.0,2550]]}
EWP=("REVIEWED 15-DECEMBER (RE-RUN) ON THE 14-DECEMBER OFFICIAL: three-month settled 2,714.50 (-42.50), a second settle below the 2,760 low, so the base case is CONFIRMED rather than re-labelled: wave (v) of C is extending. BASE CASE (about 70%, from 60%): wave (v) completes in the 2,700-2,633 zone (the weekly 78.6% area), $14.50 above the first target. ALTERNATE (about 30%): the move below 2,760 is a throw-over that ends near current levels, needing a settled close back above 2,850. "
 "INVALIDATION: of the count, a settled close above 3,097.50; of the bearish C-wave count, 3,289. Cash's $96 jump on an expiry squeeze does not alter the three-month count. Confidence moderate. ")
EWL=("REVIEWED 15-DECEMBER (RE-RUN): the week w/c 14-December opened with three-month at 2,714.50, below the 2,750 weekly trigger intraweek but the trigger is judged on Friday's close (18-December). The base case (about 55%) still reads the correction of the 2,300-3,855 advance as completing in the 2,700-2,850 zone; the alternate toward the 78.6% retracement near 2,633 rises to about 45%. A weekly close below 2,750 makes the alternate preferred; above 2,994.50 favours a completed correction; the base case loses preference only on a weekly close above 3,110. Confidence moderate-to-low. ")
for k,pfx,anchor in (('short_term',EWP,'REVIEWED 12-DECEMBER ON'),('long_term',EWL,'REVIEWED 12-DECEMBER:')):
    w=d['ew'][k]['writeup']; i0=w.index(anchor); d['ew'][k]['writeup']=pfx+w[i0:]
d['ew']['updated']=RD

M={m['name']:m for m in d['macro']}
M['EUR/USD'].update(value='1.07580',day="LME fixing on 14-December, down from 1.08280 on 11-December",note="REFRESHED 15-DECEMBER (RE-RUN) to the 14-December LME fixing via Westmetall, the same session as the LME board.")

C=d['caveats']
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE MONDAY 14-DECEMBER-2026 LME OFFICIAL, the latest published session. It ROLLED ONE SESSION on a 15-December re-run at about 08:15 UTC: the 05:35 UTC run could not yet find the 14-December session on the public Westmetall pages and carried 11-December; Westmetall has since published it. Tuesday's official prints at 13:20 London. Nothing was estimated or taken intraday; 11-December forms the previous column. "
 "Reference marks seen earlier (AL Circle about $2,729.20 on 14-December; Trading Economics about $2,678.95) are not officials and are not used in the board.")
C[1]=("SOURCE CHECK (15-DECEMBER RE-RUN): the cache-busted Westmetall ENGLISH aluminium per-metal table shows 14-December as its newest row (3,071.00 / 2,714.50 / 208,675), and the cache-busted GERMAN overview shows the full 14-December session (aluminium 3,071.00/2,714.50/208,675 (-750); copper 11,696.00/11,758.00/334,325; nickel 14,940.00/15,150.00/281,328; zinc 3,421.50/3,413.00/147,500; lead 1,850.00/1,880.00/234,000; tin 40,995.00/40,555.00/3,305; EUR/USD MTLE 1.07580). The English overview and the copper, nickel, zinc and lead per-metal tables were not re-fetched on the re-run; the German overview carries their full session with stock changes.")
C[2]=("COMPENSATING CHECKS: the aluminium per-metal table's 11- and 10-December rows match the stored series; aluminium's 14-December stock change (-750 t) reconciles with the stored 11-December stock; the German overview's aluminium figures match the English table.")
C[3]=("STOCK CHANGES 14-December: aluminium -750 to 208,675 (new series low); copper +1,475 to 334,325; nickel -12 to 281,328; zinc -75 to 147,500; lead -625 to 234,000; tin -175 to 3,305.")
C[4]=(f"THE WHOLE BOARD SITS ON ONE UNIFORM SESSION (14-December) AND NO INTRADAY OR UNOFFICIAL MARK IS USED IN IT. LME AVERAGE COLUMNS are the completed NOVEMBER-2026 official means - aluminium cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}, stock {nov_s:,} t, spread ${nov_sp:,.2f}; copper ${NAV['Copper']:,.2f}, nickel ${NAV['Nickel']:,.2f}, zinc ${NAV['Zinc']:,.2f}, lead ${NAV['Lead']:,.2f}. The EUR/USD average cell still carries the August mean and is labelled as such. Zinc and lead in the history chart use the DECEMBER month-to-date cash average (ten sessions, 01-14 December) as their latest point. "
 "The price chart axis (floor 2,600 / ceiling 3,450) brackets cash 3,071.00 and three-month 2,714.50 ($114.50 above the floor; re-bracket if three-month approaches 2,650); the stock chart axis floor of 180,000 t leaves 28,675 t headroom below visible stock; both are re-checked each run.")
C[5]="SPREAD CONVENTION, STATED EVERY RUN BECAUSE IT IS THE MOST MISREAD FIGURE ON THE PAGE: cash ABOVE three-month is BACKWARDATION; cash BELOW three-month is CONTANGO. Cash $3,071.00 against three-month $2,714.50 is therefore a $356.50 BACKWARDATION, up from $218.00 on 11-December. On 14-December the spread and three-month moved in OPPOSITE directions (cash up, three-month down). The dashboard uses the settled officials only."
hit=0
for i,cv in enumerate(C):
    if cv.startswith("FETCH NOTE"):
        C[i]=cv.replace("Monday 14-December's LME official could not be sourced (owner fallback rule 3: prior session kept on the board, everything else refreshed).","Monday 14-December's LME official could not be sourced at 05:35 UTC (fallback rule 3 applied); a 08:15 UTC re-run found it published on Westmetall (EN aluminium table, DE overview) and rolled the board.")+" Re-run appended the 14-December Copper point to inputs[].hist."; hit+=1
assert hit==1

d['so_what']={"line":"Aluminium's forward fell to a fresh 2026 low on Monday 14 December - three-month $2,714.50, down $42.50 - while cash jumped $96 to $3,071 as shorts covered into Wednesday's December-prompt expiry, blowing the backwardation out to $356.50 with LME stock at a new 208,675 t low.",
 "points":[
 "WHAT MOVED: the board rolled to Monday 14-December. Three-month fell $42.50 to $2,714.50, $45.50 below November's low; cash rose $96.00 to $3,071.00, so the backwardation (cash above three-month) widened to $356.50 from $218.00 - spread and forward moved in OPPOSITE directions. Visible LME stock fell 750 t to a 208,675 t series low. Copper, nickel, zinc and lead also fell.",
 "WHY: the front is a squeeze - the December prompt expires 16-December and traded up to $300/t over January, despite a reported third LME easing of lending rules - while the forward prices returning supply (Indonesia, Gulf restarts) and 2027 surplus forecasts (SMM ~2 Mt, ING ~0.6 Mt, S&P 0.27 Mt).",
 "48H DEVELOPMENTS: Hormuz still listed closed with unverified Iranian strike and mine claims disputed by CENTCOM; CIF Japan spot at $130/t (01-December) while Q1-2027 offers of $195-220/t remain unsettled; US-Canada tariff talks stuck on aluminium.",
 "WHAT TO WATCH: Wednesday's expiry - the spread could collapse once December rolls off; a three-month settle below $2,700 targets about $2,633, a settle back above $2,850 would signal a false break; Friday's weekly close versus $2,750; the EU Circular Economy Act and EU-India FTA (15-16 December)."]}

d['feed']=([
 {"when":"Mon 14-Dec","impact":"Bearish","text":"14-DECEMBER OFFICIAL: three-month $2,714.50 (-$42.50, a 2026 low); cash $3,071.00 (+$96.00); backwardation $356.50 (widened, opposite to the forward); stock -750 t to 208,675 t (series low)."},
]+d['feed'])[:12]
d['news']=[
 {"theme":"LME","horizon":"Immediate","impact":"Mixed","url":W,
  "headline":f"LME ALUMINIUM FORWARD AT A NEW 2026 LOW AS EXPIRY SQUEEZE LIFTS CASH. The Monday 14-December official put three-month at $2,714.50 (-$42.50) and cash at $3,071.00 (+$96.00), widening the backwardation to $356.50 from $218.00 - spread and forward moving in opposite directions ahead of the 16-December December-prompt expiry; visible stock fell 750 t to a 208,675 t series low. Copper, nickel, zinc and lead also fell on three-month. November's official means were cash ${nov_c:,.2f} and three-month ${nov_m:,.2f}."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

d['sources'].insert(0,["Westmetall - LME official prices and stocks, 14-Dec-2026 session (English aluminium per-metal table newest row 14-Dec; German overview full session incl. stocks and MTLE 1.07580), fetched on the 15-Dec re-run",WD])

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-12-11',2975.0,2757.0,209425]
ph['rows'].append(['2026-12-14',cash,m3,stk]); ph['updated']=RD   # new week w/c 14-Dec: append
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok',tl,resid,round(share,1),ALR,mh['al'][-1],mh['zn'][-1],mh['pb'][-1])
# --- cleanup: drop the superseded 05:35 'not yet available' statements (applied as a second pass)
# d['outlook']['ai_analysis'] item 1 (05:35 'not yet available') deleted; scenarios drivers 'HELD 15-DECEMBER AT 10/25/65: Monday...' segment removed.
