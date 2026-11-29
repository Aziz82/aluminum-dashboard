# Daily data refresh - 2026-11-29 (SUNDAY, ~02:40 UTC; no LME ring). Board CARRIED on the Friday 27-Nov official (re-verified this run:
# cache-busted EN + DE overviews agree on 27-Nov for all metals, stocks and MTLE 1.09660; Al per-metal table newest row 27-Nov, no later row).
# Refreshed: Hormuz (Straits 29-Nov: closed indefinitely per Iran navy; 57 holding; SW Balhaf seized off Yemen), AL Circle 27-28 Nov news,
# Q1-2027 MJP search (no offers), OPEC+ 29-Nov ministerial (outcome not yet published at compile). EW count unchanged (no new session).
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-11-29'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"
S_ST="https://straits.live/briefs/2026-11-29"; L_ST="Straits Daily Brief - Strait of Hormuz, 29-Nov-2026 (effectively closed; Iran's navy says closure indefinite until conditions met; 1 transit on 22-Nov per IMF PortWatch; 57 AIS-visible vessels holding; UKMTO: SW Balhaf seized ~64 nm SW of Balhaf, Yemen; Brent settled $95.44 +0.88% on 27-Nov; AI-assisted)"
S_AN="https://www.alcircle.com/news/al-circle-analysis-how-us-scrap-eu-carbon-rules-indian-duties-drive-aluminium-industry-122140"; L_AN="AL Circle Analysis - US scrap, EU carbon rules, Indian duties (28-Nov-2026): US scrap exports 1.65 Mt Jan-Aug (+17.6%); Norway/Iceland aluminium into CBAM from 01-Jan-2027; India 2.5% scrap duty debate"
S_TK="https://www.alcircle.com/news/tkv-seeks-to-strengthen-aluminium-hydroxide-and-alumina-supply-ties-with-kc-corporation-122148"; L_TK="AL Circle - TKV (Vietnam) seeks to strengthen aluminium hydroxide and alumina supply ties with Korea's KC Corporation for 2026-2027 (27-Nov-2026; no volumes, contract not confirmed)"
S_HY="https://www.alcircle.com/news/hydro-converts-279-000-tonnes-of-acai-waste-into-industrial-fuel-to-reduce-coal-use-at-alunorte-alumina-refinery-122143"; L_HY="AL Circle - Hydro converts 279,000 t of acai waste into industrial fuel to reduce coal use at Alunorte (27-Nov-2026)"
S_OP="https://timesofoman.com/article/178604-opec-set-to-keep-december-oil-output-targets-unchanged-focus-shifts-to-2027-quotas"; L_OP="Times of Oman - OPEC+ set to keep December targets unchanged; focus shifts to 2027 quotas at the 29-November ministerial (pre-meeting report)"

def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==2983.0 and B['LME 3-month']['cur']==2835.5 and B['LME warehouse stock (t)']['cur']==215625
assert d['lme_series'][-1][0]=='27-Nov' and d['metals_series']['asof']=='2026-11-27'

O1="COMPILED SATURDAY 28-NOVEMBER-2026 (NO RING AT THE WEEKEND; LME BOARD ROLLED TWO SESSIONS TO THE FRIDAY 27-NOVEMBER OFFICIAL, THE LAST TRADING SESSION)."
N1="COMPILED SUNDAY 29-NOVEMBER-2026 (NO RING AT THE WEEKEND; LME BOARD CARRIED ON THE FRIDAY 27-NOVEMBER OFFICIAL, THE LAST TRADING SESSION, RE-VERIFIED THIS RUN)."
O2="COMPILED SATURDAY 28-NOVEMBER-2026 ABOUT 02:45 LONDON. THERE IS NO LME RING TODAY (WEEKEND), SO THE BOARD IS THE FRIDAY 27-NOVEMBER-2026 LME OFFICIAL - THE LAST TRADING SESSION AND THE CORRECT FIGURE TO CARRY THROUGH THE WEEKEND. The board ROLLED TWO SESSIONS this run: the Thursday 26-November official, which was not yet on the public source at the previous compile, is now published and is used as the PREVIOUS column. "
N2="COMPILED SUNDAY 29-NOVEMBER-2026 ABOUT 02:40 LONDON. THERE IS NO LME RING TODAY (WEEKEND), SO THE BOARD IS THE FRIDAY 27-NOVEMBER-2026 LME OFFICIAL - THE LAST TRADING SESSION AND THE CORRECT FIGURE TO CARRY THROUGH THE WEEKEND. The board was rolled to 27-November by the Saturday run (the Thursday 26-November official is the PREVIOUS column) and is UNCHANGED this run; it was re-verified against the public source. "
cnt={'1':0,'2':0,'rv':0}
def f(s):
    for k,a,b in (('1',O1,N1),('2',O2,N2)):
        if a in s: cnt[k]+=s.count(a); s=s.replace(a,b)
    for a,b in (("REVIEWED 28-NOVEMBER: no newer public disclosure","REVIEWED 29-NOVEMBER: no newer public disclosure"),("REVIEWED 28-NOVEMBER. NO NEW DATED","REVIEWED 29-NOVEMBER. NO NEW DATED")):
        if a in s: cnt['rv']+=s.count(a); s=s.replace(a,b)
    return s
for k in list(d.keys()):
    if k in ('report_date','ew','sources'): continue
    d[k]=walk(d[k],f)
print(cnt); assert cnt['1']>=8 and cnt['2']>=5, cnt

C=d['caveats']
assert C[0].startswith("THE BOARD ON THIS PAGE IS THE COMPLETE FRIDAY 27-NOVEMBER-2026") and C[1].startswith("SOURCE CHECK THIS RUN (28-NOVEMBER)")
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE FRIDAY 27-NOVEMBER-2026 LME OFFICIAL, the last trading session before the weekend. THIS SUNDAY 29-NOVEMBER RUN IS COMPILED AT ABOUT 02:40 LONDON; THERE IS NO LME RING ON SATURDAY OR SUNDAY, so the board is CARRIED ON FRIDAY'S OFFICIAL because the market is shut - it is not lagging, and nothing was estimated or taken intraday. The board was rolled to 27-November by the Saturday run (26-November forms the previous column) and is unchanged this run. Next print: Monday 30-November, 13:20 London.")
C[1]=("SOURCE CHECK THIS RUN (29-NOVEMBER): the cache-busted Westmetall ENGLISH AND GERMAN overviews were both fetched again and AGREE on every price, stock and FX figure for the 27-November session (aluminium cash 2,983.00, three-month 2,835.50, stock 215,625; copper 12,311.50/12,330.00; nickel 15,745.00/15,845.00; zinc 3,677.00/3,565.00; lead 1,840.00/1,871.00; tin 40,275.00/40,200.00; EUR/USD MTLE 1.09660); the aluminium per-metal daily table shows 27-November as its newest row with NO later row (26-November 2,980.00/2,820.50/216,650 and 25-November 2,849.00/2,760.00/219,200 match the stored series), confirming the board is complete for the week.")
hit=0
for i,cv in enumerate(C):
    if cv.startswith("FETCH NOTE"):
        hit+=1
        C[i]=("FETCH NOTE 29-NOVEMBER (SUNDAY, WEEKEND): no authorised fetch was blocked. The Westmetall EN and DE overviews and the aluminium per-metal table, AL Circle news, SMM news (no aluminium price items dated 27-29 November) and the Straits Daily Brief (29-November) were fetched. Copper, nickel, zinc and lead per-metal tables were not re-fetched because both overviews show the same 27-November session the Saturday run verified against those tables. Trading Economics macro rows are CARRIED from the Friday 27-November session (no trading since). A WebSearch for Q1-2027 Japanese premium offers again located none; S&P Global's Q4 report says participants expect premiums to stay under pressure into Q1-2027. A WebSearch located no published outcome yet for the OPEC+ ministerial of 29-November. No inputs hist mark was appended (no new session, no new periodic print).")
    elif cv.startswith("MACRO ROWS ARE MIXED-SESSION"):
        hit+=1
        C[i]=cv.replace("The Straits Daily Brief (28-November) is AI-assisted; its transit figure is six days old, its AIS count likely undercounts, and the IRGC mine claims (via Press TV) are unattributed and unconfirmed.",
          "The Straits Daily Brief (29-November) is AI-assisted: it shows Brent settled $95.44 (+0.88%) at Friday's close, which differs in direction from the Trading Economics reading of about -2.5% on the day - the discrepancy is shown rather than resolved; its transit figure (22-November) is a week old, its AIS count likely undercounts, and IRGC claims of strikes on vessels are unconfirmed by any maritime authority.")
assert hit==2

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('STRAIT OF HORMUZ'):
        r['risk']+=(" UPDATE 29-NOVEMBER: Straits Daily Brief - still effectively CLOSED; Iranian military leadership says the closure is indefinite until Tehran's conditions are met (no active talks described); latest IMF PortWatch count 1 transit on 22-November against 85/day pre-crisis; 57 AIS-visible vessels holding (count likely understated by AIS coverage). UKMTO reported armed persons seized the cargo vessel SW Balhaf about 64 nm south-west of Balhaf, Yemen; the Financial Times reports Iran struck the same ships twice to deter transit, and IRGC claims on 27- and 28-November remain unconfirmed. Trend held at UP.")
        r['trend']='up'; hit+=1
assert hit==1
for cat in d['outlook']['catalysts']:
    if cat['date']=='Daily, from Mon 30-Nov':
        cat['event']=cat['event'].replace("OPEC+ meeting Sunday 29-November;","OPEC+ ministerial Sunday 29-November to set the 2027 production framework (outcome not yet published at the 29-November compile);",1)
d['outlook']['ai_analysis'].insert(0,"SUNDAY 29-NOVEMBER (WEEKEND, BOARD CARRIED ON THE 27-NOVEMBER OFFICIAL): no price change - three-month $2,835.50, cash $2,983.00, backwardation $147.50, stock a 215,625 t series low. Weekend news hardens the Gulf supply risk: Iran's navy now describes the Hormuz closure as indefinite until its conditions are met and no talks are described, while a cargo vessel was seized off Yemen. Structurally, AL Circle notes Norway and Iceland aluminium enter the EU CBAM from 01-January-2027 and US scrap exports are up 17.6% year to date. OPEC+ sets its 2027 framework today; no Q1-2027 Japanese premium offer has been reported.")

for p in d['producer_status']:
    p['asof']=RD
    if p['name'].startswith('Norsk Hydro (NHY) - Alunorte'):
        p['update']=("ALSO NOTED 29-NOVEMBER (AL Circle, 27-November): Hydro reports converting 279,000 t of acai waste into industrial fuel to cut coal use at Alunorte - a fuel-mix change, not a capacity change. ")+p['update']

d['so_what']={"line":"Weekend: LME aluminium holds Friday's settings - three-month $2,835.50 after a $75.50 two-day rebound, a $147.50 cash premium over three-month and stocks at a 215,625 t low - while Iran's description of the Hormuz closure as indefinite keeps Gulf supply the swing risk into Monday.",
 "points":[
 "WHAT MOVED: nothing on the LME (no weekend trading). The week closed with three-month at $2,835.50 and cash at $2,983.00, a $147.50 backwardation (cash above three-month), with visible stock drawing for a seventh session to 215,625 t.",
 "WHY IT MATTERS: the forward is weighed by a hawkish Fed and a firm dollar, while nearby metal stays scarce; the late-week bounce came with a broad metals short-covering rally, so its durability is untested.",
 "48H DEVELOPMENTS: Iran's navy says the Strait of Hormuz stays closed until its conditions are met (one transit recorded on 22-November, 57 vessels holding) and a cargo vessel was seized off Yemen. Norway and Iceland aluminium will fall under the EU carbon border mechanism from 01-January-2027, and US scrap exports rose 17.6% in January-August.",
 "WHAT TO WATCH: Monday's official against $2,894 and $2,994.50 (a settle above $2,994.50 would mark a low) versus a slip back under $2,760; the OPEC+ 2027 output framework due today; the Fed on 9-December; first Q1-2027 Japanese premium offers (none reported; Q4 settled $255/t)."]}

d['feed']=([
 {"when":"Sun 29-Nov","impact":"Bullish","text":"HORMUZ: Iran's navy says closure is indefinite until its conditions are met; 1 transit on 22-Nov, 57 vessels holding; SW Balhaf seized off Yemen (Straits brief 29-Nov)."},
 {"when":"Sat 28-Nov","impact":"Mixed","text":"POLICY: Norway and Iceland aluminium enter EU CBAM from 01-Jan-2027; US scrap exports +17.6% Jan-Aug (AL Circle analysis)."},
 {"when":"Fri 27-Nov","impact":"Mixed","text":"ALUMINA TRADE: Vietnam's TKV seeks to extend hydroxide/alumina supply to Korea's KC Corporation for 2026-27; no volumes (AL Circle)."},
]+d['feed'])[:12]

d['news']=[
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish","url":S_ST,
  "headline":"HORMUZ CLOSURE DESCRIBED AS INDEFINITE (Straits Daily Brief, 29-November): Iranian military leadership says the Strait stays closed until Tehran's conditions are met (attributed to the navy and the army chief across seven outlets); no active talks are described. IMF PortWatch shows one transit on 22-November against 85 a day pre-crisis, with 57 AIS-visible vessels holding. UKMTO reported armed persons seized the cargo vessel SW Balhaf about 64 nm south-west of Balhaf, Yemen; the Financial Times reports Iran has struck the same ships twice to deter transit, while IRGC claims on 27- and 28-November are unconfirmed by any maritime authority."},
 {"theme":"Policy","horizon":"Structural","impact":"Mixed","url":S_AN,
  "headline":"CARBON BORDER AND SCRAP FLOWS (AL Circle analysis, 28-November): Norway and Iceland would bring aluminium imports under the EU Carbon Border Adjustment Mechanism from 01-January-2027 (50 t annual threshold); US aluminium scrap exports reached 1.65 Mt in January-August (+17.6%), led by Thailand and India; the US UBC contract settled $2,635.63/t on 18-November; Indian recyclers seek removal of the 2.5% scrap import duty while the Aluminium Association of India argues to keep it."},
 {"theme":"Alumina","horizon":"0-3 months","impact":"Mixed","url":S_TK,
  "headline":"VIETNAM-KOREA ALUMINA TIES (AL Circle, 27-November): Vietnam's state group TKV met Korea's KC Corporation on 25-November to strengthen aluminium hydroxide and alumina supply for 2026-2027; no volumes were disclosed and no contract was confirmed - incremental Asian alumina trade outside China."},
 {"theme":"Supply","horizon":"Structural","impact":"Mixed","url":S_HY,
  "headline":"ALUNORTE FUEL SWITCH (AL Circle, 27-November): Hydro reports converting 279,000 t of acai waste into industrial fuel to reduce coal use at the Alunorte alumina refinery in Brazil - an emissions and fuel-cost measure with no stated capacity change."},
 {"theme":"Energy","horizon":"0-3 months","impact":"Mixed","url":S_OP,
  "headline":"OPEC+ SETS 2027 FRAMEWORK ON 29-NOVEMBER (pre-meeting reporting): ministers meet today to decide 2027 production baselines under the new capacity-assessment mechanism, after holding December targets steady; most earlier quota increases stayed on paper because of the Gulf conflict. Outcome not yet published at compile - an energy-cost input for smelters."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

d['sources'].insert(0,["Westmetall - LME official prices and stocks, 27-Nov-2026 session RE-VERIFIED 29-Nov (EN and DE overviews agree; Al per-metal table newest row 27-Nov, no later row - weekend)",W])
for x in ([L_ST,S_ST],[L_AN,S_AN],[L_TK,S_TK],[L_HY,S_HY],[L_OP,S_OP]): d['sources'].append(x)
for x in ([L_ST,S_ST],[L_AN,S_AN],[L_OP,S_OP]): d['outlook']['sources'].append(x)

for k in ('short_term','long_term'):
    w=d['ew'][k]['writeup']; assert w.startswith('REVIEWED 28-NOVEMBER'),k
    d['ew'][k]['writeup']="REVIEWED 29-NOVEMBER (WEEKEND, NO NEW SESSION): count, targets, alternates and invalidation levels unchanged from the 28-November review below. "+w
d['ew']['updated']=RD

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-11-27',2983.0,2835.5,215625]
ph['updated']=RD
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok')
