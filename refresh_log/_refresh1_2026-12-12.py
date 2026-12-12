# Daily data refresh - 2026-12-12 (SATURDAY, ~02:40 UTC; no ring today). Board ROLLED ONE SESSION to the FRIDAY 11-Dec LME official (latest session).
# Cache-busted EN + DE overviews agree on 11-Dec (Al cash 2,975.00 / 3M 2,757.00 / stock 209,425 (-575); MTLE 1.08280). Al/Cu/Ni/Zn/Pb per-metal tables
# all show 11-Dec as newest row (no later row) with 10-Dec rows matching stored values. 3M SETTLED BELOW 2,760 -> pre-registered EW condition
# ("a settled close below 2,760 resumes wave (v)") FIRED; weekly close 2,757 is ABOVE the 2,750 weekly trigger. Same week (w/c 07-Dec) -> price_history row REPLACED.
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-12-12'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"
S_ST="https://straits.live/briefs/2026-12-12"; L_ST="Straits Daily Brief - Strait of Hormuz, 12-Dec-2026 ('remains effectively closed to commercial shipping'; IMF PortWatch 2 transits on 6-Dec vs 85/day pre-crisis; UKMTO traffic ~80% below pre-conflict; IRGC claims two more tankers struck mines - unconfirmed by any maritime authority; TradeWinds reports attacks at an anchorage disrupting VLCC shuttles; AI-assisted)"
S_BR="https://tradingeconomics.com/commodity/brent-crude-oil"; L_BR="Trading Economics - Brent $84.49/bbl on 11-Dec-2026 (-6.31%; about -7% on the week), lowest since 10-August, on hopes of de-escalation in the Iran conflict (US House non-binding resolution; Israeli parliament backed a new government led by Gadi Eisenkot, per Trading Economics); IEA cut its 2027 supply forecast by 1.3 mb/d"
S_TD="https://tradingeconomics.com/united-states/currency"; L_TD="Trading Economics - Dollar index about 105.49 on 11-Dec-2026 (-0.17%), near its highest since March 2025, up nearly 0.7% on the week (seventh straight weekly gain); Fed hiked 25 bp and signalled two more in 2027; CPI 3.7% y/y, core 2.9%"
S_TE="https://tradingeconomics.com/commodity/aluminum"; L_TE="Trading Economics - Aluminum about $2,748.75/t on 11-Dec-2026 (-0.48%; CFD reference, not an official); a separate headline cites $2,727, lowest since October 2025; Indonesian output rising"
S_SK="https://www.alcircle.com/news/lme-aluminium-stocks-fall-5-in-november-with-russian-metal-holding-97-share-122314"; L_SK="AL Circle (11-Dec-2026) - LME on-warrant aluminium stocks fell 5% m/m in November to 205,850 t; Russian-origin metal 97% of available stocks at end-November (October 99.98%), Indian-origin 6,925 t; LME copper available stocks +23% m/m to 303,750 t"
S_EU="https://www.alcircle.com/news/european-smelters-seek-lower-electricity-costs-as-middle-east-tensions-add-to-energy-pressures-122317"; L_EU="AL Circle (11-Dec-2026) - European smelters seek lower electricity costs: European Aluminium says wholesale power in 19 markets more than doubled y/y in early November to a three-year high; Romania's November average EUR 256/MWh (Alro); ~14 MWh/t, so each EUR 10/MWh adds ~EUR 140/t; no new EU smelter closures announced"
S_SC="https://www.alcircle.com/news/eus-15-aluminium-scrap-export-duty-proposal-returns-to-commissions-consideration-as-circular-economy-act-raises-stakes-122316"; L_SC="AL Circle (11-Dec-2026) - EU aluminium scrap export duty back under Commission consideration (design undecided); ~1.31 Mt of EU aluminium scrap exported Aug-2025 to Jul-2026 (India 30.6%); Circular Economy Act due 15-Dec-2026; EU-India FTA signing scheduled 16-Dec"
S_NA="https://www.alcircle.com/news/alumina-shortage-looms-as-nalco-flags-supply-squeeze-despite-aluminium-surplus-122319"; L_NA="AL Circle (11-Dec-2026) - NALCO flags a looming alumina shortage as more smelters come on stream despite an aluminium surplus"
S_MJ="https://www.mining.com/web/marubeni-sees-japan-aluminum-premiums-at-100-250-in-2027/"; L_MJ="MINING.COM (Reuters) - Marubeni sees Japan aluminium premiums at $100-250/t in 2027 and $100-200/t for Q1-2027; producer Q1 offers $195-220/t; no settlement reported as of an extended search on 12-Dec"

def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==3080.0 and B['LME 3-month']['cur']==2812.0
nov_c,nov_m,nov_s,nov_sp=B['LME Cash settlement']['avg'],B['LME 3-month']['avg'],B['LME warehouse stock (t)']['avg'],B['Cash-to-3M spread']['avg']
NAV={m['name']:m['avg'] for m in d['metals_detail']}
pc,pm,ps=3080.0,2812.0,210000
cash,m3,stk=2975.0,2757.0,209425
spr=cash-m3; psp=pc-pm; assert spr==218.0 and psp==268.0 and ps-575==stk
ytd=(m3/3010.5-1)*100
CU=(12007.0,12055.5,332850); NI=(15025.0,15230.0,281340); ZN=(3495.0,3470.0,147575); PB=(1872.5,1886.0,234625)
CU0=(12270.0,12291.0,331075); NI0=(15240.0,15450.0,280488); ZN0=(3550.0,3535.0,147850); PB0=(1909.0,1912.5,236500)
R=d['metals_series']['rows']; assert d['metals_series']['asof']=='2026-12-10'
for k,c0 in (('CU',CU0),('NI',NI0),('ZN',ZN0),('PB',PB0)): assert R[k][-1]==c0[0],k

VER=("COMPILED SATURDAY 12-DECEMBER-2026 ABOUT 02:40 LONDON. THERE IS NO LME RING ON SATURDAY, SO THE BOARD IS THE FRIDAY 11-DECEMBER-2026 LME OFFICIAL - THE LATEST PUBLISHED SESSION AND THE CORRECT FIGURE TO CARRY UNTIL MONDAY 14-DECEMBER; it ROLLED ONE SESSION this run (the Thursday 10-December official is the PREVIOUS column). "
 "COMPLETENESS CHECKS: (1) the cache-busted Westmetall ENGLISH AND GERMAN overviews were BOTH fetched and AGREE on the full 11-December official for all metals with stocks and FX (EUR/USD MTLE 1.08280); (2) the aluminium, copper, nickel, zinc and lead per-metal daily tables all show 11-December as their newest row - no later row - and their 10-December rows match the stored values; (3) aluminium stock reconciles (-575 t). "
 "The whole board sits on ONE UNIFORM SESSION (11-December). AVERAGE COLUMNS remain the completed NOVEMBER-2026 official means (21 sessions, 02- to 30-November) - the prior-month average.")
ALT=(f" FRIDAY 11-DECEMBER (the board): CASH SETTLED $2,975.00, DOWN $105.00 FROM THURSDAY'S $3,080.00, reversing Thursday's spike; THREE-MONTH SETTLED $2,757.00, DOWN $55.00 OR {(m3/pm-1)*100:.2f}% FROM $2,812.00 - $3.00 BELOW the 2,760.00 settlement low of 25-November, the LOWEST THREE-MONTH OFFICIAL OF 2026 ON THIS SERIES and $253.50 BELOW the first-published 2026 three-month official of $3,010.50 (year to date {ytd:+.2f}%). "
 "THE BACKWARDATION NARROWED $50.00 TO $218.00 - still the second-widest since 24-November, a forty-second straight backwardation and the thirty-first above $15.00. SPREAD AND FLAT PRICE MOVED IN THE SAME DIRECTION (both lower): cash fell harder than three-month. "
 "VISIBLE LME STOCK FELL 575 t TO 209,425 t - a NEW SERIES LOW, below the 209,700 t of 09-December. Friday's three-month official is also the WEEKLY CLOSE for the week of 07-December (2,757.00, from 2,842.00 a week earlier). The Trading Economics aluminium reference showed about $2,748.75 (-0.48%) on 11-December - a CFD reference, cited in text only.")
d['kpi_cards']=[
 {"label":"LME CASH ($/t)","value":"2,975.0","pos":False,"delta":VER+ALT+f" November's official cash mean was ${nov_c:,.2f}; cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it."},
 {"label":"LME 3-MONTH ($/t)","value":"2,757.0","pos":False,"delta":VER+ALT+" ELLIOTT: the PRE-REGISTERED DAILY CONDITION FIRED - three-month settled 2,757.00, below the 2,760.00 low of 25-November, so wave (v) is treated as RESUMING (2,760 is no longer the candidate wave (v) end). Targets 2,700 then 2,633. The undercut is only $3.00, so a quick settled recovery above 2,850 would mark it as a marginal throw-over. Above 3,097.50 negates the count; daily invalidation of the bearish count remains 3,289. On the WEEKLY panel the close of 2,757.00 is ABOVE the 2,750 weekly trigger, so the weekly count is unchanged."},
 {"label":"CASH-TO-3M SPREAD ($/t)","value":"+218.0","pos":True,"delta":VER+f" CONVENTION: CASH ABOVE THREE-MONTH IS BACKWARDATION; CASH BELOW THREE-MONTH IS CONTANGO. Cash $2,975.00 against three-month $2,757.00 is a $218.00 BACKWARDATION, down $50.00 from $268.00 on 10-December. Cash fell $105.00 and three-month $55.00, so the spread narrowed in the SAME direction as the flat price. It stays above the published $15.00 reversal condition for a thirty-first session and is a forty-second straight backwardation; a contango beyond $24.50 would reverse the structural signal. The completed November mean spread was a ${nov_sp:,.2f} backwardation."},
 {"label":"LME STOCK (t)","value":"209,425","pos":False,"delta":VER+f" VISIBLE LME ALUMINIUM STOCK FELL 575 t TO 209,425 t ON 11-DECEMBER - a NEW SERIES LOW, 275 t below the 209,700 t of 09-December, after Thursday's 300 t build. AL Circle reports on-warrant stocks fell 5% in November to 205,850 t with Russian-origin metal 97% of available stocks. November's mean stock was {nov_s:,} tonnes; the level is {nov_s-stk:,} t below it."},
]
d['benchmark']=[
 {"name":"LME Cash settlement","cur":cash,"prev":pc,"avg":nov_c,"note":VER+ALT+f" AVERAGE COLUMN = the completed NOVEMBER-2026 official cash mean of ${nov_c:,.2f} (21 sessions); cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it. PREVIOUS COLUMN = the 10-December official."},
 {"name":"LME 3-month","cur":m3,"prev":pm,"avg":nov_m,"note":VER+f" THREE-MONTH SETTLED $2,757.00, DOWN $55.00 FROM THE 10-DECEMBER $2,812.00 - $3.00 BELOW the 2,760.00 low of 25-November, $137.00 BELOW the 2,894 weekly 61.8% and $237.50 BELOW 2,994.50; $253.50 BELOW the 02-January three-month official (year-to-date {ytd:+.2f}%). AVERAGE COLUMN = the completed NOVEMBER-2026 official three-month mean of ${nov_m:,.2f}; three-month sits ${abs(nov_m-m3):,.2f} "+("below" if m3<nov_m else "above")+" it."},
 {"name":"LME warehouse stock (t)","cur":stk,"prev":ps,"avg":nov_s,"note":VER+f" STOCK DOWN 575 t TO 209,425 t on 11-December - a new series low. AVERAGE COLUMN = the November-2026 mean of {nov_s:,} tonnes; level {nov_s-stk:,} tonnes below it."},
 {"name":"Cash-to-3M spread","cur":spr,"prev":psp,"avg":nov_sp,"note":VER+f" A $218.00 BACKWARDATION, DOWN $50.00 FROM $268.00 ON 10-DECEMBER. CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. AVERAGE COLUMN = the November-2026 mean spread of ${nov_sp:,.2f}. On 11-December cash fell $105.00 and three-month $55.00, so the spread narrowed in the same direction as the flat price. REVERSAL CONDITION (a BACKWARDATION BEYOND $15.00 on a settled official): confirmed 23-October, lost 27-October, regained 28-October, lost 29-October, regained 30-October, held every session since - latest $169.00, $268.00 and $218.00."},
 {"name":"EUR/USD LME fixing","cur":1.0828,"prev":1.0856,"avg":1.1465,"note":VER+" THE LME EURO FIXING WAS 1.08280 ON 11-DECEMBER (10-December 1.08560); the dollar index was about 105.49 on 11-December, near its highest since March 2025 and up for a seventh straight week (Trading Economics). PREVIOUS COLUMN = the 10-December fixing. AVERAGE CAVEAT: this cell still carries the AUGUST-2026 mean (1.1465) because a full later-month fixing series was not available from the public source; it is labelled rather than estimated."},
]
d['outlook']['forward_path']=[
 {"tenor":"Cash (11-Dec official)","price":"2,975.0","basis":"THE FRIDAY 11-DECEMBER-2026 OFFICIAL CASH SETTLEMENT OF $2,975.00, DOWN $105.00 (10-December $3,080.00). No ring at the weekend; next print Monday 14-December 13:20 London."},
 {"tenor":"3-month (11-Dec official)","price":"2,757.0","basis":"THE 11-DECEMBER-2026 OFFICIAL THREE-MONTH OF $2,757.00, DOWN $55.00 - $3.00 below the 2,760.00 low; also the weekly close."},
 {"tenor":"Cash-to-3M structure","price":"+218.0 (BACKWARDATION)","basis":"A $218.00 BACKWARDATION, narrowed from $268.00; spread and flat price both fell."},
 {"tenor":"Visible LME stock","price":"209,425 t","basis":f"DOWN 575 t on 11-December to a new series low; November mean {nov_s:,} t."},
]
d['outlook']['curve_note']=("THE PROMPT PREMIUM EASED BUT STAYS WIDE. On the 11-December official cash $2,975.00 sits $218.00 ABOVE three-month $2,757.00, a BACKWARDATION narrowed from $268.00 on 10-December but still above the $169.00 of 09-December (the LME cut its aluminium Tom-Next lending threshold from 50% to 30% on 25-November). "
 "CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. Since 30-October every session has been a backwardation above $15.00; the recent sequence read $144.00, $135.00, $169.00, $268.00 and now $218.00. "
 f"READ: both legs fell, cash more than the forward; the forward broke to a new 2026 low while visible stock made a new series low - nearby tightness and forward weakness coexist. The completed November mean spread was ${nov_sp:,.2f}; a contango beyond $24.50 would be the bearish structural confirmation.")
assert d['chart_price_axis']==[2600,3450] and d['chart_stock_axis']==[180000,255000]
ls=d['lme_series']; assert ls[-1][0]=='10-Dec' and len(ls)==15
d['lme_series']=ls[1:]+[["11-Dec",cash,m3,stk]]
assert all(180000<r[3]<255000 and 2600<r[1]<3450 and 2600<r[2]<3450 for r in d['lme_series'])
d['metals_board']=[
 {"name":"Aluminium","price":m3,"day":round((m3/pm-1)*100,2),"ytd":round(ytd,2)},
 {"name":"Copper","price":CU[1],"day":round((CU[1]/CU0[1]-1)*100,2),"ytd":round((CU[1]/12511-1)*100,2)},
 {"name":"Nickel","price":NI[1],"day":round((NI[1]/NI0[1]-1)*100,2),"ytd":round((NI[1]/16915-1)*100,2)},
 {"name":"Zinc","price":ZN[1],"day":round((ZN[1]/ZN0[1]-1)*100,2),"ytd":round((ZN[1]/3130.5-1)*100,2)},
 {"name":"Lead","price":PB[1],"day":round((PB[1]/PB0[1]-1)*100,2),"ytd":round((PB[1]/2008-1)*100,2)}]
mh=d['metals_history']; assert mh['labels'][-1]=='now'
mh['al'][-1]=round(mh['al'][-1]*m3/pm,1); mh['cu'][-1]=round(mh['cu'][-1]*CU[1]/CU0[1],1); mh['ni'][-1]=round(mh['ni'][-1]*NI[1]/NI0[1],1)
ZN8=[3707.0,3711.0,3525.5,3538.5,3506.0,3481.0,3503.5,3550.0]; PB8=[1843.0,1856.0,1837.5,1860.0,1857.0,1858.0,1883.5,1909.0]   # Dec MTD 8 -> 9 sessions
mh['zn'][-1]=round(mh['zn'][-1]*((sum(ZN8)+ZN[0])/9)/(sum(ZN8)/8),1); mh['pb'][-1]=round(mh['pb'][-1]*((sum(PB8)+PB[0])/9)/(sum(PB8)/8),1)
ms=d['metals_series']
for k,c in (('CU',CU),('NI',NI),('ZN',ZN),('PB',PB)): R[k]=R[k][1:]+[c[0]]; assert len(R[k])==15
ms['asof']='2026-12-11'
ms['basis']=("Last fifteen PUBLISHED LME official cash sessions per metal, ending FRIDAY 11-DECEMBER-2026 (the latest published session; no ring at the weekend). THE WINDOW ROLLED ONE SESSION THIS RUN: 20-November dropped and 11-December appended, so the window is 23-November to 11-December. The 11-December points were read directly from the Westmetall copper, nickel, zinc and lead per-metal tables on 12-December, whose 10-December rows match the stored series.")
ms['src']=["Westmetall - LME official cash settlements, per-metal tables and English/German overviews (11-December-2026 session)",W]
AVGNOTE=" AVERAGE COLUMN: the completed NOVEMBER-2026 mean of official cash (21 sessions, 02- to 30-November, from the Westmetall per-metal table) - the prior-month average for December. No reference or contract-for-difference mark is used in this panel."
def chg(a,b): return "unchanged" if a==b else f"{'up' if a>b else 'down'} ${abs(a-b):,.2f} or {abs(a/b-1)*100:.2f}%"
MD=[
 ("Copper",CU,CU0," STRUCTURE: a $48.50 CONTANGO (10-December a $21.00 contango). Stock rose 1,775 t to 332,850 t."),
 ("Nickel",NI,NI0," STRUCTURE: CONTANGO $205.00 (10-December $210.00). Stock rose 852 t to 281,340 t."),
 ("Zinc",ZN,ZN0," STRUCTURE: a $25.00 BACKWARDATION (cash above three-month; 10-December a $15.00 backwardation). Stock fell 275 t to 147,575 t. Zinc remains the strongest metal on this board year to date."),
 ("Lead",PB,PB0," STRUCTURE: CONTANGO $13.50 (10-December $3.50). Stock fell 1,875 t to 234,625 t."),
]
CROSS=(f" CROSS-METAL 11-DECEMBER: weaker across the board - three-month aluminium {(m3/pm-1)*100:+.2f}%, copper {(CU[1]/CU0[1]-1)*100:+.2f}%, nickel {(NI[1]/NI0[1]-1)*100:+.2f}%, zinc {(ZN[1]/ZN0[1]-1)*100:+.2f}% and lead {(PB[1]/PB0[1]-1)*100:+.2f}%, amid a global equity sell-off; the dollar index was about 105.49, near its highest since March 2025 (Trading Economics). The LME euro fixing was 1.0828.")
d['metals_detail']=[{"name":n,"cash":c[0],"m3":c[1],"avg":NAV[n],"src":VER+AVGNOTE+f" {n.upper()} 11-DECEMBER: cash ${c[0]:,.2f}, {chg(c[0],c0[0])} from 10-December; three-month ${c[1]:,.2f}, {chg(c[1],c0[1])}."+txt+f" November cash mean ${NAV[n]:,.2f}; cash sits ${abs(c[0]-NAV[n]):,.2f} "+("above" if c[0]>NAV[n] else "below")+" it."+CROSS,"src_url":W} for (n,c,c0,txt) in MD]

for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1][0]=='10-Dec' and i['hist'][0][0]=='20-Nov'
        i['hist']=i['hist'][1:]+[["11-Dec",CU[0]]]; assert i['hist'][0][0]=='23-Nov' and [v for _,v in i['hist']]==R['CU']
        i['val']="~12,055.50 (3M); 12,007.00 (cash) $/t"; i['ratio']="~12,007.00 $/t cash vs LME 3M 12,055.50 $/t"; i['trend']='down'
        i['src']=("LME official cash settlement, rolled ONE SESSION to the FRIDAY 11-DECEMBER-2026 session at $12,007.00 (10-December $12,270.00). 20-November dropped and 11-December appended, so the series is the last fifteen published official cash sessions, 23-November to 11-December - the same window as the LME Board sparklines. Official settlement only, from the Westmetall copper per-metal table. "
                  f"Copper structure for context: a $48.50 contango on 11-December; stock 332,850 t; November official cash mean ${NAV['Copper']:,.2f}.")
    if i['name'].startswith('Electricity'):
        assert i['hist']==[]
d['inputs_summary']=("UPDATE 12-DECEMBER: Copper rolled one session to the Friday 11-December LME official cash of $12,007.00 (window 23-November to 11-December). No new carbon, fluoride, silicon or magnesium mark was located (gaps stay gaps). POWER: European Aluminium reports wholesale electricity in 19 European markets more than doubled y/y in early November; Romania averaged EUR 256/MWh in November (Alro) - at about 14 MWh/t each EUR 10/MWh adds about EUR 140/t (AL Circle, 11-December). Energy: Brent fell 6.31% to $84.49 on 11-December on de-escalation hopes (Trading Economics). "+d['inputs_summary'])

tl=0.5*cash; resid=2403-tl; share=tl/2403*100
N1="COMPILED FRIDAY 11-DECEMBER-2026 BEFORE THE FRIDAY RING (LME BOARD ROLLED TO THE THURSDAY 10-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)."
X1="COMPILED SATURDAY 12-DECEMBER-2026, NO RING AT THE WEEKEND (LME BOARD ROLLED TO THE FRIDAY 11-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)."
ALR=f"{404/m3*100:.2f}%"
REPL=[(N1,X1),
 ("0.50 times the 10-December official cash of $3,080.00, or $1,540.00, UP $50.00 against the 09-December figure used previously",f"0.50 times the 11-December official cash of $2,975.00, or ${tl:,.2f}, DOWN ${1540-tl:,.2f} against the 10-December figure used previously"),
 ("residual market leg of $863.00, so 64.1%",f"residual market leg of ${resid:,.2f}, so {share:.1f}%"),
 ("against the 10-December aluminium three-month of $2,812.00 is 14.37%",f"against the 11-December aluminium three-month of $2,757.00 is {ALR}"),
 ("REVIEWED 11-DECEMBER: no newer public disclosure","REVIEWED 12-DECEMBER: no newer public disclosure"),
 ("REVIEWED 11-DECEMBER. NO NEW DATED","REVIEWED 12-DECEMBER. NO NEW DATED")]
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

d['premium_outlook']=("UPDATE 12-DECEMBER: STILL NO Q1-2027 SETTLEMENT (an extended search on 12-December found no report of an agreed Q1 premium); producer offers remain $195-220/t against a Marubeni forecast of $100-200/t, and one buyer cites spot deals below $150/t (MINING.COM/Reuters). Three-month LME fell to a 2026 low of $2,757 on 11-December while the backwardation stayed at $218 - a wide backwardation raises the cost of holding metal and tends to weigh on premiums. "+d['premium_outlook'])

d['lme_commentary']=("THE FORWARD BREAKS TO A 2026 LOW. Friday 11-December: cash $2,975.00 (-$105.00, reversing Thursday's spike), three-month $2,757.00 (-$55.00), $3.00 below the 2,760.00 low of 25-November; backwardation $218.00 (from $268.00) - spread and flat price both lower; visible stock 209,425 t (-575 t), a new series low. "
 "The weekly close is 2,757.00 (from 2,842.00). Base metals fell across the board (copper -1.92%, nickel -1.42%, zinc -1.84%, lead -1.39% on three-month) amid a global equity sell-off; the dollar index was about 105.49, up for a seventh week; Brent fell 6.31% to $84.49 on de-escalation hopes (Trading Economics). "
 f"Average columns are the completed November means (cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}); three-month sits ${nov_m-m3:,.2f} below its November average. Upstream, Platts alumina at $398.9/t (09-December, AL Circle) puts the alumina-to-metal ratio near {398.9/m3*100:.2f}%.")
d['net_read']=("NET: BEARISH ON THE FORWARD; PROMPT SUPPORT PERSISTS. Against: three-month at $2,757.00, a 2026 low, $253.50 below the 2026 starting official and under its November mean; a dollar near its highest since March 2025 after a 25 bp Fed hike with more signalled for 2027; Brent down 6.31% in a day, easing the energy-cost floor; Q1-2027 Japanese premium offers of $195-220/t against a $100-200/t Marubeni forecast; Gulf and Indonesian supply returning and NALCO forecasting a 1.77 Mt aluminium surplus in 2027. "
 "Supportive: a $218.00 backwardation, visible stock at a 209,425 t series low (97% Russian-origin per AL Circle), alumina near $400/t, European power costs at multi-year highs, and Hormuz still effectively closed.")
d['bottom_line']=("BOTTOM LINE: the board rolled to Friday 11-December - cash $2,975.00 (-$105.00), three-month $2,757.00 (-$55.00, $3.00 below the 2,760.00 low and a 2026 low), a $218.00 backwardation and visible stock at a 209,425 t series low. "
 "Scenario weights move to 10% bull / 25% base / 65% bear: the pre-registered daily condition (a settled close below 2,760) fired, so wave (v) is treated as resuming toward 2,700 then 2,633. A settled close back above 2,850 would mark the break as a throw-over; above 2,994.50 a completed C wave; above 3,097.50 negates the count. Next print Monday 14-December 13:20 London; Q1-2027 MJP offers $195-220/t, no settlement yet.")
c2=d['commercial']
a0=c2.find("FIRST, THE PROMPT PREMIUM"); a1=c2.find("SECOND,",a0); assert a0>=0 and a1>a0
c2=c2[:a0]+"FIRST, THE PROMPT PREMIUM EASED BUT STAYS WIDE WHILE THE FORWARD BROKE LOWER: on 11-December cash settled $2,975.00 and three-month $2,757.00 (a 2026 low), leaving a $218.00 backwardation (from $268.00); nearby metal still carries a large premium over forward metal, so there is no carry reward for holding stock. Visible LME stock fell to a 209,425 t series low, 97% Russian-origin by AL Circle's November count, so deliverable non-Russian metal stays scarce. "+c2[a1:]
o="the tariff leg of the US Midwest duty-paid premium is $1,540.00 on 10-December cash, 64.1% of the $2,403/t premium."
assert o in c2; c2=c2.replace(o,f"the tariff leg of the US Midwest duty-paid premium is ${tl:,.2f} on 11-December cash, {share:.1f}% of the $2,403/t premium.")
b0=c2.find("FOURTH, WATCH THE CALENDAR: "); b1=c2.find("; the dollar index near",b0); assert b0>=0 and b1>b0
c2=c2[:b0]+"FOURTH, WATCH THE CALENDAR: three-month at $2,757.00 and cash at $2,975.00 on 11-December; the EU Circular Economy Act due 15-December (possible export-restriction powers; an aluminium scrap export duty is back under consideration) and the EU-India FTA signing on 16-December (AL Circle, 11-December); Q1-2027 Japanese premium talks (offers $195-220/t, Marubeni forecast $100-200/t, no settlement); the EU's 31-December review point on US duties above 15% on steel and aluminium derivatives; and the EU's provisional extension of CBAM to 417 downstream products, including aluminium goods, from 2028 (AL Circle, 02-December)"+c2[b1:]
d['commercial']=c2

NEW="MOVED 12-DECEMBER TO 10/25/65: the 11-December official settled three-month at $2,757.00 (-$55.00), $3.00 below the 2,760.00 low - the pre-registered daily condition for wave (v) resuming fired - so five points move from base to bear; the undercut is marginal, so bull is held at 10%. A settled close back above 2,850 would return the five points. "
PR={'Bull':'10%','Base':'25%','Bear':'65%'}
for s in d['outlook']['scenarios']:
    assert s['prob']=={'Bull':'10%','Base':'30%','Bear':'60%'}[s['case']] and s['drivers'].startswith("HELD 11-DECEMBER AT 10/30/60")
    s['drivers']=NEW+s['drivers']; s['prob']=PR[s['case']]
for k in ('bull','base','bear'): d['outlook']['scenario_paths'][k][0]=m3

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('THE CONTANGO RISK'):
        r['risk']+=" UPDATE 12-DECEMBER: the backwardation narrowed to $218.00 on 11-December (from $268.00), still $242.50 from a $24.50 contango. Trend held at DOWN."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('THE STOCK DRAWDOWN'):
        r['risk']+=" UPDATE 12-DECEMBER: stock fell 575 t to 209,425 t on 11-December, a new series low; AL Circle reports on-warrant stocks -5% in November with Russian-origin metal 97% of available stocks. Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE COST FLOOR'):
        r['risk']+=" UPDATE 12-DECEMBER: Brent fell 6.31% to $84.49 on 11-December, lowest since 10-August, on de-escalation hopes (Trading Economics) - pulling the fuel-cost floor lower; against that, European Aluminium reports wholesale power in 19 European markets more than doubled y/y in early November (AL Circle). Trend held at DOWN."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('STRAIT OF HORMUZ'):
        r['risk']+=" UPDATE 12-DECEMBER: Straits Daily Brief - 'remains effectively closed to commercial shipping'; latest transit count 2 on 6-December (IMF PortWatch), UKMTO ~80% below pre-conflict; IRGC claims two more tankers struck mines (unconfirmed by any maritime authority). Oil markets priced de-escalation hopes on 11-December (Brent -6.31%). Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE FEDERAL RESERVE PATH'):
        r['risk']+=" UPDATE 12-DECEMBER: the dollar index (about 105.49) posted a seventh straight weekly gain, near its highest since March 2025, on expectations of further Fed hikes (Trading Economics). Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE GULF SUPPLY PICTURE'):
        r['risk']+=" UPDATE 12-DECEMBER: no new Gulf producer disclosure; EGA smelter restoration stays 75% (full Q1-2027). Trend held at FLAT."; r['trend']='flat'; hit+=1
    elif r['risk'].startswith('TARIFF POLICY'):
        r['risk']+=" UPDATE 12-DECEMBER: an EU aluminium scrap export duty is back under Commission consideration (design undecided) and the Circular Economy Act, due 15-December, may give the Commission export-restriction powers (AL Circle, 11-December)."; hit+=1
assert hit==7,hit
hc=0
for cat in d['outlook']['catalysts']:
    if cat['date']=='Daily, from Fri 11-Dec':
        hc+=1; cat['date']='Daily, from Mon 14-Dec'
        cat['event']=("FRIDAY 11-DECEMBER OFFICIAL: cash $2,975.00 (-$105.00); three-month $2,757.00 (-$55.00; $3.00 BELOW the 2,760.00 low - the wave (v) resumption condition fired; also the weekly close); backwardation $218.00; stock 209,425 t (-575 t, series low). NEXT: Monday 14-December official (13:20 London) - whether three-month extends toward 2,700 and 2,633 or recovers above 2,850 (which would mark Friday's break as a throw-over); above 2,994.50 marks a completed C wave; above 3,097.50 negates the count; invalidation 3,289. A weekly close below 2,750 would raise the weekly alternate.")
    if cat['date']=='Dec 2026' and cat['event'].startswith('Q1-2027 JAPANESE'):
        cat['event']+=" UPDATE 12-DECEMBER: still no settlement found on an extended search; offers $195-220/t."; hc+=1
assert hc==2,hc
d['outlook']['catalysts'].insert(0,{"date":"Tue 15-Dec / Wed 16-Dec","event":"EU CIRCULAR ECONOMY ACT presentation (15-December; a preliminary draft would give the Commission powers to restrict critical raw material exports, and an aluminium scrap export duty is under consideration) and EU-India FTA signing in Brussels (16-December; India would remove its 2.8% duty on EU-origin aluminium scrap) - AL Circle, 11-December.","impact":"Mixed"})
d['outlook']['ai_analysis'].insert(0,"SATURDAY 12-DECEMBER ON THE FRIDAY 11-DECEMBER OFFICIAL: three-month fell $55.00 to $2,757.00, a 2026 low and $3.00 below the 2,760 November low, while cash dropped $105.00 to $2,975.00 and the backwardation narrowed to $218.00. Visible stock made a new series low at 209,425 t. All base metals fell amid an equity sell-off and a dollar up for a seventh week; Brent slid 6.31% on de-escalation hopes. The pre-registered wave (v) condition fired; weights move to 10/25/65. No Q1 MJP settlement.")

# ---- ELLIOTT WAVE ----
st=d['ew']['short_term']; nx=st['now_x']
st['proj']={'bull':[[nx,m3],[0.99997,2850],[1.0,2994.5]],'base':[[nx,m3],[0.99997,2700],[1.0,2760]],'bear':[[nx,m3],[0.99997,2633],[1.0,2600]]}
st['fwd_pivots'][0]['p']=2850.0
st['fwd_pivots'][0]['w']=("CONDITION FIRED 12-DECEMBER: three-month settled 2,757.00 on 11-December (-55.00), $3.00 below the 2,760.00 low of 25-November after eleven settles above it (2,806.00-2,845.00 range). Per the pre-registered rule, wave (v) of C is treated as RESUMING and 2,760 is no longer the candidate wave (v) end; the 2,806-2,845 range is re-read as a minor fourth inside wave (v). Cardinal rules intact - wave (ii) at 3,289 below the 3,374 origin, wave (iii) ($294.50) longer than wave (i) ($191), wave (iv) at 3,097.50 clear of the 3,183 wave (i) low. Targets 2,700 then 2,633. A settled close back above 2,850 (the range top) would mark Friday's undercut as a throw-over and restore the completed-(v) count; above 3,097.50 negates this count.")
lt=d['ew']['long_term']
lt['proj']={'bull':[[lt['now_x'],m3],[0.78,3150],[0.9,3350],[1.0,3500]],'base':[[lt['now_x'],m3],[0.78,2850],[0.9,2950],[1.0,3050]],'bear':[[lt['now_x'],m3],[0.8,2633],[1.0,2550]]}
EWP=("REVIEWED 12-DECEMBER ON THE 11-DECEMBER OFFICIAL - PRE-REGISTERED CONDITION FIRED, COUNT RE-WEIGHTED (not re-labelled): three-month settled 2,757.00 (-55.00), $3.00 below the 2,760.00 low, after eleven sessions in a 2,806-2,845 range. The stated rule was that a settled close below 2,760 resumes wave (v), so the former alternate becomes the base case. "
 "BASE CASE (about 60%): the 2,806-2,845 range was a minor fourth and wave (v) of C is extending toward 2,700 then 2,633 (the weekly 78.6% zone). ALTERNATE (about 40%): the $3.00 undercut is a throw-over that completes wave (v) near 2,757; a settled close back above 2,850 would favour it, with a rebound toward 2,894 and 2,994.50. INVALIDATION: of the count, a settled close above 3,097.50; of the bearish C-wave count, 3,289. Confidence low - the break is marginal and on a single settle. ")
EWL=("REVIEWED 12-DECEMBER: the week w/c 07-December CLOSED at 2,757.00 on the Friday official (from 2,842.00), still inside the 2,700-2,850 completion zone for the correction of the 2,300-3,855 advance and $7.00 ABOVE the 2,750 weekly trigger, so the weekly count is unchanged. The base case (about 60%, from 65%) still reads the correction as completing in the zone; the alternate toward the 78.6% retracement near 2,633 rises to about 40% after the daily break below 2,760. A weekly close below 2,750 would make the alternate the preferred count; a weekly close above 2,994.50 would favour a completed correction; the base case loses preference only on a weekly close above 3,110. Confidence moderate-to-low. ")
for k,pfx in (('short_term',EWP),('long_term',EWL)):
    w=d['ew'][k]['writeup']; assert w.startswith('REVIEWED 11-DECEMBER'),k
    d['ew'][k]['writeup']=pfx+w[w.index('REVIEWED 05-DECEMBER'):]
d['ew']['updated']=RD

M={m['name']:m for m in d['macro']}
M['Brent crude ($/bbl)'].update(value="84.49",day="$84.49 on 11-December (-6.31%; about -7% on the week, Trading Economics), lowest since 10-August",
 note="REFRESHED SATURDAY 12-DECEMBER-2026 (Trading Economics): Brent fell to its lowest since 10-August as political developments in the US and Israel raised hopes of de-escalation in the Iran conflict (a non-binding US House resolution against military action without congressional approval; Trading Economics reports Israel's parliament backed a new minority government led by Gadi Eisenkot). The IEA warned attacks on tankers and infrastructure could slow the supply recovery and cut its 2027 supply forecast by 1.3 mb/d. SOURCE: "+S_BR)
M['US dollar index (DXY)'].update(value="105.49",day="about 105.49 on 11-December (-0.17%, Trading Economics), up nearly 0.7% on the week - a seventh straight weekly gain",
 note="REFRESHED SATURDAY 12-DECEMBER-2026 (Trading Economics): the dollar slipped on Friday but stayed near its highest since March 2025, supported by expectations of further Fed tightening (a 25 bp hike and two more signalled for 2027), inflation above target (CPI 3.7%, core 2.9%) and safe-haven demand during a global equity sell-off. SOURCE: "+S_TD)
M['EUR/USD'].update(value='1.08280',day="LME fixing on 11-December, down from 1.08560 on 10-December",note="REFRESHED SATURDAY 12-DECEMBER-2026 to the 11-December LME fixing via Westmetall, the same session as the LME board.")

for p in d['producer_status']: p['asof']=RD

C=d['caveats']
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE FRIDAY 11-DECEMBER-2026 LME OFFICIAL, the latest published session. THIS SATURDAY 12-DECEMBER RUN IS CARRIED ON FRIDAY'S OFFICIAL BECAUSE THE LME IS SHUT AT THE WEEKEND - there is no Saturday or Sunday ring; the next official prints Monday 14-December at 13:20 London. Nothing was estimated or taken intraday. The board rolled ONE session this run (10-December forms the previous column). "
 "The Trading Economics aluminium reference (about $2,748.75, -0.48% on 11-December) is a reference that tracks the forward, not an official, and is cited in text only; its note of a backwardation near $130 does not match the settled officials ($218.00) and is not used.")
C[1]=("SOURCE CHECK THIS RUN (12-DECEMBER): the cache-busted Westmetall ENGLISH AND GERMAN overviews were both fetched and AGREE on the full 11-December session (aluminium cash 2,975.00, three-month 2,757.00, stock 209,425; copper 12,007.00/12,055.50; nickel 15,025.00/15,230.00; zinc 3,495.00/3,470.00; lead 1,872.50/1,886.00; tin 41,400.00/41,125.00; EUR/USD MTLE 1.08280). All five per-metal tables were fetched and show 11-December as their newest row with NO later row, confirming the board is complete rather than lagging.")
C[2]=("COMPENSATING CHECKS: the aluminium, copper, nickel, zinc and lead per-metal tables' 10-December (and aluminium's 26-November to 09-December) rows match the stored series; aluminium's 11-December stock change (-575 t) reconciles with the stored 10-December stock.")
C[3]=("STOCK CHANGES 11-December: aluminium -575 to 209,425 (new series low); copper +1,775 to 332,850; nickel +852 to 281,340; zinc -275 to 147,575; lead -1,875 to 234,625; tin +20 to 3,480.")
C[4]=(f"THE WHOLE BOARD SITS ON ONE UNIFORM SESSION (11-December) AND NO INTRADAY OR UNOFFICIAL MARK IS USED IN IT. LME AVERAGE COLUMNS are the completed NOVEMBER-2026 official means (the prior month; 21 sessions) - aluminium cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}, stock {nov_s:,} t, spread ${nov_sp:,.2f}; copper ${NAV['Copper']:,.2f}, nickel ${NAV['Nickel']:,.2f}, zinc ${NAV['Zinc']:,.2f}, lead ${NAV['Lead']:,.2f}. The EUR/USD average cell still carries the August mean and is labelled as such. Zinc and lead in the history chart use the DECEMBER month-to-date cash average (nine sessions, 01-11 December) as their latest point. "
 "The price chart axis (floor 2,600 / ceiling 3,450) brackets cash 2,975.00 and three-month 2,757.00 ($157.00 above the floor; re-bracket if three-month approaches 2,650); the stock chart axis floor of 180,000 t leaves 29,425 t headroom below visible stock of 209,425 t; both are re-checked each run.")
C[5]="SPREAD CONVENTION, STATED EVERY RUN BECAUSE IT IS THE MOST MISREAD FIGURE ON THE PAGE: cash ABOVE three-month is BACKWARDATION; cash BELOW three-month is CONTANGO. Cash $2,975.00 against three-month $2,757.00 is therefore a $218.00 BACKWARDATION, down from $268.00 on 10-December. On 11-December the spread and three-month moved in the SAME direction (both lower). The dashboard uses the settled officials only."
hit=0
for i,cv in enumerate(C):
    if cv.startswith("MACRO ROWS ARE MIXED-SESSION"):
        C[i]=("MACRO ROWS ARE MIXED-SESSION AND LABELLED: Brent ($84.49, 11-December close per Trading Economics) and the dollar index (about 105.49, 11-December) are Friday readings; TTF and the US ten-year row are CARRIED from earlier sessions (not re-fetched). Trading Economics prices are contract-for-difference references, not official benchmarks. The report of a new Israeli government is attributed to Trading Economics and was not independently verified. The Straits Daily Brief (12-December) is AI-assisted; its transit count is uncorroborated by any maritime authority, and the IRGC claim of further tanker mine strikes is unconfirmed."); hit+=1
    elif cv.startswith("FETCH NOTE"):
        C[i]=("FETCH NOTE 12-DECEMBER (SATURDAY, MARKET SHUT): no authorised fetch was blocked. Westmetall EN and DE overviews and all five per-metal tables, Trading Economics aluminium/Brent/dollar, AL Circle news (items dated 11-December) and the Straits Daily Brief (12-December) were fetched; SMM and the mining.com search page were not used this run. An extended WebSearch for a Q1-2027 JAPANESE PREMIUM settlement found NONE; producer offers remain $195-220/t, so the offer band is carried as pending. US premium rows are carried unchanged (no new named assessment). Only the Copper hist roll was appended to inputs; no earnings_history back-fill this run."); hit+=1
assert hit==2,hit

d['so_what']={"line":"Aluminium's forward broke to a 2026 low on Friday 11 December - three-month fell $55 to $2,757, just below November's $2,760 low - as cash gave back Thursday's spike and all base metals slid; nearby tightness persists, with a $218 backwardation and LME stock at a new low.",
 "points":[
 "WHAT MOVED: the board rolled to Friday 11-December. Three-month fell $55.00 to $2,757.00, $3.00 under the 25-November low; cash fell $105.00 to $2,975.00, so the backwardation (cash above three-month) narrowed to $218.00 from $268.00 - both moved lower together. Visible LME stock fell 575 t to a 209,425 t series low. Copper, nickel, zinc and lead all fell 1.4-1.9%.",
 "WHY: a global equity sell-off and a dollar up for a seventh straight week on further Fed-hike expectations weighed on all metals; Brent fell 6.31% to $84.49 on de-escalation hopes, easing the energy-cost floor; the supply outlook (Indonesian growth, Gulf restarts, a forecast 2027 surplus) keeps the forward heavy, while scarce non-Russian warranted metal keeps nearby prices above forward.",
 "48H DEVELOPMENTS: still no Q1-2027 Japanese premium settlement (offers $195-220/t). European smelters are lobbying for power relief after wholesale prices more than doubled y/y. The EU is again weighing an aluminium scrap export duty ahead of its Circular Economy Act (15-December). Hormuz remains effectively closed; Russian metal is 97% of LME available stock.",
 "WHAT TO WATCH: Monday's official - a further settle below $2,757 targets about $2,700 then $2,633; a settle back above $2,850 would mark Friday's break as a false one. Also the weekly close versus $2,750, the EU Circular Economy Act and EU-India FTA (15-16 December), and the Q1-2027 MJP settlement."]}

d['feed']=([
 {"when":"Fri 11-Dec","impact":"Bearish","text":"11-DECEMBER OFFICIAL: three-month $2,757.00 (-$55.00, a 2026 low, below 2,760); cash $2,975.00 (-$105.00); backwardation $218.00; stock -575 t to 209,425 t (series low)."},
 {"when":"Fri 11-Dec","impact":"Bearish","text":"ENERGY: Brent -6.31% to $84.49, lowest since 10-August, on de-escalation hopes (Trading Economics)."},
 {"when":"Fri 11-Dec","impact":"Bearish","text":"MACRO: dollar index about 105.49, seventh straight weekly gain (Trading Economics)."},
 {"when":"Fri 11-Dec","impact":"Bullish","text":"STOCKS: LME on-warrant aluminium -5% in November; Russian-origin 97% of available stock (AL Circle)."},
 {"when":"Fri 11-Dec","impact":"Mixed","text":"EUROPE: smelters seek power relief as wholesale prices more than double y/y; EU weighs aluminium scrap export duty (AL Circle)."},
 {"when":"Sat 12-Dec","impact":"Bullish","text":"HORMUZ: still effectively closed; IRGC claims more tanker mine strikes, unconfirmed (Straits brief)."},
]+d['feed'])[:12]

d['news']=[
 {"theme":"LME","horizon":"Immediate","impact":"Bearish","url":W,
  "headline":f"LME ALUMINIUM THREE-MONTH BREAKS TO A 2026 LOW. The Friday 11-December official put three-month at $2,757.00 (-$55.00), $3.00 below the 25-November low of $2,760.00, and cash at $2,975.00 (-$105.00), reversing Thursday's spike; the backwardation narrowed to $218.00 from $268.00 and visible stock fell 575 t to a 209,425 t series low. Copper, nickel, zinc and lead all fell. November's completed official means were cash ${nov_c:,.2f} and three-month ${nov_m:,.2f}."},
 {"theme":"Stocks","horizon":"0-3 months","impact":"Bullish","url":S_SK,
  "headline":"LME ALUMINIUM STOCKS FALL 5% IN NOVEMBER, RUSSIAN METAL 97% OF AVAILABLE (AL Circle, 11-December): on-warrant stocks fell to 205,850 t at end-November; Russian-origin metal made up 97% of available stocks (99.98% in October) with Indian-origin 6,925 t - leaving little deliverable non-Russian metal."},
 {"theme":"Energy","horizon":"0-12 months","impact":"Bullish","url":S_EU,
  "headline":"EUROPEAN SMELTERS SEEK POWER RELIEF (AL Circle, 11-December): European Aluminium says wholesale electricity in 19 markets more than doubled y/y in early November to a three-year high; Romania averaged EUR 256/MWh in November against the ~EUR 50/MWh smelters say they need; no new closures announced, but further curtailments are called a real risk."},
 {"theme":"Policy","horizon":"0-6 months","impact":"Mixed","url":S_SC,
  "headline":"EU WEIGHS ALUMINIUM SCRAP EXPORT DUTY AGAIN (AL Circle, 11-December): the Commission is again discussing an export duty on aluminium scrap (design undecided) ahead of the Circular Economy Act on 15-December; about 1.31 Mt of EU aluminium scrap was exported in the year to July-2026, 30.6% to India; the EU-India FTA is due to be signed on 16-December."},
 {"theme":"Energy","horizon":"Immediate","impact":"Bearish","url":S_BR,
  "headline":"BRENT SLUMPS 6.3% TO $84.49 (Trading Economics, 11-December): the lowest since 10-August on hopes of de-escalation in the Iran conflict, down about 7% on the week; the IEA cut its 2027 supply forecast by 1.3 mb/d and warned attacks on tankers could slow the recovery."},
 {"theme":"Macro","horizon":"Immediate","impact":"Bearish","url":S_TD,
  "headline":"DOLLAR LOGS SEVENTH WEEKLY GAIN (Trading Economics, 11-December): the dollar index eased to about 105.49 on Friday but rose nearly 0.7% on the week, near its highest since March 2025, on expectations of further Fed hikes and safe-haven demand in an equity sell-off."},
 {"theme":"Premiums","horizon":"0-3 months","impact":"Bearish","url":S_MJ,
  "headline":"Q1-2027 JAPANESE PREMIUM STILL UNSETTLED: producer offers of $195-220/t (14-24% below Q4's $255/t) meet buyer resistance; Marubeni forecasts $100-200/t for Q1, and one buyer cites spot deals below $150/t (MINING.COM/Reuters). An extended search on 12-December found no settlement."},
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish","url":S_ST,
  "headline":"HORMUZ STILL EFFECTIVELY CLOSED (Straits Daily Brief, 12-December): latest transit count 2 on 6-December (IMF PortWatch) vs 85 a day pre-crisis, UKMTO traffic ~80% below pre-conflict; the IRGC claims two more tankers struck mines - unconfirmed by any maritime authority."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

d['sources'].insert(0,["Westmetall - LME official prices and stocks, 11-Dec-2026 session (EN and DE overviews agree; all five per-metal tables newest row 11-Dec)",W])
for x in ([L_ST,S_ST],[L_BR,S_BR],[L_TD,S_TD],[L_TE,S_TE],[L_SK,S_SK],[L_EU,S_EU],[L_SC,S_SC],[L_MJ,S_MJ]): d['sources'].append(x)
for x in ([L_ST,S_ST],[L_BR,S_BR],[L_SK,S_SK],[L_SC,S_SC],[L_MJ,S_MJ]): d['outlook']['sources'].append(x)

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-12-10',3080.0,2812.0,210000]
ph['rows'][-1]=['2026-12-11',cash,m3,stk]; ph['updated']=RD   # same week w/c 07-Dec: replace
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok',tl,resid,round(share,1),ALR,mh['al'][-1],mh['zn'][-1],mh['pb'][-1])
