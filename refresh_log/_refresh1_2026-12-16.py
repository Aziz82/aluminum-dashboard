# Daily data refresh - 2026-12-16 (WEDNESDAY ~05:45 UTC). Westmetall EN + DE overviews (cache-busted) BOTH show TUESDAY 15-Dec session;
# EN Al per-metal table newest row 15-Dec (2,770.00 / 2,669.00 / 215,275), 14-Dec row matches stored. MTLE 1.07340. Board ROLLED ONE SESSION.
# Same week (w/c 14-Dec) -> price_history current-week row REPLACED. Spread and 3M moved in the SAME direction (both down).
import json,re
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-12-16'; assert d['report_date']=='2026-12-15'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"; WD="https://www.westmetall.com/de/markdaten.php"
SMMN="https://news.metal.com/newscontent/IYC33RQXEWUSDYU5QMYXHALSDJOPAGXV2C2C7LY-lme-cuts-aluminum-premium-backwardation-cap-and-fee-rate-by-50-effective-december-15"
FINS="https://finscans.com/news/2026/12/15/lme-cuts-tom-next-backwardation-to-05-as-aluminium-supply"
KED="https://in.investing.com/news/commodities-news/aluminium-falls-on-middle-east-supply-recovery-and-rising-indonesian-production-5757488"
SMMM="https://news.metal.com/newscontent/FMS7JIFASYXIL4IDD5EWXHEAZK5OHASHGFLKDAQ-aluminum-prices-broke-below-the-20000-level-with-the-center-shifting-lower-under-pressure-from-expected-easing-smm-aluminum-morning-meeting-summary"
STR="https://straits.live/briefs/2026-12-16"
def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==3071.0 and B['LME 3-month']['cur']==2714.5
nov_c,nov_m,nov_s,nov_sp=B['LME Cash settlement']['avg'],B['LME 3-month']['avg'],B['LME warehouse stock (t)']['avg'],B['Cash-to-3M spread']['avg']
NAV={m['name']:m['avg'] for m in d['metals_detail']}
pc,pm,ps=3071.0,2714.5,208675
cash,m3,stk=2770.0,2669.0,215275
spr=cash-m3; psp=pc-pm; assert spr==101.0 and psp==356.5 and ps+6600==stk
ytd=(m3/3010.5-1)*100; dpct=(m3/pm-1)*100
CU=(11510.5,11580.0,338250); NI=(14830.0,15050.0,276480); ZN=(3401.0,3395.0,146600); PB=(1835.0,1869.0,233225)
CU0=(11696.0,11758.0,334325); NI0=(14940.0,15150.0,281328); ZN0=(3421.5,3413.0,147500); PB0=(1850.0,1880.0,234000)
R=d['metals_series']['rows']; assert d['metals_series']['asof']=='2026-12-14'
for k,c0 in (('CU',CU0),('NI',NI0),('ZN',ZN0),('PB',PB0)): assert R[k][-1]==c0[0],k
ZN10=R['ZN'][-10:]; PB10=R['PB'][-10:]   # Dec 01..14 (10 sessions)

VER=("COMPILED WEDNESDAY 16-DECEMBER-2026 (ABOUT 05:45 UTC). THE BOARD IS THE TUESDAY 15-DECEMBER-2026 LME OFFICIAL - THE LATEST PUBLISHED SESSION; Wednesday's official prints at 13:20 London. It ROLLED ONE SESSION (the Monday 14-December official is the PREVIOUS column). "
 "COMPLETENESS CHECKS: (1) the cache-busted Westmetall ENGLISH and GERMAN overviews BOTH show the full 15-December session for all metals with stocks, stock changes and FX (EUR/USD MTLE 1.07340) and agree figure-for-figure; (2) the cache-busted English aluminium per-metal table shows 15-December as its newest row and its 14-, 11- and 10-December rows match the stored series; (3) aluminium stock reconciles (+6,600 t). "
 "The whole board sits on ONE UNIFORM SESSION (15-December). AVERAGE COLUMNS remain the completed NOVEMBER-2026 official means (21 sessions) - the prior-month average.")
ALT=(f" TUESDAY 15-DECEMBER (the board): CASH SETTLED $2,770.00, DOWN $301.00 FROM MONDAY'S $3,071.00 - the largest one-session cash fall in the stored series; THREE-MONTH SETTLED $2,669.00, DOWN $45.50 OR {dpct:.2f}% - a NEW 2026 LOW, $31.00 BELOW the 2,700 wave target and $36.00 above the 2,633 next target, and $341.50 below the first-published 2026 three-month official of $3,010.50 (year to date {ytd:+.2f}%). "
 "THE BACKWARDATION COLLAPSED $255.50 TO $101.00 on the first session under the LME's Notice 26/298 (lending premium, backwardation cap and deferred-delivery fee rate all halved, effective 15-December; tom-next backwardation cap cut to 0.5% from 1%). Spread and flat price moved in the SAME direction (both down) this session. "
 "VISIBLE LME STOCK ROSE 6,600 t TO 215,275 t - the first sizeable inflow in weeks, ending the run of series lows.")
d['kpi_cards']=[
 {"label":"LME CASH ($/t)","value":"2,770.0","pos":False,"delta":VER+ALT+f" November's official cash mean was ${nov_c:,.2f}; cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it."},
 {"label":"LME 3-MONTH ($/t)","value":"2,669.0","pos":False,"delta":VER+ALT+" ELLIOTT: the settle extends wave (v) of C through the first target of 2,700; the next is 2,633 (weekly 78.6% zone), then about 2,600. The throw-over alternate (needing a settle back above 2,850) weakens further. Above 3,097.50 negates the count; daily invalidation of the bearish count remains 3,289. The WEEKLY trigger (a weekly close below 2,750) is in play for Friday 18-December."},
 {"label":"CASH-TO-3M SPREAD ($/t)","value":"+101.0","pos":True,"delta":VER+" CONVENTION: CASH ABOVE THREE-MONTH IS BACKWARDATION; CASH BELOW THREE-MONTH IS CONTANGO. Cash $2,770.00 against three-month $2,669.00 is a $101.00 BACKWARDATION, down $255.50 from $356.50 on 14-December. Cash FELL $301.00 and three-month FELL $45.50, so the spread narrowed alongside a falling forward - the SAME direction this session - as the halved LME backwardation cap and lending premiums (Notice 26/298, effective 15-December; SMM) took hold one day before the 16-December December-prompt expiry. A forty-fourth straight backwardation; a contango beyond $24.50 would reverse the structural signal. The completed November mean spread was a "+f"${nov_sp:,.2f} backwardation."},
 {"label":"LME STOCK (t)","value":"215,275","pos":True,"delta":VER+f" VISIBLE LME ALUMINIUM STOCK ROSE 6,600 t TO 215,275 t ON 15-DECEMBER - the first sizeable inflow in weeks, up from the 208,675 t series low. November's mean stock was {nov_s:,} tonnes; the level is {nov_s-stk:,} t below it."},
]
d['benchmark']=[
 {"name":"LME Cash settlement","cur":cash,"prev":pc,"avg":nov_c,"note":VER+ALT+f" AVERAGE COLUMN = the completed NOVEMBER-2026 official cash mean of ${nov_c:,.2f}; cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it. PREVIOUS COLUMN = the 14-December official."},
 {"name":"LME 3-month","cur":m3,"prev":pm,"avg":nov_m,"note":VER+f" THREE-MONTH SETTLED $2,669.00, DOWN $45.50 FROM THE 14-DECEMBER $2,714.50 - a new 2026 low, through the 2,700 wave target; $341.50 below the 02-January three-month official (year-to-date {ytd:+.2f}%). AVERAGE COLUMN = the completed NOVEMBER-2026 official three-month mean of ${nov_m:,.2f}; three-month sits ${abs(nov_m-m3):,.2f} below it."},
 {"name":"LME warehouse stock (t)","cur":stk,"prev":ps,"avg":nov_s,"note":VER+f" STOCK UP 6,600 t TO 215,275 t on 15-December - the first sizeable inflow in weeks, off the 208,675 t series low. AVERAGE COLUMN = the November-2026 mean of {nov_s:,} tonnes; level {nov_s-stk:,} tonnes below it."},
 {"name":"Cash-to-3M spread","cur":spr,"prev":psp,"avg":nov_sp,"note":VER+f" A $101.00 BACKWARDATION, DOWN $255.50 FROM $356.50 ON 14-DECEMBER. CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. AVERAGE COLUMN = the November-2026 mean spread of ${nov_sp:,.2f}. On 15-December cash fell $301.00 and three-month fell $45.50 - spread and forward moved in the SAME direction. REVERSAL CONDITION (a BACKWARDATION BEYOND $15.00 on a settled official): held every session since 30-October - latest $218.00, $356.50 and $101.00."},
 {"name":"EUR/USD LME fixing","cur":1.0734,"prev":1.0758,"avg":1.1465,"note":VER+" THE LME EURO FIXING WAS 1.07340 ON 15-DECEMBER (14-December 1.07580) - a slightly firmer dollar. PREVIOUS COLUMN = the 14-December fixing. AVERAGE CAVEAT: this cell still carries the AUGUST-2026 mean (1.1465) because a full later-month fixing series was not available from the public source; it is labelled rather than estimated."},
]
d['outlook']['forward_path']=[
 {"tenor":"Cash (15-Dec official)","price":"2,770.0","basis":"THE TUESDAY 15-DECEMBER-2026 OFFICIAL CASH SETTLEMENT OF $2,770.00, DOWN $301.00 (14-December $3,071.00). Next print Wednesday 16-December 13:20 London, the December-prompt expiry day."},
 {"tenor":"3-month (15-Dec official)","price":"2,669.0","basis":"THE 15-DECEMBER-2026 OFFICIAL THREE-MONTH OF $2,669.00, DOWN $45.50 - a new 2026 low, through the 2,700 wave target; next 2,633."},
 {"tenor":"Cash-to-3M structure","price":"+101.0 (BACKWARDATION)","basis":"A $101.00 BACKWARDATION, collapsed from $356.50 on the first session under the LME's halved backwardation cap and lending premiums (Notice 26/298); cash and three-month both down - same direction."},
 {"tenor":"Visible LME stock","price":"215,275 t","basis":f"UP 6,600 t on 15-December, off the 208,675 t series low; November mean {nov_s:,} t."},
]
d['outlook']['curve_note']=("THE PROMPT SQUEEZE BROKE ON THE FIRST SESSION UNDER THE LME'S HALVED LIMITS. On the 15-December official cash $2,770.00 sits $101.00 ABOVE three-month $2,669.00, a BACKWARDATION collapsed from $356.50 on 14-December, as LME Notice 26/298 (dated 14-December, effective 15-December; SMM) halved the aluminium lending premium level, the deferred-delivery backwardation cap and its fee rate, and the tom-next backwardation cap fell to 0.5% from 1% (FinScans citing ING via FXStreet). "
 "CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. Recent sequence: $268.00, $218.00, $356.50 and now $101.00. "
 f"READ: cash fell $301 and the forward fell $45.50 to a new 2026 low - SPREAD AND FLAT PRICE MOVED IN THE SAME DIRECTION - with visible stock up 6,600 t, the first sizeable inflow in weeks. ING still expects near-term tightness but a 2027 surplus. The December prompt expires 16-December. The completed November mean spread was ${nov_sp:,.2f}; a contango beyond $24.50 would be the bearish structural confirmation.")
assert d['chart_price_axis']==[2600,3450] and d['chart_stock_axis']==[180000,255000]
d['chart_price_axis']=[2500,3450]   # re-bracketed: three-month 2,669 was within $69 of the old 2,600 floor
ls=d['lme_series']; assert ls[-1][0]=='14-Dec' and len(ls)==15
d['lme_series']=ls[1:]+[["15-Dec",cash,m3,stk]]
assert all(180000<r[3]<255000 and 2500<r[1]<3450 and 2500<r[2]<3450 for r in d['lme_series'])
d['metals_board']=[
 {"name":"Aluminium","price":m3,"day":round(dpct,2),"ytd":round(ytd,2)},
 {"name":"Copper","price":CU[1],"day":round((CU[1]/CU0[1]-1)*100,2),"ytd":round((CU[1]/12511-1)*100,2)},
 {"name":"Nickel","price":NI[1],"day":round((NI[1]/NI0[1]-1)*100,2),"ytd":round((NI[1]/16915-1)*100,2)},
 {"name":"Zinc","price":ZN[1],"day":round((ZN[1]/ZN0[1]-1)*100,2),"ytd":round((ZN[1]/3130.5-1)*100,2)},
 {"name":"Lead","price":PB[1],"day":round((PB[1]/PB0[1]-1)*100,2),"ytd":round((PB[1]/2008-1)*100,2)}]
mh=d['metals_history']; assert mh['labels'][-1]=='now'
mh['al'][-1]=round(mh['al'][-1]*m3/pm,1); mh['cu'][-1]=round(mh['cu'][-1]*CU[1]/CU0[1],1); mh['ni'][-1]=round(mh['ni'][-1]*NI[1]/NI0[1],1)
mh['zn'][-1]=round(mh['zn'][-1]*((sum(ZN10)+ZN[0])/11)/(sum(ZN10)/10),1); mh['pb'][-1]=round(mh['pb'][-1]*((sum(PB10)+PB[0])/11)/(sum(PB10)/10),1)
ms=d['metals_series']
for k,c in (('CU',CU),('NI',NI),('ZN',ZN),('PB',PB)): R[k]=R[k][1:]+[c[0]]; assert len(R[k])==15
ms['asof']='2026-12-15'
ms['basis']=("Last fifteen PUBLISHED LME official cash sessions per metal, ending TUESDAY 15-DECEMBER-2026 (the latest published session). THE WINDOW ROLLED ONE SESSION on the 16-December run: 24-November dropped and 15-December appended, so the window is 25-November to 15-December. The 15-December points were read from the cache-busted Westmetall English and German overviews (identical full sessions with stocks and FX).")
ms['src']=["Westmetall - LME official cash settlements, English and German overviews (15-December-2026 session)",W]
AVGNOTE=" AVERAGE COLUMN: the completed NOVEMBER-2026 mean of official cash (21 sessions) - the prior-month average for December."
def chg(a,b): return "unchanged" if a==b else f"{'up' if a>b else 'down'} ${abs(a-b):,.2f} or {abs(a/b-1)*100:.2f}%"
MD=[
 ("Copper",CU,CU0," STRUCTURE: a $69.50 CONTANGO (14-December a $62.00 contango). Stock rose 3,925 t to 338,250 t. Press reports major Chinese smelters proposing output cuts of at least 10% of design capacity on scarce concentrate (Recyclaro, 15-December)."),
 ("Nickel",NI,NI0," STRUCTURE: CONTANGO $220.00 (14-December $210.00). Stock fell 4,848 t to 276,480 t."),
 ("Zinc",ZN,ZN0," STRUCTURE: a $6.00 BACKWARDATION (14-December an $8.50 backwardation). Stock fell 900 t to 146,600 t."),
 ("Lead",PB,PB0," STRUCTURE: CONTANGO $34.00 (14-December $30.00). Stock fell 775 t to 233,225 t."),
]
CROSS=(f" CROSS-METAL 15-DECEMBER: weaker again across the board on three-month - aluminium {dpct:+.2f}%, copper {(CU[1]/CU0[1]-1)*100:+.2f}%, nickel {(NI[1]/NI0[1]-1)*100:+.2f}%, zinc {(ZN[1]/ZN0[1]-1)*100:+.2f}% and lead {(PB[1]/PB0[1]-1)*100:+.2f}%; the LME euro fixing eased to 1.0734 (from 1.0758).")
d['metals_detail']=[{"name":n,"cash":c[0],"m3":c[1],"avg":NAV[n],"src":VER+AVGNOTE+f" {n.upper()} 15-DECEMBER: cash ${c[0]:,.2f}, {chg(c[0],c0[0])} from 14-December; three-month ${c[1]:,.2f}, {chg(c[1],c0[1])}."+txt+f" November cash mean ${NAV[n]:,.2f}; cash sits ${abs(c[0]-NAV[n]):,.2f} "+("above" if c[0]>NAV[n] else "below")+" it."+CROSS,"src_url":W} for (n,c,c0,txt) in MD]

for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1][0]=='14-Dec' and i['hist'][0][0]=='24-Nov'
        i['hist']=i['hist'][1:]+[["15-Dec",CU[0]]]; assert [v for _,v in i['hist']]==R['CU']
        i['val']="~11,580.00 (3M); 11,510.50 (cash) $/t"; i['ratio']="~11,510.50 $/t cash vs LME 3M 11,580.00 $/t"; i['trend']='down'
        i['src']=("LME official cash settlement, rolled ONE SESSION to the TUESDAY 15-DECEMBER-2026 session at $11,510.50 (14-December $11,696.00). 24-November dropped and 15-December appended, so the series is the last fifteen published official cash sessions, 25-November to 15-December - the same window as the LME Board sparklines. Official settlement only, from Westmetall. "
                  f"Copper structure for context: a $69.50 contango on 15-December; stock 338,250 t; November official cash mean ${NAV['Copper']:,.2f}.")
d['inputs_summary']=("UPDATE 16-DECEMBER: Copper rolled one session to the Tuesday 15-December LME official cash of $11,510.50 (window 25-November to 15-December). No new carbon, fluoride, silicon or magnesium mark was located (gaps stay gaps). "+d['inputs_summary'])

tl=0.5*cash; resid=2403-tl; share=tl/2403*100
ALR=f"{404/m3*100:.2f}%"
REPL=[
 ("COMPILED TUESDAY 15-DECEMBER-2026, RE-RUN (LME BOARD ROLLED TO THE MONDAY 14-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS).",
  "COMPILED WEDNESDAY 16-DECEMBER-2026 (LME BOARD ROLLED TO THE TUESDAY 15-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)."),
 ("0.50 times the 14-December official cash of $3,071.00, or $1,535.50, UP $48.00 against the 11-December figure used previously",f"0.50 times the 15-December official cash of $2,770.00, or ${tl:,.2f}, DOWN ${1535.5-tl:,.2f} against the 14-December figure used previously"),
 ("residual market leg of $867.50, so 63.9%",f"residual market leg of ${resid:,.2f}, so {share:.1f}%"),
 ("against the 14-December aluminium three-month of $2,714.50 is 14.88%",f"against the 15-December aluminium three-month of $2,669.00 is {ALR}"),
 ("the tariff leg of the US Midwest duty-paid premium is $1,535.50 on 14-December cash, 63.9% of",f"the tariff leg of the US Midwest duty-paid premium is ${tl:,.2f} on 15-December cash, {share:.1f}% of"),
 ("three-month at $2,757.00 and cash at $2,975.00 on 11-December;","three-month at $2,669.00 and cash at $2,770.00 on 15-December;"),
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
a0=c2.find("FIRST, THE PROMPT SQUEEZE RE-INTENSIFIED"); a1=c2.find("SECOND,",a0); assert a0>=0 and a1>a0
c2=c2[:a0]+"FIRST, THE PROMPT SQUEEZE BROKE AND THE FORWARD FELL AGAIN: on 15-December cash settled $2,770.00 (-$301.00) and three-month $2,669.00 (-$45.50, a 2026 low through the 2,700 target), collapsing the backwardation to $101.00 from $356.50 on the first session under LME Notice 26/298, which halved the lending premium, backwardation cap and deferred-delivery fee (SMM). Visible LME stock rose 6,600 t to 215,275 t, the first sizeable inflow in weeks; the December prompt expires 16-December. "+c2[a1:]
d['commercial']=c2

d['lme_commentary']=("THE SQUEEZE BREAKS, THE FORWARD KEEPS FALLING. Tuesday 15-December: cash $2,770.00 (-$301.00), three-month $2,669.00 (-$45.50, a new 2026 low, $31.00 through the 2,700 target); backwardation $101.00 (from $356.50) - spread and flat price moved in the SAME direction; visible stock 215,275 t (+6,600 t), the first sizeable inflow in weeks. "
 "The LME's Notice 26/298 (14-December, effective 15-December; SMM) halved the aluminium lending premium level, the backwardation cap and the deferred-delivery fee rate, and the tom-next backwardation cap fell to 0.5% from 1% (FinScans citing ING). The December prompt expires 16-December. Base metals fell again on three-month (copper -1.51%, nickel -0.66%, zinc -0.53%, lead -0.59%) and the LME euro fixing eased to 1.0734. SHFE aluminium broke below RMB 20,000 last week, an 8.3% weekly fall - its largest in over four years (SMM). "
 f"Average columns are the completed November means (cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}); three-month sits ${nov_m-m3:,.2f} below its November average. Alumina near $404/t puts the alumina-to-metal ratio near {ALR}.")
d['net_read']=("NET: BEARISH ON THE FORWARD; THE PROMPT SQUEEZE HAS BROKEN. Against: three-month at $2,669.00, a fresh 2026 low and $341.50 below the 2026 starting official; the backwardation cut to $101.00 under halved LME limits; a 6,600 t stock inflow; SHFE's largest weekly fall in over four years with record open interest (Kedia via Investing.com); 2027 balance forecasts leaning to surplus (SMM ~2 Mt, ING ~0.6 Mt, S&P 0.27 Mt); Indonesian and Gulf supply returning; Q1 MJP offers of $195-220/t unsettled. "
 "Supportive: a still-positive $101 backwardation, visible stock near series lows and overwhelmingly Russian-origin, alumina above $400/t, high European power costs, and Hormuz still closed with fresh tanker strikes reported 14-15 December.")
d['bottom_line']=("BOTTOM LINE: the board rolled to Tuesday 15-December - cash $2,770.00 (-$301.00), three-month $2,669.00 (-$45.50, a new 2026 low through the 2,700 target), the backwardation collapsed to $101.00 under the LME's halved limits, and stock rose 6,600 t to 215,275 t. "
 "Weights held at 10% bull / 25% base / 65% bear: wave (v) of C is extending as the base case expected, with 2,633 next. A settled close back above 2,850 would mark a throw-over; above 3,097.50 negates the count. Watch today's December-prompt expiry, Friday's weekly close versus 2,750, and the Q1-2027 MJP settlement (offers $195-220/t).")

NEW="HELD 16-DECEMBER (ON THE 15-DECEMBER OFFICIAL) AT 10/25/65: three-month settled $2,669.00 (-$45.50), through the 2,700 target - consistent with the bear-leaning weights, which already price this path; no further shift until 2,633 or a settled reversal above 2,850. Cash fell $301 as the squeeze broke under the LME's halved limits - a prompt effect. "
for s in d['outlook']['scenarios']:
    assert s['drivers'].startswith("HELD 15-DECEMBER (RE-RUN"); s['drivers']=NEW+s['drivers']
for k in ('bull','base','bear'): d['outlook']['scenario_paths'][k][0]=m3

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('THE CONTANGO RISK'):
        r['risk']+=" UPDATE 16-DECEMBER: the 15-December official backwardation COLLAPSED to $101.00 from $356.50 on the first session under the LME's halved backwardation cap and lending premiums (Notice 26/298) - still $125.50 from a $24.50 contango. Trend held at DOWN; the post-expiry rolls are the test."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('THE STOCK DRAWDOWN'):
        r['risk']+=" UPDATE 16-DECEMBER: stock ROSE 6,600 t to 215,275 t on 15-December - the first sizeable inflow in weeks, off the 208,675 t series low. One inflow does not reverse the drawdown, but it ends the run of lows. Trend cut from UP to FLAT."; r['trend']='flat'; hit+=1
assert hit==2,hit
hc=0
for cat in d['outlook']['catalysts']:
    if cat['date']=='Daily, from Tue 15-Dec':
        hc+=1; cat['date']='Daily, from Wed 16-Dec'
        cat['event']=("TUESDAY 15-DECEMBER OFFICIAL: cash $2,770.00 (-$301.00); three-month $2,669.00 (-$45.50, a new 2026 low, through the 2,700 target); backwardation $101.00 (collapsed from $356.50; same direction as the forward); stock 215,275 t (+6,600 t). NEXT: Wednesday 16-December official (13:20 London, December-prompt expiry day) - a settle below 2,633 points to about 2,600; a settle back above 2,850 would signal a throw-over; above 3,097.50 negates the count; invalidation 3,289. Friday 18-December weekly close versus the 2,750 weekly trigger.")
    elif cat['date']=='Wed 16-Dec' and cat['event'].startswith('LME DECEMBER ALUMINIUM PROMPT EXPIRES'):
        hc+=1
        cat['event']=("LME DECEMBER ALUMINIUM PROMPT EXPIRES TODAY. The squeeze broke on the eve of expiry: the 15-December official backwardation collapsed to $101.00 from $356.50 as LME Notice 26/298 (14-December, effective 15-December; SMM) halved the lending premium level, the backwardation cap and the deferred-delivery fee rate, and the tom-next backwardation cap fell to 0.5% from 1% (FinScans citing ING). Watch whether the January prompt rebuilds a premium.")
assert hc==2,hc
d['outlook']['ai_analysis'].insert(0,"WEDNESDAY 16-DECEMBER ON THE TUESDAY 15-DECEMBER OFFICIAL: the prompt squeeze broke - cash fell $301.00 to $2,770.00 and the backwardation collapsed to $101.00 from $356.50 on the first session under the LME's halved backwardation cap and lending premiums (Notice 26/298) - while three-month fell $45.50 to $2,669.00, a fresh 2026 low through the 2,700 wave target. Visible stock rose 6,600 t, the first sizeable inflow in weeks. All base metals fell on three-month. Wave (v) of C is extending toward 2,633; weights held at 10/25/65.")

st=d['ew']['short_term']; nx=st['now_x']
st['proj']={'bull':[[nx,m3],[0.99997,2850],[1.0,2994.5]],'base':[[nx,m3],[0.99997,2633],[1.0,2600]],'bear':[[nx,m3],[0.99997,2600],[1.0,2500]]}
st['fwd_pivots'][0]['w']=("UPDATED 16-DECEMBER: three-month settled 2,669.00 on 15-December (-45.50), through the 2,700 first target - wave (v) of C is extending as the base case required, and the throw-over alternate weakens further. Cardinal rules intact - wave (ii) at 3,289 below the 3,374 origin, wave (iii) ($294.50) longer than wave (i) ($191), wave (iv) at 3,097.50 clear of the 3,183 wave (i) low. Next targets 2,633 then about 2,600. A settled close back above 2,850 would still mark the extension as a throw-over; above 3,097.50 negates this count.")
lt=d['ew']['long_term']
lt['proj']={'bull':[[lt['now_x'],m3],[0.78,3150],[0.9,3350],[1.0,3500]],'base':[[lt['now_x'],m3],[0.78,2850],[0.9,2950],[1.0,3050]],'bear':[[lt['now_x'],m3],[0.8,2600],[1.0,2500]]}
EWP=("REVIEWED 16-DECEMBER ON THE 15-DECEMBER OFFICIAL: three-month settled 2,669.00 (-45.50), a third straight settle below the 2,760 low and through the 2,700 first target, so the base case is CONFIRMED, not re-labelled: wave (v) of C is extending. BASE CASE (about 75%, from 70%): wave (v) completes in the 2,633-2,600 zone (the weekly 78.6% area). ALTERNATE (about 25%): the move is a throw-over that ends near current levels, needing a settled close back above 2,850. "
 "INVALIDATION: of the count, a settled close above 3,097.50; of the bearish C-wave count, 3,289. Cash's $301 collapse as the expiry squeeze broke does not alter the three-month count. Confidence moderate. ")
EWL=("REVIEWED 16-DECEMBER: the week w/c 14-December is trading with three-month at 2,669.00, below the 2,750 weekly trigger intraweek; the trigger is judged on Friday's close (18-December). The base case (now about 50%, from 55%) reads the correction of the 2,300-3,855 advance as completing in the 2,700-2,850 zone; the alternate toward the 78.6% retracement near 2,633 rises to about 50%. A weekly close below 2,750 makes the alternate preferred; above 2,994.50 favours a completed correction; the base case loses preference only on a weekly close above 3,110. Confidence moderate-to-low. ")
for k,pfx,anchor in (('short_term',EWP,'REVIEWED 15-DECEMBER (RE-RUN) ON'),('long_term',EWL,'REVIEWED 15-DECEMBER (RE-RUN):')):
    w=d['ew'][k]['writeup']; i0=w.index(anchor); d['ew'][k]['writeup']=pfx+w[i0:]
d['ew']['updated']=RD

M={m['name']:m for m in d['macro']}
M['EUR/USD'].update(value='1.07340',day="LME fixing on 15-December, down from 1.07580 on 14-December",note="REFRESHED 16-DECEMBER to the 15-December LME fixing via Westmetall, the same session as the LME board.")

# replace 'notice not located' statements now that SMM published Notice 26/298
NN=[("(LME notice not located)","(LME Notice 26/298, per SMM)"),("LME notice not located","LME Notice 26/298, per SMM, located 16-December"),("The LME notice itself was not located by this run.","SMM (16-December run) confirms it as LME Notice 26/298, effective 15-December.")]
def g(s):
    for a,b in NN: s=s.replace(a,b)
    return s
for k in ('lme_commentary','outlook','news','caveats','commercial','net_read'):
    d[k]=walk(d[k],g)

C=d['caveats']
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE TUESDAY 15-DECEMBER-2026 LME OFFICIAL, the latest published session at about 05:45 UTC on 16-December. Wednesday's official prints at 13:20 London. Nothing was estimated or taken intraday; 14-December forms the previous column. "
 "Reference marks seen in the press (Trading Economics CFD about $2,657 on 15-December; the LME page's day-delayed three-month closing price $2,693) are not officials and are not used in the board.")
C[1]=("SOURCE CHECK (16-DECEMBER): the cache-busted Westmetall ENGLISH and GERMAN overviews both show the full 15-December session and agree figure-for-figure (aluminium 2,770.00/2,669.00/215,275 (+6,600); copper 11,510.50/11,580.00/338,250; nickel 14,830.00/15,050.00/276,480; zinc 3,401.00/3,395.00/146,600; lead 1,835.00/1,869.00/233,225; tin 40,250.00/40,225.00/3,200; EUR/USD MTLE 1.07340). The English aluminium per-metal table shows 15-December as its newest row. The copper, nickel, zinc and lead per-metal tables were not re-fetched; both overviews carry their full session with stock changes.")
C[2]=("COMPENSATING CHECKS: the aluminium per-metal table's 14-, 11- and 10-December rows match the stored series; aluminium's 15-December stock change (+6,600 t) reconciles with the stored 14-December stock; the EN and DE overviews agree with each other and with the English table.")
C[3]=("STOCK CHANGES 15-December: aluminium +6,600 to 215,275 (first sizeable inflow in weeks); copper +3,925 to 338,250; nickel -4,848 to 276,480; zinc -900 to 146,600; lead -775 to 233,225; tin -105 to 3,200.")
C[4]=(f"THE WHOLE BOARD SITS ON ONE UNIFORM SESSION (15-December) AND NO INTRADAY OR UNOFFICIAL MARK IS USED IN IT. LME AVERAGE COLUMNS are the completed NOVEMBER-2026 official means - aluminium cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}, stock {nov_s:,} t, spread ${nov_sp:,.2f}; copper ${NAV['Copper']:,.2f}, nickel ${NAV['Nickel']:,.2f}, zinc ${NAV['Zinc']:,.2f}, lead ${NAV['Lead']:,.2f}. The EUR/USD average cell still carries the August mean and is labelled as such. Zinc and lead in the history chart use the DECEMBER month-to-date cash average (eleven sessions, 01-15 December) as their latest point. "
 "The price chart axis was RE-BRACKETED this run to floor 2,500 / ceiling 3,450 because three-month 2,669.00 came within $69 of the old 2,600 floor; it brackets cash 2,770.00 and three-month 2,669.00. The stock chart axis floor of 180,000 t leaves 35,275 t headroom below visible stock; both are re-checked each run.")
C[5]="SPREAD CONVENTION, STATED EVERY RUN BECAUSE IT IS THE MOST MISREAD FIGURE ON THE PAGE: cash ABOVE three-month is BACKWARDATION; cash BELOW three-month is CONTANGO. Cash $2,770.00 against three-month $2,669.00 is therefore a $101.00 BACKWARDATION, down from $356.50 on 14-December. On 15-December the spread and three-month moved in the SAME direction (both down). The dashboard uses the settled officials only."
hit=0
for i,cv in enumerate(C):
    if cv.startswith("FETCH NOTE"):
        C[i]=("FETCH NOTE 16-DECEMBER: Westmetall EN and DE overviews and the English aluminium per-metal table, the Straits Daily Brief (16-December), SMM and FinScans pages were fetched directly; no fetch was blocked. LME, SHFE and supply items not on the authorised list were found via WebSearch and fetched from the returned URLs. Copper 15-December point appended to inputs[].hist; no other input mark appended (none newly published)."); hit+=1
assert hit==1

d['so_what']={"line":"Aluminium's December squeeze broke on Tuesday 15 December - cash plunged $301 to $2,770 and the backwardation collapsed to $101 from $356.50 under the LME's newly halved limits - while three-month fell another $45.50 to a fresh 2026 low of $2,669, through the $2,700 target, and LME stock rose 6,600 t.",
 "points":[
 "WHAT MOVED: the board rolled to Tuesday 15-December. Three-month fell $45.50 to $2,669.00 (YTD about -11.3%); cash fell $301.00 to $2,770.00, so the backwardation (cash above three-month) narrowed to $101.00 from $356.50 - spread and forward moved in the SAME direction. Visible LME stock rose 6,600 t to 215,275 t, ending the run of series lows. Copper, nickel, zinc and lead also fell.",
 "WHY: LME Notice 26/298 halved the aluminium lending premium, the backwardation cap and the deferred-delivery fee from 15-December, and the tom-next cap fell to 0.5% from 1%, deflating the prompt squeeze a day before the December expiry. The forward keeps pricing returning supply (Indonesian exports up 31% in October, EGA's Al Taweelah alumina refinery back at full rate) and 2027 surplus forecasts; SHFE posted its biggest weekly fall in over four years.",
 "48H DEVELOPMENTS: Hormuz still effectively closed (one transit on 13-December vs about 85/day pre-crisis) with two Nakilat LNG carriers struck on 14- and 15-December; an Iranian claim that the strait could reopen within 48 hours is uncorroborated. Q1-2027 Japanese premium offers of $195-220/t remain unsettled.",
 "WHAT TO WATCH: today's December-prompt expiry and whether January rebuilds a premium; a three-month settle below $2,633 points to about $2,600, a settle back above $2,850 would signal a false break; Friday's weekly close versus $2,750."]}

d['feed']=([
 {"when":"Tue 15-Dec","impact":"Bearish","text":"15-DECEMBER OFFICIAL: three-month $2,669.00 (-$45.50, a 2026 low, through 2,700); cash $2,770.00 (-$301.00); backwardation collapsed to $101.00 from $356.50; stock +6,600 t to 215,275 t."},
 {"when":"Tue 15-Dec","impact":"Bearish (spread)","text":"LME Notice 26/298 in force: lending premium, backwardation cap and deferred-delivery fee halved; tom-next backwardation cap 0.5% from 1% (SMM; FinScans citing ING)."},
 {"when":"Wed 16-Dec","impact":"Bullish (logistics)","text":"Hormuz still effectively closed - one transit on 13-Dec; second Nakilat LNG carrier struck 15-Dec (Straits Daily Brief)."},
]+d['feed'])[:12]
d['news']=[
 {"theme":"LME","horizon":"Immediate","impact":"Bearish","url":W,
  "headline":f"LME ALUMINIUM SQUEEZE BREAKS AS FORWARD SINKS THROUGH $2,700. The Tuesday 15-December official put cash at $2,770.00 (-$301.00) and three-month at $2,669.00 (-$45.50, a fresh 2026 low), collapsing the backwardation to $101.00 from $356.50 one day before the 16-December December-prompt expiry; visible stock rose 6,600 t to 215,275 t, the first sizeable inflow in weeks. Copper, nickel, zinc and lead also fell on three-month. November's official means were cash ${nov_c:,.2f} and three-month ${nov_m:,.2f}."},
 {"theme":"LME market structure","horizon":"Immediate","impact":"Bearish (spread)","url":SMMN,
  "headline":"LME NOTICE 26/298 HALVES ALUMINIUM LENDING PREMIUM, BACKWARDATION CAP AND FEE (SMM, 15-December): the exchange's 14-December notice cut by 50% the premium level at which liquidity must be provided under the aluminium lending rules, the backwardation cap under the deferred-delivery mechanism and its fee rate, effective 15-December. FinScans (citing ING via FXStreet) reports the maximum tom-next backwardation cut to 0.5% from 1%; ING expects near-term tightness to persist but a return to surplus in 2027."},
 {"theme":"Supply","horizon":"0-3 months","impact":"Bearish","url":KED,
  "headline":"ALUMINIUM FALLS ON GULF RECOVERY AND INDONESIAN OUTPUT (Kedia Advisory via Investing.com, 15-December): EGA's Al Taweelah alumina refinery is back at full production; Indonesian October exports rose 31% to over 130,000 t; China's Jan-Oct output rose 3.5% to 38.85 Mt, on track for a record above 46 Mt; IAI October global output fell 1% y/y to 6.25 Mt; SHFE open interest hit a record 899,164 lots as prices reached a 28-month low."},
 {"theme":"China","horizon":"0-3 months","impact":"Bearish","url":SMMM,
  "headline":"SHFE ALUMINIUM BREAKS BELOW RMB 20,000 (SMM, 14-December): the most-traded contract closed at RMB 18,965/t (-2.07%), down 8.3% on the week - the largest weekly drop in over four years - on Fed-tightening expectations, restarts outside China and a deepening demand off-season; SMM expects weak consolidation with a lower price centre."},
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish (logistics)","url":STR,
  "headline":"HORMUZ STILL CLOSED AS LNG CARRIERS ARE STRUCK (Straits Daily Brief, 16-December): IMF PortWatch recorded one transit on 13-December against about 85 a day pre-crisis; 67 AIS-visible vessels holding; Nakilat carriers struck on 14- and 15-December; reports of an Iranian claim that the strait could reopen within 48 hours are uncorroborated."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

d['sources'][:0]=[
 ["Westmetall - LME official prices and stocks, 15-Dec-2026 session (EN and DE overviews agree; English aluminium per-metal table newest row 15-Dec; MTLE 1.07340), fetched 16-Dec",W],
 ["SMM - LME cuts aluminium lending premium, backwardation cap and fee rate by 50% (Notice 26/298, effective 15-Dec)",SMMN],
 ["FinScans (citing ING via FXStreet) - LME tom-next backwardation cap cut to 0.5%, 15-Dec",FINS],
 ["Kedia Advisory via Investing.com - aluminium falls on Middle East supply recovery and Indonesian production, 15-Dec",KED],
 ["SMM aluminium morning meeting - SHFE below RMB 20,000, 14-Dec",SMMM],
 ["Straits Daily Brief - Hormuz status, 16-Dec",STR]]
for p in d['producer_status']: p['asof']=RD

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-12-14',3071.0,2714.5,208675]
ph['rows'][-1]=['2026-12-15',cash,m3,stk]; ph['updated']=RD   # same week w/c 14-Dec: replace
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok',tl,resid,round(share,1),ALR,mh['al'][-1],mh['zn'][-1],mh['pb'][-1])
