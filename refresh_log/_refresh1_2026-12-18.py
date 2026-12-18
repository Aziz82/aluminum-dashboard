# Daily data refresh - 2026-12-18 (FRIDAY ~02:35 UTC). Westmetall EN + DE overviews (cache-busted) BOTH show THURSDAY 17-Dec session;
# EN Al per-metal table newest row 17-Dec (2,872.50 / 2,706.00 / 218,025), 16-/15-/14-/11-Dec rows match stored. MTLE 1.07190. Board ROLLED ONE SESSION.
# Same week (w/c 14-Dec) -> price_history current-week row REPLACED. Spread NARROWED while 3M ROSE -> OPPOSITE directions.
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-12-18'; assert d['report_date']=='2026-12-17'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"
STR="https://straits.live/briefs/2026-12-18"
TEB="https://tradingeconomics.com/commodity/brent-crude-oil"
TEA="https://tradingeconomics.com/commodity/aluminum"
SMM="https://news.metal.com/newscontent/OZ47AZZDDFWXNAPHSQFXKU3X2G63ARV73H5EPHQ-chinas-aluminum-ingot-inventory-falls-on-december-17"
def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==2925.0 and B['LME 3-month']['cur']==2690.5
nov_c,nov_m,nov_s,nov_sp=B['LME Cash settlement']['avg'],B['LME 3-month']['avg'],B['LME warehouse stock (t)']['avg'],B['Cash-to-3M spread']['avg']
NAV={m['name']:m['avg'] for m in d['metals_detail']}
pc,pm,ps=2925.0,2690.5,218400
cash,m3,stk=2872.5,2706.0,218025
spr=cash-m3; psp=pc-pm; assert spr==166.5 and psp==234.5 and ps-375==stk
ytd=(m3/3010.5-1)*100; dpct=(m3/pm-1)*100
CU=(11892.5,11962.0,340950); NI=(14925.0,15125.0,274728); ZN=(3545.0,3517.5,145550); PB=(1863.0,1886.0,229850)
CU0=(11637.0,11700.0,341700); NI0=(14830.0,15040.0,275862); ZN0=(3431.0,3425.0,145550); PB0=(1862.5,1887.0,231725)
R=d['metals_series']['rows']; assert d['metals_series']['asof']=='2026-12-16'
for k,c0 in (('CU',CU0),('NI',NI0),('ZN',ZN0),('PB',PB0)): assert R[k][-1]==c0[0],k
ZN12=R['ZN'][-12:]; PB12=R['PB'][-12:]   # Dec 01..16 (12 sessions)
assert ZN12[0]==3707.0 and PB12[0]==1843.0

VER=("COMPILED FRIDAY 18-DECEMBER-2026 (ABOUT 02:35 UTC). THE BOARD IS THE THURSDAY 17-DECEMBER-2026 LME OFFICIAL - THE LATEST PUBLISHED SESSION; Friday's official prints at 13:20 London. It ROLLED ONE SESSION (the Wednesday 16-December official is the PREVIOUS column). "
 "COMPLETENESS CHECKS: (1) the cache-busted Westmetall ENGLISH and GERMAN overviews BOTH show the full 17-December session for all metals with stocks, stock changes and FX (EUR/USD MTLE 1.07190) and agree figure-for-figure; (2) the cache-busted English aluminium per-metal table shows 17-December as its newest row and its 16-, 15-, 14- and 11-December rows match the stored series; (3) aluminium stock reconciles (-375 t). "
 "The whole board sits on ONE UNIFORM SESSION (17-December). AVERAGE COLUMNS remain the completed NOVEMBER-2026 official means (21 sessions) - the prior-month average.")
ALT=(f" THURSDAY 17-DECEMBER (the board, first session with January as prompt): CASH SETTLED $2,872.50, DOWN $52.50 FROM WEDNESDAY'S $2,925.00; THREE-MONTH SETTLED $2,706.00, UP $15.50 OR {dpct:+.2f}% - a second small rise off Tuesday's 2026 low of $2,669.00, back above 2,700 but $304.50 below the first-published 2026 three-month official of $3,010.50 (year to date {ytd:+.2f}%). "
 "THE BACKWARDATION NARROWED $68.00 TO $166.50. Spread and flat price moved in OPPOSITE directions this session (forward up, spread down). "
 "VISIBLE LME STOCK FELL 375 t TO 218,025 t - a small outflow after two inflows.")
d['kpi_cards']=[
 {"label":"LME CASH ($/t)","value":"2,872.5","pos":False,"delta":VER+ALT+f" November's official cash mean was ${nov_c:,.2f}; cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it."},
 {"label":"LME 3-MONTH ($/t)","value":"2,706.0","pos":True,"delta":VER+ALT+" ELLIOTT: two small rises (+$21.50, +$15.50) do not change the count - wave (v) of C is still the base case with 2,633 next (weekly 78.6% zone), then about 2,600; the 2,669 low is NOT yet a confirmed pivot. Trading Economics' aluminium reference showed $2,725.85 (+3.49%) for 17-December (a reference only, not an official). A settled close back above 2,850 would signal a throw-over; above 3,097.50 negates the count; daily invalidation of the bearish count remains 3,289. The WEEKLY trigger (a weekly close below 2,750) is judged on today's (Friday 18-December) official."},
 {"label":"CASH-TO-3M SPREAD ($/t)","value":"+166.5","pos":False,"delta":VER+" CONVENTION: CASH ABOVE THREE-MONTH IS BACKWARDATION; CASH BELOW THREE-MONTH IS CONTANGO. Cash $2,872.50 against three-month $2,706.00 is a $166.50 BACKWARDATION, down $68.00 from $234.50 on 16-December. Cash FELL $52.50 while three-month ROSE $15.50, so the spread narrowed as the forward rose - OPPOSITE directions this session - on the first session after December expiry, with January now prompt. A forty-sixth straight backwardation; a contango beyond $24.50 would reverse the structural signal. The completed November mean spread was a "+f"${nov_sp:,.2f} backwardation."},
 {"label":"LME STOCK (t)","value":"218,025","pos":False,"delta":VER+f" VISIBLE LME ALUMINIUM STOCK FELL 375 t TO 218,025 t ON 17-DECEMBER - a small outflow after two inflows (+6,600 t and +3,125 t), still 9,350 t above the 208,675 t series low. November's mean stock was {nov_s:,} tonnes; the level is {nov_s-stk:,} t below it."},
]
d['benchmark']=[
 {"name":"LME Cash settlement","cur":cash,"prev":pc,"avg":nov_c,"note":VER+ALT+f" AVERAGE COLUMN = the completed NOVEMBER-2026 official cash mean of ${nov_c:,.2f}; cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it. PREVIOUS COLUMN = the 16-December official."},
 {"name":"LME 3-month","cur":m3,"prev":pm,"avg":nov_m,"note":VER+f" THREE-MONTH SETTLED $2,706.00, UP $15.50 FROM THE 16-DECEMBER $2,690.50 - a second small rise off the $2,669.00 2026 low; $304.50 below the 02-January three-month official (year-to-date {ytd:+.2f}%). AVERAGE COLUMN = the completed NOVEMBER-2026 official three-month mean of ${nov_m:,.2f}; three-month sits ${abs(nov_m-m3):,.2f} below it."},
 {"name":"LME warehouse stock (t)","cur":stk,"prev":ps,"avg":nov_s,"note":VER+f" STOCK DOWN 375 t TO 218,025 t on 17-December - a small outflow after two inflows, 9,350 t off the 208,675 t series low. AVERAGE COLUMN = the November-2026 mean of {nov_s:,} tonnes; level {nov_s-stk:,} tonnes below it."},
 {"name":"Cash-to-3M spread","cur":spr,"prev":psp,"avg":nov_sp,"note":VER+f" A $166.50 BACKWARDATION, DOWN $68.00 FROM $234.50 ON 16-DECEMBER. CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. AVERAGE COLUMN = the November-2026 mean spread of ${nov_sp:,.2f}. On 17-December cash fell $52.50 and three-month rose $15.50 - spread and forward moved in OPPOSITE directions. REVERSAL CONDITION (a BACKWARDATION BEYOND $15.00 on a settled official): held every session since 30-October - latest $101.00, $234.50 and $166.50."},
 {"name":"EUR/USD LME fixing","cur":1.0719,"prev":1.0707,"avg":1.1465,"note":VER+" THE LME EURO FIXING WAS 1.07190 ON 17-DECEMBER (16-December 1.07070) - a marginally softer dollar. PREVIOUS COLUMN = the 16-December fixing. AVERAGE CAVEAT: this cell still carries the AUGUST-2026 mean (1.1465) because a full later-month fixing series was not available from the public source; it is labelled rather than estimated."},
]
d['outlook']['forward_path']=[
 {"tenor":"Cash (17-Dec official)","price":"2,872.5","basis":"THE THURSDAY 17-DECEMBER-2026 OFFICIAL CASH SETTLEMENT OF $2,872.50, DOWN $52.50 (16-December $2,925.00), the first session with January as prompt. Next print Friday 18-December 13:20 London."},
 {"tenor":"3-month (17-Dec official)","price":"2,706.0","basis":"THE 17-DECEMBER-2026 OFFICIAL THREE-MONTH OF $2,706.00, UP $15.50; $37.00 above the $2,669.00 2026 low; next wave target 2,633."},
 {"tenor":"Cash-to-3M structure","price":"+166.5 (BACKWARDATION)","basis":"A $166.50 BACKWARDATION, narrowed from $234.50 after December expiry; cash down and three-month up - opposite directions."},
 {"tenor":"Visible LME stock","price":"218,025 t","basis":f"DOWN 375 t on 17-December after two inflows; November mean {nov_s:,} t."},
]
d['outlook']['curve_note']=("THE PROMPT PREMIUM EASED AFTER EXPIRY. On the 17-December official cash $2,872.50 sits $166.50 ABOVE three-month $2,706.00, a BACKWARDATION down from $234.50 on the 16-December expiry day, the third session under LME Notice 26/298 (halved lending premium, backwardation cap and deferred-delivery fee). "
 "CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. Recent sequence: $356.50, $101.00, $234.50 and now $166.50. "
 f"READ: cash fell $52.50 while the forward rose $15.50 - SPREAD AND FLAT PRICE MOVED IN OPPOSITE DIRECTIONS - as January took over as prompt; visible stock dipped 375 t. The January spread is still a large backwardation, so the squeeze has eased rather than ended. The completed November mean spread was ${nov_sp:,.2f}; a contango beyond $24.50 would be the bearish structural confirmation.")
assert d['chart_price_axis']==[2500,3450] and d['chart_stock_axis']==[180000,255000]
ls=d['lme_series']; assert ls[-1][0]=='16-Dec' and len(ls)==15
d['lme_series']=ls[1:]+[["17-Dec",cash,m3,stk]]
assert all(180000<r[3]<255000 and 2500<r[1]<3450 and 2500<r[2]<3450 for r in d['lme_series'])
d['metals_board']=[
 {"name":"Aluminium","price":m3,"day":round(dpct,2),"ytd":round(ytd,2)},
 {"name":"Copper","price":CU[1],"day":round((CU[1]/CU0[1]-1)*100,2),"ytd":round((CU[1]/12511-1)*100,2)},
 {"name":"Nickel","price":NI[1],"day":round((NI[1]/NI0[1]-1)*100,2),"ytd":round((NI[1]/16915-1)*100,2)},
 {"name":"Zinc","price":ZN[1],"day":round((ZN[1]/ZN0[1]-1)*100,2),"ytd":round((ZN[1]/3130.5-1)*100,2)},
 {"name":"Lead","price":PB[1],"day":round((PB[1]/PB0[1]-1)*100,2),"ytd":round((PB[1]/2008-1)*100,2)}]
mh=d['metals_history']; assert mh['labels'][-1]=='now'
mh['al'][-1]=round(mh['al'][-1]*m3/pm,1); mh['cu'][-1]=round(mh['cu'][-1]*CU[1]/CU0[1],1); mh['ni'][-1]=round(mh['ni'][-1]*NI[1]/NI0[1],1)
mh['zn'][-1]=round(mh['zn'][-1]*((sum(ZN12)+ZN[0])/13)/(sum(ZN12)/12),1); mh['pb'][-1]=round(mh['pb'][-1]*((sum(PB12)+PB[0])/13)/(sum(PB12)/12),1)
ms=d['metals_series']
for k,c in (('CU',CU),('NI',NI),('ZN',ZN),('PB',PB)): R[k]=R[k][1:]+[c[0]]; assert len(R[k])==15
ms['asof']='2026-12-17'
ms['basis']=("Last fifteen PUBLISHED LME official cash sessions per metal, ending THURSDAY 17-DECEMBER-2026 (the latest published session). THE WINDOW ROLLED ONE SESSION on the 18-December run: 26-November dropped and 17-December appended, so the window is 27-November to 17-December. The 17-December points were read from the cache-busted Westmetall English and German overviews (identical full sessions with stocks and FX).")
ms['src']=["Westmetall - LME official cash settlements, English and German overviews (17-December-2026 session)",W]
AVGNOTE=" AVERAGE COLUMN: the completed NOVEMBER-2026 mean of official cash (21 sessions) - the prior-month average for December."
def chg(a,b): return "unchanged" if a==b else f"{'up' if a>b else 'down'} ${abs(a-b):,.2f} or {abs(a/b-1)*100:.2f}%"
MD=[
 ("Copper",CU,CU0," STRUCTURE: a $69.50 CONTANGO (16-December a $63.00 contango). Stock fell 750 t to 340,950 t."),
 ("Nickel",NI,NI0," STRUCTURE: CONTANGO $200.00 (16-December $210.00). Stock fell 1,134 t to 274,728 t."),
 ("Zinc",ZN,ZN0," STRUCTURE: a $27.50 BACKWARDATION (16-December $6.00). Stock unchanged at 145,550 t."),
 ("Lead",PB,PB0," STRUCTURE: CONTANGO $23.00 (16-December $24.50). Stock fell 1,875 t to 229,850 t."),
]
CROSS=(f" CROSS-METAL 17-DECEMBER: a second day of gains on three-month - aluminium {dpct:+.2f}%, copper {(CU[1]/CU0[1]-1)*100:+.2f}%, nickel {(NI[1]/NI0[1]-1)*100:+.2f}%, zinc {(ZN[1]/ZN0[1]-1)*100:+.2f}% and lead {(PB[1]/PB0[1]-1)*100:+.2f}%; the LME euro fixing firmed to 1.0719 (from 1.0707).")
d['metals_detail']=[{"name":n,"cash":c[0],"m3":c[1],"avg":NAV[n],"src":VER+AVGNOTE+f" {n.upper()} 17-DECEMBER: cash ${c[0]:,.2f}, {chg(c[0],c0[0])} from 16-December; three-month ${c[1]:,.2f}, {chg(c[1],c0[1])}."+txt+f" November cash mean ${NAV[n]:,.2f}; cash sits ${abs(c[0]-NAV[n]):,.2f} "+("above" if c[0]>NAV[n] else "below")+" it."+CROSS,"src_url":W} for (n,c,c0,txt) in MD]

for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1][0]=='16-Dec' and i['hist'][0][0]=='26-Nov'
        i['hist']=i['hist'][1:]+[["17-Dec",CU[0]]]; assert [v for _,v in i['hist']]==R['CU']
        i['val']="~11,962.00 (3M); 11,892.50 (cash) $/t"; i['ratio']="~11,892.50 $/t cash vs LME 3M 11,962.00 $/t"; i['trend']='up'
        i['src']=("LME official cash settlement, rolled ONE SESSION to the THURSDAY 17-DECEMBER-2026 session at $11,892.50 (16-December $11,637.00). 26-November dropped and 17-December appended, so the series is the last fifteen published official cash sessions, 27-November to 17-December - the same window as the LME Board sparklines. Official settlement only, from Westmetall. "
                  f"Copper structure for context: a $69.50 contango on 17-December; stock 340,950 t; November official cash mean ${NAV['Copper']:,.2f}.")
d['inputs_summary']=("UPDATE 18-DECEMBER: Copper rolled one session to the Thursday 17-December LME official cash of $11,892.50 (window 27-November to 17-December). No new carbon, fluoride, silicon or magnesium mark was located (the December anode/CTP settlement cycle was not found in public sources; gaps stay gaps). "+d['inputs_summary'].split("UPDATE 17-DECEMBER: ",1)[-1].split("gaps stay gaps). ",1)[-1])

tl=0.5*cash; resid=2403-tl; share=tl/2403*100
ALR=f"{404/m3*100:.2f}%"
REPL=[
 ("COMPILED THURSDAY 17-DECEMBER-2026 (LME BOARD ROLLED TO THE WEDNESDAY 16-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS).",
  "COMPILED FRIDAY 18-DECEMBER-2026 (LME BOARD ROLLED TO THE THURSDAY 17-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)."),
 ("0.50 times the 16-December official cash of $2,925.00, or $1,462.50, UP $77.50 against the 15-December figure used previously",f"0.50 times the 17-December official cash of $2,872.50, or ${tl:,.2f}, DOWN ${1462.5-tl:,.2f} against the 16-December figure used previously"),
 ("residual market leg of $940.50, so 60.9%",f"residual market leg of ${resid:,.2f}, so {share:.1f}%"),
 ("against the 16-December aluminium three-month of $2,690.50 is 15.02%",f"against the 17-December aluminium three-month of $2,706.00 is {ALR}"),
 ("the tariff leg of the US Midwest duty-paid premium is $1,462.50 on 16-December cash, 60.9% of",f"the tariff leg of the US Midwest duty-paid premium is ${tl:,.2f} on 17-December cash, {share:.1f}% of"),
 ("three-month at $2,690.50 and cash at $2,925.00 on 16-December;","three-month at $2,706.00 and cash at $2,872.50 on 17-December;"),
]
cnt={}
def f(s):
    for a,b in REPL:
        if a in s: cnt[a[:30]]=cnt.get(a[:30],0)+s.count(a); s=s.replace(a,b)
    return s
for k in list(d.keys()):
    if k in ('report_date','ew','sources','kpi_cards','benchmark','metals_detail','news','feed'): continue
    d[k]=walk(d[k],f)
print(cnt); assert len(cnt)>=5,cnt

c2=d['commercial']
a0=c2.find("FIRST, THE PROMPT PREMIUM REBUILT ON EXPIRY DAY"); a1=c2.find("SECOND,",a0); assert a0>=0 and a1>a0
c2=c2[:a0]+"FIRST, THE PROMPT PREMIUM EASED AFTER EXPIRY WHILE THE FORWARD EDGED UP: on 17-December, the first session with January as prompt, cash settled $2,872.50 (-$52.50) and three-month $2,706.00 (+$15.50, $37.00 off the $2,669.00 2026 low), narrowing the backwardation to $166.50 from $234.50 - still a large prompt premium under the LME's halved limits (Notice 26/298). Visible LME stock dipped 375 t to 218,025 t after two inflows. "+c2[a1:]
d['commercial']=c2

d['lme_commentary']=("JANUARY TAKES OVER AS PROMPT; FORWARD EDGES OFF ITS LOW. Thursday 17-December: cash $2,872.50 (-$52.50), three-month $2,706.00 (+$15.50, a second rise off Tuesday's $2,669.00 2026 low); backwardation $166.50 (from $234.50) - spread and flat price moved in OPPOSITE directions; visible stock 218,025 t (-375 t) after two inflows. "
 "The prompt premium eased after the December expiry but remains large under the LME's Notice 26/298 limits. Base metals rose again on three-month (copper +2.24%, nickel +0.57%, zinc +2.70%, lead -0.05%) and the LME euro fixing firmed to 1.0719. Trading Economics' aluminium reference showed $2,725.85 (+3.49%) for 17-December, while its narrative cites 2027 surplus forecasts (273,000 t) and LME lending-rule changes - a reference, not an official. China's SMM social ingot inventory fell to 417,000 t on 17-December. "
 f"Average columns are the completed November means (cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}); three-month sits ${nov_m-m3:,.2f} below its November average. Alumina near $404/t puts the alumina-to-metal ratio near {ALR}.")
d['net_read']=("NET: BEARISH ON THE FORWARD; THE PROMPT REMAINS TIGHT BUT EASING. Against: three-month at $2,706.00, only $37.00 off a fresh 2026 low and $304.50 below the 2026 starting official; LME stock still 9,350 t above its low after two inflows; 2027 balance forecasts leaning to surplus (SMM ~2 Mt, ING ~0.6 Mt, S&P 0.27 Mt); Indonesian and Gulf supply returning and more restarts lined up (Tiwai Point's fourth potline in October 2027); Q1 MJP offers of $195-220/t unsettled with buyers pushing lower. "
 "Supportive: a $166.50 backwardation persisting into the January prompt, visible stock near series lows, Chinese social inventory falling (417,000 t), alumina above $400/t, Brent near $89 on record Gulf tanker attacks, and Hormuz still effectively closed.")
d['bottom_line']=("BOTTOM LINE: the board rolled to Thursday 17-December - cash $2,872.50 (-$52.50), three-month $2,706.00 (+$15.50), the backwardation narrowed to $166.50 as January became prompt, and stock dipped 375 t to 218,025 t. "
 "Weights held at 10% bull / 25% base / 65% bear: two small rises do not confirm a low, and wave (v) of C still targets 2,633 then about 2,600. A settled close back above 2,850 would mark a throw-over; above 3,097.50 negates the count. Watch today's weekly close versus 2,750, the January-prompt spreads, and the Q1-2027 MJP settlement (offers $195-220/t).")

NEW="HELD 18-DECEMBER (ON THE 17-DECEMBER OFFICIAL) AT 10/25/65: three-month rose a further $15.50 to $2,706.00 - $37 off the $2,669.00 low, still too small to confirm a wave (v) low; the bear-leaning weights stand until 2,633 prints or a settled reversal above 2,850. Cash fell $52.50 and the backwardation narrowed to $166.50 as January became prompt. "
for s in d['outlook']['scenarios']:
    assert s['drivers'].startswith("HELD 17-DECEMBER (ON THE 16-DECEMBER OFFICIAL)"); s['drivers']=NEW+s['drivers']
for k in ('bull','base','bear'): d['outlook']['scenario_paths'][k][0]=m3

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('THE CONTANGO RISK'):
        r['risk']+=" UPDATE 18-DECEMBER: the 17-December official backwardation NARROWED to $166.50 from $234.50 as January became prompt - still $191.00 from a $24.50 contango. Trend held at DOWN."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('THE STOCK DRAWDOWN'):
        r['risk']+=" UPDATE 18-DECEMBER: stock FELL 375 t to 218,025 t on 17-December after two inflows - 9,350 t off the 208,675 t low. Trend held at FLAT."; r['trend']='flat'; hit+=1
    elif r['risk'].startswith('THE EX-CHINA RESTART PIPELINE'):
        r['risk']+=" UPDATE 18-DECEMBER: no new restart announcement located; Trading Economics (17-December) again attributes the move to a 2027 surplus (273,000 t) driven by Asian capacity and Gulf smelter restarts. Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('STRAIT OF HORMUZ'):
        r['risk']+=" UPDATE 18-DECEMBER: still effectively closed (IMF PortWatch one transit on 13-December vs about 85/day pre-crisis; 60 AIS-visible vessels holding); press reports Iran hit at least eight tankers in a single day, the most since the war began, and UKMTO reported five attacks on Thursday (Straits Daily Brief; Trading Economics, 18-December). Trend held at UP."; r['trend']='up'; hit+=1
assert hit==4,hit
hc=0
for cat in d['outlook']['catalysts']:
    if cat['date']=='Daily, from Thu 17-Dec':
        hc+=1; cat['date']='Daily, from Fri 18-Dec'
        cat['event']=("THURSDAY 17-DECEMBER OFFICIAL: cash $2,872.50 (-$52.50); three-month $2,706.00 (+$15.50); backwardation $166.50 (narrowed from $234.50; opposite direction to the forward); stock 218,025 t (-375 t). NEXT: Friday 18-December official (13:20 London) and the WEEKLY CLOSE versus the 2,750 weekly trigger - a settle below 2,633 points to about 2,600; a settle back above 2,850 would signal a throw-over; above 3,097.50 negates the count; invalidation 3,289.")
assert hc==1,hc
d['outlook']['ai_analysis'].insert(0,"FRIDAY 18-DECEMBER ON THE THURSDAY 17-DECEMBER OFFICIAL: with January now prompt, cash eased $52.50 to $2,872.50 and the backwardation narrowed to $166.50 from $234.50, while three-month rose $15.50 to $2,706.00 - spread and forward in opposite directions. Visible stock dipped 375 t. Base metals extended gains (copper +2.24%, zinc +2.70%). Two small rises do not confirm a wave (v) low; weights held at 10/25/65 with 2,633 the next target; today's weekly close versus 2,750 is the test.")

st=d['ew']['short_term']; nx=st['now_x']
st['proj']={'bull':[[nx,m3],[0.99997,2850],[1.0,2994.5]],'base':[[nx,m3],[0.99997,2633],[1.0,2600]],'bear':[[nx,m3],[0.99997,2600],[1.0,2500]]}
st['fwd_pivots'][0]['w']=("UPDATED 18-DECEMBER: three-month settled 2,706.00 on 17-December (+15.50), a second minor rise after the 2,669.00 low - still inside wave (v) of C, not a confirmed low. Cardinal rules intact - wave (ii) at 3,289 below the 3,374 origin, wave (iii) ($294.50) longer than wave (i) ($191), wave (iv) at 3,097.50 clear of the 3,183 wave (i) low. Next targets 2,633 then about 2,600. A settled close back above 2,850 would mark the extension as a throw-over; above 3,097.50 negates this count.")
lt=d['ew']['long_term']
lt['proj']={'bull':[[lt['now_x'],m3],[0.78,3150],[0.9,3350],[1.0,3500]],'base':[[lt['now_x'],m3],[0.78,2850],[0.9,2950],[1.0,3050]],'bear':[[lt['now_x'],m3],[0.8,2600],[1.0,2500]]}
EWP=("REVIEWED 18-DECEMBER ON THE 17-DECEMBER OFFICIAL: three-month settled 2,706.00 (+15.50), a second small rise off the 2,669.00 low inside the extending wave (v) of C; the count is NOT re-labelled and 2,669 is not treated as a confirmed pivot. BASE CASE (about 70%): wave (v) completes in the 2,633-2,600 zone (the weekly 78.6% area). ALTERNATE (about 30%, up from 25% on two higher settles): the 2,669 low already ended a throw-over, needing a settled close back above 2,850 to confirm. "
 "INVALIDATION: of the count, a settled close above 3,097.50; of the bearish C-wave count, 3,289. Cash's $52.50 fall is a prompt-roll effect and does not alter the three-month count. Confidence moderate. ")
EWL=("REVIEWED 18-DECEMBER: the week w/c 14-December stands at 2,706.00 on Thursday's official, still below the 2,750 weekly trigger; today's (Friday 18-December) official decides it. Weights held: the base case (about 50%) reads the correction of the 2,300-3,855 advance as completing in the 2,700-2,850 zone; the alternate toward the 78.6% retracement near 2,633 is about 50%. A weekly close below 2,750 makes the alternate preferred; above 2,994.50 favours a completed correction; the base case loses preference only on a weekly close above 3,110. Confidence moderate-to-low. ")
for k,pfx,anchor in (('short_term',EWP,'REVIEWED 17-DECEMBER ON THE 16-DECEMBER OFFICIAL:'),('long_term',EWL,'REVIEWED 17-DECEMBER:')):
    w=d['ew'][k]['writeup']; i0=w.index(anchor); d['ew'][k]['writeup']=pfx+w[i0:]
d['ew']['updated']=RD

M={m['name']:m for m in d['macro']}
M['EUR/USD'].update(value='1.07190',day="LME fixing on 17-December, up from 1.07070 on 16-December",note="REFRESHED 18-DECEMBER to the 17-December LME fixing via Westmetall, the same session as the LME board.")
M['Brent crude ($/bbl)'].update(value='89.47',day="$89.47 on 18-December (-0.21%, Trading Economics; its stats section shows $89.43, -0.25%); on track for a weekly gain of about 5%",
  note="REFRESHED FRIDAY 18-DECEMBER-2026 (Trading Economics): Brent steadied around $89 after two sessions of gains, supported by attacks on Gulf shipping (UKMTO reported five tanker attacks on Thursday, the most since the Iran war began), though regional oil shipments stayed near pre-war levels and the IEA forecast a 2027 supply surplus. SOURCE: "+TEB)

C=d['caveats']
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE THURSDAY 17-DECEMBER-2026 LME OFFICIAL, the latest published session at about 02:35 UTC on 18-December. Friday's official prints at 13:20 London. Nothing was estimated or taken intraday; 16-December forms the previous column. "
 "Reference marks seen in the press (Trading Economics aluminium $2,725.85 for 17-December, +3.49%, whose own narrative cites about $2,680 - an internal inconsistency on that page) are not officials and are not used in the board.")
C[1]=("SOURCE CHECK (18-DECEMBER): the cache-busted Westmetall ENGLISH and GERMAN overviews both show the full 17-December session and agree figure-for-figure (aluminium 2,872.50/2,706.00/218,025 (-375); copper 11,892.50/11,962.00/340,950; nickel 14,925.00/15,125.00/274,728; zinc 3,545.00/3,517.50/145,550; lead 1,863.00/1,886.00/229,850; tin 41,290.00/41,250.00/3,345; EUR/USD MTLE 1.07190). The English aluminium per-metal table shows 17-December as its newest row. The copper, nickel, zinc and lead per-metal tables were not re-fetched; both overviews carry their full session with stock changes.")
C[2]=("COMPENSATING CHECKS: the aluminium per-metal table's 16-, 15-, 14- and 11-December rows match the stored series; aluminium's 17-December stock change (-375 t) reconciles with the stored 16-December stock; the EN and DE overviews agree with each other and with the English table.")
C[3]=("STOCK CHANGES 17-December: aluminium -375 to 218,025; copper -750 to 340,950; nickel -1,134 to 274,728; zinc unchanged at 145,550; lead -1,875 to 229,850; tin -15 to 3,345.")
C[4]=(f"THE WHOLE BOARD SITS ON ONE UNIFORM SESSION (17-December) AND NO INTRADAY OR UNOFFICIAL MARK IS USED IN IT. LME AVERAGE COLUMNS are the completed NOVEMBER-2026 official means - aluminium cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}, stock {nov_s:,} t, spread ${nov_sp:,.2f}; copper ${NAV['Copper']:,.2f}, nickel ${NAV['Nickel']:,.2f}, zinc ${NAV['Zinc']:,.2f}, lead ${NAV['Lead']:,.2f}. The EUR/USD average cell still carries the August mean and is labelled as such. Zinc and lead in the history chart use the DECEMBER month-to-date cash average (thirteen sessions, 01-17 December) as their latest point. "
 "The price chart axis (floor 2,500 / ceiling 3,450) brackets cash 2,872.50 and three-month 2,706.00 with $206 headroom above the floor; the stock chart axis floor of 180,000 t leaves 38,025 t headroom below visible stock; both are re-checked each run.")
C[5]="SPREAD CONVENTION, STATED EVERY RUN BECAUSE IT IS THE MOST MISREAD FIGURE ON THE PAGE: cash ABOVE three-month is BACKWARDATION; cash BELOW three-month is CONTANGO. Cash $2,872.50 against three-month $2,706.00 is therefore a $166.50 BACKWARDATION, down from $234.50 on 16-December. On 17-December the spread and three-month moved in OPPOSITE directions (spread down, forward up). The dashboard uses the settled officials only."
hit=0
for i,cv in enumerate(C):
    if cv.startswith("FETCH NOTE"):
        C[i]=("FETCH NOTE 18-DECEMBER: Westmetall EN and DE overviews and the English aluminium per-metal table, the Straits Daily Brief (18-December) and Trading Economics (aluminium, Brent) were fetched directly; no authorised fetch was blocked. Other items were found via WebSearch and fetched from the returned URLs (SMM inventory). A search-summary claim of a Thai 50% scrap export duty could not be verified and was NOT published. No public Q1-2027 MJP settlement was found (searched; offers $195-220/t, buyers pushing lower) - Q1 stays PENDING. Copper 17-December point appended to inputs[].hist; no other input mark appended (none newly published)."); hit+=1
    elif cv.startswith("MACRO ROWS ARE MIXED-SESSION"):
        C[i]=cv.split(" 17-DECEMBER NOTE:")[0]+" 18-DECEMBER NOTE: Brent REFRESHED to $89.47 (-0.21%) on 18-December per Trading Economics (its stats section shows $89.43); the Straits Daily Brief (18-December) shows $89.12 (+3.06% over 24h) and its header $89.46 - the dashboard keeps Trading Economics. The dollar index, TTF and US ten-year rows are carried. The Straits Brief's mine-strike claims are reported, not verified."; hit+=1
assert hit==2,hit

d['so_what']={"line":"With January now the LME prompt, aluminium's cash premium eased - cash fell $52.50 to $2,872.50 and the backwardation narrowed to $166.50 - while three-month edged up $15.50 to $2,706 off its 2026 low; Friday's weekly close against $2,750 is the next test.",
 "points":[
 "WHAT MOVED: the board rolled to Thursday 17-December. Three-month rose $15.50 to $2,706.00 (YTD about -10.1%), a second small gain off Tuesday's $2,669.00 low; cash fell $52.50 to $2,872.50, so the backwardation (cash above three-month) narrowed to $166.50 from $234.50 - spread and forward moved in OPPOSITE directions. Visible LME stock dipped 375 t to 218,025 t. Copper (+2.2%) and zinc (+2.7%) led base metals higher.",
 "WHY: the December prompt expired on 16-December and the January prompt carries a smaller (but still large) cash premium under the LME's halved backwardation limits; the forward is held near its low by 2027 surplus forecasts and returning supply, while China's social ingot stocks fell to 417,000 t (SMM).",
 "48H DEVELOPMENTS: Hormuz still effectively closed (one transit on 13-December vs about 85/day pre-crisis); press reports at least eight tankers hit by Iran in one day and UKMTO logged five attacks on Thursday - the most of the war. Brent steadied near $89.47, up about 5% on the week. Q1-2027 Japanese premium offers of $195-220/t remain unsettled.",
 "WHAT TO WATCH: Friday's weekly close versus $2,750; a three-month settle below $2,633 points to about $2,600, a settle back above $2,850 would signal a false break; whether the January backwardation keeps narrowing."]}

d['feed']=([
 {"when":"Thu 17-Dec","impact":"Mixed","text":"17-DECEMBER OFFICIAL (January now prompt): three-month $2,706.00 (+$15.50); cash $2,872.50 (-$52.50); backwardation narrowed to $166.50 from $234.50; stock -375 t to 218,025 t."},
 {"when":"Thu 17-Dec","impact":"Bullish","text":"China SMM electrolytic aluminium social inventory fell to 417,000 t (SMM)."},
 {"when":"Fri 18-Dec","impact":"Bullish (logistics)","text":"Hormuz still effectively closed; at least eight tankers reportedly hit in one day (Straits Daily Brief). Brent $89.47, about +5% on the week (Trading Economics)."},
]+d['feed'])[:12]
d['news']=[
 {"theme":"LME","horizon":"Immediate","impact":"Mixed","url":W,
  "headline":f"LME ALUMINIUM PROMPT PREMIUM EASES AS JANUARY BECOMES PROMPT. The Thursday 17-December official put cash at $2,872.50 (-$52.50) and three-month at $2,706.00 (+$15.50, a second rise off Tuesday's $2,669.00 2026 low), narrowing the backwardation to $166.50 from $234.50; visible stock dipped 375 t to 218,025 t. Copper and zinc rose more than 2% on three-month. November's official means were cash ${nov_c:,.2f} and three-month ${nov_m:,.2f}."},
 {"theme":"China","horizon":"Immediate","impact":"Bullish","url":SMM,
  "headline":"CHINA SOCIAL ALUMINIUM INGOT STOCKS FALL TO 417,000 T (SMM, 17-December): SMM's electrolytic aluminium social inventory declined from the prior Thursday reading; SHFE aluminium rebounded slightly and regional spot traded at 390-430 yuan/t over the SHFE January contract."},
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish (logistics)","url":STR,
  "headline":"RECORD DAY OF GULF TANKER ATTACKS; HORMUZ STILL EFFECTIVELY CLOSED (Straits Daily Brief, 18-December): IMF PortWatch recorded one transit on 13-December against about 85 a day pre-crisis; 60 AIS-visible vessels holding; Al Jazeera, IBT and gCaptain report Iran hit at least eight tankers in a single day, the most since the war began; Press TV's claim of two further mine strikes is unverified."},
 {"theme":"Energy","horizon":"Immediate","impact":"Bullish (cost)","url":TEB,
  "headline":"BRENT STEADIES NEAR $89, UP ABOUT 5% ON THE WEEK (Trading Economics, 18-December): UKMTO reported five tanker attacks on Thursday, the highest since the war began, though regional oil shipments stayed near pre-war levels and the IEA forecast a 2027 supply surplus."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

d['sources'][:0]=[
 ["Westmetall - LME official prices and stocks, 17-Dec-2026 session (EN and DE overviews agree; English aluminium per-metal table newest row 17-Dec; MTLE 1.07190), fetched 18-Dec",W],
 ["SMM - China aluminium ingot social inventory 417,000 t, 17-Dec",SMM],
 ["Trading Economics - Brent crude, 18-Dec",TEB],
 ["Trading Economics - aluminium reference, 17-Dec",TEA],
 ["Straits Daily Brief - Hormuz status, 18-Dec",STR]]
for p in d['producer_status']: p['asof']=RD

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-12-16',2925.0,2690.5,218400]
ph['rows'][-1]=['2026-12-17',cash,m3,stk]; ph['updated']=RD
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok',tl,resid,round(share,1),ALR,mh['al'][-1],mh['zn'][-1],mh['pb'][-1])
