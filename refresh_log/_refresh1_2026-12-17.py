# Daily data refresh - 2026-12-17 (THURSDAY ~02:45 UTC). Westmetall EN + DE overviews (cache-busted) BOTH show WEDNESDAY 16-Dec session;
# EN Al per-metal table newest row 16-Dec (2,925.00 / 2,690.50 / 218,400), 15-, 14-, 11-Dec rows match stored. MTLE 1.07070. Board ROLLED ONE SESSION.
# Same week (w/c 14-Dec) -> price_history current-week row REPLACED. Spread and 3M moved in the SAME direction (both up).
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-12-17'; assert d['report_date']=='2026-12-16'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"; WD="https://www.westmetall.com/de/markdaten.php"
STR="https://straits.live/briefs/2026-12-17"
TEB="https://tradingeconomics.com/commodity/brent-crude-oil"
TEA="https://tradingeconomics.com/commodity/aluminum"
ODT="https://www.odt.co.nz/news/southland/smelter-power-deal-approved-pot-line-to-restart-in-october-j8hi5gtl"
SUC="https://www.sucdenfinancial.com/en/market-insights/metals-outlook/daily-base-metals-analysis/2026-12-15/"
def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==2770.0 and B['LME 3-month']['cur']==2669.0
nov_c,nov_m,nov_s,nov_sp=B['LME Cash settlement']['avg'],B['LME 3-month']['avg'],B['LME warehouse stock (t)']['avg'],B['Cash-to-3M spread']['avg']
NAV={m['name']:m['avg'] for m in d['metals_detail']}
pc,pm,ps=2770.0,2669.0,215275
cash,m3,stk=2925.0,2690.5,218400
spr=cash-m3; psp=pc-pm; assert spr==234.5 and psp==101.0 and ps+3125==stk
ytd=(m3/3010.5-1)*100; dpct=(m3/pm-1)*100
CU=(11637.0,11700.0,341700); NI=(14830.0,15040.0,275862); ZN=(3431.0,3425.0,145550); PB=(1862.5,1887.0,231725)
CU0=(11510.5,11580.0,338250); NI0=(14830.0,15050.0,276480); ZN0=(3401.0,3395.0,146600); PB0=(1835.0,1869.0,233225)
R=d['metals_series']['rows']; assert d['metals_series']['asof']=='2026-12-15'
for k,c0 in (('CU',CU0),('NI',NI0),('ZN',ZN0),('PB',PB0)): assert R[k][-1]==c0[0],k
ZN11=R['ZN'][-11:]; PB11=R['PB'][-11:]   # Dec 01..15 (11 sessions)

VER=("COMPILED THURSDAY 17-DECEMBER-2026 (ABOUT 02:45 UTC). THE BOARD IS THE WEDNESDAY 16-DECEMBER-2026 LME OFFICIAL - THE LATEST PUBLISHED SESSION AND THE DECEMBER-PROMPT EXPIRY DAY; Thursday's official prints at 13:20 London. It ROLLED ONE SESSION (the Tuesday 15-December official is the PREVIOUS column). "
 "COMPLETENESS CHECKS: (1) the cache-busted Westmetall ENGLISH and GERMAN overviews BOTH show the full 16-December session for all metals with stocks, stock changes and FX (EUR/USD MTLE 1.07070) and agree figure-for-figure; (2) the cache-busted English aluminium per-metal table shows 16-December as its newest row and its 15-, 14- and 11-December rows match the stored series; (3) aluminium stock reconciles (+3,125 t). "
 "The whole board sits on ONE UNIFORM SESSION (16-December). AVERAGE COLUMNS remain the completed NOVEMBER-2026 official means (21 sessions) - the prior-month average.")
ALT=(f" WEDNESDAY 16-DECEMBER (the board, December-prompt expiry day): CASH SETTLED $2,925.00, UP $155.00 FROM TUESDAY'S $2,770.00; THREE-MONTH SETTLED $2,690.50, UP $21.50 OR {dpct:+.2f}% - a first bounce off Tuesday's 2026 low of $2,669.00, still below the 2,700 level and $320.00 below the first-published 2026 three-month official of $3,010.50 (year to date {ytd:+.2f}%). "
 "THE BACKWARDATION REBUILT $133.50 TO $234.50 on expiry day, even under the LME's halved backwardation cap and lending premiums (Notice 26/298). Spread and flat price moved in the SAME direction (both up) this session. "
 "VISIBLE LME STOCK ROSE A FURTHER 3,125 t TO 218,400 t - a second straight inflow.")
d['kpi_cards']=[
 {"label":"LME CASH ($/t)","value":"2,925.0","pos":True,"delta":VER+ALT+f" November's official cash mean was ${nov_c:,.2f}; cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it."},
 {"label":"LME 3-MONTH ($/t)","value":"2,690.5","pos":True,"delta":VER+ALT+" ELLIOTT: a $21.50 bounce does not change the count - wave (v) of C is still the base case with 2,633 next (weekly 78.6% zone), then about 2,600; Trading Economics' CFD traded near $2,634 late on 16-December, after the official (a reference only, not an official). The 2,669 low is NOT yet a confirmed pivot. A settled close back above 2,850 would signal a throw-over; above 3,097.50 negates the count; daily invalidation of the bearish count remains 3,289. The WEEKLY trigger (a weekly close below 2,750) is judged on Friday 18-December."},
 {"label":"CASH-TO-3M SPREAD ($/t)","value":"+234.5","pos":True,"delta":VER+" CONVENTION: CASH ABOVE THREE-MONTH IS BACKWARDATION; CASH BELOW THREE-MONTH IS CONTANGO. Cash $2,925.00 against three-month $2,669.00's successor $2,690.50 is a $234.50 BACKWARDATION, up $133.50 from $101.00 on 15-December. Cash ROSE $155.00 and three-month ROSE $21.50, so the spread widened alongside a rising forward - the SAME direction this session - on the December-prompt expiry day, a day after the LME's halved limits took effect. A forty-fifth straight backwardation; a contango beyond $24.50 would reverse the structural signal. The completed November mean spread was a "+f"${nov_sp:,.2f} backwardation."},
 {"label":"LME STOCK (t)","value":"218,400","pos":True,"delta":VER+f" VISIBLE LME ALUMINIUM STOCK ROSE 3,125 t TO 218,400 t ON 16-DECEMBER - a second straight inflow (+6,600 t on 15-December), now 9,725 t above the 208,675 t series low. November's mean stock was {nov_s:,} tonnes; the level is {nov_s-stk:,} t below it."},
]
d['kpi_cards'][2]['delta']=d['kpi_cards'][2]['delta'].replace("against three-month $2,669.00's successor $2,690.50","against three-month $2,690.50")
d['benchmark']=[
 {"name":"LME Cash settlement","cur":cash,"prev":pc,"avg":nov_c,"note":VER+ALT+f" AVERAGE COLUMN = the completed NOVEMBER-2026 official cash mean of ${nov_c:,.2f}; cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it. PREVIOUS COLUMN = the 15-December official."},
 {"name":"LME 3-month","cur":m3,"prev":pm,"avg":nov_m,"note":VER+f" THREE-MONTH SETTLED $2,690.50, UP $21.50 FROM THE 15-DECEMBER $2,669.00 (the 2026 low) - a first bounce; $320.00 below the 02-January three-month official (year-to-date {ytd:+.2f}%). AVERAGE COLUMN = the completed NOVEMBER-2026 official three-month mean of ${nov_m:,.2f}; three-month sits ${abs(nov_m-m3):,.2f} below it."},
 {"name":"LME warehouse stock (t)","cur":stk,"prev":ps,"avg":nov_s,"note":VER+f" STOCK UP 3,125 t TO 218,400 t on 16-December - a second straight inflow, 9,725 t off the 208,675 t series low. AVERAGE COLUMN = the November-2026 mean of {nov_s:,} tonnes; level {nov_s-stk:,} tonnes below it."},
 {"name":"Cash-to-3M spread","cur":spr,"prev":psp,"avg":nov_sp,"note":VER+f" A $234.50 BACKWARDATION, UP $133.50 FROM $101.00 ON 15-DECEMBER. CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. AVERAGE COLUMN = the November-2026 mean spread of ${nov_sp:,.2f}. On 16-December cash rose $155.00 and three-month rose $21.50 - spread and forward moved in the SAME direction. REVERSAL CONDITION (a BACKWARDATION BEYOND $15.00 on a settled official): held every session since 30-October - latest $356.50, $101.00 and $234.50."},
 {"name":"EUR/USD LME fixing","cur":1.0707,"prev":1.0734,"avg":1.1465,"note":VER+" THE LME EURO FIXING WAS 1.07070 ON 16-DECEMBER (15-December 1.07340) - a slightly firmer dollar again. PREVIOUS COLUMN = the 15-December fixing. AVERAGE CAVEAT: this cell still carries the AUGUST-2026 mean (1.1465) because a full later-month fixing series was not available from the public source; it is labelled rather than estimated."},
]
d['outlook']['forward_path']=[
 {"tenor":"Cash (16-Dec official)","price":"2,925.0","basis":"THE WEDNESDAY 16-DECEMBER-2026 OFFICIAL CASH SETTLEMENT OF $2,925.00, UP $155.00 (15-December $2,770.00) on the December-prompt expiry day. Next print Thursday 17-December 13:20 London; January is now the cash-prompt month."},
 {"tenor":"3-month (16-Dec official)","price":"2,690.5","basis":"THE 16-DECEMBER-2026 OFFICIAL THREE-MONTH OF $2,690.50, UP $21.50 off the $2,669.00 2026 low; next wave target 2,633."},
 {"tenor":"Cash-to-3M structure","price":"+234.5 (BACKWARDATION)","basis":"A $234.50 BACKWARDATION, rebuilt from $101.00 on expiry day despite the LME's halved backwardation cap (Notice 26/298); cash and three-month both up - same direction."},
 {"tenor":"Visible LME stock","price":"218,400 t","basis":f"UP 3,125 t on 16-December, a second straight inflow; November mean {nov_s:,} t."},
]
d['outlook']['curve_note']=("THE PROMPT PREMIUM REBUILT ON EXPIRY DAY. On the 16-December official cash $2,925.00 sits $234.50 ABOVE three-month $2,690.50, a BACKWARDATION up from $101.00 on 15-December, on the December-prompt expiry day and the second session under LME Notice 26/298 (halved lending premium, backwardation cap and deferred-delivery fee; tom-next cap 0.5% from 1%). "
 "CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. Recent sequence: $218.00, $356.50, $101.00 and now $234.50. "
 f"READ: cash rose $155 and the forward rose $21.50 off its 2026 low - SPREAD AND FLAT PRICE MOVED IN THE SAME DIRECTION - while visible stock rose a further 3,125 t. With December expired, the January-prompt spreads are the next test of whether the squeeze persists. The completed November mean spread was ${nov_sp:,.2f}; a contango beyond $24.50 would be the bearish structural confirmation.")
assert d['chart_price_axis']==[2500,3450] and d['chart_stock_axis']==[180000,255000]
ls=d['lme_series']; assert ls[-1][0]=='15-Dec' and len(ls)==15
d['lme_series']=ls[1:]+[["16-Dec",cash,m3,stk]]
assert all(180000<r[3]<255000 and 2500<r[1]<3450 and 2500<r[2]<3450 for r in d['lme_series'])
d['metals_board']=[
 {"name":"Aluminium","price":m3,"day":round(dpct,2),"ytd":round(ytd,2)},
 {"name":"Copper","price":CU[1],"day":round((CU[1]/CU0[1]-1)*100,2),"ytd":round((CU[1]/12511-1)*100,2)},
 {"name":"Nickel","price":NI[1],"day":round((NI[1]/NI0[1]-1)*100,2),"ytd":round((NI[1]/16915-1)*100,2)},
 {"name":"Zinc","price":ZN[1],"day":round((ZN[1]/ZN0[1]-1)*100,2),"ytd":round((ZN[1]/3130.5-1)*100,2)},
 {"name":"Lead","price":PB[1],"day":round((PB[1]/PB0[1]-1)*100,2),"ytd":round((PB[1]/2008-1)*100,2)}]
mh=d['metals_history']; assert mh['labels'][-1]=='now'
mh['al'][-1]=round(mh['al'][-1]*m3/pm,1); mh['cu'][-1]=round(mh['cu'][-1]*CU[1]/CU0[1],1); mh['ni'][-1]=round(mh['ni'][-1]*NI[1]/NI0[1],1)
mh['zn'][-1]=round(mh['zn'][-1]*((sum(ZN11)+ZN[0])/12)/(sum(ZN11)/11),1); mh['pb'][-1]=round(mh['pb'][-1]*((sum(PB11)+PB[0])/12)/(sum(PB11)/11),1)
ms=d['metals_series']
for k,c in (('CU',CU),('NI',NI),('ZN',ZN),('PB',PB)): R[k]=R[k][1:]+[c[0]]; assert len(R[k])==15
ms['asof']='2026-12-16'
ms['basis']=("Last fifteen PUBLISHED LME official cash sessions per metal, ending WEDNESDAY 16-DECEMBER-2026 (the latest published session). THE WINDOW ROLLED ONE SESSION on the 17-December run: 25-November dropped and 16-December appended, so the window is 26-November to 16-December. The 16-December points were read from the cache-busted Westmetall English and German overviews (identical full sessions with stocks and FX).")
ms['src']=["Westmetall - LME official cash settlements, English and German overviews (16-December-2026 session)",W]
AVGNOTE=" AVERAGE COLUMN: the completed NOVEMBER-2026 mean of official cash (21 sessions) - the prior-month average for December."
def chg(a,b): return "unchanged" if a==b else f"{'up' if a>b else 'down'} ${abs(a-b):,.2f} or {abs(a/b-1)*100:.2f}%"
MD=[
 ("Copper",CU,CU0," STRUCTURE: a $63.00 CONTANGO (15-December a $69.50 contango). Stock rose 3,450 t to 341,700 t."),
 ("Nickel",NI,NI0," STRUCTURE: CONTANGO $210.00 (15-December $220.00). Stock fell 618 t to 275,862 t."),
 ("Zinc",ZN,ZN0," STRUCTURE: a $6.00 BACKWARDATION (unchanged). Stock fell 1,050 t to 145,550 t."),
 ("Lead",PB,PB0," STRUCTURE: CONTANGO $24.50 (15-December $34.00). Stock fell 1,500 t to 231,725 t."),
]
CROSS=(f" CROSS-METAL 16-DECEMBER: a broad rebound on three-month - aluminium {dpct:+.2f}%, copper {(CU[1]/CU0[1]-1)*100:+.2f}%, nickel {(NI[1]/NI0[1]-1)*100:+.2f}%, zinc {(ZN[1]/ZN0[1]-1)*100:+.2f}% and lead {(PB[1]/PB0[1]-1)*100:+.2f}%; the LME euro fixing eased to 1.0707 (from 1.0734).")
d['metals_detail']=[{"name":n,"cash":c[0],"m3":c[1],"avg":NAV[n],"src":VER+AVGNOTE+f" {n.upper()} 16-DECEMBER: cash ${c[0]:,.2f}, {chg(c[0],c0[0])} from 15-December; three-month ${c[1]:,.2f}, {chg(c[1],c0[1])}."+txt+f" November cash mean ${NAV[n]:,.2f}; cash sits ${abs(c[0]-NAV[n]):,.2f} "+("above" if c[0]>NAV[n] else "below")+" it."+CROSS,"src_url":W} for (n,c,c0,txt) in MD]

for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1][0]=='15-Dec' and i['hist'][0][0]=='25-Nov'
        i['hist']=i['hist'][1:]+[["16-Dec",CU[0]]]; assert [v for _,v in i['hist']]==R['CU']
        i['val']="~11,700.00 (3M); 11,637.00 (cash) $/t"; i['ratio']="~11,637.00 $/t cash vs LME 3M 11,700.00 $/t"; i['trend']='up'
        i['src']=("LME official cash settlement, rolled ONE SESSION to the WEDNESDAY 16-DECEMBER-2026 session at $11,637.00 (15-December $11,510.50). 25-November dropped and 16-December appended, so the series is the last fifteen published official cash sessions, 26-November to 16-December - the same window as the LME Board sparklines. Official settlement only, from Westmetall. "
                  f"Copper structure for context: a $63.00 contango on 16-December; stock 341,700 t; November official cash mean ${NAV['Copper']:,.2f}.")
d['inputs_summary']=("UPDATE 17-DECEMBER: Copper rolled one session to the Wednesday 16-December LME official cash of $11,637.00 (window 26-November to 16-December). No new carbon, fluoride, silicon or magnesium mark was located (the December anode/CTP settlement cycle was not yet found in public sources; gaps stay gaps). "+d['inputs_summary'])

tl=0.5*cash; resid=2403-tl; share=tl/2403*100
ALR=f"{404/m3*100:.2f}%"
REPL=[
 ("COMPILED WEDNESDAY 16-DECEMBER-2026 (LME BOARD ROLLED TO THE TUESDAY 15-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS).",
  "COMPILED THURSDAY 17-DECEMBER-2026 (LME BOARD ROLLED TO THE WEDNESDAY 16-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)."),
 ("0.50 times the 15-December official cash of $2,770.00, or $1,385.00, DOWN $150.50 against the 14-December figure used previously",f"0.50 times the 16-December official cash of $2,925.00, or ${tl:,.2f}, UP ${tl-1385:,.2f} against the 15-December figure used previously"),
 ("residual market leg of $1,018.00, so 57.6%",f"residual market leg of ${resid:,.2f}, so {share:.1f}%"),
 ("against the 15-December aluminium three-month of $2,669.00 is 15.14%",f"against the 16-December aluminium three-month of $2,690.50 is {ALR}"),
 ("the tariff leg of the US Midwest duty-paid premium is $1,385.00 on 15-December cash, 57.6% of",f"the tariff leg of the US Midwest duty-paid premium is ${tl:,.2f} on 16-December cash, {share:.1f}% of"),
 ("three-month at $2,669.00 and cash at $2,770.00 on 15-December;","three-month at $2,690.50 and cash at $2,925.00 on 16-December;"),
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
a0=c2.find("FIRST, THE PROMPT SQUEEZE BROKE AND THE FORWARD FELL AGAIN"); a1=c2.find("SECOND,",a0); assert a0>=0 and a1>a0
c2=c2[:a0]+"FIRST, THE PROMPT PREMIUM REBUILT ON EXPIRY DAY AND THE FORWARD BOUNCED: on 16-December (the December-prompt expiry) cash settled $2,925.00 (+$155.00) and three-month $2,690.50 (+$21.50, off the $2,669.00 2026 low), widening the backwardation to $234.50 from $101.00 even under the LME's halved limits (Notice 26/298). Visible LME stock rose a further 3,125 t to 218,400 t, a second straight inflow; January is now the prompt month. "+c2[a1:]
d['commercial']=c2

d['lme_commentary']=("EXPIRY-DAY REBOUND, FORWARD STILL NEAR ITS LOW. Wednesday 16-December: cash $2,925.00 (+$155.00), three-month $2,690.50 (+$21.50, off Tuesday's $2,669.00 2026 low); backwardation $234.50 (from $101.00) - spread and flat price moved in the SAME direction; visible stock 218,400 t (+3,125 t), a second straight inflow. "
 "The December prompt expired with the prompt premium partly rebuilt despite the LME's Notice 26/298 (halved lending premium, backwardation cap and deferred-delivery fee from 15-December; SMM). Base metals rebounded on three-month (copper +1.04%, nickel -0.07%, zinc +0.88%, lead +0.96%) and the LME euro fixing eased to 1.0707. After the official, Trading Economics' aluminium CFD slipped to about $2,634 (-2.09%) - a reference, not an official. "
 f"Average columns are the completed November means (cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}); three-month sits ${nov_m-m3:,.2f} below its November average. Alumina near $404/t puts the alumina-to-metal ratio near {ALR}.")
d['net_read']=("NET: BEARISH ON THE FORWARD; THE PROMPT REMAINS TIGHT. Against: three-month at $2,690.50, only $21.50 off a fresh 2026 low and $320.00 below the 2026 starting official, with the post-official CFD back near $2,634; two straight LME stock inflows (+9,725 t); 2027 balance forecasts leaning to surplus (SMM ~2 Mt, ING ~0.6 Mt, S&P 0.27 Mt); Indonesian and Gulf supply returning and more restarts lined up (Tiwai Point's fourth potline power deal cleared for October 2027); Q1 MJP offers of $195-220/t unsettled with buyers pushing lower. "
 "Supportive: a $234.50 backwardation rebuilt on expiry day despite halved LME limits, visible stock still near series lows, alumina above $400/t, Brent back above $87 on renewed Gulf tanker attacks, and Hormuz still effectively closed.")
d['bottom_line']=("BOTTOM LINE: the board rolled to Wednesday 16-December - cash $2,925.00 (+$155.00), three-month $2,690.50 (+$21.50, off the $2,669.00 2026 low), the backwardation rebuilt to $234.50 on December-prompt expiry day, and stock rose another 3,125 t to 218,400 t. "
 "Weights held at 10% bull / 25% base / 65% bear: a $21.50 bounce does not confirm a low, and wave (v) of C still targets 2,633 then about 2,600. A settled close back above 2,850 would mark a throw-over; above 3,097.50 negates the count. Watch the January-prompt spreads, Friday's weekly close versus 2,750, and the Q1-2027 MJP settlement (offers $195-220/t).")

NEW="HELD 17-DECEMBER (ON THE 16-DECEMBER OFFICIAL) AT 10/25/65: three-month bounced $21.50 to $2,690.50 off the $2,669.00 low - too small to confirm a wave (v) low; the bear-leaning weights stand until 2,633 prints or a settled reversal above 2,850. Cash rose $155 as the prompt premium rebuilt on expiry day - a prompt effect. "
for s in d['outlook']['scenarios']:
    assert s['drivers'].startswith("HELD 16-DECEMBER (ON THE 15-DECEMBER OFFICIAL)"); s['drivers']=NEW+s['drivers']
for k in ('bull','base','bear'): d['outlook']['scenario_paths'][k][0]=m3

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('THE CONTANGO RISK'):
        r['risk']+=" UPDATE 17-DECEMBER: the 16-December official backwardation REBUILT to $234.50 from $101.00 on the December-prompt expiry day, even under the halved LME limits - now $259.00 from a $24.50 contango. Trend held at DOWN; the January-prompt rolls are the next test."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('THE STOCK DRAWDOWN'):
        r['risk']+=" UPDATE 17-DECEMBER: stock ROSE a further 3,125 t to 218,400 t on 16-December - a second straight inflow, 9,725 t off the 208,675 t low. Trend held at FLAT; a third inflow would argue for DOWN."; r['trend']='flat'; hit+=1
    elif r['risk'].startswith('THE EX-CHINA RESTART PIPELINE'):
        r['risk']+=" UPDATE 17-DECEMBER: New Zealand's Electricity Authority cleared (08-December) the NZAS-Contact Energy 50 MW, 3.5-year power deal from 01-October-2027; the Tiwai Point fourth potline, shut since 2020, is due to restart in October 2027, lifting the smelter to about 360,000 t/y (Otago Daily Times, 14-December). Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('STRAIT OF HORMUZ'):
        r['risk']+=" UPDATE 17-DECEMBER: still effectively closed (IMF PortWatch one transit on 13-December vs about 85/day pre-crisis; 65 AIS-visible vessels holding); an Iranian claim of a tanker mine strike east of the strait is uncorroborated (Straits Daily Brief, 17-December). Trend held at UP."; r['trend']='up'; hit+=1
assert hit==4,hit
hc=0
for cat in d['outlook']['catalysts']:
    if cat['date']=='Daily, from Wed 16-Dec':
        hc+=1; cat['date']='Daily, from Thu 17-Dec'
        cat['event']=("WEDNESDAY 16-DECEMBER OFFICIAL: cash $2,925.00 (+$155.00); three-month $2,690.50 (+$21.50, off the $2,669.00 2026 low); backwardation $234.50 (rebuilt from $101.00; same direction as the forward); stock 218,400 t (+3,125 t). NEXT: Thursday 17-December official (13:20 London, January now prompt) - a settle below 2,633 points to about 2,600; a settle back above 2,850 would signal a throw-over; above 3,097.50 negates the count; invalidation 3,289. Friday 18-December weekly close versus the 2,750 weekly trigger.")
    elif cat['date']=='Wed 16-Dec' and cat['event'].startswith('LME DECEMBER ALUMINIUM PROMPT EXPIRES'):
        hc+=1; cat['date']='Resolved Wed 16-Dec'
        cat['event']=("RESOLVED - LME DECEMBER ALUMINIUM PROMPT EXPIRED 16-DECEMBER. The squeeze had broken on the eve of expiry (15-December backwardation $101.00 after LME Notice 26/298 halved the lending premium, backwardation cap and deferred-delivery fee), but the expiry-day official rebuilt the backwardation to $234.50 with cash at $2,925.00. January is now the prompt; watch whether its spreads stay elevated.")
assert hc==2,hc
d['outlook']['ai_analysis'].insert(0,"THURSDAY 17-DECEMBER ON THE WEDNESDAY 16-DECEMBER OFFICIAL: on December-prompt expiry day cash rose $155.00 to $2,925.00 and the backwardation rebuilt to $234.50 from $101.00 despite the LME's halved limits, while three-month bounced $21.50 to $2,690.50 off Tuesday's 2026 low. Visible stock rose a further 3,125 t (second straight inflow). Base metals rebounded. The bounce is too small to confirm a wave (v) low; weights held at 10/25/65 with 2,633 the next target.")

st=d['ew']['short_term']; nx=st['now_x']
st['proj']={'bull':[[nx,m3],[0.99997,2850],[1.0,2994.5]],'base':[[nx,m3],[0.99997,2633],[1.0,2600]],'bear':[[nx,m3],[0.99997,2600],[1.0,2500]]}
st['fwd_pivots'][0]['w']=("UPDATED 17-DECEMBER: three-month settled 2,690.50 on 16-December (+21.50) after the 2,669.00 low - a minor bounce inside wave (v) of C, not a confirmed low. Cardinal rules intact - wave (ii) at 3,289 below the 3,374 origin, wave (iii) ($294.50) longer than wave (i) ($191), wave (iv) at 3,097.50 clear of the 3,183 wave (i) low. Next targets 2,633 then about 2,600. A settled close back above 2,850 would mark the extension as a throw-over; above 3,097.50 negates this count.")
lt=d['ew']['long_term']
lt['proj']={'bull':[[lt['now_x'],m3],[0.78,3150],[0.9,3350],[1.0,3500]],'base':[[lt['now_x'],m3],[0.78,2850],[0.9,2950],[1.0,3050]],'bear':[[lt['now_x'],m3],[0.8,2600],[1.0,2500]]}
EWP=("REVIEWED 17-DECEMBER ON THE 16-DECEMBER OFFICIAL: three-month settled 2,690.50 (+21.50), a small bounce off the 2,669.00 low that sits inside the extending wave (v) of C; the count is NOT re-labelled and 2,669 is not treated as a confirmed pivot. BASE CASE (about 75%): wave (v) completes in the 2,633-2,600 zone (the weekly 78.6% area) - the post-official CFD near 2,634 is consistent, though not an official. ALTERNATE (about 25%): the 2,669 low already ended a throw-over, needing a settled close back above 2,850 to confirm. "
 "INVALIDATION: of the count, a settled close above 3,097.50; of the bearish C-wave count, 3,289. Cash's $155 rebound on expiry day is a prompt effect and does not alter the three-month count. Confidence moderate. ")
EWL=("REVIEWED 17-DECEMBER: the week w/c 14-December is trading with three-month at 2,690.50, below the 2,750 weekly trigger intraweek; the trigger is judged on Friday's close (18-December). Weights held: the base case (about 50%) reads the correction of the 2,300-3,855 advance as completing in the 2,700-2,850 zone; the alternate toward the 78.6% retracement near 2,633 is about 50%. A weekly close below 2,750 makes the alternate preferred; above 2,994.50 favours a completed correction; the base case loses preference only on a weekly close above 3,110. Confidence moderate-to-low. ")
for k,pfx,anchor in (('short_term',EWP,'REVIEWED 16-DECEMBER ON THE 15-DECEMBER OFFICIAL:'),('long_term',EWL,'REVIEWED 16-DECEMBER:')):
    w=d['ew'][k]['writeup']; i0=w.index(anchor); d['ew'][k]['writeup']=pfx+w[i0:]
d['ew']['updated']=RD

M={m['name']:m for m in d['macro']}
M['EUR/USD'].update(value='1.07070',day="LME fixing on 16-December, down from 1.07340 on 15-December",note="REFRESHED 17-DECEMBER to the 16-December LME fixing via Westmetall, the same session as the LME board.")
M['Brent crude ($/bbl)'].update(value='87.44',day="$87.44 on 17-December (+1.47%, Trading Economics; its stats section shows $87.24, +1.23%)",
  note="REFRESHED THURSDAY 17-DECEMBER-2026 (Trading Economics): Brent rose as escalating attacks on tankers in the Persian Gulf kept supply-disruption fears alive, though Gulf exports have nearly recovered to pre-war levels with many tankers loading in the Gulf of Oman; OPEC's top official rejected forecasts of a 2027 surplus, and US crude inventories fell 2.074 million barrels, the first weekly draw in six weeks. SOURCE: "+TEB)

C=d['caveats']
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE WEDNESDAY 16-DECEMBER-2026 LME OFFICIAL, the latest published session at about 02:45 UTC on 17-December. Thursday's official prints at 13:20 London. Nothing was estimated or taken intraday; 15-December forms the previous column. "
 "Reference marks seen in the press (Trading Economics aluminium CFD about $2,633.90 on 16-December, -2.09%, after the official) are not officials and are not used in the board.")
C[1]=("SOURCE CHECK (17-DECEMBER): the cache-busted Westmetall ENGLISH and GERMAN overviews both show the full 16-December session and agree figure-for-figure (aluminium 2,925.00/2,690.50/218,400 (+3,125); copper 11,637.00/11,700.00/341,700; nickel 14,830.00/15,040.00/275,862; zinc 3,431.00/3,425.00/145,550; lead 1,862.50/1,887.00/231,725; tin 40,605.00/40,510.00/3,360; EUR/USD MTLE 1.07070). The English aluminium per-metal table shows 16-December as its newest row. The copper, nickel, zinc and lead per-metal tables were not re-fetched; both overviews carry their full session with stock changes.")
C[2]=("COMPENSATING CHECKS: the aluminium per-metal table's 15-, 14- and 11-December rows match the stored series; aluminium's 16-December stock change (+3,125 t) reconciles with the stored 15-December stock; the EN and DE overviews agree with each other and with the English table.")
C[3]=("STOCK CHANGES 16-December: aluminium +3,125 to 218,400 (second straight inflow); copper +3,450 to 341,700; nickel -618 to 275,862; zinc -1,050 to 145,550; lead -1,500 to 231,725; tin +160 to 3,360.")
C[4]=(f"THE WHOLE BOARD SITS ON ONE UNIFORM SESSION (16-December) AND NO INTRADAY OR UNOFFICIAL MARK IS USED IN IT. LME AVERAGE COLUMNS are the completed NOVEMBER-2026 official means - aluminium cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}, stock {nov_s:,} t, spread ${nov_sp:,.2f}; copper ${NAV['Copper']:,.2f}, nickel ${NAV['Nickel']:,.2f}, zinc ${NAV['Zinc']:,.2f}, lead ${NAV['Lead']:,.2f}. The EUR/USD average cell still carries the August mean and is labelled as such. Zinc and lead in the history chart use the DECEMBER month-to-date cash average (twelve sessions, 01-16 December) as their latest point. "
 "The price chart axis (floor 2,500 / ceiling 3,450) brackets cash 2,925.00 and three-month 2,690.50 with $190 headroom above the floor; the stock chart axis floor of 180,000 t leaves 38,400 t headroom below visible stock; both are re-checked each run.")
C[5]="SPREAD CONVENTION, STATED EVERY RUN BECAUSE IT IS THE MOST MISREAD FIGURE ON THE PAGE: cash ABOVE three-month is BACKWARDATION; cash BELOW three-month is CONTANGO. Cash $2,925.00 against three-month $2,690.50 is therefore a $234.50 BACKWARDATION, up from $101.00 on 15-December. On 16-December the spread and three-month moved in the SAME direction (both up). The dashboard uses the settled officials only."
hit=0
for i,cv in enumerate(C):
    if cv.startswith("FETCH NOTE"):
        C[i]=("FETCH NOTE 17-DECEMBER: Westmetall EN and DE overviews and the English aluminium per-metal table, the Straits Daily Brief (17-December) and Trading Economics (aluminium, Brent) were fetched directly; no authorised fetch was blocked. Sucden Financial's 16-December page returned HTTP 403 and was not used. Supply items not on the authorised list were found via WebSearch and fetched from the returned URLs. No public Q1-2027 MJP settlement was found (searched; offers $195-220/t, buyers pushing lower) - Q1 stays PENDING. Copper 16-December point appended to inputs[].hist; no other input mark appended (none newly published)."); hit+=1
    elif cv.startswith("MACRO ROWS ARE MIXED-SESSION"):
        C[i]=cv+" 17-DECEMBER NOTE: Brent REFRESHED to $87.44 (+1.47%) on 17-December per Trading Economics (its stats section shows $87.24); the Straits Daily Brief (17-December) shows $86.47 (+4.00% over 24h) and its own header $87.07 - the dashboard keeps Trading Economics. The dollar index, TTF and US ten-year rows are carried. The Straits Brief's tanker-mine and US Treasury tanker-purchase items are reported claims, not verified."; hit+=1
assert hit==2,hit

d['so_what']={"line":"Aluminium's December prompt expired with the squeeze partly back - on Wednesday 16 December cash jumped $155 to $2,925 and the backwardation rebuilt to $234.50 despite the LME's halved limits - while three-month bounced only $21.50 to $2,690.50 off its 2026 low and LME stock rose for a second day.",
 "points":[
 "WHAT MOVED: the board rolled to Wednesday 16-December. Three-month rose $21.50 to $2,690.50 (YTD about -10.6%) after Tuesday's $2,669.00 low; cash rose $155.00 to $2,925.00, so the backwardation (cash above three-month) widened to $234.50 from $101.00 - spread and forward moved in the SAME direction. Visible LME stock rose 3,125 t to 218,400 t. Copper, zinc and lead also rose.",
 "WHY: expiry-day positioning in the December prompt rebuilt the cash premium even under the LME's Notice 26/298 caps, while the forward stays pinned near its low by returning supply and 2027 surplus forecasts; after the official, Trading Economics' CFD slipped back to about $2,634.",
 "48H DEVELOPMENTS: Hormuz still effectively closed (one transit on 13-December vs about 85/day pre-crisis), with an uncorroborated Iranian claim of a tanker mine strike; Brent rose to $87.44 (+1.47%). New Zealand cleared the power deal that lets Tiwai Point restart its fourth potline in October 2027 (about 360,000 t/y). Q1-2027 Japanese premium offers of $195-220/t remain unsettled.",
 "WHAT TO WATCH: whether January-prompt spreads stay elevated; a three-month settle below $2,633 points to about $2,600, a settle back above $2,850 would signal a false break; Friday's weekly close versus $2,750."]}

d['feed']=([
 {"when":"Wed 16-Dec","impact":"Mixed","text":"16-DECEMBER OFFICIAL (December-prompt expiry): three-month $2,690.50 (+$21.50); cash $2,925.00 (+$155.00); backwardation rebuilt to $234.50 from $101.00; stock +3,125 t to 218,400 t."},
 {"when":"Wed 16-Dec","impact":"Bearish","text":"Trading Economics aluminium CFD about $2,634 (-2.09%) after the official - a reference only."},
 {"when":"Thu 17-Dec","impact":"Bullish (logistics)","text":"Hormuz still effectively closed; Iranian claim of a tanker mine strike east of the strait uncorroborated (Straits Daily Brief). Brent $87.44 (+1.47%, Trading Economics)."},
]+d['feed'])[:12]
d['news']=[
 {"theme":"LME","horizon":"Immediate","impact":"Mixed","url":W,
  "headline":f"LME ALUMINIUM PROMPT PREMIUM REBUILDS ON EXPIRY DAY. The Wednesday 16-December official - the December-prompt expiry - put cash at $2,925.00 (+$155.00) and three-month at $2,690.50 (+$21.50, off Tuesday's $2,669.00 2026 low), widening the backwardation to $234.50 from $101.00 despite the LME's halved backwardation cap; visible stock rose 3,125 t to 218,400 t, a second straight inflow. Copper, zinc and lead rose on three-month. November's official means were cash ${nov_c:,.2f} and three-month ${nov_m:,.2f}."},
 {"theme":"Supply","horizon":"6-12 months","impact":"Bearish","url":ODT,
  "headline":"TIWAI POINT FOURTH POTLINE CLEARED TO RESTART IN OCTOBER 2027 (Otago Daily Times, 14-December): New Zealand's Electricity Authority approved on 08-December the 3.5-year, 50 MW power agreement between New Zealand Aluminium Smelter and Contact Energy starting 01-October-2027; the potline, closed since 2020, is due to restart then, returning the smelter to about 360,000 t/y."},
 {"theme":"Energy","horizon":"Immediate","impact":"Bullish (cost)","url":TEB,
  "headline":"BRENT RISES TO $87.44 ON GULF TANKER ATTACKS (Trading Economics, 17-December): escalating attacks on tankers in the Persian Gulf kept supply fears alive even as Gulf exports nearly recovered to pre-war levels; OPEC's top official rejected 2027 surplus forecasts and US crude stocks fell 2.074 million barrels."},
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish (logistics)","url":STR,
  "headline":"HORMUZ STILL EFFECTIVELY CLOSED (Straits Daily Brief, 17-December): IMF PortWatch recorded one transit on 13-December against about 85 a day pre-crisis; 65 AIS-visible vessels holding; Iran's navy claims a tanker struck a mine east of the strait (uncorroborated by any maritime authority); Bloomberg via Newsquawk reports US Treasury talks with at least five companies about buying sanctioned tankers to boost flows through the strait."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

d['sources'][:0]=[
 ["Westmetall - LME official prices and stocks, 16-Dec-2026 session (EN and DE overviews agree; English aluminium per-metal table newest row 16-Dec; MTLE 1.07070), fetched 17-Dec",W],
 ["Otago Daily Times - Tiwai Point power deal approved, fourth potline to restart October 2027, 14-Dec",ODT],
 ["Trading Economics - Brent crude, 17-Dec",TEB],
 ["Trading Economics - aluminium CFD reference, 16-Dec",TEA],
 ["Straits Daily Brief - Hormuz status, 17-Dec",STR]]
for p in d['producer_status']: p['asof']=RD

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-12-15',2770.0,2669.0,215275]
ph['rows'][-1]=['2026-12-16',cash,m3,stk]; ph['updated']=RD   # same week w/c 14-Dec: replace
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok',tl,resid,round(share,1),ALR,mh['al'][-1],mh['zn'][-1],mh['pb'][-1])
