# Daily data refresh - 2026-12-11 (FRIDAY, ~02:45 UTC; before Friday's ring). Board ROLLED ONE SESSION to the THURSDAY 10-Dec LME official.
# Cache-busted EN + DE overviews agree on 10-Dec (Al cash 3,080.00 / 3M 2,812.00 / stock 210,000 (+300); MTLE 1.08560); Al/Cu/Ni/Zn/Pb per-metal
# tables all show 10-Dec as newest row with 09-Dec rows matching stored values. Spread WIDENED 169.00 -> 268.00 while 3M rose only +1.00 (same direction).
# No EW trigger (2,760 < 2,812 < 2,994.50). Same week (w/c 07-Dec) -> price_history current-week row REPLACED.
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-12-11'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"
S_ST="https://straits.live/briefs/2026-12-11"; L_ST="Straits Daily Brief - Strait of Hormuz, 11-Dec-2026 (listed CLOSED, 'effectively closed to normal traffic'; IMF PortWatch 2 transits on 6-Dec vs 85/day pre-crisis, uncorroborated; attacks near Fujairah persist with ship-to-ship transfers shifting to Oman (gCaptain 8-Dec); Iranian claim of a downed US drone over Qeshm 11-Dec, uncorroborated; US officials urged more transits without added military support; AI-assisted)"
S_BR="https://tradingeconomics.com/commodity/brent-crude-oil"; L_BR="Trading Economics - Brent about $88.63/bbl on 11-Dec-2026 (-1.72%; page stats 88.70); slipped below $89 and on track for a weekly decline as a strong supply outlook eased concern over tanker attacks; record Gulf shipments; IEA sees surplus this quarter"
S_TD="https://tradingeconomics.com/united-states/currency"; L_TD="Trading Economics - Dollar index about 105.61 on 11-Dec-2026 (-0.08%; page stats 105.58), near a 21-month high; Fed hiked 25 bp and signalled two more in 2027; US November CPI -0.1% m/m, 3.7% y/y; core +0.2% m/m, 2.9% y/y"
S_TE="https://tradingeconomics.com/commodity/aluminum"; L_TE="Trading Economics - Aluminum about $2,762.00/t on 10-Dec-2026 (-1.61%; CFD reference, not an official); approaching an over-one-year low; Indonesian October exports +31% y/y to over 130 kt; LME widened lending rules and approved a new Indonesian smelter for delivery"
S_AC="https://www.alcircle.com/news/lme-aluminium-cash-bid-rises-to-2-978-as-three-month-prices-edge-lower-122296"; L_AC="AL Circle (10-Dec-2026) - LME aluminium 09-Dec: cash bid $2,978/t (+$28.50), three-month offer $2,811/t; Dec-2027 bid $2,735/t; live warrants 197,425 t; cancelled warrants 12,275 t; Platts alumina $398.9/t; Asian Reference Price $2,813/t"
S_GH="https://www.alcircle.com/news/ghana-plans-to-ban-raw-bauxite-exports-by-2030-under-1-5bn-processing-drive-122307"; L_GH="AL Circle (10/11-Dec-2026) - Ghana plans to ban raw bauxite and manganese exports by end-2030 under a $1.5bn mineral-processing programme (2027 Budget Statement, 12-Nov-2026)"
S_NA="https://www.alcircle.com/news/nalco-plans-38-alumina-output-growth-to-3-3-mt-next-year-as-new-refinery-stream-ramps-up-122303"; L_NA="AL Circle (10-Dec-2026) - NALCO plans alumina output of 3.2-3.3 Mt in 2027 (about 2.4 Mt in 2026) as a fifth 1 Mt/yr refinery stream ramps up; expects alumina $400-420/t and an aluminium surplus of about 1.77 Mt in 2027; sees aluminium at $2,800-2,900/t"
S_HS="https://www.alcircle.com/news/alcoa-s-hillside-takeover-faces-job-protection-and-investment-conditions-122301"; L_HS="AL Circle (10-Dec-2026) - South Africa's Competition Commission (09-Dec) recommends conditional approval of Alcoa's acquisition of the Hillside smelter from South32 (job-protection, investment and local-supply conditions); Competition Tribunal decides; completion expected H1-2027"
S_PM="https://www.alcircle.com/news/petros-signs-natural-gas-supply-deal-with-press-metal-to-support-aluminium-production-at-samalaju-122298"; L_PM="AL Circle (10-Dec-2026) - Petros signs a natural gas supply agreement with Press Metal Bintulu for operations at Samalaju, Sarawak (value and start date undisclosed)"
S_MJ="https://www.mining.com/web/marubeni-sees-japan-aluminum-premiums-at-100-250-in-2027/"; L_MJ="MINING.COM (Reuters) - Marubeni sees Japan aluminium premiums at $100-250/t in 2027 and $100-200/t for Q1-2027; producer Q1 offers $195-220/t; no settlement reported as of 11-Dec search"

def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==2980.0 and B['LME 3-month']['cur']==2811.0
nov_c,nov_m,nov_s,nov_sp=B['LME Cash settlement']['avg'],B['LME 3-month']['avg'],B['LME warehouse stock (t)']['avg'],B['Cash-to-3M spread']['avg']
NAV={m['name']:m['avg'] for m in d['metals_detail']}
pc,pm,ps=2980.0,2811.0,209700
cash,m3,stk=3080.0,2812.0,210000
spr=cash-m3; psp=pc-pm; assert spr==268.0 and psp==169.0 and ps+300==stk
ytd=(m3/3010.5-1)*100
CU=(12270.0,12291.0,331075); NI=(15240.0,15450.0,280488); ZN=(3550.0,3535.0,147850); PB=(1909.0,1912.5,236500)
CU0=(12195.0,12265.0,336525); NI0=(15160.0,15365.0,280938); ZN0=(3503.5,3497.5,148075); PB0=(1883.5,1890.0,238650)
R=d['metals_series']['rows']; assert d['metals_series']['asof']=='2026-12-09'
for k,c0 in (('CU',CU0),('NI',NI0),('ZN',ZN0),('PB',PB0)): assert R[k][-1]==c0[0],k

VER=("COMPILED FRIDAY 11-DECEMBER-2026 ABOUT 02:45 LONDON, BEFORE FRIDAY'S RING. THE BOARD IS THE THURSDAY 10-DECEMBER-2026 LME OFFICIAL - THE LATEST PUBLISHED SESSION; it ROLLED ONE SESSION this run (the Wednesday 09-December official is the PREVIOUS column). Friday's official prints at 13:20 London. "
 "COMPLETENESS CHECKS: (1) the cache-busted Westmetall ENGLISH AND GERMAN overviews were BOTH fetched and AGREE on the full 10-December official for all metals with stocks and FX (EUR/USD MTLE 1.08560); (2) the aluminium, copper, nickel, zinc and lead per-metal daily tables all show 10-December as their newest row and their 09-December rows match the stored values; (3) aluminium stock reconciles (+300 t). "
 "The whole board sits on ONE UNIFORM SESSION (10-December). AVERAGE COLUMNS remain the completed NOVEMBER-2026 official means (21 sessions, 02- to 30-November) - the prior-month average.")
ALT=(f" THURSDAY 10-DECEMBER (the board): CASH SETTLED $3,080.00, UP $100.00 FROM WEDNESDAY'S $2,980.00 - the first cash settlement above $3,000 since the late-November squeeze; THREE-MONTH SETTLED $2,812.00, UP $1.00 OR {(m3/pm-1)*100:.2f}% FROM $2,811.00 - $52.00 above the 2,760.00 low and $82.00 below the 2,894 weekly 61.8%; $198.50 BELOW the first-published 2026 three-month official of $3,010.50 (year to date {ytd:+.2f}%). "
 "THE BACKWARDATION WIDENED $99.00 TO $268.00 - the widest since 24-November ($331.50), a forty-first straight backwardation and the thirtieth above $15.00. CASH JUMPED WHILE THREE-MONTH BARELY MOVED, so the move is almost entirely PROMPT (nearby) tightness, not outright buying. "
 "VISIBLE LME STOCK ROSE 300 t TO 210,000 t - the first build after fifteen straight draws, still close to the 209,700 t series low; cancelled warrants were 12,275 t on 09-December (AL Circle). The Trading Economics aluminium reference showed about $2,762.00 (-1.61%) on 10-December - a CFD reference, cited in text only, which tracks the forward rather than cash.")
d['kpi_cards']=[
 {"label":"LME CASH ($/t)","value":"3,080.0","pos":True,"delta":VER+ALT+f" November's official cash mean was ${nov_c:,.2f}; cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it."},
 {"label":"LME 3-MONTH ($/t)","value":"2,812.0","pos":True,"delta":VER+ALT+" ELLIOTT: three-month edged up to 2,812.00, an eleventh session holding above the 2,760.00 settlement of 25-November; no rule break and no trigger - the low is a CANDIDATE wave (v) end but is not promoted to a confirmed pivot until a settled close back above 2,994.50 (completed C wave). A settled close below 2,760 resumes wave (v); above 3,097.50 negates the count; daily invalidation of the bearish count remains 3,289."},
 {"label":"CASH-TO-3M SPREAD ($/t)","value":"+268.0","pos":True,"delta":VER+f" CONVENTION: CASH ABOVE THREE-MONTH IS BACKWARDATION; CASH BELOW THREE-MONTH IS CONTANGO. Cash $3,080.00 against three-month $2,812.00 is a $268.00 BACKWARDATION, up $99.00 from $169.00 on 09-December and the widest since 24-November. Three-month rose only $1.00 while the spread widened $99.00 - the move was cash-led. It stays above the published $15.00 reversal condition for a thirtieth session and is a forty-first straight backwardation; a contango beyond $24.50 would reverse the structural signal. The completed November mean spread was a ${nov_sp:,.2f} backwardation."},
 {"label":"LME STOCK (t)","value":"210,000","pos":False,"delta":VER+f" VISIBLE LME ALUMINIUM STOCK ROSE 300 t TO 210,000 t ON 10-DECEMBER - the first build after fifteen straight draws, 300 t above the 209,700 t series low of 09-December; cancelled warrants were 12,275 t on 09-December (AL Circle). November's mean stock was {nov_s:,} tonnes; the level is {nov_s-stk:,} t below it."},
]
d['benchmark']=[
 {"name":"LME Cash settlement","cur":cash,"prev":pc,"avg":nov_c,"note":VER+ALT+f" AVERAGE COLUMN = the completed NOVEMBER-2026 official cash mean of ${nov_c:,.2f} (21 sessions); cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it. PREVIOUS COLUMN = the 09-December official."},
 {"name":"LME 3-month","cur":m3,"prev":pm,"avg":nov_m,"note":VER+f" THREE-MONTH SETTLED $2,812.00, UP $1.00 FROM THE 09-DECEMBER $2,811.00 - $52.00 above the 2,760.00 low, $82.00 BELOW the 2,894 weekly 61.8% and $182.50 BELOW 2,994.50; $198.50 BELOW the 02-January three-month official (year-to-date {ytd:+.2f}%). AVERAGE COLUMN = the completed NOVEMBER-2026 official three-month mean of ${nov_m:,.2f}; three-month sits ${abs(nov_m-m3):,.2f} "+("below" if m3<nov_m else "above")+" it."},
 {"name":"LME warehouse stock (t)","cur":stk,"prev":ps,"avg":nov_s,"note":VER+f" STOCK UP 300 t TO 210,000 t on 10-December - the first build after fifteen straight draws, just above the 209,700 t series low. AVERAGE COLUMN = the November-2026 mean of {nov_s:,} tonnes; level {nov_s-stk:,} tonnes below it."},
 {"name":"Cash-to-3M spread","cur":spr,"prev":psp,"avg":nov_sp,"note":VER+f" A $268.00 BACKWARDATION, UP $99.00 FROM $169.00 ON 09-DECEMBER - the widest since 24-November. CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. AVERAGE COLUMN = the November-2026 mean spread of ${nov_sp:,.2f}. On 10-December cash rose $100.00 while three-month rose $1.00, so the spread widening was almost entirely cash-led (same direction as the forward, far larger magnitude). REVERSAL CONDITION (a BACKWARDATION BEYOND $15.00 on a settled official): confirmed 23-October, lost 27-October, regained 28-October, lost 29-October, regained 30-October, held every session since - latest $135.00, $169.00 and $268.00."},
 {"name":"EUR/USD LME fixing","cur":1.0856,"prev":1.0882,"avg":1.1465,"note":VER+" THE LME EURO FIXING WAS 1.08560 ON 10-DECEMBER (09-December 1.08820); the dollar index was about 105.61 on 11-December, near a 21-month high, after US November CPI held at 3.7% y/y (Trading Economics). PREVIOUS COLUMN = the 09-December fixing. AVERAGE CAVEAT: this cell still carries the AUGUST-2026 mean (1.1465) because a full later-month fixing series was not available from the public source; it is labelled rather than estimated."},
]
d['outlook']['forward_path']=[
 {"tenor":"Cash (10-Dec official)","price":"3,080.0","basis":"THE THURSDAY 10-DECEMBER-2026 OFFICIAL CASH SETTLEMENT OF $3,080.00, UP $100.00 (09-December $2,980.00). Next print Friday 11-December 13:20 London."},
 {"tenor":"3-month (10-Dec official)","price":"2,812.0","basis":"THE 10-DECEMBER-2026 OFFICIAL THREE-MONTH OF $2,812.00, UP $1.00 - $52.00 above the 2,760.00 low and $82.00 below 2,894."},
 {"tenor":"Cash-to-3M structure","price":"+268.0 (BACKWARDATION)","basis":"A $268.00 BACKWARDATION, widened from $169.00 and the widest since 24-November; the widening was cash-led (cash +$100, three-month +$1)."},
 {"tenor":"Visible LME stock","price":"210,000 t","basis":f"UP 300 t on 10-December, the first build after fifteen straight draws; November mean {nov_s:,} t."},
]
d['outlook']['curve_note']=("THE PROMPT PREMIUM BLEW OUT AGAIN. On the 10-December official cash $3,080.00 sits $268.00 ABOVE three-month $2,812.00, a BACKWARDATION widened from $169.00 on 09-December and $135.00 on 08-December - the widest since 24-November (the LME cut its aluminium Tom-Next lending threshold from 50% to 30% on 25-November). "
 "CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. Since 30-October every session has been a backwardation above $15.00; the recent sequence read $155.50, $144.00, $135.00, $169.00 and now $268.00. "
 f"READ: cash jumped $100.00 while the forward rose just $1.00 - the tightness is concentrated at the nearby date, consistent with scarce available non-Russian warranted metal, even as visible stock ticked up 300 t. The completed November mean spread was ${nov_sp:,.2f}; a contango beyond $24.50 would be the bearish structural confirmation.")
assert d['chart_price_axis']==[2600,3450] and d['chart_stock_axis']==[180000,255000]
ls=d['lme_series']; assert ls[-1][0]=='09-Dec' and len(ls)==15
d['lme_series']=ls[1:]+[["10-Dec",cash,m3,stk]]
assert all(180000<r[3]<255000 and 2600<r[1]<3450 and 2600<r[2]<3450 for r in d['lme_series'])
d['metals_board']=[
 {"name":"Aluminium","price":m3,"day":round((m3/pm-1)*100,2),"ytd":round(ytd,2)},
 {"name":"Copper","price":CU[1],"day":round((CU[1]/CU0[1]-1)*100,2),"ytd":round((CU[1]/12511-1)*100,2)},
 {"name":"Nickel","price":NI[1],"day":round((NI[1]/NI0[1]-1)*100,2),"ytd":round((NI[1]/16915-1)*100,2)},
 {"name":"Zinc","price":ZN[1],"day":round((ZN[1]/ZN0[1]-1)*100,2),"ytd":round((ZN[1]/3130.5-1)*100,2)},
 {"name":"Lead","price":PB[1],"day":round((PB[1]/PB0[1]-1)*100,2),"ytd":round((PB[1]/2008-1)*100,2)}]
mh=d['metals_history']; assert mh['labels'][-1]=='now'
mh['al'][-1]=round(mh['al'][-1]*m3/pm,1); mh['cu'][-1]=round(mh['cu'][-1]*CU[1]/CU0[1],1); mh['ni'][-1]=round(mh['ni'][-1]*NI[1]/NI0[1],1)
ZN7=[3707.0,3711.0,3525.5,3538.5,3506.0,3481.0,3503.5]; PB7=[1843.0,1856.0,1837.5,1860.0,1857.0,1858.0,1883.5]   # Dec MTD 7 -> 8 sessions
mh['zn'][-1]=round(mh['zn'][-1]*((sum(ZN7)+ZN[0])/8)/(sum(ZN7)/7),1); mh['pb'][-1]=round(mh['pb'][-1]*((sum(PB7)+PB[0])/8)/(sum(PB7)/7),1)
ms=d['metals_series']
for k,c in (('CU',CU),('NI',NI),('ZN',ZN),('PB',PB)): R[k]=R[k][1:]+[c[0]]; assert len(R[k])==15
ms['asof']='2026-12-10'
ms['basis']=("Last fifteen PUBLISHED LME official cash sessions per metal, ending THURSDAY 10-DECEMBER-2026 (the latest published session). THE WINDOW ROLLED ONE SESSION THIS RUN: 19-November dropped and 10-December appended, so the window is 20-November to 10-December. The 10-December points were read directly from the Westmetall copper, nickel, zinc and lead per-metal tables on 11-December, whose 09-December rows match the stored series.")
ms['src']=["Westmetall - LME official cash settlements, per-metal tables and English/German overviews (10-December-2026 session)",W]
AVGNOTE=" AVERAGE COLUMN: the completed NOVEMBER-2026 mean of official cash (21 sessions, 02- to 30-November, from the Westmetall per-metal table) - the prior-month average for December. No reference or contract-for-difference mark is used in this panel."
def chg(a,b): return "unchanged" if a==b else f"{'up' if a>b else 'down'} ${abs(a-b):,.2f} or {abs(a/b-1)*100:.2f}%"
MD=[
 ("Copper",CU,CU0," STRUCTURE: a $21.00 CONTANGO (09-December a $70.00 contango). Stock fell 5,450 t to 331,075 t."),
 ("Nickel",NI,NI0," STRUCTURE: CONTANGO $210.00 (09-December $205.00). Stock fell 450 t to 280,488 t."),
 ("Zinc",ZN,ZN0," STRUCTURE: a $15.00 BACKWARDATION (cash above three-month; 09-December a $6.00 backwardation). Stock fell 225 t to 147,850 t. Zinc remains the strongest metal on this board year to date."),
 ("Lead",PB,PB0," STRUCTURE: CONTANGO $3.50 (09-December $6.50). Stock fell 2,150 t to 236,500 t."),
]
CROSS=(f" CROSS-METAL 10-DECEMBER: firmer across the board - three-month aluminium {(m3/pm-1)*100:+.2f}%, copper {(CU[1]/CU0[1]-1)*100:+.2f}%, nickel {(NI[1]/NI0[1]-1)*100:+.2f}%, zinc {(ZN[1]/ZN0[1]-1)*100:+.2f}% and lead {(PB[1]/PB0[1]-1)*100:+.2f}%, the day US November CPI held at 3.7% y/y; the dollar index was about 105.61 on 11-December, near a 21-month high (Trading Economics). The LME euro fixing was 1.0856.")
d['metals_detail']=[{"name":n,"cash":c[0],"m3":c[1],"avg":NAV[n],"src":VER+AVGNOTE+f" {n.upper()} 10-DECEMBER: cash ${c[0]:,.2f}, {chg(c[0],c0[0])} from 09-December; three-month ${c[1]:,.2f}, {chg(c[1],c0[1])}."+txt+f" November cash mean ${NAV[n]:,.2f}; cash sits ${abs(c[0]-NAV[n]):,.2f} "+("above" if c[0]>NAV[n] else "below")+" it."+CROSS,"src_url":W} for (n,c,c0,txt) in MD]

for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1][0]=='09-Dec' and i['hist'][0][0]=='19-Nov'
        i['hist']=i['hist'][1:]+[["10-Dec",CU[0]]]; assert i['hist'][0][0]=='20-Nov' and [v for _,v in i['hist']]==R['CU']
        i['val']="~12,291.00 (3M); 12,270.00 (cash) $/t"; i['ratio']="~12,270.00 $/t cash vs LME 3M 12,291.00 $/t"; i['trend']='up'
        i['src']=("LME official cash settlement, rolled ONE SESSION to the THURSDAY 10-DECEMBER-2026 session at $12,270.00 (09-December $12,195.00). 19-November dropped and 10-December appended, so the series is the last fifteen published official cash sessions, 20-November to 10-December - the same window as the LME Board sparklines. Official settlement only, from the Westmetall copper per-metal table. "
                  f"Copper structure for context: a $21.00 contango on 10-December; stock 331,075 t; November official cash mean ${NAV['Copper']:,.2f}.")
d['inputs_summary']=("UPDATE 11-DECEMBER: Copper rolled one session to the Thursday 10-December LME official cash of $12,270.00 (window 20-November to 10-December). No new carbon, fluoride, silicon or magnesium mark was located on SMM or AL Circle (gaps stay gaps). Alumina: AL Circle reports Platts alumina at $398.9/t on 09-December, and NALCO guides alumina at $400-420/t into 2027 while adding a 1 Mt/yr refinery stream. Energy: Brent slipped to about $88.63 on 11-December on supply signals (Trading Economics). "+d['inputs_summary'])

tl=0.5*cash; resid=2403-tl; share=tl/2403*100
N1="COMPILED THURSDAY 10-DECEMBER-2026 BEFORE THE THURSDAY RING (LME BOARD ROLLED TO THE WEDNESDAY 09-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)."
X1="COMPILED FRIDAY 11-DECEMBER-2026 BEFORE THE FRIDAY RING (LME BOARD ROLLED TO THE THURSDAY 10-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)."
ALR=f"{404/m3*100:.2f}%"
REPL=[(N1,X1),
 ("0.50 times the 09-December official cash of $2,980.00, or $1,490.00, UP $15.50 against the 08-December figure used previously",f"0.50 times the 10-December official cash of $3,080.00, or ${tl:,.2f}, UP ${tl-1490:,.2f} against the 09-December figure used previously"),
 ("residual market leg of $913.00, so 62.0%",f"residual market leg of ${resid:,.2f}, so {share:.1f}%"),
 ("against the 09-December aluminium three-month of $2,811.00 is 14.37%",f"against the 10-December aluminium three-month of $2,812.00 is {ALR}"),
 ("REVIEWED 10-DECEMBER: no newer public disclosure","REVIEWED 11-DECEMBER: no newer public disclosure"),
 ("REVIEWED 10-DECEMBER. NO NEW DATED","REVIEWED 11-DECEMBER. NO NEW DATED")]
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

d['premium_outlook']=("UPDATE 11-DECEMBER: STILL NO Q1-2027 SETTLEMENT (a fresh extended search found no report of an agreed Q1 premium); producer offers remain $195-220/t against a Marubeni forecast of $100-200/t, and one buyer cites spot deals below $150/t (MINING.COM/Reuters). The LME backwardation widened to $268 on 10-December, which raises the cost of holding metal and tends to pull premiums lower as stock is released. "+d['premium_outlook'])

d['lme_commentary']=("CASH SPIKES $100; THE SQUEEZE IS BACK AT THE PROMPT. Thursday 10-December: cash $3,080.00 (+$100.00), three-month $2,812.00 (+$1.00), backwardation $268.00 (from $169.00, widest since 24-November) - a cash-led move with the forward almost flat - and visible stock 210,000 t (+300 t), the first build after fifteen straight draws. "
 "Three-month is an eleventh session above the 2,760.00 low and below the 2,894 weekly 61.8%. Base metals firmed (copper +0.21%, nickel +0.55%, zinc +1.07%, lead +1.19% on three-month) as US November CPI held at 3.7% y/y; the dollar index was about 105.61 on 11-December, near a 21-month high. "
 f"Average columns are the completed November means (cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}); three-month sits ${nov_m-m3:,.2f} below its November average. Upstream, Platts alumina at $398.9/t (09-December, AL Circle) puts the alumina-to-metal ratio near {398.9/m3*100:.2f}%.")
d['net_read']=("NET: BEARISH-TO-NEUTRAL ON THE FORWARD; PROMPT SUPPORT INTENSIFYING. Against: three-month at $2,812.00, $198.50 below the 2026 starting official and under the 2,894 weekly 61.8% and its November mean; a dollar near a 21-month high after a 25 bp Fed hike with more signalled for 2027; Q1-2027 Japanese premium offers of $195-220/t against a $100-200/t Marubeni forecast; US Midwest premiums down about 11% in early December; Gulf and Indonesian supply returning and NALCO forecasting a 1.77 Mt aluminium surplus in 2027. "
 "Supportive: a $268.00 backwardation (cash above $3,000 again), visible stock near a 210,000 t series low, alumina near $400/t, and Hormuz still effectively closed.")
d['bottom_line']=("BOTTOM LINE: the board rolled to Thursday 10-December - cash $3,080.00 (+$100.00), three-month $2,812.00 (+$1.00, $52.00 above the 2,760.00 low), a $268.00 backwardation and visible stock 210,000 t. "
 "Scenario weights hold at 10% bull / 30% base / 60% bear (no pre-registered trigger fired; the cash spike did not move the forward). A settled close back above 2,994.50 would mark a completed C wave; below 2,760 resumes wave (v); above 3,097.50 negates the count; daily invalidation 3,289. Next print Friday 11-December 13:20 London; Q1-2027 MJP offers are $195-220/t against a Marubeni forecast of $100-200/t, with no settlement yet.")
c2=d['commercial']
a0=c2.find("FIRST, THE PROMPT PREMIUM"); a1=c2.find("SECOND,",a0); assert a0>=0 and a1>a0
c2=c2[:a0]+"FIRST, THE PROMPT PREMIUM BLEW OUT: on 10-December cash settled $3,080.00 and three-month $2,812.00, leaving a $268.00 backwardation (from $169.00 on 09-December and $135.00 on 08-December), the widest since 24-November; nearby metal carries a large premium over forward metal, so there is no carry reward for holding stock. Visible LME stock ticked up 300 t to 210,000 t after fifteen draws, so the squeeze is about availability of deliverable metal rather than a fresh drain. "+c2[a1:]
o="the tariff leg of the US Midwest duty-paid premium is $1,490.00 on 09-December cash, 62.0% of the $2,403/t premium."
assert o in c2; c2=c2.replace(o,f"the tariff leg of the US Midwest duty-paid premium is ${tl:,.2f} on 10-December cash, {share:.1f}% of the $2,403/t premium.")
b0=c2.find("FOURTH, WATCH THE CALENDAR: "); b1=c2.find("; the dollar index near",b0); assert b0>=0 and b1>b0
c2=c2[:b0]+"FOURTH, WATCH THE CALENDAR: three-month at $2,812.00 and cash at $3,080.00 on 10-December; US November CPI held at 3.7% y/y and the Fed has signalled two more hikes in 2027 (Trading Economics 11-December); Q1-2027 Japanese premium talks (offers $195-220/t, Marubeni forecast $100-200/t, no settlement); the EU's 31-December review point on US duties above 15% on steel and aluminium derivatives; and the EU's provisional extension of CBAM to 417 downstream products, including aluminium goods, from 2028 (AL Circle, 02-December)"+c2[b1:]
d['commercial']=c2

NEW="HELD 11-DECEMBER AT 10/30/60: the 10-December official left three-month at $2,812.00 (+$1.00), still between the 2,760.00 low and the 2,994.50 reversal trigger, so no pre-registered trigger fired; cash jumped $100.00 and the backwardation widened to $268.00, a prompt squeeze that did not lift the forward. "
for s in d['outlook']['scenarios']:
    assert s['prob']=={'Bull':'10%','Base':'30%','Bear':'60%'}[s['case']] and s['drivers'].startswith("HELD 10-DECEMBER AT 10/30/60")
    s['drivers']=NEW+s['drivers']
for k in ('bull','base','bear'): d['outlook']['scenario_paths'][k][0]=m3

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('THE CONTANGO RISK'):
        r['risk']+=" UPDATE 11-DECEMBER: the backwardation widened to $268.00 on 10-December (from $169.00), the widest since 24-November; $292.50 from a $24.50 contango. Trend held at DOWN."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('THE STOCK DRAWDOWN'):
        r['risk']+=" UPDATE 11-DECEMBER: stock rose 300 t to 210,000 t on 10-December, the first build after fifteen draws, but cash jumped $100.00 and the backwardation widened to $268.00 - deliverable-metal tightness intensified. Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE COST FLOOR'):
        r['risk']+=" UPDATE 11-DECEMBER: Brent slipped to about $88.63 on 11-December, on track for a weekly fall (Trading Economics); Platts alumina $398.9/t on 09-December (AL Circle). Trend held at DOWN."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('STRAIT OF HORMUZ'):
        r['risk']+=" UPDATE 11-DECEMBER: Straits Daily Brief - listed CLOSED, 'effectively closed to normal traffic'; latest transit count 2 on 6-December (IMF PortWatch, uncorroborated); attacks near Fujairah persist and ship-to-ship transfers are shifting to Oman (gCaptain); an Iranian claim of a downed US drone over Qeshm (11-December) is uncorroborated; US officials urged more transits without added military support. Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE FEDERAL RESERVE PATH'):
        r['risk']+=" UPDATE 11-DECEMBER: US November CPI fell 0.1% m/m but held at 3.7% y/y (core 2.9%); the Fed has signalled two more quarter-point hikes in 2027 and the dollar index is near a 21-month high at about 105.61 (Trading Economics). Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE GULF SUPPLY PICTURE'):
        r['risk']+=" UPDATE 11-DECEMBER: no new Gulf producer disclosure; EGA smelter restoration stays 75% (full Q1-2027). Trend held at FLAT."; r['trend']='flat'; hit+=1
    elif r['risk'].startswith('THE EX-CHINA RESTART PIPELINE'):
        r['risk']+=" UPDATE 11-DECEMBER: NALCO (AL Circle, 10-December) forecasts a 1.77 Mt aluminium surplus in 2027 on new Middle East, Indonesian and Vietnamese capacity - a contrast with AL Circle's own 0.4 Mt deficit projection (05-December); third-party balances disagree."; hit+=1
assert hit==7,hit
hc=0
for cat in d['outlook']['catalysts']:
    if cat['date']=='Daily, from Thu 10-Dec':
        hc+=1; cat['date']='Daily, from Fri 11-Dec'
        cat['event']=("THURSDAY 10-DECEMBER OFFICIAL: cash $3,080.00 (+$100.00); three-month $2,812.00 (+$1.00; $52.00 above the 2,760.00 low); backwardation $268.00 (widest since 24-November); stock 210,000 t (+300 t). NEXT: Friday 11-December official (13:20 London), then Monday 14-December - whether three-month holds above 2,760 (a settled close below resumes wave (v)) or recovers toward 2,894 and 2,994.50 (a settled close above it marks a completed C wave); whether the cash squeeze persists; above 3,097.50 negates the count; invalidation 3,289.")
    if cat['date']=='Dec 2026' and cat['event'].startswith('Q1-2027 JAPANESE'):
        cat['event']+=" UPDATE 11-DECEMBER: still no settlement found on an extended search; offers $195-220/t, a buyer cites spot deals below $150/t."; hc+=1
assert hc==2,hc
d['outlook']['ai_analysis'].insert(0,"FRIDAY 11-DECEMBER ON THE THURSDAY 10-DECEMBER OFFICIAL: cash jumped $100.00 to $3,080.00 while three-month rose only $1.00 to $2,812.00, blowing the backwardation out to $268.00, the widest since 24-November - a prompt squeeze that left the forward pinned just above the 2,760 low. Visible stock ticked up 300 t, ending fifteen straight draws. Base metals firmed; US CPI held at 3.7% and the dollar sits near a 21-month high. No Q1 MJP settlement. Weights hold at 10/30/60.")

# ---- ELLIOTT WAVE ----
st=d['ew']['short_term']; nx=st['now_x']
st['proj']={'bull':[[nx,m3],[0.99997,2994.5],[1.0,3100]],'base':[[nx,m3],[0.99997,2894],[1.0,2950]],'bear':[[nx,m3],[0.99997,2760],[1.0,2700]]}
st['fwd_pivots'][0]['w']=("COUNT HELD 11-DECEMBER: three-month settled 2,812.00 on 10-December (+1.00), an eleventh settle above the 2,760.00 low of 25-November (sequence 2,820.50, 2,835.50, 2,806.00, 2,818.00, 2,845.00, 2,807.50, 2,842.00, 2,816.50, 2,814.00, 2,811.00, 2,812.00) - a sideways, overlapping base inside the 2,700-2,850 objective zone, capped repeatedly near 2,845. Cardinal rules intact - wave (ii) at 3,289 below the 3,374 origin, wave (iii) ($294.50) longer than wave (i) ($191), wave (iv) at 3,097.50 clear of the 3,183 wave (i) low. 2,760 remains the CANDIDATE wave (v) end; a settled close above 2,994.50 confirms a completed C wave. A settled close back below 2,760 resumes wave (v) toward 2,750-2,700; above 3,097.50 negates this count.")
lt=d['ew']['long_term']
lt['proj']={'bull':[[lt['now_x'],m3],[0.78,3200],[0.9,3400],[1.0,3550]],'base':[[lt['now_x'],m3],[0.78,2900],[0.9,2980],[1.0,3080]],'bear':[[lt['now_x'],m3],[0.8,2633],[1.0,2550]]}
EWP=("REVIEWED 11-DECEMBER ON THE 10-DECEMBER OFFICIAL - COUNT HELD: three-month settled 2,812.00 (+1.00), an eleventh session above the 2,760.00 low and still inside the 2,806-2,845 range - a sideways, overlapping structure that fits a corrective base after a wave (v) low. The $100 cash spike did not carry into the forward, so it is a prompt-structure signal, not a wave-count signal. "
 "BASE CASE (about 60%): wave (v) - and the C wave from 3,374 - completed near 2,760, with a corrective rebound toward 2,894 then 2,994.50-3,097.50; a settled close above 2,850 would be the first sign of it. ALTERNATE (about 40%): the range is a minor fourth within an unfinished wave (v); a settled close below 2,760 targets 2,700 and 2,633. INVALIDATION: of the count, a settled close above 3,097.50; of the bearish C-wave count, 3,289. Confidence low. ")
EWL=("REVIEWED 11-DECEMBER: the week w/c 07-December is trading at 2,812.00 on the Thursday official, still inside the 2,700-2,850 completion zone for the correction of the 2,300-3,855 advance and above 2,750; the last completed weekly close was 2,842.00 (04-December), and Friday's official will set this week's close. The base case (about 65%) holds and the alternate toward the 78.6% retracement near 2,633 stays at about 35%. A weekly close above 2,994.50 would favour a completed correction; a weekly close below 2,750 would raise the alternate; the base case loses preference only on a weekly close above 3,110. Confidence moderate. ")
for k,pfx in (('short_term',EWP),('long_term',EWL)):
    w=d['ew'][k]['writeup']; assert w.startswith('REVIEWED 10-DECEMBER'),k
    d['ew'][k]['writeup']=pfx+w[w.index('REVIEWED 05-DECEMBER'):]
d['ew']['updated']=RD

M={m['name']:m for m in d['macro']}
M['Brent crude ($/bbl)'].update(value="88.63",day="about $88.63 on 11-December (-1.72%, Trading Economics; page stats 88.70), on track for a weekly decline",
 note="REFRESHED FRIDAY 11-DECEMBER-2026 (Trading Economics): Brent slipped below $89 as a strong supply outlook eased concern over tanker attacks in the Middle East; US Central Command reported record shipments leaving the Gulf; Goldman Sachs and JPMorgan see a possible 2027 surplus and the IEA a surplus this quarter. SOURCE: "+S_BR)
M['US dollar index (DXY)'].update(value="105.61",day="about 105.61 on 11-December (-0.08%, Trading Economics; page stats 105.58), near a 21-month high",
 note="REFRESHED FRIDAY 11-DECEMBER-2026 (Trading Economics): the dollar is near a 21-month high on expectations of further Fed hikes (two more quarter-point increases signalled for 2027); US November CPI fell 0.1% m/m but annual inflation held at 3.7% (core +0.2% m/m, 2.9% y/y); safe-haven demand as global equities sold off. SOURCE: "+S_TD)
M['EUR/USD'].update(value='1.08560',day="LME fixing on 10-December, down from 1.08820 on 09-December",note="REFRESHED FRIDAY 11-DECEMBER-2026 to the 10-December LME fixing via Westmetall, the same session as the LME board.")

ah=0
for p in d['producer_status']:
    p['asof']=RD
    if p['name'].startswith('Alcoa'):
        p['update']=("UPDATED 11-DECEMBER: South Africa's Competition Commission on 09-December recommended conditional approval of Alcoa's acquisition of South32's Hillside smelter (177 kt in the September quarter) - job-protection, investment and local-supply conditions; the Competition Tribunal makes the final decision and completion is expected in H1-2027 (AL Circle, 10-December). "+p['update'])
        p['src']=[L_HS,S_HS]; ah+=1
assert ah==1

C=d['caveats']
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE THURSDAY 10-DECEMBER-2026 LME OFFICIAL, the latest published session. THIS FRIDAY 11-DECEMBER RUN IS COMPILED AT ABOUT 02:45 LONDON, BEFORE TODAY'S RING (Friday's official prints at 13:20 London), so Thursday's official is the latest published figure - nothing was estimated or taken intraday. The board rolled ONE session this run (09-December forms the previous column). "
 "The Trading Economics aluminium reference (about $2,762.00, -1.61% on 10-December) is a reference that tracks the forward, not an official, and is cited in text only.")
C[1]=("SOURCE CHECK THIS RUN (11-DECEMBER): the cache-busted Westmetall ENGLISH AND GERMAN overviews were both fetched and AGREE on the full 10-December session (aluminium cash 3,080.00, three-month 2,812.00, stock 210,000; copper 12,270.00/12,291.00; nickel 15,240.00/15,450.00; zinc 3,550.00/3,535.00; lead 1,909.00/1,912.50; tin 42,125.00/41,950.00; EUR/USD MTLE 1.08560). All five per-metal tables were fetched and show 10-December as their newest row. The $100 cash jump was checked against both language versions and the aluminium per-metal table, which agree.")
C[2]=("COMPENSATING CHECKS: the aluminium, copper, nickel, zinc and lead per-metal tables' 09-December (and aluminium's 03- to 08-December) rows match the stored series; aluminium's 10-December stock change (+300 t) reconciles with the stored 09-December stock.")
C[3]=("STOCK CHANGES 10-December: aluminium +300 to 210,000 (first build after fifteen straight draws); copper -5,450 to 331,075; nickel -450 to 280,488; zinc -225 to 147,850; lead -2,150 to 236,500; tin +20 to 3,460.")
C[4]=(f"THE WHOLE BOARD SITS ON ONE UNIFORM SESSION (10-December) AND NO INTRADAY OR UNOFFICIAL MARK IS USED IN IT. LME AVERAGE COLUMNS are the completed NOVEMBER-2026 official means (the prior month; 21 sessions) - aluminium cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}, stock {nov_s:,} t, spread ${nov_sp:,.2f}; copper ${NAV['Copper']:,.2f}, nickel ${NAV['Nickel']:,.2f}, zinc ${NAV['Zinc']:,.2f}, lead ${NAV['Lead']:,.2f}. The EUR/USD average cell still carries the August mean and is labelled as such. Zinc and lead in the history chart use the DECEMBER month-to-date cash average (eight sessions, 01-10 December) as their latest point. "
 "The price chart axis (floor 2,600 / ceiling 3,450) brackets cash 3,080.00 and three-month 2,812.00; the stock chart axis floor of 180,000 t leaves 30,000 t headroom below visible stock of 210,000 t; both are re-checked each run.")
C[5]="SPREAD CONVENTION, STATED EVERY RUN BECAUSE IT IS THE MOST MISREAD FIGURE ON THE PAGE: cash ABOVE three-month is BACKWARDATION; cash BELOW three-month is CONTANGO. Cash $3,080.00 against three-month $2,812.00 is therefore a $268.00 BACKWARDATION, up from $169.00 on 09-December. On 10-December the spread and three-month moved in the SAME direction, but the spread widened $99.00 against a $1.00 forward gain - a cash-led move. The dashboard uses the settled officials only."
hit=0
for i,cv in enumerate(C):
    if cv.startswith("MACRO ROWS ARE MIXED-SESSION"):
        C[i]=("MACRO ROWS ARE MIXED-SESSION AND LABELLED: Brent (about $88.63 on Trading Economics for 11-December; page stats 88.70) and the dollar index (about 105.61, 11-December) are early-session readings; TTF and the US ten-year row are CARRIED from earlier sessions (not re-fetched). Trading Economics prices are contract-for-difference references, not official benchmarks. The Straits Daily Brief (11-December) is AI-assisted; its transit count (2 on 6-December) is uncorroborated by any maritime authority, and claims such as the Iranian report of a downed US drone are uncorroborated. A Trading Economics remark on an Israeli leadership change was not independently verified and is not used."); hit+=1
    elif cv.startswith("FETCH NOTE"):
        C[i]=("FETCH NOTE 11-DECEMBER (FRIDAY, PRE-RING): no authorised fetch was blocked. Westmetall EN and DE overviews and all five per-metal tables, Trading Economics aluminium/Brent/dollar, AL Circle news (items dated 10-December), SMM news (only a weekly outlook headline; the article itself returned HTTP 404, so no SMM figure is used) and the Straits Daily Brief (11-December) were fetched; the mining.com search page was not used this run. WebSearch was used to check for context on the cash jump (no dated public report explains the 10-December move beyond SMM's note on the 09-December widening) and for a Q1-2027 JAPANESE PREMIUM settlement: NONE found; producer offers remain $195-220/t, so the offer band is carried as pending. US premium rows are carried unchanged (no new named assessment). Only the Copper hist roll was appended to inputs; no earnings_history back-fill this run."); hit+=1
assert hit==2,hit

d['so_what']={"line":"Aluminium's prompt squeeze flared again on Thursday 10 December - cash jumped $100 to $3,080 while three-month held at $2,812, blowing the backwardation out to $268, the widest since late November - but the forward stays pinned just above its one-year low as a strong dollar and rising supply weigh.",
 "points":[
 "WHAT MOVED: the board rolled to Thursday 10-December. Cash rose $100.00 to $3,080.00 while three-month rose just $1.00 to $2,812.00, so the backwardation (cash above three-month) widened to $268.00 from $169.00. Visible LME stock ticked up 300 t to 210,000 t, the first build after fifteen draws. Copper, nickel, zinc and lead all firmed.",
 "WHY: deliverable metal for nearby dates is scarce on the exchange, which is pushing cash up on its own; the forward stays heavy on the supply outlook (Indonesian exports up 31% y/y, Gulf restarts, NALCO forecasting a 1.77 Mt surplus in 2027) and a dollar near a 21-month high after US CPI held at 3.7%.",
 "48H DEVELOPMENTS: still no Q1-2027 Japanese premium settlement (offers $195-220/t; a buyer cites spot deals below $150/t). Ghana plans to ban raw bauxite exports by 2030. South Africa's competition regulator recommended conditional approval of the Hillside smelter sale. Hormuz stays effectively closed, yet Brent slipped to about $88.63 on supply signals.",
 "WHAT TO WATCH: Friday's official - whether the cash squeeze persists, and three-month against $2,760 (a settle below resumes the decline) and $2,850-2,894 / $2,994.50 (a settle above $2,994.50 would mark a low); Friday also sets the weekly close; the Q1-2027 MJP settlement."]}

d['feed']=([
 {"when":"Thu 10-Dec","impact":"Mixed","text":"10-DECEMBER OFFICIAL: cash $3,080.00 (+$100.00); three-month $2,812.00 (+$1.00); backwardation $268.00 (from $169.00); stock +300 t to 210,000 t."},
 {"when":"Thu 10-Dec","impact":"Bearish","text":"ALUMINA/SUPPLY: NALCO plans 3.2-3.3 Mt alumina in 2027 and sees a 1.77 Mt aluminium surplus (AL Circle)."},
 {"when":"Thu 10-Dec","impact":"Bullish","text":"BAUXITE: Ghana plans to ban raw bauxite exports by end-2030 (AL Circle)."},
 {"when":"Fri 11-Dec","impact":"Bearish","text":"MACRO: dollar index about 105.61, near a 21-month high; US CPI held at 3.7% y/y; Brent about $88.63 (Trading Economics)."},
 {"when":"Fri 11-Dec","impact":"Bullish","text":"HORMUZ: still effectively closed; Fujairah attacks persist, transfers shift to Oman (Straits brief)."},
]+d['feed'])[:12]

d['news']=[
 {"theme":"LME","horizon":"Immediate","impact":"Mixed","url":W,
  "headline":f"LME ALUMINIUM CASH SPIKES $100 AS THE PROMPT SQUEEZE RETURNS. The Thursday 10-December official put cash at $3,080.00 (+$100.00) and three-month at $2,812.00 (+$1.00), a $268.00 backwardation (from $169.00), the widest since 24-November - a cash-led move with the forward almost flat; visible stock rose 300 t to 210,000 t, the first build after fifteen draws. Copper, nickel, zinc and lead all firmed. November's completed official means were cash ${nov_c:,.2f} and three-month ${nov_m:,.2f}."},
 {"theme":"Premiums","horizon":"0-3 months","impact":"Bearish","url":S_MJ,
  "headline":"Q1-2027 JAPANESE PREMIUM STILL UNSETTLED: producer offers of $195-220/t (14-24% below Q4's $255/t) meet buyer resistance; Marubeni forecasts $100-200/t for Q1 and $100-250/t for 2027, and one buyer cites spot deals below $150/t (MINING.COM/Reuters). A fresh search on 11-December found no settlement."},
 {"theme":"Alumina","horizon":"0-12 months","impact":"Bearish","url":S_NA,
  "headline":"NALCO TO LIFT ALUMINA OUTPUT 38% IN 2027 (AL Circle, 10-December): India's NALCO plans 3.2-3.3 Mt of alumina next year from about 2.4 Mt as a fifth 1 Mt/yr refinery stream ramps up; it expects alumina at $400-420/t, an aluminium surplus of about 1.77 Mt in 2027 on Middle East, Indonesian and Vietnamese capacity, and aluminium at $2,800-2,900/t."},
 {"theme":"Bauxite","horizon":"Structural","impact":"Bullish","url":S_GH,
  "headline":"GHANA PLANS RAW BAUXITE EXPORT BAN BY 2030 (AL Circle): Ghana intends to prohibit raw bauxite and manganese exports by end-2030 under a $1.5bn mineral-processing programme within its $10bn 2027-2030 New Economy plan, with a processing hub proposed at Takoradi."},
 {"theme":"Macro","horizon":"Immediate","impact":"Bearish","url":S_TD,
  "headline":"DOLLAR NEAR 21-MONTH HIGH AS US CPI HOLDS AT 3.7% (Trading Economics, 11-December): November CPI fell 0.1% m/m but annual inflation held at 3.7% (core 2.9%); with the Fed signalling two more quarter-point hikes in 2027, the dollar index sits about 105.61."},
 {"theme":"Smelters","horizon":"0-6 months","impact":"Mixed","url":S_HS,
  "headline":"HILLSIDE SALE GETS CONDITIONAL REGULATOR NOD (AL Circle, 10-December): South Africa's Competition Commission recommended approval, with job-protection, investment and local-supply conditions, of Alcoa's acquisition of South32's Hillside smelter (177 kt in the September quarter); the Competition Tribunal decides and completion is expected in H1-2027."},
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish","url":S_ST,
  "headline":"HORMUZ STILL EFFECTIVELY CLOSED (Straits Daily Brief, 11-December): latest transit count 2 on 6-December (IMF PortWatch, uncorroborated) vs 85 a day pre-crisis; attacks near Fujairah persist and ship-to-ship transfers are moving to Oman (gCaptain); US officials urged shippers to increase transits but offered no added military support; an Iranian claim of a downed US drone is uncorroborated."},
 {"theme":"Energy","horizon":"Immediate","impact":"Bearish","url":S_BR,
  "headline":"BRENT HEADS FOR A WEEKLY LOSS (Trading Economics, 11-December): about $88.63 as a strong supply outlook - record Gulf shipments and surplus forecasts from the IEA, Goldman Sachs and JPMorgan - eased concern over tanker attacks."},
 {"theme":"Energy","horizon":"0-12 months","impact":"Mixed","url":S_PM,
  "headline":"SARAWAK GAS FOR SAMALAJU (AL Circle, 10-December): Petros signed a natural gas supply agreement with Press Metal Bintulu for operations at Samalaju Industrial Park; value and start date were not disclosed."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

d['sources'].insert(0,["Westmetall - LME official prices and stocks, 10-Dec-2026 session (EN and DE overviews agree; all five per-metal tables newest row 10-Dec)",W])
for x in ([L_ST,S_ST],[L_BR,S_BR],[L_TD,S_TD],[L_TE,S_TE],[L_AC,S_AC],[L_GH,S_GH],[L_NA,S_NA],[L_HS,S_HS],[L_PM,S_PM],[L_MJ,S_MJ]): d['sources'].append(x)
for x in ([L_ST,S_ST],[L_TD,S_TD],[L_NA,S_NA],[L_MJ,S_MJ]): d['outlook']['sources'].append(x)

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-12-09',2980.0,2811.0,209700]
ph['rows'][-1]=['2026-12-10',cash,m3,stk]; ph['updated']=RD   # same week w/c 07-Dec: replace
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok',tl,resid,round(share,1),ALR,mh['al'][-1],mh['zn'][-1],mh['pb'][-1])
