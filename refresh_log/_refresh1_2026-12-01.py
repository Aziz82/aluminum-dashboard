# Daily data refresh - 2026-12-01 (TUESDAY, ~02:35 UTC, BEFORE the 13:20 ring). Board ROLLED ONE SESSION to the MONDAY 30-Nov LME official.
# Cache-busted EN + DE overviews agree on 30-Nov (Al cash 2,929.00 / 3M 2,806.00 / stock 215,025; MTLE 1.08990); Al, Cu, Ni, Zn, Pb per-metal
# tables all show 30-Nov as newest row; their 02..27-Nov rows supply the COMPLETED NOVEMBER means (21 sessions) -> MONTH ROLL of every avg column.
# Spread NARROWED 147.50 -> 123.00 while flat price FELL (same direction). No EW trigger (2,760 < 2,806 < 2,994.50).
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-12-01'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"
S_ST="https://straits.live/briefs/2026-12-01"; L_ST="Straits Daily Brief - Strait of Hormuz, 01-Dec-2026 (status closed; 1 transit on 22-Nov per IMF PortWatch vs 85/day pre-crisis; 48 AIS-visible vessels holding; UKMTO: tanker and tug struck by unidentified projectiles 30-Nov; US aircraft destroyed an IRGC mine-laying sea drone (The Hill); US-Iran terms exchanged via Qatar/Oman, nothing signed; AI-assisted)"
S_OP="https://thedeepdive.ca/opec-postpones-2027-production-decision-to-june-as-iraq-disputes-its-capacity-estimate/"; L_OP="The Deep Dive - OPEC+ postpones 2027 production decision to June as Iraq disputes its capacity estimate (29-Nov-2026): no 2027 levels set; decision moved to the 6-June-2027 ministerial; Q1-2027 quotas agreed in principle unchanged (delegates)"
S_BR="https://tradingeconomics.com/commodity/brent-crude-oil"; L_BR="Trading Economics - Brent about $91.1/bbl on 01-Dec-2026 (+0.8%), down about 13% over the month; Goldman Sachs, JPMorgan and the IEA expect a return to surplus"
S_TD="https://tradingeconomics.com/united-states/currency"; L_TD="Trading Economics - Dollar index about 104.37 on 01-Dec-2026; markets price about a 92% chance of a 25bp Fed hike next week and about three more hikes by mid-2027"
S_TE="https://tradingeconomics.com/commodity/aluminum"; L_TE="Trading Economics - Aluminum about $2,791/t on 30-Nov-2026 (+0.30%; -9.81% on the month; CFD reference after the official); forecast about $2,764 end-Q4 and $2,587 in 12 months"
S_EU="https://www.alcircle.com/news/eu-aluminium-imports-fall-13-63-in-ytd-2026-as-mozal-shutdown-russian-supply-cuts-and-higher-prices-reshape-sourcing-122158"; L_EU="AL Circle - EU aluminium imports fall 13.63% in Jan-Aug 2026 to 3.32 Mt as Mozal shutdown, Russian supply cuts and higher prices reshape sourcing (30-Nov-2026)"
S_CG="https://www.alcircle.com/news/chalco-advances-overseas-expansion-with-987m-alumina-refinery-project-in-guinea-122156"; L_CG="AL Circle - Chalco advances overseas expansion with $987m (CNY 6.56bn) 1.2 Mtpa alumina refinery EPC contract in Guinea; commissioning by 15-Sep-2028 (30-Nov-2026)"
S_SM="https://www.metal.com/en/newscontent/ZY3NOXRIVZIWJSVS5BLD3HFWXDZ2YT3WQ7F4COQ-aluminum-prices-drop-in-central-china-amid-production-limits-and-weak-demand"; L_SM="SMM - Aluminum prices drop in Central China amid production limits and weak demand (spot centred on a 460-490 yuan/mt premium to SHFE December; 01-Dec-2026 front page)"

def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==2983.0 and B['LME 3-month']['cur']==2835.5
oct_c,oct_m,oct_s,oct_sp=B['LME Cash settlement']['avg'],B['LME 3-month']['avg'],B['LME warehouse stock (t)']['avg'],B['Cash-to-3M spread']['avg']
# ---- November tables (Westmetall per-metal, 21 sessions 02..30 Nov, chronological) ----
DATES=['02-Nov','03-Nov','04-Nov','05-Nov','06-Nov','09-Nov','10-Nov','11-Nov','12-Nov','13-Nov','16-Nov','17-Nov','18-Nov','19-Nov','20-Nov','23-Nov','24-Nov','25-Nov','26-Nov','27-Nov','30-Nov']
AL=[(3095.0,3060.0,230775),(3082.0,3042.0,229475),(3135.0,3074.0,228750),(3160.0,3097.5,228475),(3117.0,3050.0,227600),(3147.0,3059.5,226975),(3137.0,3027.0,226850),(3223.5,3064.0,226725),(3155.5,3032.0,226350),(3150.5,3018.0,224150),(3332.0,3020.0,221900),(3060.5,2940.0,220350),(3095.0,2865.0,226150),(3105.0,2845.0,224425),(3184.5,2831.5,223525),(3201.5,2834.0,221400),(3120.5,2789.0,220350),(2849.0,2760.0,219200),(2980.0,2820.5,216650),(2983.0,2835.5,215625),(2929.0,2806.0,215025)]
CUc=[14380.0,14110.5,14201.0,14110.0,13955.0,14030.0,13992.0,13875.5,13712.0,13610.0,13375.0,13225.5,12750.0,12570.0,12230.5,12165.0,12035.0,11703.0,11965.0,12311.5,12177.0]
NIc=[15260.0,15200.0,15465.0,16100.0,16095.0,16190.0,15875.0,15930.0,16010.0,16025.0,15805.0,15790.0,15800.0,15425.0,15310.0,15215.0,15060.0,15035.0,15665.0,15745.0,15720.0]
ZNc=[3935.0,3869.0,3875.0,3877.0,3759.0,3754.0,3768.0,3794.0,3760.5,3745.0,3848.0,3776.0,3732.0,3714.5,3670.0,3630.5,3665.0,3520.5,3646.0,3677.0,3715.0]
PBc=[1869.5,1862.0,1858.0,1866.5,1857.0,1854.0,1846.0,1845.0,1843.0,1853.0,1856.0,1840.0,1831.0,1822.0,1825.0,1788.0,1786.0,1792.0,1844.0,1840.0,1835.0]
assert all(len(x)==21 for x in (AL,CUc,NIc,ZNc,PBc))
# cross-check stored windows
ls=d['lme_series']; assert ls[-1][0]=='27-Nov' and len(ls)==15
for r in ls:
    i=DATES.index(r[0]); assert tuple(r[1:])==AL[i],r
R=d['metals_series']['rows']; assert d['metals_series']['asof']=='2026-11-27'
for k,arr in (('CU',CUc),('NI',NIc),('ZN',ZNc),('PB',PBc)): assert R[k]==arr[5:20],k
nov_c=round(sum(a[0] for a in AL)/21,2); nov_m=round(sum(a[1] for a in AL)/21,2); nov_s=round(sum(a[2] for a in AL)/21); nov_sp=round(sum(a[0]-a[1] for a in AL)/21,2)
NAV={'Copper':round(sum(CUc)/21,2),'Nickel':round(sum(NIc)/21,2),'Zinc':round(sum(ZNc)/21,2),'Lead':round(sum(PBc)/21,2)}
OAV={m['name']:m['avg'] for m in d['metals_detail']}
print('NOV',nov_c,nov_m,nov_s,nov_sp,NAV)
pc,pm,ps=2983.0,2835.5,215625
cash,m3,stk=2929.0,2806.0,215025
spr=cash-m3; psp=pc-pm; assert spr==123.0 and psp==147.5 and ps-600==stk
ytd=(m3/3010.5-1)*100; dc=cash-pc; dm=m3-pm
CU=(12177.0,12173.0,346175); NI=(15720.0,15850.0,275604); ZN=(3715.0,3592.5,142475); PB=(1835.0,1860.0,248650)
CU0=(12311.5,12330.0,338325); NI0=(15745.0,15845.0,275604); ZN0=(3677.0,3565.0,143050); PB0=(1840.0,1871.0,252225)

VER=("COMPILED TUESDAY 01-DECEMBER-2026 ABOUT 02:35 LONDON, BEFORE THE RING (TUESDAY'S OFFICIAL PRINTS 13:20 LONDON). THE BOARD IS THE MONDAY 30-NOVEMBER-2026 LME OFFICIAL - THE LATEST PUBLISHED SESSION AND THE LAST SESSION OF NOVEMBER; it ROLLED ONE SESSION this run (the Friday 27-November official is the PREVIOUS column). "
 "COMPLETENESS CHECKS: (1) the cache-busted Westmetall ENGLISH AND GERMAN overviews were BOTH fetched and AGREE on the full 30-November official for all metals with stocks and FX (EUR/USD MTLE 1.08990); (2) the aluminium, copper, nickel, zinc and lead per-metal daily tables all show 30-November as their newest row and their 02- to 27-November rows match the stored series; (3) aluminium stock reconciles (-600 t). "
 "The whole board sits on ONE UNIFORM SESSION (30-November). THE MONTH HAS ROLLED: average columns are now the completed NOVEMBER-2026 official means (21 sessions, 02- to 30-November).")
ALT=(f" MONDAY 30-NOVEMBER (the board): CASH SETTLED $2,929.00, DOWN $54.00 FROM FRIDAY'S $2,983.00; THREE-MONTH SETTLED $2,806.00, DOWN $29.50 OR {abs(dm/pm*100):.2f}% FROM $2,835.50 - giving back $29.50 of the $75.50 two-session rebound off the 2,760.00 low; $204.50 BELOW the first-published 2026 three-month official of $3,010.50 (year to date {ytd:+.2f}%). "
 "THE BACKWARDATION NARROWED $24.50 TO $123.00 - a thirty-third straight backwardation and the twenty-second above $15.00. Flat price FELL and the spread NARROWED - the SAME direction (both softer). "
 "VISIBLE LME STOCK FELL 600 t TO 215,025 t - eight straight draws and a NEW SERIES LOW. Three-month closed November $254.00 below the 02-November official of $3,060.00. The Trading Economics aluminium reference showed about $2,791 (+0.30%) later on 30-November - a CFD reference after the official, cited in text only.")
d['kpi_cards']=[
 {"label":"LME CASH ($/t)","value":"2,929.0","pos":False,"delta":VER+ALT+f" November's official cash mean was ${nov_c:,.2f} (October ${oct_c:,.2f}); cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it."},
 {"label":"LME 3-MONTH ($/t)","value":"2,806.0","pos":False,"delta":VER+ALT+" ELLIOTT: three-month eased to 2,806.00 after the rebound from the 2,760.00 settlement of 25-November; no rule break and no trigger - the low is a CANDIDATE wave (v) end but is not promoted to a confirmed pivot until a settled close back above 2,994.50 (completed C wave). A settled close below 2,760 resumes wave (v); above 3,097.50 negates the count; daily invalidation of the bearish count remains 3,289."},
 {"label":"CASH-TO-3M SPREAD ($/t)","value":"+123.0","pos":True,"delta":VER+f" CONVENTION: CASH ABOVE THREE-MONTH IS BACKWARDATION; CASH BELOW THREE-MONTH IS CONTANGO. Cash $2,929.00 against three-month $2,806.00 is a $123.00 BACKWARDATION, down $24.50 from $147.50 on 27-November. FLAT PRICE AND SPREAD BOTH EASED (SAME DIRECTION). It stays above the published $15.00 reversal condition for a twenty-second session and is a thirty-third straight backwardation; a contango beyond $24.50 would reverse the structural signal. The completed November mean spread was a ${nov_sp:,.2f} backwardation (October ${oct_sp:,.2f})."},
 {"label":"LME STOCK (t)","value":"215,025","pos":True,"delta":VER+f" VISIBLE LME ALUMINIUM STOCK FELL 600 t TO 215,025 t ON 30-NOVEMBER - eight straight draws and a NEW SERIES LOW. November's mean stock was {nov_s:,} tonnes (October {oct_s:,}); stock fell from 230,775 t on 02-November to 215,025 t on 30-November (-15,750 t over the month)."},
]
d['benchmark']=[
 {"name":"LME Cash settlement","cur":cash,"prev":pc,"avg":nov_c,"note":VER+ALT+f" AVERAGE COLUMN ROLLED from the October mean (${oct_c:,.2f}) to the completed NOVEMBER-2026 official cash mean of ${nov_c:,.2f} (21 sessions); cash sits ${abs(cash-nov_c):,.2f} "+("above" if cash>nov_c else "below")+" it. November's cash range was $2,849.00 (25-November) to $3,332.00 (16-November). PREVIOUS COLUMN = the 27-November official."},
 {"name":"LME 3-month","cur":m3,"prev":pm,"avg":nov_m,"note":VER+f" THREE-MONTH SETTLED $2,806.00, DOWN $29.50 FROM THE 27-NOVEMBER $2,835.50 - $88.00 BELOW the 2,894 weekly 61.8% and $188.50 BELOW 2,994.50; $204.50 BELOW the 02-January three-month official (year-to-date {ytd:+.2f}%). AVERAGE COLUMN ROLLED from the October mean (${oct_m:,.2f}) to the completed NOVEMBER-2026 official three-month mean of ${nov_m:,.2f}; three-month sits ${abs(nov_m-m3):,.2f} "+("below" if m3<nov_m else "above")+" it. November's three-month range was 2,760.00 (25-November) to 3,097.50 (05-November)."},
 {"name":"LME warehouse stock (t)","cur":stk,"prev":ps,"avg":nov_s,"note":VER+f" STOCK DOWN 600 t TO 215,025 t on 30-November - eight straight draws and a NEW SERIES LOW. AVERAGE COLUMN ROLLED from the October mean ({oct_s:,} t) to the November-2026 mean of {nov_s:,} tonnes; level about {nov_s-stk:,} tonnes below it. Stock fell 15,750 t over November (230,775 t on 02-November)."},
 {"name":"Cash-to-3M spread","cur":spr,"prev":psp,"avg":nov_sp,"note":VER+f" A $123.00 BACKWARDATION, DOWN $24.50 FROM $147.50 ON 27-NOVEMBER. CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. AVERAGE COLUMN ROLLED from the October mean (${oct_sp:,.2f}) to the November-2026 mean spread of ${nov_sp:,.2f} (backwardation every session of the month). On 30-November flat price fell (cash -$54.00, three-month -$29.50) and the spread narrowed - the SAME direction. REVERSAL CONDITION (a BACKWARDATION BEYOND $15.00 on a settled official): confirmed 23-October, lost 27-October, regained 28-October, lost 29-October, regained 30-October, held every session since - latest $159.50, $147.50 and $123.00."},
 {"name":"EUR/USD LME fixing","cur":1.0899,"prev":1.0966,"avg":1.1465,"note":VER+" THE LME EURO FIXING WAS 1.08990 ON 30-NOVEMBER (27-November 1.09660), with the dollar index about 104.37 on 01-December (Trading Economics). PREVIOUS COLUMN = the 27-November fixing. AVERAGE CAVEAT: this cell still carries the AUGUST-2026 mean (1.1465) because a full later-month fixing series was not available from the public source; it is labelled rather than estimated."},
]
d['outlook']['forward_path']=[
 {"tenor":"Cash (30-Nov official)","price":"2,929.0","basis":"THE MONDAY 30-NOVEMBER-2026 OFFICIAL CASH SETTLEMENT OF $2,929.00, DOWN $54.00 (27-November $2,983.00). Next print Tuesday 01-December 13:20 London."},
 {"tenor":"3-month (30-Nov official)","price":"2,806.0","basis":"THE 30-NOVEMBER-2026 OFFICIAL THREE-MONTH OF $2,806.00, DOWN $29.50 - still $46.00 above the 2,760.00 low; November month-end close."},
 {"tenor":"Cash-to-3M structure","price":"+123.0 (BACKWARDATION)","basis":"A $123.00 BACKWARDATION, narrowed from $147.50; flat price and spread both eased on 30-November."},
 {"tenor":"Visible LME stock","price":"215,025 t","basis":f"DOWN 600 t on 30-November, eight straight draws and a new series low; November mean {nov_s:,} t (October {oct_s:,} t)."},
]
d['outlook']['curve_note']=("THE PROMPT PREMIUM EASES BUT HOLDS WIDE. On the 30-November official cash $2,929.00 sits $123.00 ABOVE three-month $2,806.00, a BACKWARDATION narrowed from $147.50 on 27-November and $159.50 on 26-November, after the LME cut its aluminium Tom-Next lending threshold from 50% to 30% on 25-November. "
 "CONVENTION: cash below three-month is CONTANGO; cash above three-month is BACKWARDATION. Since 30-October every session has been a backwardation above $15.00; the late-November sequence read $331.50, $89.00, $159.50, $147.50 and now $123.00. "
 f"READ: visible stock drew again to a 215,025 t series low, so nearby metal still commands a sizeable premium even as both cash and the forward eased. The completed November mean spread was ${nov_sp:,.2f} (October ${oct_sp:,.2f}); a contango beyond $24.50 would be the bearish structural confirmation.")
assert d['chart_price_axis']==[2600,3450] and d['chart_stock_axis']==[190000,255000]
d['lme_series']=ls[1:]+[["30-Nov",cash,m3,stk]]
d['metals_board']=[
 {"name":"Aluminium","price":m3,"day":round((m3/pm-1)*100,2),"ytd":round(ytd,2)},
 {"name":"Copper","price":CU[1],"day":round((CU[1]/CU0[1]-1)*100,2),"ytd":round((CU[1]/12511-1)*100,2)},
 {"name":"Nickel","price":NI[1],"day":round((NI[1]/NI0[1]-1)*100,2),"ytd":round((NI[1]/16915-1)*100,2)},
 {"name":"Zinc","price":ZN[1],"day":round((ZN[1]/ZN0[1]-1)*100,2),"ytd":round((ZN[1]/3130.5-1)*100,2)},
 {"name":"Lead","price":PB[1],"day":round((PB[1]/PB0[1]-1)*100,2),"ytd":round((PB[1]/2008-1)*100,2)}]
mh=d['metals_history']; assert mh['labels'][-1]=='now'
mh['al'][-1]=round(mh['al'][-1]*m3/pm,1); mh['cu'][-1]=round(mh['cu'][-1]*CU[1]/CU0[1],1); mh['ni'][-1]=round(mh['ni'][-1]*NI[1]/NI0[1],1)
mh['zn'][-1]=round(mh['zn'][-1]*(sum(ZNc)/21)/(sum(ZNc[:20])/20),1); mh['pb'][-1]=round(mh['pb'][-1]*(sum(PBc)/21)/(sum(PBc[:20])/20),1)
ms=d['metals_series']
for k,arr in (('CU',CUc),('NI',NIc),('ZN',ZNc),('PB',PBc)): R[k]=arr[6:21]; assert len(R[k])==15
ms['asof']='2026-11-30'
ms['basis']=("Last fifteen PUBLISHED LME official cash sessions per metal, ending MONDAY 30-NOVEMBER-2026 (the latest published session). THE WINDOW ROLLED ONE SESSION THIS RUN: 09-November dropped and 30-November appended, so the window is 10-November to 30-November. The 30-November points were read directly from the Westmetall copper, nickel, zinc and lead per-metal tables on 01-December, whose earlier November rows match the stored series.")
ms['src']=["Westmetall - LME official cash settlements, per-metal tables and English/German overviews (30-November-2026 session)",W]
AVGNOTE=" AVERAGE COLUMN ROLLED THIS RUN: it is now the completed NOVEMBER-2026 mean of official cash (21 sessions, 02- to 30-November, from the Westmetall per-metal table). No reference or contract-for-difference mark is used in this panel."
def chg(a,b): return "unchanged" if a==b else f"{'up' if a>b else 'down'} ${abs(a-b):,.2f} or {abs(a/b-1)*100:.2f}%"
MD=[
 ("Copper",CU,CU0,f" STRUCTURE: a $4.00 BACKWARDATION (27-November an $18.50 contango). Stock rose 7,850 t to 346,175 t. Copper fell about 15% across November on the officials (02-November cash $14,380.00)."),
 ("Nickel",NI,NI0," STRUCTURE: CONTANGO $130.00 (27-November $100.00). Stock unchanged at 275,604 t for a fourth session."),
 ("Zinc",ZN,ZN0," STRUCTURE: BACKWARDATION $122.50 (27-November $112.00). Stock fell 575 t to 142,475 t. Zinc remains the strongest metal on this board year to date."),
 ("Lead",PB,PB0," STRUCTURE: CONTANGO $25.00 (27-November $31.00). Stock fell 3,575 t to 248,650 t."),
]
CROSS=(f" CROSS-METAL 30-NOVEMBER: mixed - three-month zinc {(ZN[1]/ZN0[1]-1)*100:+.2f}% and nickel {(NI[1]/NI0[1]-1)*100:+.2f}%, while copper {(CU[1]/CU0[1]-1)*100:+.2f}%, aluminium {(m3/pm-1)*100:+.2f}% and lead {(PB[1]/PB0[1]-1)*100:+.2f}% gave back part of last week's short-covering rebound. The dollar index held near 104.4 with a 9-December Fed hike about 92% priced (Trading Economics, 01-December). The LME euro fixing was 1.0899.")
d['metals_detail']=[{"name":n,"cash":c[0],"m3":c[1],"avg":NAV[n],"src":VER+AVGNOTE+f" {n.upper()} 30-NOVEMBER: cash ${c[0]:,.2f}, {chg(c[0],c0[0])} from 27-November; three-month ${c[1]:,.2f}, {chg(c[1],c0[1])}."+txt+f" November cash mean ${NAV[n]:,.2f} (October ${OAV[n]:,.2f}); cash sits ${abs(c[0]-NAV[n]):,.2f} "+("above" if c[0]>NAV[n] else "below")+" it."+CROSS,"src_url":W} for (n,c,c0,txt) in MD]

for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1][0]=='27-Nov' and i['hist'][0][0]=='09-Nov'
        i['hist']=i['hist'][1:]+[["30-Nov",CU[0]]]; assert i['hist'][0][0]=='10-Nov' and [v for _,v in i['hist']]==R['CU']
        i['val']="~12,173.00 (3M); 12,177.00 (cash) $/t"; i['ratio']="~12,177.00 $/t cash vs LME 3M 12,173.00 $/t"; i['trend']='down'
        i['src']=("LME official cash settlement, rolled ONE SESSION to the MONDAY 30-NOVEMBER-2026 session at $12,177.00 (27-November $12,311.50). 09-November dropped and 30-November appended, so the series is the last fifteen published official cash sessions, 10-November to 30-November - the same window as the LME Board sparklines. Official settlement only, from the Westmetall copper per-metal table. "
                  f"Copper structure for context: a $4.00 backwardation on 30-November; stock 346,175 t; November official cash mean ${NAV['Copper']:,.2f}.")
d['inputs_summary']=("UPDATE 01-DECEMBER: Copper rolled one session to the Monday 30-November LME official cash of $12,177.00 (window 10- to 30-November). No new carbon, fluoride, silicon or magnesium mark was located (gaps stay gaps; the December Shandong anode tender has not been located). Raw materials: Chalco signed a CNY 6.56bn (about $987m) EPC contract for a 1.2 Mtpa alumina refinery in Guinea, commissioning by 15-September-2028 (AL Circle, 30-November). Energy: Brent about $91 on 01-December (Trading Economics); OPEC+ deferred 2027 quotas to June. "+d['inputs_summary'])

tl=0.5*cash; resid=2403-tl; share=tl/2403*100
N1="COMPILED MONDAY 30-NOVEMBER-2026 BEFORE THE RING (LME BOARD ON THE FRIDAY 27-NOVEMBER OFFICIAL, THE LATEST PUBLISHED SESSION, RE-VERIFIED THIS RUN; MONDAY'S OFFICIAL PRINTS 13:20 LONDON)."
X1="COMPILED TUESDAY 01-DECEMBER-2026 BEFORE THE RING (LME BOARD ROLLED TO THE MONDAY 30-NOVEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; NOVEMBER AVERAGES ROLLED IN)."
N2="COMPILED MONDAY 30-NOVEMBER-2026 ABOUT 02:40 LONDON, BEFORE THE RING. MONDAY'S OFFICIAL PRINTS AT 13:20 LONDON, SO THE BOARD IS THE FRIDAY 27-NOVEMBER-2026 LME OFFICIAL - THE LATEST PUBLISHED SESSION. The board was rolled to 27-November by the Saturday run (the Thursday 26-November official is the PREVIOUS column) and is UNCHANGED this run; it was re-verified against the public source. "
X2="COMPILED TUESDAY 01-DECEMBER-2026 ABOUT 02:35 LONDON, BEFORE THE RING. THE BOARD IS THE MONDAY 30-NOVEMBER-2026 LME OFFICIAL - THE LATEST PUBLISHED SESSION; it ROLLED ONE SESSION this run (the Friday 27-November official is the PREVIOUS column). Figures below that cite an earlier session are labelled with that session. "
REPL=[(N1,X1),(N2,X2),
 ("0.50 times the 27-November official cash of $2,983.00, or $1,491.50, UP $67.00 against the 25-November figure used previously",f"0.50 times the 30-November official cash of $2,929.00, or ${tl:,.2f}, DOWN ${1491.50-tl:,.2f} against the 27-November figure used previously"),
 ("residual market leg of $911.50, so 62.1%",f"residual market leg of ${resid:,.2f}, so {share:.1f}%"),
 ("THE RATIO: LME Alumina at $398.24/t against the 27-November aluminium three-month of $2,835.50 is 14.04%",f"THE RATIO: LME Alumina at $398.24/t against the 30-November aluminium three-month of $2,806.00 is {398.24/m3*100:.2f}%"),
 ("REVIEWED 30-NOVEMBER: no newer public disclosure","REVIEWED 01-DECEMBER: no newer public disclosure"),
 ("REVIEWED 30-NOVEMBER. NO NEW DATED","REVIEWED 01-DECEMBER. NO NEW DATED")]
cnt={}
def f(s):
    for a,b in REPL:
        if a in s: cnt[a[:30]]=cnt.get(a[:30],0)+s.count(a); s=s.replace(a,b)
    return s
for k in list(d.keys()):
    if k in ('report_date','ew','sources','kpi_cards','benchmark','metals_detail'): continue
    d[k]=walk(d[k],f)
print(cnt)
blob=json.dumps(d,ensure_ascii=False)
assert N1 not in blob and N2 not in blob

d['lme_commentary']=("NOVEMBER ENDS SOFT; THE PROMPT PREMIUM EASES BUT HOLDS. Monday 30-November: cash $2,929.00 (-$54.00), three-month $2,806.00 (-$29.50), backwardation $123.00 (from $147.50) - flat price and spread both eased (same direction) - and visible stock 215,025 t, an eighth straight draw and a new series low. "
 "Three-month gave back $29.50 of last week's $75.50 rebound but held $46.00 above the 2,760.00 low; it sits below the 2,894 weekly 61.8% and well below 2,994.50. Copper and lead also eased while zinc and nickel firmed. The Trading Economics CFD reference was about $2,791 after the official - a reference, not used on the board. "
 f"THE MONTH ROLLED: November's completed official means were cash ${nov_c:,.2f} and three-month ${nov_m:,.2f} (October ${oct_c:,.2f} / ${oct_m:,.2f}); three-month closed the month ${nov_m-m3:,.2f} below its November average and $254.00 below the 02-November official. Forecasts still disagree on 2027 (Trading Economics-cited 830 kt surplus; others near balance or deficit).")
d['net_read']=("NET: BEARISH-TO-NEUTRAL ON THE FORWARD; PROMPT SUPPORT INTACT. Against: three-month at $2,806.00, $204.50 below the 2026 starting official, under the 2,894 weekly 61.8% and below its November mean; a firm dollar (about 104.4) with a 9-December Fed hike about 92% priced; Brent down about 13-20% in November; forecasts of a 2027 surplus as Indonesian capacity arrives. "
 "Supportive: a $123.00 backwardation, visible stock at a 215,025 t series low after eight draws, and Hormuz still closed with fresh tanker strikes reported.")
d['bottom_line']=("BOTTOM LINE: the board rolled to Monday 30-November - cash $2,929.00, three-month $2,806.00 (-$29.50, still above the 2,760.00 low), a $123.00 backwardation and visible stock at a 215,025 t series low. November averages rolled in (cash "+f"${nov_c:,.2f}, three-month ${nov_m:,.2f}). "
 "Scenario weights hold at 10% bull / 30% base / 60% bear (no pre-registered trigger fired). A settled close back above 2,994.50 would mark a completed C wave; below 2,760 resumes wave (v); above 3,097.50 negates the count; daily invalidation 3,289. Next print Tuesday 01-December 13:20 London; US jobs data this week; the Fed decides 9-December.")
c2=d['commercial']
a0=c2.find("FIRST, THE PROMPT PREMIUM PARTLY REBUILDS - FORWARD OFF ITS LOW:"); a1=c2.find("SECOND,",a0); assert a0>=0 and a1>a0
c2=c2[:a0]+"FIRST, THE PROMPT PREMIUM EASES BUT HOLDS WIDE: on 30-November cash settled $2,929.00 and three-month $2,806.00, leaving a $123.00 backwardation (from $147.50 on 27-November); nearby metal still carries a sizeable premium over forward metal, so there is no carry reward for holding stock - and visible LME stock drew for an eighth session to a 215,025 t series low. "+c2[a1:]
o="on a verified 50% Section 232 rate, the tariff leg of the US Midwest duty-paid premium is $1,491.50 on 27-November cash, 62.1% of the $2,403/t premium."
assert o in c2; c2=c2.replace(o,f"on a verified 50% Section 232 rate, the tariff leg of the US Midwest duty-paid premium is ${tl:,.2f} on 30-November cash, {share:.1f}% of the $2,403/t premium.")
b0=c2.find("FOURTH, WATCH THE CALENDAR: "); b1=c2.find("; the dollar index near",b0); assert b0>=0 and b1>b0
c2=c2[:b0]+"FOURTH, WATCH THE CALENDAR: November closed with three-month at $2,806.00 and cash at $2,929.00; OPEC+ deferred its 2027 quota decision to 6-June-2027 with Q1 quotas reportedly unchanged; US jobs data this week; the Fed decides 9-December with a 25bp hike about 92% priced (Trading Economics 01-December); first Q1-2027 Japanese premium offers, which typically emerge from late November or early December (none located by 01-December; participants expect premiums to stay under pressure, below Q4's $255)"+c2[b1:]
d['commercial']=c2

for s in d['outlook']['scenarios']:
    assert s['prob']=={'Bull':'10%','Base':'30%','Bear':'60%'}[s['case']]
    s['drivers']="HELD 01-DECEMBER AT 10/30/60: the 30-November official eased three-month to $2,806.00 (-$29.50), between the 2,760.00 low and the 2,994.50 reversal trigger, so no pre-registered trigger fired; the backwardation narrowed to $123.00. "+s['drivers']
for k in ('bull','base','bear'): d['outlook']['scenario_paths'][k][0]=m3

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('THE CONTANGO RISK'):
        r['risk']+=" UPDATE 01-DECEMBER: the backwardation narrowed to $123.00 on 30-November but remains far from contango. Trend held at DOWN."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('THE STOCK DRAWDOWN'):
        r['risk']+=" UPDATE 01-DECEMBER: stock fell 600 t to 215,025 t on 30-November, an eighth straight draw and a new series low; -15,750 t over November. Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE COST FLOOR'):
        r['risk']+=" UPDATE 01-DECEMBER: Brent about $91 on 01-December, down about 13% over the month (Trading Economics); OPEC+ deferred 2027 quotas to June with Q1 quotas reportedly unchanged (The Deep Dive, 29-November). Trend held at DOWN."; r['trend']='down'; hit+=1
    elif r['risk'].startswith('STRAIT OF HORMUZ'):
        r['risk']+=" UPDATE 01-DECEMBER: Straits Daily Brief - still closed; 48 AIS-visible vessels holding; UKMTO reports a tanker and a tug struck by unidentified projectiles (30-November); a US aircraft reportedly destroyed an IRGC mine-laying sea drone; US-Iran terms are being exchanged via Qatari and Omani mediators with nothing signed. Trend held at UP."; r['trend']='up'; hit+=1
    elif r['risk'].startswith('THE FEDERAL RESERVE PATH'):
        r['risk']+=" UPDATE 01-DECEMBER: dollar index about 104.37; markets price about a 92% chance of a 25bp hike on 9-December and about three more by mid-2027 (Trading Economics). Trend held at UP."; r['trend']='up'; hit+=1
assert hit==5,hit
hc=0
for cat in d['outlook']['catalysts']:
    if cat['date']=='Daily, from Mon 30-Nov':
        hc+=1; cat['date']='Daily, from Tue 01-Dec'
        cat['event']=("MONDAY 30-NOVEMBER OFFICIAL (month-end): cash $2,929.00; three-month $2,806.00 (-$29.50; $46.00 above the 2,760.00 low); backwardation $123.00; stock a new 215,025 t low. NEXT: Tuesday 01-December official (13:20 London) - whether three-month holds above 2,760 or extends toward 2,894 and 2,994.50 (a settled close above it marks a completed C wave); whether the backwardation holds above $15.00; above 3,097.50 negates the count; invalidation 3,289. OPEC+ RESOLVED 29-November: 2027 quotas deferred to 6-June-2027, Q1 quotas reportedly unchanged. US jobs data this week; the Fed on 9-December (about 92% priced for 25bp); first Q1-2027 Japanese premium offers (none located by 01-December).")
assert hc==1
d['outlook']['ai_analysis'].insert(0,f"TUESDAY 01-DECEMBER ON THE MONDAY 30-NOVEMBER OFFICIAL (month-end): three-month eased $29.50 to $2,806.00 and cash $54.00 to $2,929.00, giving back part of last week's rebound but holding above the 2,760.00 low; the backwardation narrowed to $123.00 and visible stock drew to a 215,025 t series low. November's official means rolled in at cash ${nov_c:,.2f} and three-month ${nov_m:,.2f} - the forward closed the month below its average. OPEC+ deferred 2027 quotas to June (Q1 reportedly unchanged) and Brent sits near $91; Hormuz stays closed with fresh tanker strikes reported. Weights hold at 10/30/60.")

# ---- ELLIOTT WAVE ----
st=d['ew']['short_term']; nx=st['now_x']
st['proj']={'bull':[[nx,m3],[0.99997,2994.5],[1.0,3100]],'base':[[nx,m3],[0.99997,2894],[1.0,2950]],'bear':[[nx,m3],[0.99997,2760],[1.0,2700]]}
st['fwd_pivots'][0]['w']=("COUNT HELD 01-DECEMBER: three-month settled 2,806.00 on 30-November (-29.50), after 2,820.50 and 2,835.50 - a partial retrace of the rebound from the 2,760.00 settlement of 25-November inside the 2,700-2,790 objective zone. Cardinal rules intact - wave (ii) at 3,289 below the 3,374 origin, wave (iii) ($294.50) longer than wave (i) ($191), wave (iv) at 3,097.50 clear of the 3,183 wave (i) low. 2,760 remains the CANDIDATE wave (v) end; a settled close above 2,994.50 confirms a completed C wave. A settled close back below 2,760 resumes wave (v) toward 2,750-2,700; above 3,097.50 negates this count.")
lt=d['ew']['long_term']
lt['proj']={'bull':[[lt['now_x'],m3],[0.78,3200],[0.9,3400],[1.0,3550]],'base':[[lt['now_x'],m3],[0.78,2900],[0.9,2980],[1.0,3080]],'bear':[[lt['now_x'],m3],[0.8,2633],[1.0,2550]]}
EWP=("REVIEWED 01-DECEMBER ON THE 30-NOVEMBER OFFICIAL - COUNT HELD: three-month settled 2,806.00 (-29.50), retracing about 39% of the 2,760.00-2,835.50 rebound - consistent with a first pullback after a wave (v) low, and still above 2,760, so the base case is unchanged at about 60%. "
 "BASE CASE: wave (v) - and the C wave from 3,374 - completed near 2,760, with a corrective rebound toward 2,894 then 2,994.50-3,097.50. ALTERNATE (about 40%): the bounce was a minor fourth within an unfinished wave (v); a settled close below 2,760 targets 2,700 and 2,633. INVALIDATION: of the count, a settled close above 3,097.50; of the bearish C-wave count, 3,289. Confidence low. ")
EWL=("REVIEWED 01-DECEMBER (MONTHLY CLOSE): November closed at 2,806.00 three-month, inside the 2,700-2,850 completion zone for the correction of the 2,300-3,855 advance and above 2,750, so the base case (about 65%) holds and the alternate toward the 78.6% retracement near 2,633 stays at about 35%. A weekly close above 2,994.50 would favour a completed correction; a weekly close below 2,750 would raise the alternate; the base case loses preference only on a weekly close above 3,110. Confidence moderate. ")
for k,pfx in (('short_term',EWP),('long_term',EWL)):
    w=d['ew'][k]['writeup']; assert w.startswith('REVIEWED 30-NOVEMBER'),k
    d['ew'][k]['writeup']=pfx+w[w.index('REVIEWED 28-NOVEMBER'):]
d['ew']['updated']=RD

M={m['name']:m for m in d['macro']}
M['Brent crude ($/bbl)'].update(value="91.1",day="about $91.13 on 01-December (+0.76%, Trading Economics); Straits brief shows $90.53-91.03 (timestamps differ)",
 note="REFRESHED TUESDAY 01-DECEMBER-2026 (Trading Economics): Brent is down about 13% over the past month (on track for a near-20% November drop, its first monthly loss since June); Saudi October output 10.5 mb/d, the highest since 2022; Goldman Sachs, JPMorgan and the IEA expect a return to surplus. OPEC+ (29-November) deferred 2027 quotas to 6-June-2027, Q1 quotas reportedly unchanged. SOURCE: "+S_BR)
M['US dollar index (DXY)'].update(value="104.37",day="about 104.37 on 01-December (-0.05%, Trading Economics)",
 note="REFRESHED TUESDAY 01-DECEMBER-2026 (Trading Economics): markets see about a 92% chance of a 25bp Fed hike next week and about three more hikes by mid-2027; this week's US jobs data (payrolls, JOLTS, ADP) in focus. SOURCE: "+S_TD)
M['EUR/USD'].update(value='1.08990',day="LME fixing on 30-November, down from 1.09660 on 27-November",note="REFRESHED TUESDAY 01-DECEMBER-2026 to the 30-November LME fixing via Westmetall, the same session as the LME board.")

C=d['caveats']
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE MONDAY 30-NOVEMBER-2026 LME OFFICIAL, the latest published session. THIS TUESDAY 01-DECEMBER RUN IS COMPILED AT ABOUT 02:35 LONDON, BEFORE THE RING; Tuesday's official prints at 13:20 London, so Monday's official is the correct figure to show - nothing was estimated or taken intraday. The board rolled ONE session this run (27-November forms the previous column). "
 "The Trading Economics aluminium reference (about $2,791, +0.30% on 30-November) is a reference, not an official, and is cited in text only.")
C[1]=("SOURCE CHECK THIS RUN (01-DECEMBER): the cache-busted Westmetall ENGLISH AND GERMAN overviews were both fetched and AGREE on the full 30-November session (aluminium cash 2,929.00, three-month 2,806.00, stock 215,025; copper 12,177.00/12,173.00; nickel 15,720.00/15,850.00; zinc 3,715.00/3,592.50; lead 1,835.00/1,860.00; tin 40,525.00/40,000.00; EUR/USD MTLE 1.08990). All five per-metal tables were fetched, show 30-November as their newest row, and supply the full November series used for the month roll.")
C[2]=("COMPENSATING CHECKS: the aluminium per-metal table's 10- to 27-November rows match the stored lme_series; the copper, nickel, zinc and lead per-metal tables' 09- to 27-November rows match the stored sparkline points exactly; aluminium's 30-November stock change (-600 t) reconciles with the stored 27-November stock.")
C[3]=("STOCK CHANGES 30-November: aluminium -600 to 215,025 (eight straight draws, new series low); copper +7,850 to 346,175; nickel unchanged at 275,604; zinc -575 to 142,475; lead -3,575 to 248,650; tin 3,625.")
C[4]=(f"THE WHOLE BOARD SITS ON ONE UNIFORM SESSION (30-November) AND NO INTRADAY OR UNOFFICIAL MARK IS USED IN IT. THE MONTH HAS ROLLED: LME averages are now the completed NOVEMBER-2026 official means (21 sessions, 02- to 30-November) - aluminium cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}, stock {nov_s:,} t, spread ${nov_sp:,.2f}; copper ${NAV['Copper']:,.2f}, nickel ${NAV['Nickel']:,.2f}, zinc ${NAV['Zinc']:,.2f}, lead ${NAV['Lead']:,.2f} - recomputed from the Westmetall per-metal tables. The EUR/USD average cell still carries the August mean and is labelled as such. Zinc and lead in the history chart use the completed November cash average (21 sessions) as their latest point until the first December session. "
 "The price chart axis (floor 2,600 / ceiling 3,450) brackets cash 2,929.00 and three-month 2,806.00; the stock chart axis floor of 190,000 t leaves 25,025 t headroom below visible stock of 215,025 t and will be lowered before stock approaches it; both are re-checked each run.")
C[5]="SPREAD CONVENTION, STATED EVERY RUN BECAUSE IT IS THE MOST MISREAD FIGURE ON THE PAGE: cash ABOVE three-month is BACKWARDATION; cash BELOW three-month is CONTANGO. Cash $2,929.00 against three-month $2,806.00 is therefore a $123.00 BACKWARDATION, down from $147.50 on 27-November. On 30-November the spread NARROWED while flat price FELL - the same direction. The dashboard uses the settled officials only."
hit=0
for i,cv in enumerate(C):
    if cv.startswith("MACRO ROWS ARE MIXED-SESSION"):
        C[i]=("MACRO ROWS ARE MIXED-SESSION AND LABELLED: Brent (about $91.13 on Trading Economics, $90.53-91.03 in the Straits brief - timestamps differ) and the dollar index (about 104.37) are readings for 01-December; TTF and the US ten-year row are CARRIED from earlier sessions (not re-fetched). Trading Economics prices are contract-for-difference references, not official benchmarks. The Straits Daily Brief (01-December) is AI-assisted; its transit figure (22-November) is nine days old, its AIS holding count (48) likely undercounts, and most incident reports (Iranian claims of attacks on four tankers; a third tanker exploding) are unverified or single-source; the UKMTO report of a tanker and tug struck is the most authoritative item."); hit+=1
    elif cv.startswith("FETCH NOTE"):
        C[i]=("FETCH NOTE 01-DECEMBER (TUESDAY, PRE-RING): no authorised fetch was blocked. Westmetall EN and DE overviews and all five per-metal tables, Trading Economics aluminium/Brent/dollar, AL Circle news, SMM news and the Straits Daily Brief (01-December) were fetched. The OPEC+ 29-November outcome was located via WebSearch (The Deep Dive, citing Reuters: 2027 quotas deferred to 6-June-2027). A search for Q1-2027 Japanese premium offers again located none (only Q4-2026 coverage and prior-year Q1 rounds, which are NOT used). No inputs hist mark other than the Copper roll was appended; no earnings_history back-fill this run."); hit+=1
assert hit==2,hit

d['so_what']={"line":"Aluminium closed November soft - three-month eased $29.50 to $2,806.00 on Monday, still above last week's $2,760 low, while a $123 backwardation and an eighth straight LME stock draw to 215,025 t keep nearby metal tight.",
 "points":[
 f"WHAT MOVED: the board rolled to Monday 30-November. Cash fell $54.00 to $2,929.00 and three-month $29.50 to $2,806.00; the backwardation (cash above three-month) narrowed to $123.00 from $147.50 - price and spread eased together. Visible LME stock fell 600 t to a 215,025 t series low. November's averages were cash ${nov_c:,.0f} and three-month ${nov_m:,.0f}, so the month closed below its average.",
 "WHY: part of last week's short-covering rebound faded with copper and lead, against a firm dollar (about 104.4) and a 9-December Fed hike about 92% priced; public forecasts of a 2027 surplus as Indonesian capacity arrives still weigh on the forward, while scarce nearby metal props up the prompt.",
 "48H DEVELOPMENTS: OPEC+ deferred its 2027 quota decision to June, with Q1 quotas reportedly unchanged; Brent is near $91, down about 13% in a month. Hormuz stays closed - UKMTO reports a tanker and a tug struck, and Iranian claims of further attacks are unverified. Chalco signed a $987m contract for a 1.2 Mtpa alumina refinery in Guinea; EU aluminium imports fell 13.6% in January-August.",
 "WHAT TO WATCH: Tuesday's official against $2,760 (a settle below resumes the decline) and $2,894 / $2,994.50 (a settle above $2,994.50 would mark a low); whether the backwardation holds; US jobs data this week; the Fed on 9-December; first Q1-2027 Japanese premium offers (Q4 settled $255/t)."]}

d['feed']=([
 {"when":"Mon 30-Nov","impact":"Bearish","text":"30-NOVEMBER OFFICIAL (month-end): cash $2,929.00 (-$54.00); three-month $2,806.00 (-$29.50); backwardation $123.00; stock -600 t to a new 215,025 t low."},
 {"when":"Tue 01-Dec","impact":"Mixed","text":f"MONTH ROLL: November official means - cash ${nov_c:,.2f}, three-month ${nov_m:,.2f}, stock {nov_s:,} t; month closed below its average."},
 {"when":"Sun 29-Nov","impact":"Mixed","text":"OPEC+: 2027 quotas deferred to 6-June-2027; Q1 quotas reportedly unchanged (The Deep Dive, citing Reuters)."},
 {"when":"Tue 01-Dec","impact":"Bullish","text":"HORMUZ: still closed; 48 vessels holding; UKMTO reports tanker and tug struck 30-Nov (Straits brief 01-Dec)."},
]+d['feed'])[:12]

d['news']=[
 {"theme":"LME","horizon":"Immediate","impact":"Bearish","url":W,
  "headline":f"LME ALUMINIUM ENDS NOVEMBER SOFT, PROMPT STILL TIGHT. The Monday 30-November official put cash at $2,929.00 (-$54.00) and three-month at $2,806.00 (-$29.50), a $123.00 backwardation (from $147.50); visible stock fell to a 215,025 t series low after eight straight draws. November's completed official means were cash ${nov_c:,.2f} and three-month ${nov_m:,.2f} (October ${oct_c:,.2f} / ${oct_m:,.2f})."},
 {"theme":"Energy","horizon":"0-3 months","impact":"Mixed","url":S_OP,
  "headline":"OPEC+ DEFERS 2027 QUOTAS TO JUNE (The Deep Dive, 29-November, citing Reuters): the ministerial ended without 2027 production levels, endorsing an outside capacity assessment as reference while Iraq and Kazakhstan dispute their numbers; the decision moves to the 6-June-2027 meeting, and delegates say Q1-2027 quotas were agreed in principle unchanged. Brent is near $91 (Trading Economics, 01-December), down about 13% over the month."},
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish","url":S_ST,
  "headline":"HORMUZ STAYS CLOSED AS STRIKES CONTINUE (Straits Daily Brief, 01-December): 48 AIS-visible vessels holding (likely undercounted); UKMTO reports a tanker and a tug struck by unidentified projectiles on 30-November; The Hill reports a US aircraft destroyed an IRGC sea drone attempting to lay mines; Iranian claims of attacks on four tankers are unverified. Washington and Tehran are exchanging terms via Qatari and Omani mediators; nothing has been signed."},
 {"theme":"Alumina","horizon":"1-5 years","impact":"Bearish","url":S_CG,
  "headline":"CHALCO SIGNS $987M GUINEA ALUMINA REFINERY CONTRACT (AL Circle, 30-November): a CNY 6.56bn fixed-price EPC contract for a 1.2 Mtpa refinery in Guinea, signed 27-November with commissioning by 15-September-2028; a related-party deal still subject to shareholder approval. Adds to ex-China alumina supply later in the decade."},
 {"theme":"Europe","horizon":"0-3 months","impact":"Mixed","url":S_EU,
  "headline":"EU ALUMINIUM IMPORTS DOWN 13.6% YEAR TO DATE (AL Circle, 30-November): unwrought imports fell to 3.32 Mt in January-August 2026 as Mozal went on care and maintenance and Russian supply dropped to about 1.4% share; Rotterdam duty-paid premiums ranged from about $335/t in January to $575-600/t in April and $460-510/t by late August."},
 {"theme":"China","horizon":"Immediate","impact":"Bearish","url":S_SM,
  "headline":"CENTRAL CHINA SPOT PRICES SLIP (SMM, 01-December front page): aluminium prices in Central China fell amid production limits and weak demand, with spot trades centred on a premium of 460-490 yuan/mt to the SHFE December contract."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])
for p in d['producer_status']: p['asof']=RD

d['sources'].insert(0,["Westmetall - LME official prices and stocks, 30-Nov-2026 session (EN and DE overviews agree; all five per-metal tables newest row 30-Nov; full November series for the month roll)",W])
for x in ([L_ST,S_ST],[L_OP,S_OP],[L_BR,S_BR],[L_TD,S_TD],[L_TE,S_TE],[L_EU,S_EU],[L_CG,S_CG],[L_SM,S_SM]): d['sources'].append(x)
for x in ([L_ST,S_ST],[L_OP,S_OP],[L_BR,S_BR],[L_TD,S_TD],[L_CG,S_CG]): d['outlook']['sources'].append(x)

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-11-27',2983.0,2835.5,215625]
ph['rows'].append(['2026-11-30',cash,m3,stk]); ph['updated']=RD   # new week (w/c 30-Nov)
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok',tl,resid,round(share,1),mh['al'][-1],mh['zn'][-1],mh['pb'][-1])
