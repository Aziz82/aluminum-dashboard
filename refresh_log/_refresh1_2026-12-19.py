# Daily data refresh - 2026-12-19 (SATURDAY ~02:40 UTC). Westmetall EN + DE overviews (cache-busted) BOTH show FRIDAY 18-Dec session (identical);
# EN Al per-metal table newest row 18-Dec (2,925.00 / 2,713.00 / 218,350), 17-/16-/15-/14-/11-Dec rows match stored. MTLE 1.07060. Board ROLLED ONE SESSION
# to the last session of the week (no ring Sat/Sun). Same week (w/c 14-Dec) -> price_history current-week row REPLACED (week close 2,713 < 2,750 weekly trigger).
# Spread WIDENED (166.5 -> 212.0) while 3M ROSE -> SAME direction.
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-12-19'; assert d['report_date']=='2026-12-18'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"
STR="https://straits.live/briefs/2026-12-19"
TEB="https://tradingeconomics.com/commodity/brent-crude-oil"
TEA="https://tradingeconomics.com/commodity/aluminum"
MJP="https://www.mining.com/web/marubeni-sees-japan-aluminum-premiums-at-100-250-in-2027/"
def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==2872.5 and B['LME 3-month']['cur']==2706.0
nov_c,nov_m,nov_s,nov_sp=B['LME Cash settlement']['avg'],B['LME 3-month']['avg'],B['LME warehouse stock (t)']['avg'],B['Cash-to-3M spread']['avg']
NAV={m['name']:m['avg'] for m in d['metals_detail']}
pc,pm,ps=2872.5,2706.0,218025
cash,m3,stk=2925.0,2713.0,218350
spr=cash-m3; psp=pc-pm; assert spr==212.0 and psp==166.5 and ps+325==stk
ytd=(m3/3010.5-1)*100; dpct=(m3/pm-1)*100
CU=(11866.0,11920.0,345150); NI=(14805.0,15010.0,271914); ZN=(3536.5,3523.0,144700); PB=(1847.0,1872.0,228825)
CU0=(11892.5,11962.0,340950); NI0=(14925.0,15125.0,274728); ZN0=(3545.0,3517.5,145550); PB0=(1863.0,1886.0,229850)
R=d['metals_series']['rows']; assert d['metals_series']['asof']=='2026-12-17'
for k,c0 in (('CU',CU0),('NI',NI0),('ZN',ZN0),('PB',PB0)): assert R[k][-1]==c0[0],k
ZN13=R['ZN'][-13:]; PB13=R['PB'][-13:]   # Dec 01..17 (13 sessions)
assert ZN13[0]==3707.0 and PB13[0]==1843.0

VER=("COMPILED SATURDAY 19-DECEMBER-2026 (ABOUT 02:40 UTC). THE BOARD IS THE FRIDAY 18-DECEMBER-2026 LME OFFICIAL - THE LAST SESSION OF THE WEEK AND THE LATEST PUBLISHED; there is no ring on Saturday or Sunday, so this board is carried until Monday 21-December's official prints at 13:20 London. It ROLLED ONE SESSION (the Thursday 17-December official is the PREVIOUS column). "
 "COMPLETENESS CHECKS: (1) the cache-busted Westmetall ENGLISH and GERMAN overviews BOTH show the full 18-December session for all metals with stocks, stock changes and FX (EUR/USD MTLE 1.07060) and agree figure-for-figure; (2) the cache-busted English aluminium per-metal table shows 18-December as its newest row (no later row) and its 17-, 16-, 15-, 14- and 11-December rows match the stored series; (3) aluminium stock reconciles (+325 t). "
 "The whole board sits on ONE UNIFORM SESSION (18-December). AVERAGE COLUMNS remain the completed NOVEMBER-2026 official means (21 sessions) - the prior-month average.")
ALT=(f" FRIDAY 18-DECEMBER (the board): CASH SETTLED $2,925.00, UP $52.50 FROM THURSDAY'S $2,872.50; THREE-MONTH SETTLED $2,713.00, UP $7.00 OR {dpct:+.2f}% - a third small rise off Tuesday's 2026 low of $2,669.00, $297.50 below the first-published 2026 three-month official of $3,010.50 (year to date {ytd:+.2f}%). "
 "THE BACKWARDATION WIDENED $45.50 TO $212.00. Spread and flat price moved in the SAME direction this session (both up). "
 "VISIBLE LME STOCK ROSE 325 t TO 218,350 t. WEEKLY: the week w/c 14-December closed at $2,713.00 on three-month, BELOW the $2,750 weekly trigger (prior week close $2,757.00).")
d['kpi_cards']=[
 {"label":"LME CASH ($/t)","value":"2,925.0","pos":True,"delta":VER+ALT+f" November's official cash mean was ${nov_c:,.2f}; cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it."},
 {"label":"LME 3-MONTH ($/t)","value":"2,713.0","pos":True,"delta":VER+ALT+" ELLIOTT: three small rises (+$21.50, +$15.50, +$7.00) do not change the short-term count - wave (v) of C is still the base case with 2,633 next, then about 2,600; the 2,669 low is NOT yet a confirmed pivot. The WEEKLY close below 2,750 makes the weekly alternate (a deeper correction toward the 78.6% retracement near 2,633) the PREFERRED weekly count. Trading Economics' aluminium reference showed $2,744.20 for 18-December (a reference only, not an official). A settled close back above 2,850 would signal a throw-over; above 3,097.50 negates the count; daily invalidation of the bearish count remains 3,289."},
 {"label":"CASH-TO-3M SPREAD ($/t)","value":"+212.0","pos":False,"delta":VER+" CONVENTION: CASH ABOVE THREE-MONTH IS BACKWARDATION; CASH BELOW THREE-MONTH IS CONTANGO. Cash $2,925.00 against three-month $2,713.00 is a $212.00 BACKWARDATION, up $45.50 from $166.50 on 17-December. Cash ROSE $52.50 and three-month ROSE $7.00, so the spread widened with the forward - SAME direction this session - in the second session with January as prompt. A forty-seventh straight backwardation; a contango beyond $24.50 would reverse the structural signal. The completed November mean spread was a "+f"${nov_sp:,.2f} backwardation."},
 {"label":"LME STOCK (t)","value":"218,350","pos":False,"delta":VER+f" VISIBLE LME ALUMINIUM STOCK ROSE 325 t TO 218,350 t ON 18-DECEMBER after a 375 t dip, 9,675 t above the 208,675 t series low. November's mean stock was {nov_s:,} tonnes; the level is {nov_s-stk:,} t below it."},
]
d['benchmark']=[
 {"name":"LME Cash settlement","cur":cash,"prev":pc,"avg":nov_c,"note":VER+ALT+f" AVERAGE COLUMN = the completed NOVEMBER-2026 official cash mean of ${nov_c:,.2f}; cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it. PREVIOUS COLUMN = the 17-December official."},
 {"name":"LME 3-month","cur":m3,"prev":pm,"avg":nov_m,"note":VER+f" THREE-MONTH SETTLED $2,713.00, UP $7.00 FROM THE 17-DECEMBER $2,706.00 - a third small rise off the $2,669.00 2026 low; $297.50 below the 02-January three-month official (year-to-date {ytd:+.2f}%). The week closed below the $2,750 weekly trigger. AVERAGE COLUMN = the completed NOVEMBER-2026 official three-month mean of ${nov_m:,.2f}; three-month sits ${abs(nov_m-m3):,.2f} below it."},
 {"name":"LME warehouse stock (t)","cur":stk,"prev":ps,"avg":nov_s,"note":VER+f" STOCK UP 325 t TO 218,350 t on 18-December after a 375 t dip, 9,675 t off the 208,675 t series low. AVERAGE COLUMN = the November-2026 mean of {nov_s:,} tonnes; level {nov_s-stk:,} tonnes below it."},
 {"name":"Cash-to-3M spread","cur":spr,"prev":psp,"avg":nov_sp,"note":VER+f" A $212.00 BACKWARDATION, UP $45.50 FROM $166.50 ON 17-DECEMBER. CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. AVERAGE COLUMN = the November-2026 mean spread of ${nov_sp:,.2f}. On 18-December cash rose $52.50 and three-month rose $7.00 - spread and forward moved in the SAME direction. REVERSAL CONDITION (a BACKWARDATION BEYOND $15.00 on a settled official): held every session since 30-October - latest $234.50, $166.50 and $212.00."},
 {"name":"EUR/USD LME fixing","cur":1.0706,"prev":1.0719,"avg":1.1465,"note":VER+" THE LME EURO FIXING WAS 1.07060 ON 18-DECEMBER (17-December 1.07190) - a marginally firmer dollar. PREVIOUS COLUMN = the 17-December fixing. AVERAGE CAVEAT: this cell still carries the AUGUST-2026 mean (1.1465) because a full later-month fixing series was not available from the public source; it is labelled rather than estimated."},
]
d['outlook']['forward_path']=[
 {"tenor":"Cash (18-Dec official)","price":"2,925.0","basis":"THE FRIDAY 18-DECEMBER-2026 OFFICIAL CASH SETTLEMENT OF $2,925.00, UP $52.50 (17-December $2,872.50). No ring at the weekend; next print Monday 21-December 13:20 London."},
 {"tenor":"3-month (18-Dec official)","price":"2,713.0","basis":"THE 18-DECEMBER-2026 OFFICIAL THREE-MONTH OF $2,713.00, UP $7.00; $44.00 above the $2,669.00 2026 low; weekly close below 2,750; next wave target 2,633."},
 {"tenor":"Cash-to-3M structure","price":"+212.0 (BACKWARDATION)","basis":"A $212.00 BACKWARDATION, widened from $166.50; cash and three-month both up - same direction."},
 {"tenor":"Visible LME stock","price":"218,350 t","basis":f"UP 325 t on 18-December after a 375 t dip; November mean {nov_s:,} t."},
]
d['outlook']['curve_note']=("THE PROMPT PREMIUM REBUILT PART OF ITS EXPIRY-DAY LOSS. On the 18-December official cash $2,925.00 sits $212.00 ABOVE three-month $2,713.00, a BACKWARDATION up from $166.50 on 17-December, the fourth session under LME Notice 26/298 (halved lending premium, backwardation cap and deferred-delivery fee). "
 "CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. Recent sequence: $101.00, $234.50, $166.50 and now $212.00. "
 f"READ: cash rose $52.50 and the forward $7.00 - SPREAD AND FLAT PRICE MOVED IN THE SAME DIRECTION - while visible stock rose 325 t. The January spread remains a large backwardation, so the nearby tightness has not ended. The completed November mean spread was ${nov_sp:,.2f}; a contango beyond $24.50 would be the bearish structural confirmation.")
assert d['chart_price_axis']==[2500,3450] and d['chart_stock_axis']==[180000,255000]
ls=d['lme_series']; assert ls[-1][0]=='17-Dec' and len(ls)==15
d['lme_series']=ls[1:]+[["18-Dec",cash,m3,stk]]
assert all(180000<r[3]<255000 and 2500<r[1]<3450 and 2500<r[2]<3450 for r in d['lme_series'])
d['metals_board']=[
 {"name":"Aluminium","price":m3,"day":round(dpct,2),"ytd":round(ytd,2)},
 {"name":"Copper","price":CU[1],"day":round((CU[1]/CU0[1]-1)*100,2),"ytd":round((CU[1]/12511-1)*100,2)},
 {"name":"Nickel","price":NI[1],"day":round((NI[1]/NI0[1]-1)*100,2),"ytd":round((NI[1]/16915-1)*100,2)},
 {"name":"Zinc","price":ZN[1],"day":round((ZN[1]/ZN0[1]-1)*100,2),"ytd":round((ZN[1]/3130.5-1)*100,2)},
 {"name":"Lead","price":PB[1],"day":round((PB[1]/PB0[1]-1)*100,2),"ytd":round((PB[1]/2008-1)*100,2)}]
mh=d['metals_history']; assert mh['labels'][-1]=='now'
mh['al'][-1]=round(mh['al'][-1]*m3/pm,1); mh['cu'][-1]=round(mh['cu'][-1]*CU[1]/CU0[1],1); mh['ni'][-1]=round(mh['ni'][-1]*NI[1]/NI0[1],1)
mh['zn'][-1]=round(mh['zn'][-1]*((sum(ZN13)+ZN[0])/14)/(sum(ZN13)/13),1); mh['pb'][-1]=round(mh['pb'][-1]*((sum(PB13)+PB[0])/14)/(sum(PB13)/13),1)
ms=d['metals_series']
for k,c in (('CU',CU),('NI',NI),('ZN',ZN),('PB',PB)): R[k]=R[k][1:]+[c[0]]; assert len(R[k])==15
ms['asof']='2026-12-18'
ms['basis']=("Last fifteen PUBLISHED LME official cash sessions per metal, ending FRIDAY 18-DECEMBER-2026 (the latest published session; no ring at the weekend). THE WINDOW ROLLED ONE SESSION on the 19-December run: 27-November dropped and 18-December appended, so the window is 30-November to 18-December. The 18-December points were read from the cache-busted Westmetall English and German overviews (identical full sessions with stocks and FX).")
ms['src']=["Westmetall - LME official cash settlements, English and German overviews (18-December-2026 session)",W]
AVGNOTE=" AVERAGE COLUMN: the completed NOVEMBER-2026 mean of official cash (21 sessions) - the prior-month average for December."
def chg(a,b): return "unchanged" if a==b else f"{'up' if a>b else 'down'} ${abs(a-b):,.2f} or {abs(a/b-1)*100:.2f}%"
MD=[
 ("Copper",CU,CU0," STRUCTURE: a $54.00 CONTANGO (17-December a $69.50 contango). Stock rose 4,200 t to 345,150 t."),
 ("Nickel",NI,NI0," STRUCTURE: CONTANGO $205.00 (17-December $200.00). Stock fell 2,814 t to 271,914 t."),
 ("Zinc",ZN,ZN0," STRUCTURE: a $13.50 BACKWARDATION (17-December $27.50). Stock fell 850 t to 144,700 t."),
 ("Lead",PB,PB0," STRUCTURE: CONTANGO $25.00 (17-December $23.00). Stock fell 1,025 t to 228,825 t."),
]
CROSS=(f" CROSS-METAL 18-DECEMBER: mixed on three-month - aluminium {dpct:+.2f}%, copper {(CU[1]/CU0[1]-1)*100:+.2f}%, nickel {(NI[1]/NI0[1]-1)*100:+.2f}%, zinc {(ZN[1]/ZN0[1]-1)*100:+.2f}% and lead {(PB[1]/PB0[1]-1)*100:+.2f}%; the LME euro fixing eased to 1.0706 (from 1.0719).")
d['metals_detail']=[{"name":n,"cash":c[0],"m3":c[1],"avg":NAV[n],"src":VER+AVGNOTE+f" {n.upper()} 18-DECEMBER: cash ${c[0]:,.2f}, {chg(c[0],c0[0])} from 17-December; three-month ${c[1]:,.2f}, {chg(c[1],c0[1])}."+txt+f" November cash mean ${NAV[n]:,.2f}; cash sits ${abs(c[0]-NAV[n]):,.2f} "+("above" if c[0]>NAV[n] else "below")+" it."+CROSS,"src_url":W} for (n,c,c0,txt) in MD]

for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1][0]=='17-Dec' and i['hist'][0][0]=='27-Nov'
        i['hist']=i['hist'][1:]+[["18-Dec",CU[0]]]; assert [v for _,v in i['hist']]==R['CU']
        i['val']="~11,920.00 (3M); 11,866.00 (cash) $/t"; i['ratio']="~11,866.00 $/t cash vs LME 3M 11,920.00 $/t"; i['trend']='flat'
        i['src']=("LME official cash settlement, rolled ONE SESSION to the FRIDAY 18-DECEMBER-2026 session at $11,866.00 (17-December $11,892.50). 27-November dropped and 18-December appended, so the series is the last fifteen published official cash sessions, 30-November to 18-December - the same window as the LME Board sparklines. Official settlement only, from Westmetall. "
                  f"Copper structure for context: a $54.00 contango on 18-December; stock 345,150 t; November official cash mean ${NAV['Copper']:,.2f}.")
d['inputs_summary']=("UPDATE 19-DECEMBER: Copper rolled one session to the Friday 18-December LME official cash of $11,866.00 (window 30-November to 18-December). No new carbon, fluoride, silicon or magnesium mark was located (gaps stay gaps). "+d['inputs_summary'].split("UPDATE 18-DECEMBER: ",1)[-1].split("gaps stay gaps). ",1)[-1])

tl=0.5*cash; resid=2403-tl; share=tl/2403*100
ALR=f"{404/m3*100:.2f}%"
REPL=[
 ("COMPILED FRIDAY 18-DECEMBER-2026 (LME BOARD ROLLED TO THE THURSDAY 17-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS).",
  "COMPILED SATURDAY 19-DECEMBER-2026 (LME BOARD ROLLED TO THE FRIDAY 18-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION - NO WEEKEND RING; AVERAGES = COMPLETED NOVEMBER MEANS)."),
 ("0.50 times the 17-December official cash of $2,872.50, or $1,436.25, DOWN $26.25 against the 16-December figure used previously",f"0.50 times the 18-December official cash of $2,925.00, or ${tl:,.2f}, UP ${tl-1436.25:,.2f} against the 17-December figure used previously"),
 ("residual market leg of $966.75, so 59.8%",f"residual market leg of ${resid:,.2f}, so {share:.1f}%"),
 ("against the 17-December aluminium three-month of $2,706.00 is 14.93%",f"against the 18-December aluminium three-month of $2,713.00 is {ALR}"),
 ("the tariff leg of the US Midwest duty-paid premium is $1,436.25 on 17-December cash, 59.8% of",f"the tariff leg of the US Midwest duty-paid premium is ${tl:,.2f} on 18-December cash, {share:.1f}% of"),
 ("three-month at $2,706.00 and cash at $2,872.50 on 17-December;","three-month at $2,713.00 and cash at $2,925.00 on 18-December;"),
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
a0=c2.find("FIRST, THE PROMPT PREMIUM EASED AFTER EXPIRY WHILE THE FORWARD EDGED UP"); a1=c2.find("SECOND,",a0); assert a0>=0 and a1>a0
c2=c2[:a0]+"FIRST, THE PROMPT PREMIUM REBUILT AND THE WEEK CLOSED BELOW 2,750: on Friday 18-December cash settled $2,925.00 (+$52.50) and three-month $2,713.00 (+$7.00, $44.00 off the $2,669.00 2026 low), widening the backwardation to $212.00 from $166.50 - still a large prompt premium under the LME's halved limits (Notice 26/298). The week closed at $2,713.00 on three-month, below the $2,750 weekly trigger. Visible LME stock rose 325 t to 218,350 t. "+c2[a1:]
d['commercial']=c2

d['lme_commentary']=("WEEK ENDS BELOW 2,750 AS THE PROMPT PREMIUM REBUILDS. Friday 18-December: cash $2,925.00 (+$52.50), three-month $2,713.00 (+$7.00, a third small rise off Tuesday's $2,669.00 2026 low); backwardation $212.00 (from $166.50) - spread and flat price moved in the SAME direction; visible stock 218,350 t (+325 t). The week w/c 14-December closed at $2,713.00 on three-month, down $44.00 from the prior week's $2,757.00 and below the $2,750 weekly trigger. "
 "Base metals were mixed on three-month (copper -0.35%, nickel -0.76%, zinc +0.16%, lead -0.74%) and the LME euro fixing eased to 1.0706. Trading Economics' aluminium reference showed $2,744.20 for 18-December, while its narrative cites a 2027 surplus forecast (273,000 t), Indonesian capacity, Gulf restarts, LME lending-rule changes and a firmer dollar - a reference, not an official. "
 f"Average columns are the completed November means (cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}); three-month sits ${nov_m-m3:,.2f} below its November average. Alumina near $404/t puts the alumina-to-metal ratio near {ALR}. No ring at the weekend: the board is carried until Monday 21-December's official.")
d['net_read']=("NET: BEARISH ON THE FORWARD; THE PROMPT REMAINS TIGHT. Against: three-month at $2,713.00, only $44.00 off a fresh 2026 low, $297.50 below the 2026 starting official, and a weekly close below the 2,750 trigger; LME stock 9,675 t above its low; 2027 balance forecasts leaning to surplus (SMM ~2 Mt, ING ~0.6 Mt, S&P and Trading Economics 0.27 Mt); Indonesian and Gulf supply returning; Q1 MJP offers of $195-220/t unsettled with buyers pushing lower (Marubeni sees $100-200/t for Q1). "
 "Supportive: a $212.00 backwardation into the January prompt, visible stock near series lows, Chinese social inventory falling (417,000 t on 17-December), alumina above $400/t, Brent back near $90 on intensifying Gulf tanker attacks, and Hormuz still effectively closed.")
d['bottom_line']=("BOTTOM LINE: the board rolled to Friday 18-December and is carried over the weekend - cash $2,925.00 (+$52.50), three-month $2,713.00 (+$7.00), the backwardation widened to $212.00 and stock rose 325 t to 218,350 t. "
 "The week closed at $2,713.00, below the 2,750 weekly trigger, so the weekly alternate (a deeper correction toward about 2,633) is now preferred. Weights held at 10% bull / 25% base / 65% bear: wave (v) of C still targets 2,633 then about 2,600; a settled close back above 2,850 would mark a throw-over and above 3,097.50 negates the count. Watch Monday's official, the January-prompt spreads, and the Q1-2027 MJP settlement (offers $195-220/t).")

NEW="HELD 19-DECEMBER (ON THE FRIDAY 18-DECEMBER OFFICIAL) AT 10/25/65: three-month rose $7.00 to $2,713.00 - $44 off the $2,669.00 low, too small to confirm a wave (v) low - and the week closed below the 2,750 weekly trigger, reinforcing the bear lean; weights stand until 2,633 prints or a settled reversal above 2,850. Cash rose $52.50 and the backwardation widened to $212.00. "
for s in d['outlook']['scenarios']:
    assert s['drivers'].startswith("HELD 18-DECEMBER (ON THE 17-DECEMBER OFFICIAL)"); s['drivers']=NEW+s['drivers']
for k in ('bull','base','bear'): d['outlook']['scenario_paths'][k][0]=m3

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('THE CONTANGO RISK'):
        r['risk']+=" UPDATE 19-DECEMBER: the 18-December official backwardation WIDENED to $212.00 from $166.50 - $236.50 from a $24.50 contango. Trend held at DOWN."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('THE STOCK DRAWDOWN'):
        r['risk']+=" UPDATE 19-DECEMBER: stock ROSE 325 t to 218,350 t on 18-December - 9,675 t off the 208,675 t low. Trend held at FLAT."; r['trend']='flat'; hit+=1
    elif r['risk'].startswith('THE EX-CHINA RESTART PIPELINE'):
        r['risk']+=" UPDATE 19-DECEMBER: no new restart announcement located; Trading Economics (18-December) again cites a 2027 surplus (273,000 t), Indonesian expansion and gradual GCC smelter restarts. Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('STRAIT OF HORMUZ'):
        r['risk']+=" UPDATE 19-DECEMBER: still effectively closed (IMF PortWatch one transit on 13-December vs about 85/day pre-crisis; 39 AIS-visible vessels holding, a count Straits flags as understated); Iran's IRGC claims mine strikes on tankers, and Orbital Risk Intelligence (via gCaptain) assesses attacks on shipping at their highest intensity of the war; eight countries met in Berlin on ending the war and reopening the strait (Straits Daily Brief, 19-December). Trend held at UP."; r['trend']='up'; hit+=1
assert hit==4,hit
hc=0
for cat in d['outlook']['catalysts']:
    if cat['date']=='Daily, from Fri 18-Dec':
        hc+=1; cat['date']='Daily, from Mon 21-Dec'
        cat['event']=("FRIDAY 18-DECEMBER OFFICIAL (carried over the weekend): cash $2,925.00 (+$52.50); three-month $2,713.00 (+$7.00); backwardation $212.00 (widened from $166.50; same direction as the forward); stock 218,350 t (+325 t). WEEK CLOSED BELOW 2,750 (weekly alternate now preferred). NEXT: Monday 21-December official (13:20 London) - a settle below 2,633 points to about 2,600; a settle back above 2,850 would signal a throw-over; above 3,097.50 negates the count; invalidation 3,289.")
assert hc==1,hc
d['outlook']['ai_analysis'].insert(0,"SATURDAY 19-DECEMBER ON THE FRIDAY 18-DECEMBER OFFICIAL (no weekend ring): cash rose $52.50 to $2,925.00 and three-month $7.00 to $2,713.00, widening the backwardation to $212.00 - spread and forward in the same direction. Visible stock rose 325 t. The week closed below the 2,750 weekly trigger, making the deeper weekly alternate (toward about 2,633) preferred; daily weights held at 10/25/65. Base metals were mixed, Brent recovered toward $90 on Gulf tanker attacks, and the Q1-2027 MJP remains unsettled.")

st=d['ew']['short_term']; nx=st['now_x']
st['proj']={'bull':[[nx,m3],[0.99997,2850],[1.0,2994.5]],'base':[[nx,m3],[0.99997,2633],[1.0,2600]],'bear':[[nx,m3],[0.99997,2600],[1.0,2500]]}
st['fwd_pivots'][0]['w']=("UPDATED 19-DECEMBER: three-month settled 2,713.00 on 18-December (+7.00), a third minor rise after the 2,669.00 low - still inside wave (v) of C, not a confirmed low. Cardinal rules intact - wave (ii) at 3,289 below the 3,374 origin, wave (iii) ($294.50) longer than wave (i) ($191), wave (iv) at 3,097.50 clear of the 3,183 wave (i) low. Next targets 2,633 then about 2,600. A settled close back above 2,850 would mark the extension as a throw-over; above 3,097.50 negates this count.")
lt=d['ew']['long_term']
lt['proj']={'bull':[[lt['now_x'],m3],[0.78,3150],[0.9,3350],[1.0,3500]],'base':[[lt['now_x'],m3],[0.78,2633],[0.9,2850],[1.0,3000]],'bear':[[lt['now_x'],m3],[0.8,2600],[1.0,2500]]}
EWP=("REVIEWED 19-DECEMBER ON THE FRIDAY 18-DECEMBER OFFICIAL: three-month settled 2,713.00 (+7.00), a third small rise off the 2,669.00 low inside the extending wave (v) of C; the count is NOT re-labelled and 2,669 is not treated as a confirmed pivot. BASE CASE (about 70%): wave (v) completes in the 2,633-2,600 zone (the weekly 78.6% area). ALTERNATE (about 30%): the 2,669 low already ended a throw-over, needing a settled close back above 2,850 to confirm. "
 "INVALIDATION: of the count, a settled close above 3,097.50; of the bearish C-wave count, 3,289. Cash's $52.50 rise and the wider backwardation are prompt-spread effects and do not alter the three-month count. Confidence moderate. ")
EWL=("REVIEWED 19-DECEMBER: the week w/c 14-December CLOSED at 2,713.00 on Friday's official - BELOW the 2,750 weekly trigger - so, as pre-stated, the alternate becomes preferred: the correction of the 2,300-3,855 advance is now read as extending toward the 78.6% retracement near 2,633 (about 60%), with the shallower 2,700-2,850 completion zone the secondary case (about 40%). No historical pivot is re-labelled. A weekly close above 2,994.50 would favour a completed correction; a weekly close above 3,110 negates the deeper path. Confidence moderate-to-low. ")
for k,pfx,anchor in (('short_term',EWP,'REVIEWED 18-DECEMBER ON THE 17-DECEMBER OFFICIAL:'),('long_term',EWL,'REVIEWED 18-DECEMBER:')):
    w=d['ew'][k]['writeup']; i0=w.index(anchor); d['ew'][k]['writeup']=pfx+w[i0:]
d['ew']['updated']=RD

M={m['name']:m for m in d['macro']}
M['EUR/USD'].update(value='1.07060',day="LME fixing on 18-December, down from 1.07190 on 17-December",note="REFRESHED 19-DECEMBER to the 18-December LME fixing via Westmetall, the same session as the LME board.")
M['Brent crude ($/bbl)'].update(value='90.48',day="$90.48 on 18-December (+0.91%, Trading Economics stats; its price table shows about $90.02, +0.40%); up about 5% on the week",
  note="REFRESHED SATURDAY 19-DECEMBER-2026 (Trading Economics, 18-December close): Brent climbed back toward $90 from a four-month low near $83 over three sessions on continued Iranian attacks on tankers in the Gulf, though Middle East oil shipments were estimated near pre-war levels (~23 mb/d) and the IEA projects a 2027 surplus. The Straits Daily Brief (19-December) also shows $90.48. SOURCE: "+TEB)

C=d['caveats']
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE FRIDAY 18-DECEMBER-2026 LME OFFICIAL, the last session of the week and the latest published at about 02:40 UTC on Saturday 19-December. THE MARKET IS SHUT AT THE WEEKEND, so this board is CARRIED until Monday 21-December's official (13:20 London). Nothing was estimated or taken intraday; 17-December forms the previous column. "
 "Reference marks seen in the press (Trading Economics aluminium $2,744.20 for 18-December, with an internally inconsistent daily change of +0.67% vs 0%) are not officials and are not used in the board.")
C[1]=("SOURCE CHECK (19-DECEMBER): the cache-busted Westmetall ENGLISH and GERMAN overviews both show the full 18-December session and agree figure-for-figure (aluminium 2,925.00/2,713.00/218,350 (+325); copper 11,866.00/11,920.00/345,150; nickel 14,805.00/15,010.00/271,914; zinc 3,536.50/3,523.00/144,700; lead 1,847.00/1,872.00/228,825; tin 41,150.00/41,225.00/3,390; EUR/USD MTLE 1.07060). The English aluminium per-metal table shows 18-December as its newest row with NO later row (complete, not lagging). The copper, nickel, zinc and lead per-metal tables were not re-fetched; both overviews carry their full session with stock changes.")
C[2]=("COMPENSATING CHECKS: the aluminium per-metal table's 17-, 16-, 15-, 14- and 11-December rows match the stored series; aluminium's 18-December stock change (+325 t) reconciles with the stored 17-December stock; the EN and DE overviews agree with each other and with the English table.")
C[3]=("STOCK CHANGES 18-December: aluminium +325 to 218,350; copper +4,200 to 345,150; nickel -2,814 to 271,914; zinc -850 to 144,700; lead -1,025 to 228,825; tin +45 to 3,390.")
C[4]=(f"THE WHOLE BOARD SITS ON ONE UNIFORM SESSION (18-December) AND NO INTRADAY OR UNOFFICIAL MARK IS USED IN IT. LME AVERAGE COLUMNS are the completed NOVEMBER-2026 official means - aluminium cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}, stock {nov_s:,} t, spread ${nov_sp:,.2f}; copper ${NAV['Copper']:,.2f}, nickel ${NAV['Nickel']:,.2f}, zinc ${NAV['Zinc']:,.2f}, lead ${NAV['Lead']:,.2f}. The EUR/USD average cell still carries the August mean and is labelled as such. Zinc and lead in the history chart use the DECEMBER month-to-date cash average (fourteen sessions, 01-18 December) as their latest point. "
 "The price chart axis (floor 2,500 / ceiling 3,450) brackets cash 2,925.00 and three-month 2,713.00 with $213 headroom above the floor; the stock chart axis floor of 180,000 t leaves 38,350 t headroom below visible stock; both are re-checked each run.")
C[5]="SPREAD CONVENTION, STATED EVERY RUN BECAUSE IT IS THE MOST MISREAD FIGURE ON THE PAGE: cash ABOVE three-month is BACKWARDATION; cash BELOW three-month is CONTANGO. Cash $2,925.00 against three-month $2,713.00 is therefore a $212.00 BACKWARDATION, up from $166.50 on 17-December. On 18-December the spread and three-month moved in the SAME direction (both up). The dashboard uses the settled officials only."
hit=0
for i,cv in enumerate(C):
    if cv.startswith("FETCH NOTE"):
        C[i]=("FETCH NOTE 19-DECEMBER (SATURDAY): Westmetall EN and DE overviews and the English aluminium per-metal table, the Straits Daily Brief (19-December) and Trading Economics (aluminium, Brent) were fetched directly; no authorised fetch was blocked. Other items were found via WebSearch (Q1 MJP status). No public Q1-2027 MJP settlement was found (searched 'Japanese aluminium buyers premium first quarter 2027 agree'; offers $195-220/t, Marubeni seeks lower and forecasts $100-200/t) - Q1 stays PENDING. No new smelter operational change was located for 18-19 December. Copper 18-December point appended to inputs[].hist; no other input mark appended (none newly published). Iranian claims of mine strikes are reported, not verified."); hit+=1
    elif cv.startswith("MACRO ROWS ARE MIXED-SESSION"):
        C[i]=cv.split(" 18-DECEMBER NOTE:")[0]+" 19-DECEMBER NOTE: Brent REFRESHED to $90.48 (+0.91%) for the 18-December close per Trading Economics' stats section (its price table shows about $90.02, +0.40% - an internal inconsistency); the Straits Daily Brief (19-December) also shows $90.48. The dollar index, TTF and US ten-year rows are carried."; hit+=1
assert hit==2,hit

d['so_what']={"line":"Aluminium ended the week below $2,750 - three-month settled $2,713 on Friday, $44 off its 2026 low - even as the prompt premium rebuilt to a $212 backwardation; the weekly chart now leans toward a deeper dip near $2,633.",
 "points":[
 "WHAT MOVED: the board rolled to Friday 18-December (carried over the weekend; no ring until Monday). Three-month rose $7.00 to $2,713.00 (YTD about -9.9%); cash rose $52.50 to $2,925.00, so the backwardation (cash above three-month) widened to $212.00 from $166.50 - spread and forward moved in the SAME direction. Visible LME stock rose 325 t to 218,350 t. Other base metals were mixed (copper -0.4%, nickel -0.8%, zinc +0.2%, lead -0.7%).",
 "WHY: nearby tightness persists in the January prompt under the LME's halved backwardation limits, but the forward is capped by 2027 surplus forecasts (273,000 t per Trading Economics), Indonesian capacity, gradual Gulf smelter restarts and a firmer dollar. The week closed $44 lower at $2,713, below the $2,750 weekly trigger.",
 "48H DEVELOPMENTS: Hormuz still effectively closed (one transit on 13-December vs about 85/day pre-crisis); attacks on shipping assessed at their highest intensity of the war, Iran claims mine strikes on tankers, and eight countries met in Berlin on reopening the strait. Brent recovered to about $90.48, up about 5% on the week. Q1-2027 Japanese premium offers of $195-220/t remain unsettled, with buyers seeking lower.",
 "WHAT TO WATCH: Monday 21-December's official; a three-month settle below $2,633 points to about $2,600, a settle back above $2,850 would signal a false break; the January backwardation; any Q1 MJP settlement."]}

d['feed']=([
 {"when":"Fri 18-Dec","impact":"Bearish","text":"18-DECEMBER OFFICIAL: three-month $2,713.00 (+$7.00); cash $2,925.00 (+$52.50); backwardation widened to $212.00; stock +325 t to 218,350 t. Week closed below $2,750."},
 {"when":"Sat 19-Dec","impact":"Bullish (logistics)","text":"Hormuz still effectively closed; attacks on shipping at highest intensity of the war (Orbital Risk via gCaptain); Berlin talks on reopening (Straits Daily Brief)."},
 {"when":"Fri 18-Dec","impact":"Bullish (cost)","text":"Brent back near $90.48, about +5% on the week (Trading Economics)."},
]+d['feed'])[:12]
d['news']=[
 {"theme":"LME","horizon":"Immediate","impact":"Bearish","url":W,
  "headline":f"LME ALUMINIUM WEEK CLOSES BELOW $2,750 AS PROMPT PREMIUM REBUILDS. The Friday 18-December official put cash at $2,925.00 (+$52.50) and three-month at $2,713.00 (+$7.00, a third small rise off Tuesday's $2,669.00 2026 low), widening the backwardation to $212.00 from $166.50; visible stock rose 325 t to 218,350 t. The week closed $44 lower on three-month (prior week $2,757.00). November's official means were cash ${nov_c:,.2f} and three-month ${nov_m:,.2f}."},
 {"theme":"Premiums","horizon":"Near-term","impact":"Bearish","url":MJP,
  "headline":"Q1-2027 JAPANESE PREMIUM STILL UNSETTLED: producers have offered $195-220/t for January-March shipments (14-24% below Q4's $255/t); Marubeni says the offers are too high and forecasts $100-200/t for Q1 as Indonesian supply grows (MINING.COM/Reuters). No settlement reported as of 19-December."},
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish (logistics)","url":STR,
  "headline":"HORMUZ STILL EFFECTIVELY CLOSED; ATTACKS AT WAR HIGH (Straits Daily Brief, 19-December): IMF PortWatch recorded one transit on 13-December against about 85 a day pre-crisis; 39 AIS-visible vessels holding (flagged as understated); Orbital Risk Intelligence (via gCaptain) assesses attacks on shipping at their highest intensity since the war began; the IRGC claims mine strikes on tankers (unverified); eight countries met in Berlin to discuss ending the war and reopening the strait."},
 {"theme":"Energy","horizon":"Immediate","impact":"Bullish (cost)","url":TEB,
  "headline":"BRENT RECOVERS TO ABOUT $90 (Trading Economics, 18-December): up from a four-month low near $83 over three sessions on Iranian strikes on Gulf tankers, about +5% on the week; Middle East shipments near pre-war levels (~23 mb/d) and the IEA's 2027 surplus forecast cap gains."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

d['sources'][:0]=[
 ["Westmetall - LME official prices and stocks, 18-Dec-2026 session (EN and DE overviews agree; English aluminium per-metal table newest row 18-Dec; MTLE 1.07060), fetched 19-Dec",W],
 ["MINING.COM / Reuters - Marubeni sees Japan aluminium premiums at $100-250 in 2027; Q1 offers $195-220/t",MJP],
 ["Trading Economics - Brent crude, 18-Dec close",TEB],
 ["Trading Economics - aluminium reference, 18-Dec",TEA],
 ["Straits Daily Brief - Hormuz status, 19-Dec",STR]]
for p in d['producer_status']: p['asof']=RD

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-12-17',2872.5,2706.0,218025]
ph['rows'][-1]=['2026-12-18',cash,m3,stk]; ph['updated']=RD
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok',tl,resid,round(share,1),ALR,mh['al'][-1],mh['zn'][-1],mh['pb'][-1])
