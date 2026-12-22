# Daily data refresh - 2026-12-22 (TUESDAY ~05:35 UTC, before the ring). Westmetall EN + DE overviews (cache-busted) BOTH show MONDAY 21-Dec session (identical);
# EN Al per-metal table newest row 21-Dec (2,895.00 / 2,702.00 / 218,700), 18-/17-/16-/15-/14-/11-Dec rows match stored. MTLE 1.07100. Board ROLLED ONE SESSION.
# New week (w/c 21-Dec) -> price_history row APPENDED. Spread NARROWED (212.0 -> 193.0) while 3M FELL -> SAME direction (both down).
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-12-22'; assert d['report_date']=='2026-12-21'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"
STR="https://straits.live/briefs/2026-12-22"
TEA="https://tradingeconomics.com/commodity/aluminum"; TEB="https://tradingeconomics.com/commodity/brent-crude-oil"; TDX="https://tradingeconomics.com/united-states/currency"
EA="https://www.alcircle.com/news/european-aluminium-urges-lme-review-of-primary-aluminium-price-spreads-122438"
MJP="https://www.mining.com/web/marubeni-sees-japan-aluminum-premiums-at-100-250-in-2027/"
SMMC="https://www.metal.com/newscontent/XS4YNYPSHFGIUJTGVGLK5ZZQEWNWSHSYA5BAICQ-aluminum-futures-stable-central-china-production-curbs-tighten-premiums-drop-amid-weak-demand"
def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==2925.0 and B['LME 3-month']['cur']==2713.0
nov_c,nov_m,nov_s,nov_sp=B['LME Cash settlement']['avg'],B['LME 3-month']['avg'],B['LME warehouse stock (t)']['avg'],B['Cash-to-3M spread']['avg']
NAV={m['name']:m['avg'] for m in d['metals_detail']}
pc,pm,ps=2925.0,2713.0,218350
cash,m3,stk=2895.0,2702.0,218700
spr=cash-m3; psp=pc-pm; assert spr==193.0 and psp==212.0 and ps+350==stk
ytd=(m3/3010.5-1)*100; dpct=(m3/pm-1)*100
CU=(11961.0,12031.0,349525); NI=(14900.0,15090.0,265722); ZN=(3550.5,3541.0,144325); PB=(1851.5,1874.0,226750)
CU0=(11866.0,11920.0,345150); NI0=(14805.0,15010.0,271914); ZN0=(3536.5,3523.0,144700); PB0=(1847.0,1872.0,228825)
R=d['metals_series']['rows']; assert d['metals_series']['asof']=='2026-12-18'
for k,c0 in (('CU',CU0),('NI',NI0),('ZN',ZN0),('PB',PB0)): assert R[k][-1]==c0[0],k
ZN14=R['ZN'][-14:]; PB14=R['PB'][-14:]   # Dec 01..18 (14 sessions)
assert ZN14[0]==3707.0 and PB14[0]==1843.0

VER=("COMPILED TUESDAY 22-DECEMBER-2026 (ABOUT 05:35 UTC, BEFORE THE LONDON RING). THE BOARD IS THE MONDAY 21-DECEMBER-2026 LME OFFICIAL - THE LATEST PUBLISHED SESSION; Tuesday's official prints at 13:20 London, after this run. It ROLLED ONE SESSION (the Friday 18-December official is the PREVIOUS column). "
 "COMPLETENESS CHECKS: (1) the cache-busted Westmetall ENGLISH and GERMAN overviews BOTH show the full 21-December session for all metals with stocks, stock changes and FX (EUR/USD MTLE 1.07100) and agree figure-for-figure; (2) the cache-busted English aluminium per-metal table shows 21-December as its newest row and its 18-, 17-, 16-, 15-, 14- and 11-December rows match the stored series; (3) aluminium stock reconciles (+350 t). "
 "The whole board sits on ONE UNIFORM SESSION (21-December). AVERAGE COLUMNS remain the completed NOVEMBER-2026 official means (21 sessions) - the prior-month average.")
ALT=(f" MONDAY 21-DECEMBER (the board): CASH SETTLED $2,895.00, DOWN $30.00 FROM FRIDAY'S $2,925.00; THREE-MONTH SETTLED $2,702.00, DOWN $11.00 OR {dpct:+.2f}% - $33.00 above the 15-December 2026 low of $2,669.00 and $308.50 below the first-published 2026 three-month official of $3,010.50 (year to date {ytd:+.2f}%). "
 "THE BACKWARDATION NARROWED $19.00 TO $193.00. Spread and flat price moved in the SAME direction this session (both down). "
 "VISIBLE LME STOCK ROSE 350 t TO 218,700 t. WEEKLY: the first session of w/c 21-December, opening below the prior week's $2,713.00 close and the $2,750 weekly trigger.")
d['kpi_cards']=[
 {"label":"LME CASH ($/t)","value":"2,895.0","pos":False,"delta":VER+ALT+f" November's official cash mean was ${nov_c:,.2f}; cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it."},
 {"label":"LME 3-MONTH ($/t)","value":"2,702.0","pos":False,"delta":VER+ALT+" ELLIOTT: the $11.00 dip keeps the short-term count unchanged - wave (v) of C is still the base case with 2,633 next, then about 2,600; the 2,669 low is NOT a confirmed pivot. Trading Economics' aluminium reference showed $2,715.75 (-1.04%) for 21-December and described prices dipping below $2,700, the lowest since October 2025 (a reference only, not an official). A settled close back above 2,850 would signal a throw-over; above 3,097.50 negates the count; daily invalidation of the bearish count remains 3,289."},
 {"label":"CASH-TO-3M SPREAD ($/t)","value":"+193.0","pos":False,"delta":VER+" CONVENTION: CASH ABOVE THREE-MONTH IS BACKWARDATION; CASH BELOW THREE-MONTH IS CONTANGO. Cash $2,895.00 against three-month $2,702.00 is a $193.00 BACKWARDATION, down $19.00 from $212.00 on 18-December. Cash FELL $30.00 and three-month FELL $11.00, so the spread narrowed with the forward - SAME direction this session. A forty-eighth straight backwardation; a contango beyond $24.50 would reverse the structural signal. European Aluminium has asked the LME (letter of 17-December) to assess whether market concentration is driving the backwardation. The completed November mean spread was a "+f"${nov_sp:,.2f} backwardation."},
 {"label":"LME STOCK (t)","value":"218,700","pos":False,"delta":VER+f" VISIBLE LME ALUMINIUM STOCK ROSE 350 t TO 218,700 t ON 21-DECEMBER, a second small rise, 10,025 t above the 208,675 t series low. November's mean stock was {nov_s:,} tonnes; the level is {nov_s-stk:,} t below it."},
]
d['benchmark']=[
 {"name":"LME Cash settlement","cur":cash,"prev":pc,"avg":nov_c,"note":VER+ALT+f" AVERAGE COLUMN = the completed NOVEMBER-2026 official cash mean of ${nov_c:,.2f}; cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it. PREVIOUS COLUMN = the 18-December official."},
 {"name":"LME 3-month","cur":m3,"prev":pm,"avg":nov_m,"note":VER+f" THREE-MONTH SETTLED $2,702.00, DOWN $11.00 FROM THE 18-DECEMBER $2,713.00 - $33.00 above the $2,669.00 2026 low; $308.50 below the 02-January three-month official (year-to-date {ytd:+.2f}%). AVERAGE COLUMN = the completed NOVEMBER-2026 official three-month mean of ${nov_m:,.2f}; three-month sits ${abs(nov_m-m3):,.2f} below it."},
 {"name":"LME warehouse stock (t)","cur":stk,"prev":ps,"avg":nov_s,"note":VER+f" STOCK UP 350 t TO 218,700 t on 21-December, 10,025 t off the 208,675 t series low. AVERAGE COLUMN = the November-2026 mean of {nov_s:,} tonnes; level {nov_s-stk:,} tonnes below it."},
 {"name":"Cash-to-3M spread","cur":spr,"prev":psp,"avg":nov_sp,"note":VER+f" A $193.00 BACKWARDATION, DOWN $19.00 FROM $212.00 ON 18-DECEMBER. CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. AVERAGE COLUMN = the November-2026 mean spread of ${nov_sp:,.2f}. On 21-December cash fell $30.00 and three-month fell $11.00 - spread and forward moved in the SAME direction. REVERSAL CONDITION (a BACKWARDATION BEYOND $15.00 on a settled official): held every session since 30-October - latest $166.50, $212.00 and $193.00."},
 {"name":"EUR/USD LME fixing","cur":1.071,"prev":1.0706,"avg":1.1465,"note":VER+" THE LME EURO FIXING WAS 1.07100 ON 21-DECEMBER (18-December 1.07060) - a marginally softer dollar on the fixing. PREVIOUS COLUMN = the 18-December fixing. AVERAGE CAVEAT: this cell still carries the AUGUST-2026 mean (1.1465) because a full later-month fixing series was not available from the public source; it is labelled rather than estimated."},
]
d['outlook']['forward_path']=[
 {"tenor":"Cash (21-Dec official)","price":"2,895.0","basis":"THE MONDAY 21-DECEMBER-2026 OFFICIAL CASH SETTLEMENT OF $2,895.00, DOWN $30.00 (18-December $2,925.00). Next print Tuesday 22-December 13:20 London."},
 {"tenor":"3-month (21-Dec official)","price":"2,702.0","basis":"THE 21-DECEMBER-2026 OFFICIAL THREE-MONTH OF $2,702.00, DOWN $11.00; $33.00 above the $2,669.00 2026 low; next wave target 2,633."},
 {"tenor":"Cash-to-3M structure","price":"+193.0 (BACKWARDATION)","basis":"A $193.00 BACKWARDATION, narrowed from $212.00; cash and three-month both down - same direction."},
 {"tenor":"Visible LME stock","price":"218,700 t","basis":f"UP 350 t on 21-December; November mean {nov_s:,} t."},
]
d['outlook']['curve_note']=("THE PROMPT PREMIUM EASED BACK BELOW $200. On the 21-December official cash $2,895.00 sits $193.00 ABOVE three-month $2,702.00, a BACKWARDATION down from $212.00 on 18-December, the fifth session under LME Notice 26/298 (halved lending premium, backwardation cap and deferred-delivery fee). "
 "CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. Recent sequence: $234.50, $166.50, $212.00 and now $193.00. "
 "READ: cash fell $30.00 and the forward $11.00 - SPREAD AND FLAT PRICE MOVED IN THE SAME DIRECTION - while visible stock rose 350 t. European Aluminium's 17-December letter asks the LME to assess whether market concentration is driving the backwardation (spreads topped $400/t in November, the highest since 1988). "
 f"The completed November mean spread was ${nov_sp:,.2f}; a contango beyond $24.50 would be the bearish structural confirmation.")
assert d['chart_price_axis']==[2500,3450] and d['chart_stock_axis']==[180000,255000]
ls=d['lme_series']; assert ls[-1][0]=='18-Dec' and len(ls)==15
d['lme_series']=ls[1:]+[["21-Dec",cash,m3,stk]]
assert all(180000<r[3]<255000 and 2500<r[1]<3450 and 2500<r[2]<3450 for r in d['lme_series'])
d['metals_board']=[
 {"name":"Aluminium","price":m3,"day":round(dpct,2),"ytd":round(ytd,2)},
 {"name":"Copper","price":CU[1],"day":round((CU[1]/CU0[1]-1)*100,2),"ytd":round((CU[1]/12511-1)*100,2)},
 {"name":"Nickel","price":NI[1],"day":round((NI[1]/NI0[1]-1)*100,2),"ytd":round((NI[1]/16915-1)*100,2)},
 {"name":"Zinc","price":ZN[1],"day":round((ZN[1]/ZN0[1]-1)*100,2),"ytd":round((ZN[1]/3130.5-1)*100,2)},
 {"name":"Lead","price":PB[1],"day":round((PB[1]/PB0[1]-1)*100,2),"ytd":round((PB[1]/2008-1)*100,2)}]
mh=d['metals_history']; assert mh['labels'][-1]=='now'
mh['al'][-1]=round(mh['al'][-1]*m3/pm,1); mh['cu'][-1]=round(mh['cu'][-1]*CU[1]/CU0[1],1); mh['ni'][-1]=round(mh['ni'][-1]*NI[1]/NI0[1],1)
mh['zn'][-1]=round(mh['zn'][-1]*((sum(ZN14)+ZN[0])/15)/(sum(ZN14)/14),1); mh['pb'][-1]=round(mh['pb'][-1]*((sum(PB14)+PB[0])/15)/(sum(PB14)/14),1)
ms=d['metals_series']
for k,c in (('CU',CU),('NI',NI),('ZN',ZN),('PB',PB)): R[k]=R[k][1:]+[c[0]]; assert len(R[k])==15
ms['asof']='2026-12-21'
ms['basis']=("Last fifteen PUBLISHED LME official cash sessions per metal, ending MONDAY 21-DECEMBER-2026 (the latest published session). THE WINDOW ROLLED ONE SESSION on the 22-December run: 30-November dropped and 21-December appended, so the window is 01-December to 21-December. The 21-December points were read from the cache-busted Westmetall English and German overviews (identical full sessions with stocks and FX).")
ms['src']=["Westmetall - LME official cash settlements, English and German overviews (21-December-2026 session)",W]
AVGNOTE=" AVERAGE COLUMN: the completed NOVEMBER-2026 mean of official cash (21 sessions) - the prior-month average for December."
def chg(a,b): return "unchanged" if a==b else f"{'up' if a>b else 'down'} ${abs(a-b):,.2f} or {abs(a/b-1)*100:.2f}%"
MD=[
 ("Copper",CU,CU0," STRUCTURE: a $70.00 CONTANGO (18-December a $54.00 contango). Stock rose 4,375 t to 349,525 t."),
 ("Nickel",NI,NI0," STRUCTURE: CONTANGO $190.00 (18-December $205.00). Stock fell 6,192 t to 265,722 t."),
 ("Zinc",ZN,ZN0," STRUCTURE: a $9.50 BACKWARDATION (18-December $13.50). Stock fell 375 t to 144,325 t."),
 ("Lead",PB,PB0," STRUCTURE: CONTANGO $22.50 (18-December $25.00). Stock fell 2,075 t to 226,750 t."),
]
CROSS=(f" CROSS-METAL 21-DECEMBER: aluminium was the only decliner on three-month - aluminium {dpct:+.2f}%, copper {(CU[1]/CU0[1]-1)*100:+.2f}%, nickel {(NI[1]/NI0[1]-1)*100:+.2f}%, zinc {(ZN[1]/ZN0[1]-1)*100:+.2f}% and lead {(PB[1]/PB0[1]-1)*100:+.2f}%; the LME euro fixing was 1.0710 (from 1.0706).")
d['metals_detail']=[{"name":n,"cash":c[0],"m3":c[1],"avg":NAV[n],"src":VER+AVGNOTE+f" {n.upper()} 21-DECEMBER: cash ${c[0]:,.2f}, {chg(c[0],c0[0])} from 18-December; three-month ${c[1]:,.2f}, {chg(c[1],c0[1])}."+txt+f" November cash mean ${NAV[n]:,.2f}; cash sits ${abs(c[0]-NAV[n]):,.2f} "+("above" if c[0]>NAV[n] else "below")+" it."+CROSS,"src_url":W} for (n,c,c0,txt) in MD]

for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1]==['18-Dec',11866.0] and i['hist'][0][0]=='30-Nov'
        i['hist']=i['hist'][1:]+[["21-Dec",CU[0]]]; assert [v for _,v in i['hist']]==R['CU']
        i['val']="~12,031.00 (3M); 11,961.00 (cash) $/t"; i['ratio']="~11,961.00 $/t cash vs LME 3M 12,031.00 $/t"; i['trend']='up'
        i['src']=("LME official cash settlement, rolled ONE SESSION to the MONDAY 21-DECEMBER-2026 session at $11,961.00 (18-December $11,866.00). 30-November dropped and 21-December appended, so the series is the last fifteen published official cash sessions, 01-December to 21-December - the same window as the LME Board sparklines. Official settlement only, from Westmetall. "
                  f"Copper structure for context: a $70.00 contango on 21-December; stock 349,525 t; November official cash mean ${NAV['Copper']:,.2f}.")
d['inputs_summary']=("UPDATE 22-DECEMBER: Copper rolled one session to the Monday 21-December LME official cash of $11,961.00 (window 01-December to 21-December). No new carbon, fluoride, silicon or magnesium mark was located (gaps stay gaps). "+d['inputs_summary'].split("UPDATE 19-DECEMBER: ",1)[-1].split("gaps stay gaps). ",1)[-1])

tl=0.5*cash; resid=2403-tl; share=tl/2403*100
ALR=f"{404/m3*100:.2f}%"
REPL=[
 ("COMPILED MONDAY 21-DECEMBER-2026 (LME BOARD CARRIED ON THE FRIDAY 18-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION - MONDAY'S RING IS AFTER THIS RUN; AVERAGES = COMPLETED NOVEMBER MEANS)",
  "COMPILED TUESDAY 22-DECEMBER-2026 (LME BOARD ROLLED TO THE MONDAY 21-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)"),
 ("0.50 times the 18-December official cash of $2,925.00, or $1,462.50, UP $26.25 against the 17-December figure used previously",f"0.50 times the 21-December official cash of $2,895.00, or ${tl:,.2f}, DOWN ${1462.50-tl:,.2f} against the 18-December figure used previously"),
 ("residual market leg of $940.50, so 60.9%",f"residual market leg of ${resid:,.2f}, so {share:.1f}%"),
 ("against the 18-December aluminium three-month of $2,713.00 is 14.89%",f"against the 21-December aluminium three-month of $2,702.00 is {ALR}"),
 ("the tariff leg of the US Midwest duty-paid premium is $1,462.50 on 18-December cash, 60.9% of",f"the tariff leg of the US Midwest duty-paid premium is ${tl:,.2f} on 21-December cash, {share:.1f}% of"),
 ("three-month at $2,713.00 and cash at $2,925.00 on 18-December;","three-month at $2,702.00 and cash at $2,895.00 on 21-December;"),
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
a0=c2.find("FIRST, THE PROMPT PREMIUM REBUILT AND THE WEEK CLOSED BELOW 2,750"); a1=c2.find("SECOND,",a0); assert a0>=0 and a1>a0
c2=c2[:a0]+"FIRST, THE NEW WEEK OPENED LOWER AND THE PROMPT PREMIUM EASED: on Monday 21-December cash settled $2,895.00 (-$30.00) and three-month $2,702.00 (-$11.00, $33.00 off the $2,669.00 2026 low), narrowing the backwardation to $193.00 from $212.00 - still a large prompt premium under the LME's halved limits (Notice 26/298), now under formal challenge from European Aluminium, which asked the LME on 17-December to assess the role of market concentration. Visible LME stock rose 350 t to 218,700 t. "+c2[a1:]
d['commercial']=c2

d['lme_commentary']=("NEW WEEK OPENS LOWER; ALUMINIUM LAGS THE COMPLEX. Monday 21-December: cash $2,895.00 (-$30.00), three-month $2,702.00 (-$11.00, $33.00 above the $2,669.00 2026 low); backwardation $193.00 (from $212.00) - spread and flat price moved in the SAME direction; visible stock 218,700 t (+350 t). "
 "Aluminium was the only base metal lower on three-month (copper +0.93%, nickel +0.53%, zinc +0.51%, lead +0.11%), consistent with metal-specific supply pressure rather than a macro sell-off; the LME euro fixing was 1.0710. Trading Economics' aluminium reference showed $2,715.75 (-1.04%) for 21-December, citing a swing from a 2026 deficit (995,000 t) to a 2027 surplus (273,000 t), Indonesian capacity, GCC restarts and a strong dollar - a reference, not an official. "
 f"Average columns are the completed November means (cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}); three-month sits ${nov_m-m3:,.2f} below its November average. Alumina near $404/t puts the alumina-to-metal ratio near {ALR}.")
d['net_read']=("NET: BEARISH ON THE FORWARD; THE PROMPT REMAINS TIGHT BUT EASING. Against: three-month at $2,702.00, only $33.00 off a fresh 2026 low, $308.50 below the 2026 starting official, aluminium underperforming every other LME base metal on 21-December; LME stock 10,025 t above its low; 2027 balance forecasts leaning to surplus (SMM ~2 Mt, ING ~0.6 Mt, S&P and Trading Economics 0.27 Mt); Indonesian and Gulf supply returning; a dollar index near 106.2 with markets pricing a possible January Fed hike; Q1 MJP offers of $195-220/t unsettled with buyers pushing lower. "
 "Supportive: a $193.00 backwardation into the January prompt, visible stock near series lows, alumina above $400/t, Brent near $91 on renewed Hormuz strikes, and the strait still restricted.")
d['bottom_line']=("BOTTOM LINE: the board rolled to Monday 21-December - cash $2,895.00 (-$30.00), three-month $2,702.00 (-$11.00), the backwardation narrowed to $193.00 and stock rose 350 t to 218,700 t. Aluminium was the only base metal down on the day. "
 "Weights held at 10% bull / 25% base / 65% bear: wave (v) of C still targets 2,633 then about 2,600; a settled close back above 2,850 would mark a throw-over and above 3,097.50 negates the count. Watch Tuesday's official, the January-prompt spread (and any LME response to European Aluminium's concentration letter), US PCE data, and the Q1-2027 MJP settlement (offers $195-220/t).")

NEW="HELD 22-DECEMBER (ON THE MONDAY 21-DECEMBER OFFICIAL) AT 10/25/65: three-month fell $11.00 to $2,702.00 - $33 above the $2,669.00 low, no new low and no reversal - and aluminium underperformed the rest of the LME complex, keeping the bear lean; weights stand until 2,633 prints or a settled reversal above 2,850. Cash fell $30.00 and the backwardation narrowed to $193.00. "
for s in d['outlook']['scenarios']:
    assert s['drivers'].startswith("HELD 21-DECEMBER AT 10/25/65"); s['drivers']=NEW+s['drivers']
for k in ('bull','base','bear'): d['outlook']['scenario_paths'][k][0]=m3

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('THE CONTANGO RISK'):
        r['risk']+=" UPDATE 22-DECEMBER: the 21-December official backwardation NARROWED to $193.00 from $212.00 - $217.50 from a $24.50 contango; European Aluminium has asked the LME to assess whether market concentration drives the backwardation (AL Circle, 21-December). Trend held at DOWN."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('THE STOCK DRAWDOWN'):
        r['risk']+=" UPDATE 22-DECEMBER: stock ROSE 350 t to 218,700 t on 21-December - 10,025 t off the 208,675 t low. Trend held at FLAT."; r['trend']='flat'; hit+=1
    elif r['risk'].startswith('THE EX-CHINA RESTART PIPELINE'):
        r['risk']+=" UPDATE 22-DECEMBER: no new restart announcement located; Trading Economics (21-December) again cites a 2027 surplus (273,000 t) after a 995,000 t 2026 deficit, Indonesian expansion and gradual GCC smelter restarts. Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('STRAIT OF HORMUZ'):
        r['risk']+=" UPDATE 22-DECEMBER: status 'restricted' - UKMTO verified at least 174 transits on 10-16 December, about 80% below pre-war; UKMTO reports a tanker and a bulk carrier struck by projectiles (gCaptain/Reuters: within 90 minutes); Iran's army says vessels must coordinate with its forces before transiting; IRGC claims of further tanker fires are unverified (Straits Daily Brief, 22-December). Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE FEDERAL RESERVE PATH'):
        r['risk']+=" UPDATE 22-DECEMBER: the dollar index holds near 106.2, close to its strongest since February 2025, with markets pricing a high chance of a January Fed hike (Trading Economics). Trend held at UP."; r['trend']='up'; hit+=1
assert hit==5,hit
hc=0
for cat in d['outlook']['catalysts']:
    if cat['date']=='Daily, from Mon 21-Dec':
        hc+=1; cat['date']='Daily, from Tue 22-Dec'
        cat['event']=("MONDAY 21-DECEMBER OFFICIAL: cash $2,895.00 (-$30.00); three-month $2,702.00 (-$11.00); backwardation $193.00 (narrowed from $212.00; same direction as the forward); stock 218,700 t (+350 t). NEXT: Tuesday 22-December official (13:20 London) - a settle below 2,669 opens 2,633 then about 2,600; a settle back above 2,850 would signal a throw-over; above 3,097.50 negates the count; invalidation 3,289.")
    elif cat['date']=='Dec 2026' and cat['event'].startswith('Q1-2027 JAPANESE'):
        cat['event']+=" UPDATE 22-DECEMBER: still no settlement found on an extended search (offers $195-220/t; Marubeni targets $100-200/t)."
assert hc==1,hc
d['outlook']['ai_analysis'].insert(0,"TUESDAY 22-DECEMBER ON THE MONDAY 21-DECEMBER OFFICIAL: cash fell $30.00 to $2,895.00 and three-month $11.00 to $2,702.00, narrowing the backwardation to $193.00 - spread and forward in the same direction; visible stock rose 350 t to 218,700 t. Aluminium was the only LME base metal lower on the day while copper gained 0.9%, pointing to metal-specific supply pressure (2027 surplus forecasts, Indonesian and GCC supply). European Aluminium asked the LME to assess market concentration behind the backwardation. Hormuz attacks continued (UKMTO: tanker and bulk carrier struck); Brent near $90.6; dollar index near 106.2. Daily weights held at 10/25/65; Q1-2027 MJP still unsettled.")

st=d['ew']['short_term']; nx=st['now_x']
st['proj']={'bull':[[nx,m3],[0.99997,2850],[1.0,2994.5]],'base':[[nx,m3],[0.99997,2633],[1.0,2600]],'bear':[[nx,m3],[0.99997,2600],[1.0,2500]]}
st['fwd_pivots'][0]['w']=("UPDATED 22-DECEMBER: three-month settled 2,702.00 on 21-December (-11.00), turning lower after three minor rises off the 2,669.00 low - still inside wave (v) of C, not a confirmed low. Cardinal rules intact - wave (ii) at 3,289 below the 3,374 origin, wave (iii) ($294.50) longer than wave (i) ($191), wave (iv) at 3,097.50 clear of the 3,183 wave (i) low. Next targets 2,633 then about 2,600. A settled close back above 2,850 would mark the extension as a throw-over; above 3,097.50 negates this count.")
lt=d['ew']['long_term']
lt['proj']={'bull':[[lt['now_x'],m3],[0.78,3150],[0.9,3350],[1.0,3500]],'base':[[lt['now_x'],m3],[0.78,2633],[0.9,2850],[1.0,3000]],'bear':[[lt['now_x'],m3],[0.8,2600],[1.0,2500]]}
EWP=("REVIEWED 22-DECEMBER ON THE MONDAY 21-DECEMBER OFFICIAL: three-month settled 2,702.00 (-11.00), rolling over after a three-session bounce of $44 off the 2,669.00 low - a small corrective bounce consistent with the extending wave (v) of C; the count is NOT re-labelled and 2,669 is not treated as a confirmed pivot. BASE CASE (about 70%): wave (v) completes in the 2,633-2,600 zone (the weekly 78.6% area); a settle below 2,669 would confirm the next leg. ALTERNATE (about 30%): the 2,669 low already ended a throw-over, needing a settled close back above 2,850 to confirm. "
 "INVALIDATION: of the count, a settled close above 3,097.50; of the bearish C-wave count, 3,289. Cash's $30.00 fall and the narrower backwardation are prompt-spread effects and do not alter the three-month count. Confidence moderate. ")
EWL=("REVIEWED 22-DECEMBER: the week w/c 21-December opened at 2,702.00, below the prior week's 2,713.00 close and the 2,750 weekly trigger, so the preferred weekly count stands: the correction of the 2,300-3,855 advance extending toward the 78.6% retracement near 2,633 (about 60%), with the shallower 2,700-2,850 completion zone the secondary case (about 40%). No historical pivot is re-labelled. A weekly close above 2,994.50 would favour a completed correction; a weekly close above 3,110 negates the deeper path. Confidence moderate-to-low. ")
for k,pfx,anchor in (('short_term',EWP,'REVIEWED 21-DECEMBER'),('long_term',EWL,'REVIEWED 21-DECEMBER')):
    w=d['ew'][k]['writeup']; assert w.startswith(anchor)
    i0=w.index('REVIEWED 20-DECEMBER') if 'REVIEWED 20-DECEMBER' in w else w.index('REVIEWED 19-DECEMBER')
    i1=w.index('REVIEWED 19-DECEMBER')
    d['ew'][k]['writeup']=pfx+w[i1:]
d['ew']['updated']=RD

M={m['name']:m for m in d['macro']}
M['EUR/USD'].update(value='1.07100',day="LME fixing on 21-December, up from 1.07060 on 18-December",note="REFRESHED 22-DECEMBER to the 21-December LME fixing via Westmetall, the same session as the LME board.")
M['Brent crude ($/bbl)'].update(value='90.63',day="about $90.63 on 22-December (Asian trade; Trading Economics header +0.02%, its stats section shows $90.43 / -0.19% - an internal inconsistency); Straits Daily Brief $90.83 (+0.28% over 24h) at 23:35 UTC - marks differ by timing and are not averaged",
  note="REFRESHED TUESDAY 22-DECEMBER-2026 (Trading Economics): Brent held near $91 after a 0.7% gain in the prior session on attacks on commercial vessels and tanker mine strikes around Hormuz; up roughly 50% this year, though 2027 surplus expectations cap gains. SOURCE: "+TEB+" ; "+STR)
M['US dollar index (DXY)'].update(value='106.24',day="about 106.24 on 22-December (+0.09%; +1.8% on the month, +8.5% on the year, Trading Economics)",
  note="REFRESHED TUESDAY 22-DECEMBER-2026 (Trading Economics): the dollar stays close to its strongest since February 2025, supported by expectations of further Fed tightening (markets price a high chance of a January hike), sticky inflation and safe-haven demand. A firm dollar weighs on dollar-priced metals. SOURCE: "+TDX)

C=d['caveats']
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE MONDAY 21-DECEMBER-2026 LME OFFICIAL, the latest published at about 05:35 UTC on Tuesday 22-December (Tuesday's official prints at 13:20 London, after the run). Nothing was estimated or taken intraday; 18-December forms the previous column. "
 "Reference marks seen in the press (Trading Economics aluminium $2,715.75 for 21-December, described as dipping below $2,700) are not officials and are not used in the board.")
C[1]=("SOURCE CHECK (22-DECEMBER): the cache-busted Westmetall ENGLISH and GERMAN overviews both show the full 21-December session and agree figure-for-figure (aluminium 2,895.00/2,702.00/218,700 (+350); copper 11,961.00/12,031.00/349,525 (+4,375); nickel 14,900.00/15,090.00/265,722 (-6,192); zinc 3,550.50/3,541.00/144,325 (-375); lead 1,851.50/1,874.00/226,750 (-2,075); tin 42,100.00/41,605.00/3,340 (-50); EUR/USD MTLE 1.07100). The English aluminium per-metal table shows 21-December as its newest row. The copper, nickel, zinc and lead per-metal tables were not re-fetched; both overviews carry their full session with stock changes.")
C[2]=("COMPENSATING CHECKS: the aluminium per-metal table's 18-, 17-, 16-, 15-, 14- and 11-December rows match the stored series; aluminium's 21-December stock change (+350 t) reconciles with the stored 18-December stock; the EN and DE overviews agree with each other and with the English table.")
C[3]=("STOCK CHANGES 21-December: aluminium +350 to 218,700; copper +4,375 to 349,525; nickel -6,192 to 265,722; zinc -375 to 144,325; lead -2,075 to 226,750; tin -50 to 3,340.")
C[4]=(f"THE WHOLE BOARD SITS ON ONE UNIFORM SESSION (21-December) AND NO INTRADAY OR UNOFFICIAL MARK IS USED IN IT. LME AVERAGE COLUMNS are the completed NOVEMBER-2026 official means - aluminium cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}, stock {nov_s:,} t, spread ${nov_sp:,.2f}; copper ${NAV['Copper']:,.2f}, nickel ${NAV['Nickel']:,.2f}, zinc ${NAV['Zinc']:,.2f}, lead ${NAV['Lead']:,.2f}. The EUR/USD average cell still carries the August mean and is labelled as such. Zinc and lead in the history chart use the DECEMBER month-to-date cash average (fifteen sessions, 01-21 December) as their latest point. "
 "The price chart axis (floor 2,500 / ceiling 3,450) brackets cash 2,895.00 and three-month 2,702.00 with $202 headroom above the floor; the stock chart axis floor of 180,000 t leaves 38,700 t headroom below visible stock; both are re-checked each run.")
C[5]="SPREAD CONVENTION, STATED EVERY RUN BECAUSE IT IS THE MOST MISREAD FIGURE ON THE PAGE: cash ABOVE three-month is BACKWARDATION; cash BELOW three-month is CONTANGO. Cash $2,895.00 against three-month $2,702.00 is therefore a $193.00 BACKWARDATION, down from $212.00 on 18-December. On 21-December the spread and three-month moved in the SAME direction (both down). The dashboard uses the settled officials only."
hit=0
for i,cv in enumerate(C):
    if cv.startswith("FETCH NOTE"):
        C[i]=("FETCH NOTE 22-DECEMBER (TUESDAY): no authorised fetch was blocked. Westmetall EN and DE overviews and the English aluminium per-metal table, the Straits Daily Brief (22-December), AL Circle news (incl. the European Aluminium spread letter), SMM news and Trading Economics (aluminium, Brent, dollar index) were fetched directly; the Q1-2027 MJP status was checked by an extended WebSearch (no settlement - Q1 stays PENDING). No new smelter operational change was located for 21-22 December. Copper 21-December point appended to inputs[].hist; no other input mark appended (none newly published). IRGC claims of tanker fires are reported, not verified; the projectile strikes are UKMTO-sourced."); hit+=1
    elif cv.startswith("MACRO UPDATE 21-DECEMBER"):
        C[i]=("MACRO UPDATE 22-DECEMBER: Brent ($90.63, Trading Economics 22-December) and the dollar index (106.24, 22-December) were refreshed this run; EUR/USD moved to the 21-December LME fixing (1.07100); TTF stays on the 18-December close (EUR 68.5) and the US ten-year row keeps its labelled date. "+cv.split("Other macro rows keep their labelled dates. ",1)[-1]); hit+=1
assert hit==2,hit

d['so_what']={"line":"Aluminium opened the week lower - three-month $2,702, just $33 above its 2026 low - and was the only LME base metal to fall on Monday, a sign that supply-side pressure (2027 surplus, Indonesian and Gulf restarts) rather than macro is driving the slide toward about $2,633.",
 "points":[
 "WHAT MOVED: the board rolled to Monday 21-December. Three-month fell $11.00 to $2,702.00 (YTD about -10.2%); cash fell $30.00 to $2,895.00, so the backwardation (cash above three-month) narrowed to $193.00 from $212.00 - spread and forward moved in the SAME direction. Visible LME stock rose 350 t to 218,700 t. Copper (+0.9%), nickel (+0.5%), zinc (+0.5%) and lead (+0.1%) all rose.",
 "WHY: forecasters see the market swinging from a 2026 deficit to a 2027 surplus (273,000 t per Trading Economics) on Indonesian capacity and GCC restarts, while a dollar index near 106.2 - close to its strongest since February 2025, with a January Fed hike priced - weighs on the forward. The prompt stays tight, and European Aluminium has asked the LME to assess whether market concentration is driving the backwardation.",
 "48H DEVELOPMENTS: UKMTO reports a tanker and a bulk carrier struck by projectiles in the Strait of Hormuz; Iran's army says ships must coordinate with its forces before transiting; verified transits run about 80% below pre-war. Brent holds near $90.6. Q1-2027 Japanese premium still unsettled (offers $195-220/t; buyers report spot below $150/t).",
 "WHAT TO WATCH: Tuesday's official - a three-month settle below $2,669 opens about $2,633-2,600, a settle back above $2,850 would signal a false break; any LME response on spreads; US PCE data this week; a Q1 MJP settlement."]}

d['feed']=([
 {"when":"Mon 21-Dec","impact":"Bearish","text":"21-DECEMBER OFFICIAL: three-month $2,702.00 (-$11.00); cash $2,895.00 (-$30.00); backwardation narrowed to $193.00; stock +350 t to 218,700 t. Aluminium the only LME base metal lower."},
 {"when":"Mon 21-Dec","impact":"Mixed","text":"European Aluminium asks the LME to assess market concentration behind extreme backwardation (AL Circle)."},
 {"when":"Tue 22-Dec","impact":"Bullish (logistics)","text":"HORMUZ: UKMTO reports a tanker and a bulk carrier struck by projectiles; Iran demands transit coordination (Straits brief)."},
]+d['feed'])[:12]
d['news']=[
 {"theme":"LME","horizon":"Immediate","impact":"Bearish","url":W,
  "headline":f"LME ALUMINIUM OPENS THE WEEK LOWER, ALONE AMONG BASE METALS. The Monday 21-December official put cash at $2,895.00 (-$30.00) and three-month at $2,702.00 (-$11.00, $33.00 above the 15-December $2,669.00 2026 low), narrowing the backwardation to $193.00 from $212.00; visible stock rose 350 t to 218,700 t. Copper, nickel, zinc and lead all closed higher on three-month. Trading Economics' reference (not an official) cited the lowest prices since October 2025 on a projected 2027 surplus."},
 {"theme":"LME / market structure","horizon":"0-3 months","impact":"Mixed","url":EA,
  "headline":"EUROPEAN ALUMINIUM URGES LME REVIEW OF SPREADS (AL Circle, 21-December): in a 17-December letter to LME CEO Matt Chamberlain, Director General Paul Voss asked for a transparent assessment of whether market concentration is driving the extreme backwardation, a review of the exchange's interventions and extra safeguards for prolonged backwardation. Cash-to-three-month spreads topped $400/t in November, the highest since 1988, and rebounded above $200/t by 18-December despite the LME's measures, with stocks at their lowest since 1990."},
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish (logistics)","url":STR,
  "headline":"MORE STRIKES IN HORMUZ; IRAN DEMANDS TRANSIT COORDINATION (Straits Daily Brief, 22-December): UKMTO reports a tanker and a bulk carrier struck by projectiles in the strait (gCaptain, citing Reuters: within 90 minutes); Iran's army says vessels must coordinate with its forces before entering; IRGC claims of further tanker fires are unverified. UKMTO verified at least 174 transits on 10-16 December, about 80% below pre-war. Brent about $90.8."},
 {"theme":"Macro","horizon":"0-3 months","impact":"Bearish","url":TDX,
  "headline":"DOLLAR NEAR 10-MONTH HIGH ON JANUARY HIKE BETS (Trading Economics, 22-December): the dollar index sits about 106.24, close to its strongest since February 2025 and up about 8.5% on the year, as markets price a high chance of a January Fed hike - a headwind for dollar-priced metals."},
 {"theme":"China","horizon":"Near-term","impact":"Bearish","url":SMMC,
  "headline":"CHINA SPOT PREMIUMS SLIP ON WEAK DEMAND (SMM): central China aluminium ingot premiums were mostly about 200 yuan/t over the SHFE January contract (some lows at 190 yuan) as downstream demand stayed weak, even as regional production curbs tightened."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

d['sources'][:0]=[
 ["Westmetall - LME official prices and stocks, 21-Dec-2026 session (EN and DE overviews agree; English aluminium per-metal table newest row 21-Dec; MTLE 1.07100), fetched 22-Dec",W],
 ["AL Circle - European Aluminium urges LME review of primary aluminium price spreads (21-Dec-2026)",EA],
 ["Straits Daily Brief - Hormuz status, 22-Dec-2026",STR],
 ["Trading Economics - aluminium reference, 21-Dec-2026 ($2,715.75, -1.04%)",TEA],
 ["Trading Economics - Brent crude, 22-Dec-2026",TEB],
 ["Trading Economics - US dollar index, 22-Dec-2026 (about 106.24)",TDX],
 ["SMM - China aluminium spot premiums and production curbs, Dec-2026",SMMC],
 ["MINING.COM / Reuters - Q1-2027 Japan premium offers $195-220/t; Marubeni view (no settlement as of 22-Dec)",MJP]]
for x in (["AL Circle - European Aluminium letter to LME on spreads (21-Dec-2026)",EA],["Straits Daily Brief - Hormuz, 22-Dec-2026",STR]): d['outlook']['sources'].append(x)
for p in d['producer_status']: p['asof']=RD

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-12-18',2925.0,2713.0,218350]
ph['rows'].append(['2026-12-21',cash,m3,stk]); ph['updated']=RD
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok',tl,resid,round(share,1),ALR,mh['al'][-1],mh['zn'][-1],mh['pb'][-1])
