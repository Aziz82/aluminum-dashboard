# Daily data refresh - 2026-12-10 (THURSDAY, ~02:45 UTC; before Thursday's ring). Board ROLLED ONE SESSION to the WEDNESDAY 09-Dec LME official.
# Cache-busted EN + DE overviews agree on 09-Dec (Al cash 2,980.00 / 3M 2,811.00 / stock 209,700; MTLE 1.08820); Al/Cu/Ni/Zn/Pb per-metal tables
# all show 09-Dec as newest row with 08-Dec rows matching stored values. Spread WIDENED 135.00 -> 169.00 while three-month FELL (-3.00) -> OPPOSITE direction.
# No EW trigger (2,760 < 2,811 < 2,994.50). Same week (w/c 07-Dec) -> price_history current-week row REPLACED.
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-12-10'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"
S_ST="https://straits.live/briefs/2026-12-10"; L_ST="Straits Daily Brief - Strait of Hormuz, 10-Dec-2026 (listed CLOSED; IMF PortWatch 2 transits on 6-Dec vs 85/day pre-crisis, uncorroborated; 59 AIS-visible vessels holding at 23:30 UTC 9-Dec (a floor); Fujairah tanker attack reported 9-Dec; Bloomberg: tanker shuttling shifting toward Oman; US says sanctions and naval blockade have halted Iranian oil exports; AI-assisted)"
S_BR="https://tradingeconomics.com/commodity/brent-crude-oil"; L_BR="Trading Economics - Brent about $89.49/bbl on 10-Dec-2026 (-0.23%; page stats 89.68); back below $90 as ample supply outweighs Gulf tanker attacks; fifth straight US crude stock build (+2.362 mb); at least three vessels struck near Fujairah since 4-Dec"
S_TD="https://tradingeconomics.com/united-states/currency"; L_TD="Trading Economics - Dollar index about 104.69 on 10-Dec-2026 (+0.10%); Fed raised rates 25 bp; Chair Warsh flagged possible further hikes in 2027 (projections show two more); yields fell on a less-hawkish read; US CPI next"
S_TE="https://tradingeconomics.com/commodity/aluminum"; L_TE="Trading Economics - Aluminum about $2,807.15/t on 09-Dec-2026 (-0.42%; CFD reference, not an official); near the late-November one-year low of $2,775; backwardation narrowed to about $130 from over $400 weeks earlier; Indonesian October exports +31% y/y to over 130 kt"
S_AC="https://www.alcircle.com/news/lme-aluminium-cash-bid-slips-11-50-as-cancelled-warrants-jump-46-75-122283"; L_AC="AL Circle (09-Dec-2026) - LME aluminium cancelled warrants jumped 46.75% to 12,400 t on 08-Dec; live warrants 198,300 t; Platts alumina $400.7/t on 08-Dec; Asian Reference Price $2,820.50/t"
S_US="https://www.alcircle.com/news/us-midwest-aluminium-premium-falls-11-2-in-early-december-as-lme-backwardation-drives-inventory-sales-122285"; L_US="AL Circle (09-Dec-2026) - US Midwest aluminium premium falls 11.2% in early December to about $2,058.68/t (about 93 c/lb) on 04-Dec from $2,318.42/t on 01-Dec, as the LME backwardation drives inventory sales (assessor not named); June peak 119 c/lb"
S_JM="https://www.alcircle.com/news/jamaica-submits-mining-reform-plan-to-cabinet-targets-jamalco-divestment-by-2027-122291"; L_JM="AL Circle (09/10-Dec-2026) - Jamaica submits mining reform plan to Cabinet; targets divestment of the government's Jamalco stake by end-2027; new royalty and tax regime; critical-minerals recovery from bauxite residue"
S_GN="https://www.alcircle.com/news/guinea-approves-financing-agreement-of-350m-for-nimba-mining-s-gac-asset-takeover-122289"; L_GN="AL Circle (09-Dec-2026) - Guinea approves a $350m financing agreement for Nimba Mining's takeover of the GAC bauxite asset"
S_SB="https://www.metal.com/en/newscontent/4EEGLAQ7D5KD5KHLXR426KM5ZUFVZDZVZWNQ4ZQ-chinas-6063-aluminum-billet-inventory-falls-on-december-10"; L_SB="SMM (10-Dec-2026) - China 6063 aluminium billet inventory at major consumption sites 101,000 t on 10-Dec, down week on week"

def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==2949.0 and B['LME 3-month']['cur']==2814.0
nov_c,nov_m,nov_s,nov_sp=B['LME Cash settlement']['avg'],B['LME 3-month']['avg'],B['LME warehouse stock (t)']['avg'],B['Cash-to-3M spread']['avg']
NAV={m['name']:m['avg'] for m in d['metals_detail']}
pc,pm,ps=2949.0,2814.0,210700
cash,m3,stk=2980.0,2811.0,209700
spr=cash-m3; psp=pc-pm; assert spr==169.0 and psp==135.0 and ps-1000==stk
ytd=(m3/3010.5-1)*100
CU=(12195.0,12265.0,336525); NI=(15160.0,15365.0,280938); ZN=(3503.5,3497.5,148075); PB=(1883.5,1890.0,238650)
CU0=(12095.5,12160.0,338925); NI0=(15065.0,15260.0,281046); ZN0=(3481.0,3480.0,144225); PB0=(1858.0,1881.0,239050)
R=d['metals_series']['rows']; assert d['metals_series']['asof']=='2026-12-08'
for k,c0 in (('CU',CU0),('NI',NI0),('ZN',ZN0),('PB',PB0)): assert R[k][-1]==c0[0],k

VER=("COMPILED THURSDAY 10-DECEMBER-2026 ABOUT 02:45 LONDON, BEFORE THURSDAY'S RING. THE BOARD IS THE WEDNESDAY 09-DECEMBER-2026 LME OFFICIAL - THE LATEST PUBLISHED SESSION; it ROLLED ONE SESSION this run (the Tuesday 08-December official is the PREVIOUS column). Thursday's official prints at 13:20 London. "
 "COMPLETENESS CHECKS: (1) the cache-busted Westmetall ENGLISH AND GERMAN overviews were BOTH fetched and AGREE on the full 09-December official for all metals with stocks and FX (EUR/USD MTLE 1.08820); (2) the aluminium, copper, nickel, zinc and lead per-metal daily tables all show 09-December as their newest row and their 08-December rows match the stored values; (3) aluminium stock reconciles (-1,000 t). "
 "The whole board sits on ONE UNIFORM SESSION (09-December). AVERAGE COLUMNS remain the completed NOVEMBER-2026 official means (21 sessions, 02- to 30-November) - the prior-month average.")
ALT=(f" WEDNESDAY 09-DECEMBER (the board): CASH SETTLED $2,980.00, UP $31.00 FROM TUESDAY'S $2,949.00; THREE-MONTH SETTLED $2,811.00, DOWN $3.00 OR {(m3/pm-1)*100:.2f}% FROM $2,814.00 - $51.00 above the 2,760.00 low and $83.00 below the 2,894 weekly 61.8%; $199.50 BELOW the first-published 2026 three-month official of $3,010.50 (year to date {ytd:+.2f}%). "
 "THE BACKWARDATION WIDENED $34.00 TO $169.00 - a fortieth straight backwardation and the twenty-ninth above $15.00. CASH ROSE WHILE THREE-MONTH FELL, SO THE SPREAD WIDENED WHILE THE FORWARD FELL - OPPOSITE DIRECTIONS (prompt tightness, not outright buying). "
 "VISIBLE LME STOCK FELL 1,000 t TO 209,700 t - fifteen straight draws and a NEW SERIES LOW; cancelled warrants jumped 46.75% to 12,400 t on 08-December (AL Circle). The Trading Economics aluminium reference showed about $2,807.15 (-0.42%) on 09-December - a CFD reference, cited in text only.")
d['kpi_cards']=[
 {"label":"LME CASH ($/t)","value":"2,980.0","pos":True,"delta":VER+ALT+f" November's official cash mean was ${nov_c:,.2f}; cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it."},
 {"label":"LME 3-MONTH ($/t)","value":"2,811.0","pos":False,"delta":VER+ALT+" ELLIOTT: three-month eased to 2,811.00, a tenth session holding above the 2,760.00 settlement of 25-November; no rule break and no trigger - the low is a CANDIDATE wave (v) end but is not promoted to a confirmed pivot until a settled close back above 2,994.50 (completed C wave). A settled close below 2,760 resumes wave (v); above 3,097.50 negates the count; daily invalidation of the bearish count remains 3,289."},
 {"label":"CASH-TO-3M SPREAD ($/t)","value":"+169.0","pos":True,"delta":VER+f" CONVENTION: CASH ABOVE THREE-MONTH IS BACKWARDATION; CASH BELOW THREE-MONTH IS CONTANGO. Cash $2,980.00 against three-month $2,811.00 is a $169.00 BACKWARDATION, up $34.00 from $135.00 on 08-December. THREE-MONTH FELL WHILE THE SPREAD WIDENED (OPPOSITE DIRECTIONS). It stays above the published $15.00 reversal condition for a twenty-ninth session and is a fortieth straight backwardation; a contango beyond $24.50 would reverse the structural signal. The completed November mean spread was a ${nov_sp:,.2f} backwardation."},
 {"label":"LME STOCK (t)","value":"209,700","pos":True,"delta":VER+f" VISIBLE LME ALUMINIUM STOCK FELL 1,000 t TO 209,700 t ON 09-DECEMBER - fifteen straight draws and a NEW SERIES LOW; cancelled warrants rose 46.75% to 12,400 t on 08-December (AL Circle). November's mean stock was {nov_s:,} tonnes; the level is {nov_s-stk:,} t below it."},
]
d['benchmark']=[
 {"name":"LME Cash settlement","cur":cash,"prev":pc,"avg":nov_c,"note":VER+ALT+f" AVERAGE COLUMN = the completed NOVEMBER-2026 official cash mean of ${nov_c:,.2f} (21 sessions); cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it. PREVIOUS COLUMN = the 08-December official."},
 {"name":"LME 3-month","cur":m3,"prev":pm,"avg":nov_m,"note":VER+f" THREE-MONTH SETTLED $2,811.00, DOWN $3.00 FROM THE 08-DECEMBER $2,814.00 - $51.00 above the 2,760.00 low, $83.00 BELOW the 2,894 weekly 61.8% and $183.50 BELOW 2,994.50; $199.50 BELOW the 02-January three-month official (year-to-date {ytd:+.2f}%). AVERAGE COLUMN = the completed NOVEMBER-2026 official three-month mean of ${nov_m:,.2f}; three-month sits ${abs(nov_m-m3):,.2f} "+("below" if m3<nov_m else "above")+" it."},
 {"name":"LME warehouse stock (t)","cur":stk,"prev":ps,"avg":nov_s,"note":VER+f" STOCK DOWN 1,000 t TO 209,700 t on 09-December - fifteen straight draws and a NEW SERIES LOW. AVERAGE COLUMN = the November-2026 mean of {nov_s:,} tonnes; level {nov_s-stk:,} tonnes below it."},
 {"name":"Cash-to-3M spread","cur":spr,"prev":psp,"avg":nov_sp,"note":VER+f" A $169.00 BACKWARDATION, UP $34.00 FROM $135.00 ON 08-DECEMBER. CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. AVERAGE COLUMN = the November-2026 mean spread of ${nov_sp:,.2f}. On 09-December cash rose $31.00 while three-month fell $3.00, so the spread WIDENED in the OPPOSITE direction to the forward. REVERSAL CONDITION (a BACKWARDATION BEYOND $15.00 on a settled official): confirmed 23-October, lost 27-October, regained 28-October, lost 29-October, regained 30-October, held every session since - latest $144.00, $135.00 and $169.00."},
 {"name":"EUR/USD LME fixing","cur":1.0882,"prev":1.0847,"avg":1.1465,"note":VER+" THE LME EURO FIXING WAS 1.08820 ON 09-DECEMBER (08-December 1.08470); the dollar index was about 104.69 on 10-December after the Fed's 25 bp hike (Trading Economics). PREVIOUS COLUMN = the 08-December fixing. AVERAGE CAVEAT: this cell still carries the AUGUST-2026 mean (1.1465) because a full later-month fixing series was not available from the public source; it is labelled rather than estimated."},
]
d['outlook']['forward_path']=[
 {"tenor":"Cash (09-Dec official)","price":"2,980.0","basis":"THE WEDNESDAY 09-DECEMBER-2026 OFFICIAL CASH SETTLEMENT OF $2,980.00, UP $31.00 (08-December $2,949.00). Next print Thursday 10-December 13:20 London."},
 {"tenor":"3-month (09-Dec official)","price":"2,811.0","basis":"THE 09-DECEMBER-2026 OFFICIAL THREE-MONTH OF $2,811.00, DOWN $3.00 - $51.00 above the 2,760.00 low and $83.00 below 2,894."},
 {"tenor":"Cash-to-3M structure","price":"+169.0 (BACKWARDATION)","basis":"A $169.00 BACKWARDATION, widened from $135.00; cash rose while the forward fell - spread and forward moved in OPPOSITE directions."},
 {"tenor":"Visible LME stock","price":"209,700 t","basis":f"DOWN 1,000 t on 09-December, fifteen straight draws and a new series low; November mean {nov_s:,} t."},
]
d['outlook']['curve_note']=("THE PROMPT PREMIUM WIDENED AGAIN. On the 09-December official cash $2,980.00 sits $169.00 ABOVE three-month $2,811.00, a BACKWARDATION widened from $135.00 on 08-December and $144.00 on 07-December (the LME cut its aluminium Tom-Next lending threshold from 50% to 30% on 25-November). "
 "CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. Since 30-October every session has been a backwardation above $15.00; the recent sequence read $103.00, $155.50, $144.00, $135.00 and now $169.00. "
 f"READ: cash rose $31.00 while the forward fell $3.00 - the spread and the three-month moved in OPPOSITE directions - as visible stock drew for a fifteenth session to a 209,700 t series low and cancelled warrants jumped. The completed November mean spread was ${nov_sp:,.2f}; a contango beyond $24.50 would be the bearish structural confirmation.")
assert d['chart_price_axis']==[2600,3450] and d['chart_stock_axis']==[180000,255000]
ls=d['lme_series']; assert ls[-1][0]=='08-Dec' and len(ls)==15
d['lme_series']=ls[1:]+[["09-Dec",cash,m3,stk]]
assert all(180000<r[3]<255000 and 2600<r[1]<3450 and 2600<r[2]<3450 for r in d['lme_series'])
d['metals_board']=[
 {"name":"Aluminium","price":m3,"day":round((m3/pm-1)*100,2),"ytd":round(ytd,2)},
 {"name":"Copper","price":CU[1],"day":round((CU[1]/CU0[1]-1)*100,2),"ytd":round((CU[1]/12511-1)*100,2)},
 {"name":"Nickel","price":NI[1],"day":round((NI[1]/NI0[1]-1)*100,2),"ytd":round((NI[1]/16915-1)*100,2)},
 {"name":"Zinc","price":ZN[1],"day":round((ZN[1]/ZN0[1]-1)*100,2),"ytd":round((ZN[1]/3130.5-1)*100,2)},
 {"name":"Lead","price":PB[1],"day":round((PB[1]/PB0[1]-1)*100,2),"ytd":round((PB[1]/2008-1)*100,2)}]
mh=d['metals_history']; assert mh['labels'][-1]=='now'
mh['al'][-1]=round(mh['al'][-1]*m3/pm,1); mh['cu'][-1]=round(mh['cu'][-1]*CU[1]/CU0[1],1); mh['ni'][-1]=round(mh['ni'][-1]*NI[1]/NI0[1],1)
ZN6=[3707.0,3711.0,3525.5,3538.5,3506.0,3481.0]; PB6=[1843.0,1856.0,1837.5,1860.0,1857.0,1858.0]   # Dec MTD 6 -> 7 sessions
mh['zn'][-1]=round(mh['zn'][-1]*((sum(ZN6)+ZN[0])/7)/(sum(ZN6)/6),1); mh['pb'][-1]=round(mh['pb'][-1]*((sum(PB6)+PB[0])/7)/(sum(PB6)/6),1)
ms=d['metals_series']
for k,c in (('CU',CU),('NI',NI),('ZN',ZN),('PB',PB)): R[k]=R[k][1:]+[c[0]]; assert len(R[k])==15
ms['asof']='2026-12-09'
ms['basis']=("Last fifteen PUBLISHED LME official cash sessions per metal, ending WEDNESDAY 09-DECEMBER-2026 (the latest published session). THE WINDOW ROLLED ONE SESSION THIS RUN: 18-November dropped and 09-December appended, so the window is 19-November to 09-December. The 09-December points were read directly from the Westmetall copper, nickel, zinc and lead per-metal tables on 10-December, whose 08-December rows match the stored series.")
ms['src']=["Westmetall - LME official cash settlements, per-metal tables and English/German overviews (09-December-2026 session)",W]
AVGNOTE=" AVERAGE COLUMN: the completed NOVEMBER-2026 mean of official cash (21 sessions, 02- to 30-November, from the Westmetall per-metal table) - the prior-month average for December. No reference or contract-for-difference mark is used in this panel."
def chg(a,b): return "unchanged" if a==b else f"{'up' if a>b else 'down'} ${abs(a-b):,.2f} or {abs(a/b-1)*100:.2f}%"
MD=[
 ("Copper",CU,CU0," STRUCTURE: a $70.00 CONTANGO (08-December a $64.50 contango). Stock fell 2,400 t to 336,525 t."),
 ("Nickel",NI,NI0," STRUCTURE: CONTANGO $205.00 (08-December $195.00). Stock fell 108 t to 280,938 t."),
 ("Zinc",ZN,ZN0," STRUCTURE: a $6.00 BACKWARDATION (cash above three-month; 08-December a $1.00 backwardation). Stock rose 3,850 t to 148,075 t. Zinc remains the strongest metal on this board year to date."),
 ("Lead",PB,PB0," STRUCTURE: CONTANGO $6.50 (08-December $23.00). Stock fell 400 t to 238,650 t."),
]
CROSS=(f" CROSS-METAL 09-DECEMBER: broadly firmer - three-month aluminium {(m3/pm-1)*100:+.2f}%, copper {(CU[1]/CU0[1]-1)*100:+.2f}%, nickel {(NI[1]/NI0[1]-1)*100:+.2f}%, zinc {(ZN[1]/ZN0[1]-1)*100:+.2f}% and lead {(PB[1]/PB0[1]-1)*100:+.2f}%, ahead of the Fed's 25 bp hike later on 9-December; the dollar index was about 104.69 on 10-December (Trading Economics). The LME euro fixing was 1.0882.")
d['metals_detail']=[{"name":n,"cash":c[0],"m3":c[1],"avg":NAV[n],"src":VER+AVGNOTE+f" {n.upper()} 09-DECEMBER: cash ${c[0]:,.2f}, {chg(c[0],c0[0])} from 08-December; three-month ${c[1]:,.2f}, {chg(c[1],c0[1])}."+txt+f" November cash mean ${NAV[n]:,.2f}; cash sits ${abs(c[0]-NAV[n]):,.2f} "+("above" if c[0]>NAV[n] else "below")+" it."+CROSS,"src_url":W} for (n,c,c0,txt) in MD]

for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1][0]=='08-Dec' and i['hist'][0][0]=='18-Nov'
        i['hist']=i['hist'][1:]+[["09-Dec",CU[0]]]; assert i['hist'][0][0]=='19-Nov' and [v for _,v in i['hist']]==R['CU']
        i['val']="~12,265.00 (3M); 12,195.00 (cash) $/t"; i['ratio']="~12,195.00 $/t cash vs LME 3M 12,265.00 $/t"; i['trend']='up'
        i['src']=("LME official cash settlement, rolled ONE SESSION to the WEDNESDAY 09-DECEMBER-2026 session at $12,195.00 (08-December $12,095.50). 18-November dropped and 09-December appended, so the series is the last fifteen published official cash sessions, 19-November to 09-December - the same window as the LME Board sparklines. Official settlement only, from the Westmetall copper per-metal table. "
                  f"Copper structure for context: a $70.00 contango on 09-December; stock 336,525 t; November official cash mean ${NAV['Copper']:,.2f}.")
d['inputs_summary']=("UPDATE 10-DECEMBER: Copper rolled one session to the Wednesday 09-December LME official cash of $12,195.00 (window 19-November to 09-December). No new carbon, fluoride, silicon or magnesium mark was located on SMM or AL Circle (gaps stay gaps). Alumina: AL Circle reports Platts alumina at $400.7/t on 08-December. Energy: Brent slipped back below $90 (about $89.49 on 10-December) as supply signals outweighed Gulf tanker attacks (Trading Economics). "+d['inputs_summary'])

tl=0.5*cash; resid=2403-tl; share=tl/2403*100
N1="COMPILED WEDNESDAY 09-DECEMBER-2026 BEFORE THE WEDNESDAY RING (LME BOARD ROLLED TO THE TUESDAY 08-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)."
X1="COMPILED THURSDAY 10-DECEMBER-2026 BEFORE THE THURSDAY RING (LME BOARD ROLLED TO THE WEDNESDAY 09-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS)."
ALR=f"{404/m3*100:.2f}%"
REPL=[(N1,X1),
 ("0.50 times the 08-December official cash of $2,949.00, or $1,474.50, DOWN $5.75 against the 07-December figure used previously",f"0.50 times the 09-December official cash of $2,980.00, or ${tl:,.2f}, UP ${tl-1474.5:,.2f} against the 08-December figure used previously"),
 ("residual market leg of $928.50, so 61.4%",f"residual market leg of ${resid:,.2f}, so {share:.1f}%"),
 ("against the 08-December aluminium three-month of $2,814.00 is 14.36%",f"against the 09-December aluminium three-month of $2,811.00 is {ALR}"),
 ("REVIEWED 09-DECEMBER: no newer public disclosure","REVIEWED 10-DECEMBER: no newer public disclosure"),
 ("REVIEWED 09-DECEMBER. NO NEW DATED","REVIEWED 10-DECEMBER. NO NEW DATED")]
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

# premium drivers: replace the stale Sept China-semis driver with the fresh US Midwest public mark (context, assessor not named; rows not substituted)
pdv=d['premium_drivers']; assert pdv[1]['t'].startswith('Chinese semis exports')
pdv[1]={"t":"The backwardation is now draining the US Midwest premium too",
 "d":"AL Circle (09-December) reports the US Midwest aluminium premium fell about 11.2% in early December, from about $2,318/t on 01-December to about $2,059/t (about 93 US cents/lb) on 04-December, against a June peak of 119 cents/lb, as the widening LME backwardation raised the cost of holding metal and pushed inventory sales; softer end-use demand and shifting tariff expectations (possible Canadian relief, a possible Mexico interim deal) also weighed. The article does not name the assessor, so the US rows in this panel are NOT substituted - the figure is context. WHY IT MATTERS: with the tariff leg fixed at 50% of LME cash, falls in the duty-paid premium come out of the market leg.",
 "src":[L_US,S_US]}
d['premium_outlook']=("UPDATE 10-DECEMBER: NO Q1-2027 SETTLEMENT YET (extended search found no report of an agreed Q1 premium); producer offers remain $195-220/t against a Marubeni forecast of $100-200/t. US Midwest premiums fell about 11.2% in early December as the LME backwardation drove inventory sales (AL Circle, 09-December; assessor not named). "+d['premium_outlook'])

d['lme_commentary']=("CASH JUMPS, FORWARD SLIPS; PROMPT PREMIUM WIDENS AS STOCKS KEEP DRAWING. Wednesday 09-December: cash $2,980.00 (+$31.00), three-month $2,811.00 (-$3.00), backwardation $169.00 (from $135.00) - the spread and the forward moved in OPPOSITE directions - and visible stock 209,700 t, a fifteenth straight draw and a new series low; cancelled warrants jumped 46.75% to 12,400 t on 08-December (AL Circle). "
 "Three-month is a tenth session above the 2,760.00 low and below the 2,894 weekly 61.8%. Base metals firmed (copper +0.86%, nickel +0.69%, zinc +0.50%, lead +0.48% on three-month). The Fed raised rates 25 bp and Chair Warsh flagged possible further hikes in 2027; the dollar index was about 104.69 on 10-December. "
 f"Average columns are the completed November means (cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}); three-month sits ${nov_m-m3:,.2f} below its November average. Upstream, Platts alumina at $400.7/t (08-December, AL Circle) puts the alumina-to-metal ratio near {400.7/m3*100:.2f}%.")
d['net_read']=("NET: BEARISH-TO-NEUTRAL ON THE FORWARD; PROMPT SUPPORT STRENGTHENING. Against: three-month at $2,811.00, $199.50 below the 2026 starting official and under the 2,894 weekly 61.8% and its November mean; a 25 bp Fed hike with more signalled for 2027; Q1-2027 Japanese premium offers of $195-220/t against a $100-200/t Marubeni forecast; US Midwest premiums down about 11% in early December; Gulf and Indonesian supply returning (EGA 75% restored; Indonesian October exports +31% y/y per Trading Economics). "
 "Supportive: a $169.00 backwardation, visible stock at a 209,700 t series low after fifteen draws with cancelled warrants rising, alumina above $400/t, and Hormuz still closed with attacks around Fujairah.")
d['bottom_line']=("BOTTOM LINE: the board rolled to Wednesday 09-December - cash $2,980.00 (+$31.00), three-month $2,811.00 (-$3.00, $51.00 above the 2,760.00 low), a $169.00 backwardation and visible stock at a 209,700 t series low. "
 "Scenario weights hold at 10% bull / 30% base / 60% bear (no pre-registered trigger fired). A settled close back above 2,994.50 would mark a completed C wave; below 2,760 resumes wave (v); above 3,097.50 negates the count; daily invalidation 3,289. Next print Thursday 10-December 13:20 London; US CPI is next after the Fed's 25 bp hike; Q1-2027 MJP offers are $195-220/t against a Marubeni forecast of $100-200/t, with no settlement yet.")
c2=d['commercial']
a0=c2.find("FIRST, THE PROMPT PREMIUM"); a1=c2.find("SECOND,",a0); assert a0>=0 and a1>a0
c2=c2[:a0]+"FIRST, THE PROMPT PREMIUM WIDENED AGAIN: on 09-December cash settled $2,980.00 and three-month $2,811.00, leaving a $169.00 backwardation (from $135.00 on 08-December and $144.00 on 07-December); nearby metal carries a large premium over forward metal, so there is no carry reward for holding stock, visible LME stock drew for a fifteenth session to a 209,700 t series low and cancelled warrants jumped 46.75% (AL Circle). "+c2[a1:]
o="the tariff leg of the US Midwest duty-paid premium is $1,474.50 on 08-December cash, 61.4% of the $2,403/t premium."
assert o in c2; c2=c2.replace(o,f"the tariff leg of the US Midwest duty-paid premium is ${tl:,.2f} on 09-December cash, {share:.1f}% of the $2,403/t premium.")
b0=c2.find("FOURTH, WATCH THE CALENDAR: "); b1=c2.find("; the dollar index near",b0); assert b0>=0 and b1>b0
c2=c2[:b0]+"FOURTH, WATCH THE CALENDAR: three-month at $2,811.00 and cash at $2,980.00 on 09-December; the Fed raised rates 25 bp with further hikes flagged for 2027 and US CPI is next (Trading Economics 10-December); Q1-2027 Japanese premium talks (offers $195-220/t, Marubeni forecast $100-200/t, no settlement); the EU's 31-December review point on US duties above 15% on steel and aluminium derivatives; and the EU's provisional extension of CBAM to 417 downstream products, including aluminium goods, from 2028 (AL Circle, 02-December)"+c2[b1:]
d['commercial']=c2

OLD="HELD 09-DECEMBER AT 10/30/60: the 08-December official eased three-month to $2,814.00 (-$2.50), still between the 2,760.00 low and the 2,994.50 reversal trigger, so no pre-registered trigger fired; the backwardation narrowed to $135.00. "
NEW="HELD 10-DECEMBER AT 10/30/60: the 09-December official eased three-month to $2,811.00 (-$3.00), still between the 2,760.00 low and the 2,994.50 reversal trigger, so no pre-registered trigger fired; the backwardation widened to $169.00 as cash rose. "
for s in d['outlook']['scenarios']:
    assert s['prob']=={'Bull':'10%','Base':'30%','Bear':'60%'}[s['case']] and s['drivers'].startswith(OLD)
    s['drivers']=NEW+s['drivers'][len(OLD):]
for k in ('bull','base','bear'): d['outlook']['scenario_paths'][k][0]=m3

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('THE CONTANGO RISK'):
        r['risk']+=" UPDATE 10-DECEMBER: the backwardation widened to $169.00 on 09-December (from $135.00); $193.50 from a $24.50 contango. Trend held at DOWN."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('THE STOCK DRAWDOWN'):
        r['risk']+=" UPDATE 10-DECEMBER: stock fell 1,000 t to 209,700 t on 09-December, a fifteenth straight draw and a new series low; cancelled warrants jumped 46.75% to 12,400 t on 08-December (AL Circle). Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE COST FLOOR'):
        r['risk']+=" UPDATE 10-DECEMBER: Brent slipped back to about $89.49 on 10-December on ample-supply signals (Trading Economics); Platts alumina $400.7/t on 08-December (AL Circle). Trend held at DOWN."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('STRAIT OF HORMUZ'):
        r['risk']+=" UPDATE 10-DECEMBER: Straits Daily Brief - listed CLOSED; 2 transits on 6-December (IMF PortWatch, uncorroborated) and 59 AIS-visible vessels holding (a floor); a tanker attack near Fujairah reported 9-December, with tanker shuttling shifting toward Oman (Bloomberg via the brief); at least three vessels struck near Fujairah since 4-December (Trading Economics). Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE FEDERAL RESERVE PATH'):
        r['risk']+=" UPDATE 10-DECEMBER: the Fed raised rates 25 bp; Chair Warsh said further increases are possible in 2027 and projections show two more quarter-point hikes, though yields fell on a less-hawkish read; the dollar index about 104.69; US CPI next (Trading Economics). Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE GULF SUPPLY PICTURE'):
        r['risk']+=" UPDATE 10-DECEMBER: no new Gulf producer disclosure; EGA smelter restoration stays 75% (full Q1-2027). Trend held at FLAT."; r['trend']='flat'; hit+=1
assert hit==6,hit
hc=0
for cat in d['outlook']['catalysts']:
    if cat['date']=='Daily, from Wed 09-Dec':
        hc+=1; cat['date']='Daily, from Thu 10-Dec'
        cat['event']=("WEDNESDAY 09-DECEMBER OFFICIAL: cash $2,980.00 (+$31.00); three-month $2,811.00 (-$3.00; $51.00 above the 2,760.00 low); backwardation $169.00; stock a new 209,700 t low. NEXT: Thursday 10-December official (13:20 London) - whether three-month holds above 2,760 (a settled close below resumes wave (v)) or recovers toward 2,894 and 2,994.50 (a settled close above it marks a completed C wave); whether the backwardation holds above $15.00; above 3,097.50 negates the count; invalidation 3,289. The Fed hiked 25 bp on 9-December; US CPI is next.")
    if cat['date']=='Dec 2026' and cat['event'].startswith('Q1-2027 JAPANESE'):
        cat['event']+=" UPDATE 10-DECEMBER: still no settlement found on an extended search; offers $195-220/t."; hc+=1
assert hc==2,hc
d['outlook']['ai_analysis'].insert(0,"THURSDAY 10-DECEMBER ON THE WEDNESDAY 09-DECEMBER OFFICIAL: cash rose $31.00 to $2,980.00 while three-month slipped $3.00 to $2,811.00, widening the backwardation to $169.00 - spread and forward moved in OPPOSITE directions - and visible stock drew for a fifteenth session to a 209,700 t series low as cancelled warrants jumped. Base metals firmed; the Fed hiked 25 bp and signalled more for 2027. US Midwest premiums fell about 11% in early December; no Q1 MJP settlement. Weights hold at 10/30/60.")

# ---- ELLIOTT WAVE ----
st=d['ew']['short_term']; nx=st['now_x']
st['proj']={'bull':[[nx,m3],[0.99997,2994.5],[1.0,3100]],'base':[[nx,m3],[0.99997,2894],[1.0,2950]],'bear':[[nx,m3],[0.99997,2760],[1.0,2700]]}
st['fwd_pivots'][0]['w']=("COUNT HELD 10-DECEMBER: three-month settled 2,811.00 on 09-December (-3.00), a tenth settle above the 2,760.00 low of 25-November (sequence 2,820.50, 2,835.50, 2,806.00, 2,818.00, 2,845.00, 2,807.50, 2,842.00, 2,816.50, 2,814.00, 2,811.00) - a sideways, overlapping base inside the 2,700-2,850 objective zone, capped repeatedly near 2,845. Cardinal rules intact - wave (ii) at 3,289 below the 3,374 origin, wave (iii) ($294.50) longer than wave (i) ($191), wave (iv) at 3,097.50 clear of the 3,183 wave (i) low. 2,760 remains the CANDIDATE wave (v) end; a settled close above 2,994.50 confirms a completed C wave. A settled close back below 2,760 resumes wave (v) toward 2,750-2,700; above 3,097.50 negates this count.")
lt=d['ew']['long_term']
lt['proj']={'bull':[[lt['now_x'],m3],[0.78,3200],[0.9,3400],[1.0,3550]],'base':[[lt['now_x'],m3],[0.78,2900],[0.9,2980],[1.0,3080]],'bear':[[lt['now_x'],m3],[0.8,2633],[1.0,2550]]}
EWP=("REVIEWED 10-DECEMBER ON THE 09-DECEMBER OFFICIAL - COUNT HELD: three-month settled 2,811.00 (-3.00), a tenth session above the 2,760.00 low, near the lower half of the 2,806-2,845 range - a sideways, overlapping structure that fits a corrective base after a wave (v) low; the drift lower in the forward while cash jumped shows the strength is prompt-led, and the repeated cap near 2,845 keeps the alternate alive. "
 "BASE CASE (about 60%): wave (v) - and the C wave from 3,374 - completed near 2,760, with a corrective rebound toward 2,894 then 2,994.50-3,097.50; a settled close above 2,850 would be the first sign of it. ALTERNATE (about 40%): the range is a minor fourth within an unfinished wave (v); a settled close below 2,760 targets 2,700 and 2,633. INVALIDATION: of the count, a settled close above 3,097.50; of the bearish C-wave count, 3,289. Confidence low. ")
EWL=("REVIEWED 10-DECEMBER: the week w/c 07-December is trading at 2,811.00 on the Wednesday official, still inside the 2,700-2,850 completion zone for the correction of the 2,300-3,855 advance and above 2,750; the last completed weekly close was 2,842.00 (04-December). The base case (about 65%) holds and the alternate toward the 78.6% retracement near 2,633 stays at about 35%. A weekly close above 2,994.50 would favour a completed correction; a weekly close below 2,750 would raise the alternate; the base case loses preference only on a weekly close above 3,110. Confidence moderate. ")
for k,pfx in (('short_term',EWP),('long_term',EWL)):
    w=d['ew'][k]['writeup']; assert w.startswith('REVIEWED 09-DECEMBER'),k
    d['ew'][k]['writeup']=pfx+w[w.index('REVIEWED 05-DECEMBER'):]
d['ew']['updated']=RD

M={m['name']:m for m in d['macro']}
M['Brent crude ($/bbl)'].update(value="89.49",day="about $89.49 on 10-December (-0.23%, Trading Economics; page stats 89.68), back below $90",
 note="REFRESHED THURSDAY 10-DECEMBER-2026 (Trading Economics): Brent fell back below $90 toward multi-month lows as signs of ample supply outweighed Gulf tanker attacks; Gulf exports continue, analysts expect a 2027 surplus, US crude stocks rose 2.362 mb (fifth straight build); at least three vessels struck near Fujairah since 4-December. SOURCE: "+S_BR)
M['US dollar index (DXY)'].update(value="104.69",day="about 104.69 on 10-December (+0.10%, Trading Economics)",
 note="REFRESHED THURSDAY 10-DECEMBER-2026 (Trading Economics): the Fed raised rates 25 bp as expected; Chair Warsh said further increases are possible in 2027 and projections show two more quarter-point hikes; yields fell on a less-hawkish read and some traders price a cut in H2-2027; the dollar gave back a move to about 105.2; US CPI next. SOURCE: "+S_TD)
M['EUR/USD'].update(value='1.08820',day="LME fixing on 09-December, up from 1.08470 on 08-December",note="REFRESHED THURSDAY 10-DECEMBER-2026 to the 09-December LME fixing via Westmetall, the same session as the LME board.")

for p in d['producer_status']:
    p['asof']=RD
    if p['name'].startswith('US / Canada trade policy'):
        p['update']=("UPDATED 10-DECEMBER: AL Circle (09-December) reports shifting US tariff expectations - possible relief for Canadian metal and a possible interim Mexico trade deal to cut Section 232 tariffs - among the drivers of an 11.2% early-December fall in the US Midwest premium; no change to the 50% Section 232 headline rate was found in public sources (Proclamation of 02-April-2026). "+p['update'])
        p['src']=[L_US,S_US]

C=d['caveats']
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE WEDNESDAY 09-DECEMBER-2026 LME OFFICIAL, the latest published session. THIS THURSDAY 10-DECEMBER RUN IS COMPILED AT ABOUT 02:45 LONDON, BEFORE TODAY'S RING (Thursday's official prints at 13:20 London), so Wednesday's official is the latest published figure - nothing was estimated or taken intraday. The board rolled ONE session this run (08-December forms the previous column). "
 "The Trading Economics aluminium reference (about $2,807.15, -0.42% on 09-December) is a reference, not an official, and is cited in text only.")
C[1]=("SOURCE CHECK THIS RUN (10-DECEMBER): the cache-busted Westmetall ENGLISH AND GERMAN overviews were both fetched and AGREE on the full 09-December session (aluminium cash 2,980.00, three-month 2,811.00, stock 209,700; copper 12,195.00/12,265.00; nickel 15,160.00/15,365.00; zinc 3,503.50/3,497.50; lead 1,883.50/1,890.00; tin 42,010.00/42,000.00; EUR/USD MTLE 1.08820). All five per-metal tables were fetched and show 09-December as their newest row.")
C[2]=("COMPENSATING CHECKS: the aluminium, copper, nickel, zinc and lead per-metal tables' 08-December (and aluminium's 04- and 07-December) rows match the stored series; aluminium's 09-December stock change (-1,000 t) reconciles with the stored 08-December stock.")
C[3]=("STOCK CHANGES 09-December: aluminium -1,000 to 209,700 (fifteen straight draws, new series low); copper -2,400 to 336,525; nickel -108 to 280,938; zinc +3,850 to 148,075; lead -400 to 238,650; tin +35 to 3,440.")
C[4]=(f"THE WHOLE BOARD SITS ON ONE UNIFORM SESSION (09-December) AND NO INTRADAY OR UNOFFICIAL MARK IS USED IN IT. LME AVERAGE COLUMNS are the completed NOVEMBER-2026 official means (the prior month; 21 sessions) - aluminium cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}, stock {nov_s:,} t, spread ${nov_sp:,.2f}; copper ${NAV['Copper']:,.2f}, nickel ${NAV['Nickel']:,.2f}, zinc ${NAV['Zinc']:,.2f}, lead ${NAV['Lead']:,.2f}. The EUR/USD average cell still carries the August mean and is labelled as such. Zinc and lead in the history chart use the DECEMBER month-to-date cash average (seven sessions, 01-09 December) as their latest point. "
 "The price chart axis (floor 2,600 / ceiling 3,450) brackets cash 2,980.00 and three-month 2,811.00; the stock chart axis floor of 180,000 t leaves 29,700 t headroom below visible stock of 209,700 t; both are re-checked each run.")
C[5]="SPREAD CONVENTION, STATED EVERY RUN BECAUSE IT IS THE MOST MISREAD FIGURE ON THE PAGE: cash ABOVE three-month is BACKWARDATION; cash BELOW three-month is CONTANGO. Cash $2,980.00 against three-month $2,811.00 is therefore a $169.00 BACKWARDATION, up from $135.00 on 08-December. On 09-December the spread WIDENED while three-month FELL - OPPOSITE directions (cash rose $31.00). The dashboard uses the settled officials only."
hit=0
for i,cv in enumerate(C):
    if cv.startswith("MACRO ROWS ARE MIXED-SESSION"):
        C[i]=("MACRO ROWS ARE MIXED-SESSION AND LABELLED: Brent (about $89.49 on Trading Economics for 10-December; page stats 89.68) and the dollar index (about 104.69, 10-December) are early-session readings; TTF and the US ten-year row are CARRIED from earlier sessions (not re-fetched). Trading Economics prices are contract-for-difference references, not official benchmarks. The Straits Daily Brief (10-December) is AI-assisted; its transit count (2 on 6-December) is uncorroborated by any maritime authority, its AIS holding count (59) is a floor, and attributions of tanker strikes are reported claims, not independently confirmed."); hit+=1
    elif cv.startswith("FETCH NOTE"):
        C[i]=("FETCH NOTE 10-DECEMBER (THURSDAY, PRE-RING): the authorised mining.com search page returned HTTP 403; per the fallback rule it was not retried by other means, and WebSearch was used instead (no newer aluminium item beyond AL Circle's was found). Westmetall EN and DE overviews and all five per-metal tables, Trading Economics aluminium/Brent/dollar, AL Circle news (items dated 09-December), SMM news (billet inventory 10-December; no carbon/fluoride/silicon/magnesium marks) and the Straits Daily Brief (10-December) were fetched. Q1-2027 JAPANESE PREMIUM: a fresh extended web search found NO settlement; producer offers remain $195-220/t, so the offer band is carried as pending. US MIDWEST: AL Circle's ~$2,059/t (04-December) mark names no assessor, so it is cited as context and the US premium rows are carried unchanged. Only the Copper hist roll was appended to inputs; no earnings_history back-fill this run."); hit+=1
assert hit==2,hit

d['so_what']={"line":"Aluminium's prompt tightness deepened on Wednesday 9 December - cash jumped $31 to $2,980 while three-month slipped $3 to $2,811, widening the backwardation to $169 as LME stocks fell for a fifteenth day to a new 209,700 t low - while the Fed hiked 25 bp and US premiums keep falling.",
 "points":[
 "WHAT MOVED: the board rolled to Wednesday 09-December. Cash rose $31.00 to $2,980.00 and three-month fell $3.00 to $2,811.00, so the backwardation (cash above three-month) widened to $169.00 from $135.00 - spread and forward moved in OPPOSITE directions. Visible LME stock fell 1,000 t to a 209,700 t series low and cancelled warrants jumped 46.75%; copper, nickel, zinc and lead all firmed.",
 "WHY: nearby metal is scarce on the exchange (fifteen straight draws, more metal queued for removal), which lifts cash; the forward stays heavy on the supply outlook (Indonesian exports up 31% y/y, Gulf restarts, Chinese output above 46 Mt) and a firmer-for-longer Fed - which hiked 25 bp and flagged more for 2027.",
 "48H DEVELOPMENTS: US Midwest premiums fell about 11% in early December as the backwardation pushed inventory sales (AL Circle). Hormuz stays closed, with tanker attacks near Fujairah shifting shuttling toward Oman, but Brent slipped back below $90 on supply signals. Still no Q1-2027 Japanese premium settlement (offers $195-220/t).",
 "WHAT TO WATCH: Thursday's official against $2,760 (a settle below resumes the decline) and $2,850-2,894 / $2,994.50 (a settle above $2,994.50 would mark a low); US CPI; whether the backwardation keeps widening; the Q1-2027 MJP settlement."]}

d['feed']=([
 {"when":"Wed 09-Dec","impact":"Mixed","text":"09-DECEMBER OFFICIAL: cash $2,980.00 (+$31.00); three-month $2,811.00 (-$3.00); backwardation $169.00 (from $135.00); stock -1,000 t to a new 209,700 t low."},
 {"when":"Wed 09-Dec","impact":"Bearish","text":"PREMIUMS: US Midwest premium down about 11.2% in early December to about $2,059/t as the LME backwardation drives inventory sales (AL Circle)."},
 {"when":"Wed 09-Dec","impact":"Bullish","text":"LME: aluminium cancelled warrants +46.75% to 12,400 t on 08-Dec; Platts alumina $400.7/t (AL Circle)."},
 {"when":"Thu 10-Dec","impact":"Bearish","text":"MACRO: Fed hiked 25 bp, more flagged for 2027; dollar index about 104.69; Brent back below $90 (Trading Economics)."},
 {"when":"Thu 10-Dec","impact":"Bullish","text":"HORMUZ: still closed; tanker attack near Fujairah, shuttling shifts toward Oman; 59 vessels holding (Straits brief)."},
]+d['feed'])[:12]

d['news']=[
 {"theme":"LME","horizon":"Immediate","impact":"Mixed","url":W,
  "headline":f"LME ALUMINIUM CASH JUMPS AS STOCKS HIT ANOTHER LOW. The Wednesday 09-December official put cash at $2,980.00 (+$31.00) and three-month at $2,811.00 (-$3.00), a $169.00 backwardation (from $135.00) - spread and forward moved in opposite directions; visible stock fell to a 209,700 t series low after fifteen straight draws. Copper, nickel, zinc and lead all firmed. November's completed official means were cash ${nov_c:,.2f} and three-month ${nov_m:,.2f}."},
 {"theme":"Premiums","horizon":"0-3 months","impact":"Bearish","url":S_US,
  "headline":"US MIDWEST PREMIUM FALLS 11.2% IN EARLY DECEMBER (AL Circle, 09-December): the premium slid from about $2,318/t on 01-December to about $2,059/t (about 93 c/lb) on 04-December, well below June's 119 c/lb peak, as the widening LME backwardation made holding metal costly and drove inventory sales; softer demand and shifting tariff expectations (possible Canadian relief, a possible Mexico interim deal) also weighed. The article does not name the assessor."},
 {"theme":"LME","horizon":"Immediate","impact":"Bullish","url":S_AC,
  "headline":"CANCELLED WARRANTS JUMP 46.75% (AL Circle, 09-December): LME aluminium cancelled warrants rose to 12,400 t on 08-December from 8,450 t while live warrants fell to 198,300 t, signalling more metal queued to leave LME sheds; Platts alumina settled at $400.7/t."},
 {"theme":"Macro","horizon":"Immediate","impact":"Bearish","url":S_TD,
  "headline":"FED HIKES 25 BP, FLAGS MORE FOR 2027 (Trading Economics, 10-December): Chair Warsh said further increases are possible next year and projections show two more quarter-point hikes, but yields fell on a less-hawkish read; the dollar index eased to about 104.69 after touching about 105.2. US CPI is next."},
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish","url":S_ST,
  "headline":"HORMUZ: ATTACKS SHIFT TANKER TRAFFIC TOWARD OMAN (Straits Daily Brief, 10-December): the strait is listed closed - 2 transits on 6-December (IMF PortWatch, uncorroborated) vs 85 a day pre-crisis - with 59 AIS-visible vessels holding (a floor); a tanker attack near Fujairah was reported on 9-December and Bloomberg reports shuttling moving toward Oman; the US says sanctions and its naval blockade have halted Iranian oil exports."},
 {"theme":"Energy","horizon":"Immediate","impact":"Bearish","url":S_BR,
  "headline":"BRENT BACK BELOW $90 (Trading Economics, 10-December): about $89.49 as ample-supply signals outweighed Gulf tanker attacks; US crude inventories rose for a fifth straight week (+2.362 mb) and analysts expect a 2027 surplus."},
 {"theme":"Bauxite","horizon":"Structural","impact":"Mixed","url":S_JM,
  "headline":"JAMAICA TARGETS JAMALCO DIVESTMENT BY END-2027 (AL Circle): the new Ministry of Mining and Geology submitted a reform plan to Cabinet covering divestment of state interests in Clarendon Alumina Production and Jamalco, a new royalty and tax regime, and critical-minerals recovery from bauxite residue."},
 {"theme":"Bauxite","horizon":"Structural","impact":"Mixed","url":S_GN,
  "headline":"GUINEA APPROVES $350M FINANCING FOR NIMBA MINING'S GAC TAKEOVER (AL Circle, 09-December): approval of the financing agreement advances the transfer of the GAC bauxite asset."},
 {"theme":"China","horizon":"Immediate","impact":"Bullish","url":S_SB,
  "headline":"CHINA BILLET STOCKS FALL (SMM, 10-December): 6063 aluminium billet inventory at major consumption sites fell to 101,000 t, down week on week, with declines in Wuxi, Foshan, Changzhou and Nanchang."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

d['sources'].insert(0,["Westmetall - LME official prices and stocks, 09-Dec-2026 session (EN and DE overviews agree; all five per-metal tables newest row 09-Dec)",W])
for x in ([L_ST,S_ST],[L_BR,S_BR],[L_TD,S_TD],[L_TE,S_TE],[L_AC,S_AC],[L_US,S_US],[L_JM,S_JM],[L_GN,S_GN],[L_SB,S_SB]): d['sources'].append(x)
for x in ([L_ST,S_ST],[L_TD,S_TD],[L_AC,S_AC],[L_US,S_US]): d['outlook']['sources'].append(x)

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-12-08',2949.0,2814.0,210700]
ph['rows'][-1]=['2026-12-09',cash,m3,stk]; ph['updated']=RD   # same week w/c 07-Dec: replace
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok',tl,resid,round(share,1),ALR,mh['al'][-1],mh['zn'][-1],mh['pb'][-1])
