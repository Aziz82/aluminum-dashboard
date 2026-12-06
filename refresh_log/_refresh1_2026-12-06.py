# Daily data refresh - 2026-12-06 (SUNDAY, ~02:40 UTC; no LME ring). Board CARRIED on the Friday 04-Dec official (re-verified this run:
# cache-busted EN + DE overviews agree on 04-Dec for all metals, stocks and MTLE 1.08030; Al per-metal table newest row 04-Dec, no later row).
# Refreshed: Hormuz (Straits 06-Dec: closed; 140 holding; IRGC now claims five tankers hit, unconfirmed; Qatar/Oman mediation, nothing signed),
# AL Circle 05-06 Dec (alumina/deficit analysis; tariff analysis; Hindalco Aditya expansion phase-2 contract), Q1-2027 MJP search (no settlement;
# SMM 01-Dec: South32 first offer $195/t). EW count unchanged (no new session).
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-12-06'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"
S_ST="https://straits.live/briefs/2026-12-06"; L_ST="Straits Daily Brief - Strait of Hormuz, 06-Dec-2026 (effectively closed to commercial shipping; 3 transits on 29-Nov per IMF PortWatch vs 85/day pre-crisis; 140 AIS-visible vessels holding at 00:00 UTC (a floor); IRGC now claims five tankers exploded east of the strait (uncorroborated); US-Iran terms exchanged via Qatari and Omani mediators, nothing signed; Brent settled $91.63 (-1.41%) Friday; AI-assisted)"
S_AN="https://www.alcircle.com/news/al-circle-analysis-guineas-bauxite-dominance-alumina-prices-above-400-t-and-egas-75-recovery-point-to-a-0-4mt-aluminium-deficit-in-2027-122246"; L_AN="AL Circle Analysis (05-Dec-2026) - Platts alumina benchmark $400.40/t in November (+5.03% m/m); EGA Al Taweelah restoration 75% complete at 01-Dec (987 cells restarted, full restart targeted Q1-2027); Emkay Global sees ~400 kt aluminium deficit in 2027; Guinea 73.9% of global bauxite exports 2024-26"
S_TA="https://www.alcircle.com/news/al-circle-analysis-15-eu-tariff-cap-605-us-duties-meet-balls-650m-push-indias-ev-and-grid-expansion-122245"; L_TA="AL Circle Analysis (05-Dec-2026) - EU may suspend concessions if US duties above 15% stay in force on 31-Dec (Reg. (EU) 2026/1455); US circumvention cash deposits above 605% on uncertified aluminium containers from Vietnam/Thailand; Korea foil duty could rise to 105.8%; US floats Section 301 tariff up to 25% on India (not stacking on Section 232)"
S_HI="https://www.alcircle.com/news/hcc-secures-2-045-billion-hindalco-order-for-odisha-aluminium-smelter-expansion-122249"; L_HI="AL Circle (06-Dec-2026) - HCC wins ~INR 2.045bn phase-2 contract (181 pot shells and superstructures) for Hindalco's Aditya smelter expansion, Lapanga, Odisha; project adds 374,000 tpa across two phases"
S_S32="https://news.metal.com/newscontent/FAL74YYGLZ5LVXN7IDEHOAVNAE23LIAV7VYPH5I-smm-flash-news-south32-quotes-its-first-2027-q1-cif-mjp-premium-at-195tonne"; L_S32="SMM (01-Dec-2026) - South32 quotes its first Q1-2027 CIF MJP premium at $195/t, $60 below Q4's $255/t; offer valid to 03-December"

def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==2997.5 and B['LME 3-month']['cur']==2842.0 and B['LME warehouse stock (t)']['cur']==211600
assert d['lme_series'][-1][0]=='04-Dec' and d['metals_series']['asof']=='2026-12-04'

REPL=[("COMPILED SATURDAY 05-DECEMBER-2026 ABOUT 02:40 LONDON","COMPILED SUNDAY 06-DECEMBER-2026 ABOUT 02:40 LONDON"),
 ("it ROLLED ONE SESSION this run (the Thursday 03-December official is the PREVIOUS column)","it was rolled to 04-December by the Saturday 05-December run (the Thursday 03-December official is the PREVIOUS column) and is UNCHANGED this run, re-verified against the public source"),
 ("COMPILED SATURDAY 05-DECEMBER-2026, NO RING AT THE WEEKEND (LME BOARD ROLLED TO THE FRIDAY 04-DECEMBER OFFICIAL","COMPILED SUNDAY 06-DECEMBER-2026, NO RING AT THE WEEKEND (LME BOARD CARRIED ON THE FRIDAY 04-DECEMBER OFFICIAL"),
 ("THE WINDOW ROLLED ONE SESSION THIS RUN","THE WINDOW WAS ROLLED ONE SESSION BY THE SATURDAY 05-DECEMBER RUN AND IS UNCHANGED THIS SUNDAY RUN (NO RING)"),
 ("rolled ONE SESSION to the FRIDAY 04-DECEMBER-2026 session","rolled (Saturday 05-December run) to the FRIDAY 04-DECEMBER-2026 session, unchanged at the weekend"),
 ("REVIEWED 05-DECEMBER: no newer public disclosure","REVIEWED 06-DECEMBER: no newer public disclosure"),
 ("REVIEWED 05-DECEMBER. NO NEW DATED","REVIEWED 06-DECEMBER. NO NEW DATED")]
cnt={}
def f(s):
    for a,b in REPL:
        if a in s: cnt[a[:25]]=cnt.get(a[:25],0)+s.count(a); s=s.replace(a,b)
    return s
for k in list(d.keys()):
    if k in ('report_date','ew','sources'): continue
    d[k]=walk(d[k],f)
print(cnt); assert len(cnt)==6 and cnt["COMPILED SATURDAY 05-DECE"]==23,cnt

C=d['caveats']
assert C[0].startswith("THE BOARD ON THIS PAGE IS THE COMPLETE FRIDAY 04-DECEMBER-2026") and C[1].startswith("SOURCE CHECK THIS RUN (05-DECEMBER)")
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE FRIDAY 04-DECEMBER-2026 LME OFFICIAL, the last trading session before the weekend. THIS SUNDAY 06-DECEMBER RUN IS COMPILED AT ABOUT 02:40 LONDON; THERE IS NO LME RING ON SATURDAY OR SUNDAY, so the board is CARRIED ON FRIDAY'S OFFICIAL because the market is shut - it is not lagging, and nothing was estimated or taken intraday. The board was rolled to 04-December by the Saturday run (03-December forms the previous column) and is unchanged this run. Next print: Monday 07-December, 13:20 London. "
 "The Trading Economics aluminium reference (about $2,851.10, +0.36% on 04-December) is a reference, not an official, and is cited in text only.")
C[1]=("SOURCE CHECK THIS RUN (06-DECEMBER): the cache-busted Westmetall ENGLISH AND GERMAN overviews were both fetched again and AGREE on every price, stock and FX figure for the 04-December session (aluminium cash 2,997.50, three-month 2,842.00, stock 211,600; copper 12,106.50/12,175.00; nickel 15,430.00/15,620.00; zinc 3,538.50/3,541.50; lead 1,860.00/1,887.00; tin 41,700.00/41,050.00; EUR/USD MTLE 1.08030); the aluminium per-metal daily table shows 04-December as its newest row with NO later row (03-December 2,910.50/2,807.50/211,825, 02-December 2,961.00/2,845.00/212,050, 01-December 2,905.00/2,818.00/213,025 and 30-November 2,929.00/2,806.00/215,025 match the stored series), confirming the board is complete for the week.")
hit=0
for i,cv in enumerate(C):
    if cv.startswith("FETCH NOTE"):
        hit+=1
        C[i]=("FETCH NOTE 06-DECEMBER (SUNDAY, WEEKEND): no authorised fetch was blocked except mining.com (HTTP 403; not retried, no other client used - AL Circle and SMM covered the same ground). The Westmetall EN and DE overviews and the aluminium per-metal table, AL Circle news (items dated 04-06 December), SMM news (no aluminium price items dated 05-06 December) and the Straits Daily Brief (06-December) were fetched. Copper, nickel, zinc and lead per-metal tables were not re-fetched because both overviews show the same 04-December session the Saturday run verified against those tables. Trading Economics macro rows are CARRIED from the Friday 04-December session (no trading since). Q1-2027 JAPANESE PREMIUM: a fresh web search found NO settlement; SMM (01-December) reports South32's first Q1 offer at $195/t (valid to 03-December) and Reuters-sourced reports show producer offers of $195-220/t, so the offer band is carried as pending. No inputs hist mark was appended (no new session, no new periodic print); no earnings_history back-fill this run.")
    elif cv.startswith("MACRO ROWS ARE MIXED-SESSION"):
        hit+=1
        o="The Straits Daily Brief (05-December) is AI-assisted; its transit figure (29-November) is six days old, its AIS holding count (77) is a floor, the IMO '150 ships attacked' figure is single-source, and the IRGC claim that three tankers struck mines is unconfirmed by any maritime authority."
        assert o in cv
        C[i]=cv.replace(o,"The Straits Daily Brief (06-December) is AI-assisted; it shows Brent settled $91.63 (-1.41%) at Friday's close, within the Trading Economics range; its transit figure (29-November) is a week old, its AIS holding count (140 at 00:00 UTC, up from 77 a day earlier, reflecting a wider watch box/coverage rather than a confirmed surge) is a floor, and the IRGC claim that five tankers exploded is uncorroborated by any maritime authority.")
assert hit==2,hit

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('STRAIT OF HORMUZ'):
        r['risk']+=(" UPDATE 06-DECEMBER: Straits Daily Brief - still effectively CLOSED to commercial shipping; latest IMF PortWatch count 3 transits on 29-November against 85/day pre-crisis; 140 AIS-visible vessels holding (a floor). The IRGC now claims five tankers exploded east of the strait (up from three), uncorroborated by any maritime authority; Washington and Tehran are exchanging terms via Qatari and Omani mediators but nothing has been signed. Trend held at UP.")
        r['trend']='up'; hit+=1
    elif r['risk'].startswith('TARIFF POLICY'):
        r['risk']+=(" UPDATE 06-DECEMBER (AL Circle analysis, 05-December): the EU can suspend trade concessions if US duties above 15% on its metal exports remain in force on 31-December; the US finalised circumvention rulings putting cash deposits above 605% on uncertified aluminium containers from Vietnam and Thailand; a Section 301 tariff of up to 25% on India is floated (not stacking on Section 232). Trend held at "+r['trend'].upper()+".")
        hit+=1
assert hit==2,hit
d['outlook']['ai_analysis'].insert(0,"SUNDAY 06-DECEMBER (WEEKEND, BOARD CARRIED ON THE 04-DECEMBER OFFICIAL): no price change - three-month $2,842.00, cash $2,997.50, backwardation $155.50, stock a 211,600 t series low. Weekend news is mixed: AL Circle notes the Platts alumina benchmark at $400.40/t in November and an Emkay Global projection of a ~400 kt deficit in 2027, against EGA's Al Taweelah at 75% restoration and new capacity in India (Hindalco's 374,000 tpa Aditya expansion contracting its second phase). Hormuz stays closed with mediation unsigned. Q1-2027 Japanese premium talks remain open (South32 first offer $195/t vs Q4 $255/t).")

for p in d['producer_status']:
    p['asof']=RD
    if p['name'].startswith('EGA'):
        p['update']="CONFIRMED 06-DECEMBER (AL Circle analysis, 05-December): restoration 75% complete at 01-December - 987 reduction cells restarted, all 404 cells of potline 1 operating; full restart targeted in Q1-2027. "+p['update']
        p['src']=[L_AN,S_AN]

d['so_what']={"line":"Weekend: LME aluminium holds Friday's settings - three-month $2,842, a $155.50 cash premium over three-month and stocks at a 211,600 t low - with Hormuz still closed and Q1-2027 Japanese premium talks unresolved going into Monday's ring.",
 "points":[
 "WHAT MOVED: nothing on the LME (no weekend trading). The week closed with three-month at $2,842.00 (+$36.00 on the week from $2,806.00) and cash at $2,997.50, a $155.50 backwardation (cash above three-month), with visible stock drawing for a twelfth session to 211,600 t.",
 "WHY IT MATTERS: nearby metal is getting scarcer while the forward stays capped. Costs are rising (the alumina benchmark averaged about $400/t in November) and analysts at Emkay Global project a ~400 kt deficit in 2027, but EGA's Al Taweelah is 75% restored and new capacity is coming in India.",
 "48H DEVELOPMENTS: Hormuz remains effectively closed (3 transits on 29-November vs 85/day pre-crisis); US-Iran terms are passing through Qatari and Omani mediators with nothing signed. The EU can suspend trade concessions if US metal duties above 15% persist on 31-December. South32's first Q1-2027 Japanese premium offer was $195/t, down from Q4's $255/t.",
 "WHAT TO WATCH: Monday's official against $2,760 (a settle below resumes the decline) and $2,894 / $2,994.50 (a settle above $2,994.50 would mark a low); whether the backwardation holds above $15; the Fed on 9-December; the Q1-2027 Japanese premium settlement."]}

d['feed']=([
 {"when":"Sun 06-Dec","impact":"Bullish","text":"HORMUZ: still closed; 140 vessels holding; IRGC claims five tankers hit (uncorroborated); Qatar/Oman mediation, nothing signed (Straits brief 06-Dec)."},
 {"when":"Sat 05-Dec","impact":"Bullish","text":"ALUMINA/DEFICIT: Platts alumina $400.40/t in November; Emkay sees ~400 kt deficit in 2027; EGA 75% restored (AL Circle analysis)."},
 {"when":"Sat 05-Dec","impact":"Mixed","text":"TARIFFS: EU may suspend concessions if US metal duties above 15% persist on 31-Dec; US 605%+ deposits on uncertified Vietnam/Thailand containers (AL Circle)."},
 {"when":"Sun 06-Dec","impact":"Bearish","text":"CAPACITY: HCC wins phase-2 pot-line contract for Hindalco's 374,000 tpa Aditya expansion, Odisha (AL Circle)."},
]+d['feed'])[:12]

d['news']=[
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish","url":S_ST,
  "headline":"HORMUZ STILL CLOSED; MEDIATION UNSIGNED (Straits Daily Brief, 06-December): the strait remains effectively closed to commercial shipping - IMF PortWatch shows 3 transits on 29-November against 85 a day pre-crisis - with 140 AIS-visible vessels holding at 00:00 UTC (a floor). The IRGC now claims five tankers exploded and caught fire east of the strait, up from three, uncorroborated by any maritime authority. Washington and Tehran continue to exchange terms through Qatari and Omani mediators; nothing has been signed."},
 {"theme":"Alumina","horizon":"0-12 months","impact":"Bullish","url":S_AN,
  "headline":"ALUMINA ABOVE $400 AND A 2027 DEFICIT CALL (AL Circle analysis, 05-December): the Platts alumina benchmark reached $400.40/t in November, up 5.03% on the month and 14.44% since 30-September; Emkay Global projects an aluminium deficit of about 400,000 t in 2027 and a similar gap in 2028. Guinea supplies 73.9% of global bauxite exports and 91.7% of China's seaborne bauxite imports - a concentration risk for the alumina chain. EGA's Al Taweelah is 75% restored with full restart targeted in Q1-2027."},
 {"theme":"Policy","horizon":"0-3 months","impact":"Mixed","url":S_TA,
  "headline":"TARIFF PRESSURE POINTS (AL Circle analysis, 05-December): under Regulation (EU) 2026/1455 the EU can suspend trade concessions if US duties above 15% remain on 31-December, with roughly half of EU metal exports reportedly above the cap; the US finalised circumvention rulings putting cash deposits above 605% on uncertified aluminium containers from Vietnam and Thailand made from Chinese foil; a preliminary ruling could raise Korean foil duties to 105.8%; Washington floats a Section 301 tariff of up to 25% on India that would not stack on Section 232 metal duties."},
 {"theme":"Supply","horizon":"Structural","impact":"Bearish","url":S_HI,
  "headline":"INDIAN CAPACITY ADVANCES (AL Circle, 06-December): HCC won a ~INR 2.045bn repeat contract for the second phase of Hindalco's Aditya aluminium smelter expansion at Lapanga, Odisha - 181 pot shells and superstructures (360 across both phases); the project is planned to add 374,000 tpa of smelting capacity in two phases."},
 {"theme":"Premiums","horizon":"0-3 months","impact":"Bearish","url":S_S32,
  "headline":"FIRST Q1-2027 MJP OFFER AT $195 (SMM, 01-December): South32 quoted its first January-March CIF Japan premium at $195/t, $60 below Q4's $255/t (offer valid to 03-December); broader Reuters-sourced reports show offers of $195-220/t with buyers citing spot deals below $150/t. No settlement had been reported by 06-December."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

d['sources'].insert(0,["Westmetall - LME official prices and stocks, 04-Dec-2026 session RE-VERIFIED 06-Dec (EN and DE overviews agree; Al per-metal table newest row 04-Dec, no later row - weekend)",W])
for x in ([L_ST,S_ST],[L_AN,S_AN],[L_TA,S_TA],[L_HI,S_HI],[L_S32,S_S32]): d['sources'].append(x)
for x in ([L_ST,S_ST],[L_AN,S_AN],[L_TA,S_TA],[L_S32,S_S32]): d['outlook']['sources'].append(x)

for k in ('short_term','long_term'):
    w=d['ew'][k]['writeup']; assert w.startswith('REVIEWED 05-DECEMBER'),k
    d['ew'][k]['writeup']="REVIEWED 06-DECEMBER (WEEKEND, NO NEW SESSION): count, targets, alternates and invalidation levels unchanged from the 05-December review below; the weekly candle closed at 2,842.00 inside the 2,700-2,850 completion zone. "+w
d['ew']['updated']=RD

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-12-04',2997.5,2842.0,211600]
ph['updated']=RD
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok')
