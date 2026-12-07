# Daily data refresh - 2026-12-07 (MONDAY, ~02:40 UTC; BEFORE Monday's 13:20 London ring). Board CARRIED on the Friday 04-Dec official, the latest
# published session (re-verified: cache-busted EN + DE overviews agree on 04-Dec incl. stocks and MTLE 1.08030; Al per-metal table newest row 04-Dec).
# Refreshed: Hormuz (Straits 07-Dec: closed; 191 holding; UKMTO tanker struck off Khor Fakkan 06-Dec; US forces disabled M/T Fogas; CENTCOM 166 redirected),
# Q1-2027 MJP search (no settlement; offers $195-220/t), AL Circle 05-Dec (US renewables), SMM 07-Dec (China ingot/billet inventories). EW unchanged.
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-12-07'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"
S_ST="https://straits.live/briefs/2026-12-07"; L_ST="Straits Daily Brief - Strait of Hormuz, 07-Dec-2026 (effectively closed to commercial shipping; 3 transits on 29-Nov per IMF PortWatch vs 85/day pre-crisis; 191 AIS-visible vessels holding at 00:00 UTC (a floor); UKMTO: tanker struck off Khor Fakkan 06-Dec; US forces disabled M/T Fogas in the Gulf of Oman; CENTCOM: 166 vessels redirected since July; Iranian claim of five tankers on fire uncorroborated; AI-assisted)"
S_MJ="https://rallies.ai/news/global-aluminium-producers-seek-q1-premiums-of-195-220t-from-japan-buyers-01a79259a3d4704a"; L_MJ="Reuters via rallies.ai - Global aluminium producers seek Q1-2027 premiums of $195-$220/t from Japan buyers; buyers cite spot deals below $150/t; talks open (no settlement found by 07-Dec search)"
S_RE="https://www.alcircle.com/news/us-renewable-energy-generation-grows-10-9-in-h1-2026-strengthening-the-cleaner-power-outlook-for-the-aluminium-industry-a-look-ahead-to-2027-122242"; L_RE="AL Circle (05-Dec-2026) - US renewable generation +10.9% in H1-2026; renewables 30.2% of US electricity (27.8% a year earlier); solar +21.6%, hydro +10.1%"
S_SM="https://www.metal.com/en/newscontent/UP7VLE4GP2VCLXLQNDZM4VBKN3JHE4BZIYIKSPQ-chinas-secondary-aluminum-alloy-ingot-inventory-down-by-115-mt-on-december-7"; L_SM="SMM (07-Dec-2026) - China secondary aluminium alloy ingot inventory down 115 t on 07-December; 6063 billet inventory also lower"
S_TE="https://tradingeconomics.com/commodity/aluminum"; L_TE="Trading Economics - aluminium $2,851.10 (04-Dec, +0.36%); EGA Al Taweelah 75% restored; China output on track to exceed a record 46 Mt in 2026 (reference only, not an official)"

def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==2997.5 and B['LME 3-month']['cur']==2842.0 and B['LME warehouse stock (t)']['cur']==211600
assert d['lme_series'][-1][0]=='04-Dec' and d['metals_series']['asof']=='2026-12-04'

REPL=[("COMPILED SUNDAY 06-DECEMBER-2026 ABOUT 02:40 LONDON. THERE IS NO LME RING ON SATURDAY OR SUNDAY, SO THE BOARD IS THE FRIDAY","COMPILED MONDAY 07-DECEMBER-2026 ABOUT 02:40 LONDON, BEFORE MONDAY'S RING (TODAY'S OFFICIAL PRINTS 13:20 LONDON), SO THE BOARD IS STILL THE FRIDAY"),
 ("and is UNCHANGED this run, re-verified against the public source","and is UNCHANGED this Monday pre-ring run, re-verified against the public source on 07-December"),
 ("The next official prints Monday 07-December 13:20 London.","The next official prints today, Monday 07-December, 13:20 London."),
 ("COMPILED SUNDAY 06-DECEMBER-2026, NO RING AT THE WEEKEND (LME BOARD CARRIED ON THE FRIDAY 04-DECEMBER OFFICIAL","COMPILED MONDAY 07-DECEMBER-2026 BEFORE THE MONDAY RING (LME BOARD CARRIED ON THE FRIDAY 04-DECEMBER OFFICIAL"),
 ("AND IS UNCHANGED THIS SUNDAY RUN (NO RING)","AND IS UNCHANGED THROUGH THIS MONDAY PRE-RING RUN"),
 ("unchanged at the weekend","unchanged through the Monday 07-December pre-ring run"),
 ("REVIEWED 06-DECEMBER: no newer public disclosure","REVIEWED 07-DECEMBER: no newer public disclosure"),
 ("REVIEWED 06-DECEMBER. NO NEW DATED","REVIEWED 07-DECEMBER. NO NEW DATED")]
cnt={}
def f(s):
    for a,b in REPL:
        if a in s: cnt[a[:30]]=cnt.get(a[:30],0)+s.count(a); s=s.replace(a,b)
    return s
for k in list(d.keys()):
    if k in ('report_date','ew','sources'): continue
    d[k]=walk(d[k],f)
print(cnt); assert len(cnt)==7 and cnt['COMPILED SUNDAY 06-DECEMBER-20']==23,cnt

C=d['caveats']
assert C[0].startswith("THE BOARD ON THIS PAGE IS THE COMPLETE FRIDAY 04-DECEMBER-2026") and C[1].startswith("SOURCE CHECK THIS RUN (06-DECEMBER)")
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE FRIDAY 04-DECEMBER-2026 LME OFFICIAL, the latest published session. THIS MONDAY 07-DECEMBER RUN IS COMPILED AT ABOUT 02:40 LONDON, BEFORE TODAY'S RING (the Monday official prints at 13:20 London), so Friday's official is the latest published figure and is CARRIED - it is not lagging, and nothing was estimated or taken intraday. 03-December forms the previous column. "
 "The Trading Economics aluminium reference (about $2,851.10, +0.36% on 04-December) is a reference, not an official, and is cited in text only.")
C[1]=("SOURCE CHECK THIS RUN (07-DECEMBER): the cache-busted Westmetall ENGLISH AND GERMAN overviews were both fetched again and AGREE on every price, stock and FX figure for the 04-December session (aluminium cash 2,997.50, three-month 2,842.00, stock 211,600; copper 12,106.50/12,175.00; nickel 15,430.00/15,620.00; zinc 3,538.50/3,541.50; lead 1,860.00/1,887.00; tin 41,700.00/41,050.00; EUR/USD MTLE 1.08030); the aluminium per-metal daily table shows 04-December as its newest row with NO later row (03-December 2,910.50/2,807.50/211,825, 02-December 2,961.00/2,845.00/212,050, 01-December 2,905.00/2,818.00/213,025, 30-November 2,929.00/2,806.00/215,025 match the stored series).")
hit=0
for i,cv in enumerate(C):
    if cv.startswith("FETCH NOTE"):
        hit+=1
        C[i]=("FETCH NOTE 07-DECEMBER (MONDAY, PRE-RING): no authorised fetch was blocked; mining.com was not attempted (blocked on prior runs; AL Circle and SMM covered the same ground). The Westmetall EN and DE overviews and the aluminium per-metal table, Trading Economics aluminium, AL Circle news (latest items dated 05-December), SMM news (items dated 07-December: China secondary ingot and billet inventories) and the Straits Daily Brief (07-December) were fetched. Copper, nickel, zinc and lead per-metal tables were not re-fetched because both overviews still show the 04-December session verified against those tables on 05-December. Trading Economics macro rows are CARRIED from the Friday 04-December session. Q1-2027 JAPANESE PREMIUM: a fresh extended web search found NO settlement; producer offers remain $195-220/t (South32 first offer $195/t) against buyer reports of spot deals below $150/t, so the offer band is carried as pending. No inputs hist mark was appended (no new session, no new periodic print); no earnings_history back-fill this run.")
    elif cv.startswith("MACRO ROWS ARE MIXED-SESSION"):
        hit+=1
        o="The Straits Daily Brief (06-December) is AI-assisted; it shows Brent settled $91.63 (-1.41%) at Friday's close, within the Trading Economics range; its transit figure (29-November) is a week old, its AIS holding count (140 at 00:00 UTC, up from 77 a day earlier, reflecting a wider watch box/coverage rather than a confirmed surge) is a floor, and the IRGC claim that five tankers exploded is uncorroborated by any maritime authority."
        assert o in cv
        C[i]=cv.replace(o,"The Straits Daily Brief (07-December) is AI-assisted; it shows Brent at $91.39 (-0.26%) at 23:40 UTC but a conflicting $92.60 in its status bar, so neither is used as a figure here; its transit figure (29-November) is eight days old, its AIS holding count (191 at 00:00 UTC, up from 140) is a floor that excludes ships near working ports and off Fujairah/Khor Fakkan, and the Iranian claim that five tankers caught fire remains uncorroborated by any maritime authority.")
assert hit==2,hit

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('STRAIT OF HORMUZ'):
        r['risk']+=(" UPDATE 07-DECEMBER: Straits Daily Brief - still effectively CLOSED; 191 AIS-visible vessels holding (a floor, up from 140); UKMTO reported a tanker struck off Khor Fakkan on 06-December, a Romanian sailor was reported injured on the tanker Andromeda off Fujairah, and US forces disabled the Angola-flagged M/T Fogas in the Gulf of Oman for ignoring blockade warnings (CENTCOM: 166 vessels redirected since July). Incidents are spreading to the Gulf of Oman anchorages outside the strait. Trend held at UP.")
        r['trend']='up'; hit+=1
assert hit==1,hit
d['outlook']['ai_analysis'].insert(0,"MONDAY 07-DECEMBER (PRE-RING, BOARD CARRIED ON THE 04-DECEMBER OFFICIAL): no new LME print until 13:20 London - three-month $2,842.00, cash $2,997.50, backwardation $155.50, stock a 211,600 t series low. Overnight the Hormuz picture worsened at the margin: a tanker was struck off Khor Fakkan and US forces disabled a blockade runner in the Gulf of Oman, pushing incidents outside the strait itself, while the holding queue grew to 191 vessels. Q1-2027 Japanese premium talks remain open (offers $195-220/t vs Q4 $255/t). The Fed decision on 9-December is the week's macro event.")

for p in d['producer_status']:
    p['asof']=RD

d['so_what']={"line":"Monday pre-ring: LME aluminium carries Friday's settings - three-month $2,842, a $155.50 cash premium over three-month and stocks at a 211,600 t low - as Hormuz incidents spread into the Gulf of Oman and Q1-2027 Japanese premium talks stay open.",
 "points":[
 "WHAT MOVED: no new LME official yet (Monday's prints at 13:20 London). Friday closed three-month at $2,842.00 (+$36.00 on the week) and cash at $2,997.50, a $155.50 backwardation (cash above three-month), with visible stock down for a twelfth session to 211,600 t.",
 "WHY IT MATTERS: nearby metal stays scarce while the forward is capped. Freight and Gulf supply risk is rising again - a tanker was struck off Khor Fakkan on 06-December and US forces disabled a blockade runner in the Gulf of Oman - and 191 vessels are holding around the strait.",
 "48H DEVELOPMENTS: Q1-2027 Japanese premium offers are $195-220/t (South32 first offer $195/t, Q4 settled $255/t) with buyers citing spot below $150/t - no settlement yet. China's secondary alloy ingot and billet inventories edged lower on 07-December (SMM).",
 "WHAT TO WATCH: today's official against $2,760 (a settle below resumes the decline) and $2,894 / $2,994.50 (a settle above $2,994.50 would mark a low); whether the backwardation holds; the Fed on 9-December; the Q1-2027 Japanese premium settlement."]}

d['feed']=([
 {"when":"Mon 07-Dec","impact":"Bullish","text":"HORMUZ: still closed; 191 vessels holding; UKMTO tanker struck off Khor Fakkan 06-Dec; US disables M/T Fogas in Gulf of Oman (Straits brief 07-Dec)."},
 {"when":"Mon 07-Dec","impact":"Bearish","text":"MJP Q1-2027: offers $195-220/t vs Q4 $255/t; buyers cite spot deals below $150/t; no settlement yet (Reuters)."},
 {"when":"Mon 07-Dec","impact":"Mixed","text":"CHINA: secondary aluminium alloy ingot inventory -115 t; 6063 billet inventory lower on 07-Dec (SMM)."},
]+d['feed'])[:12]

d['news']=[
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish","url":S_ST,
  "headline":"HORMUZ INCIDENTS SPREAD TO GULF OF OMAN ANCHORAGES (Straits Daily Brief, 07-December): the strait remains effectively closed - IMF PortWatch shows 3 transits on 29-November against 85 a day pre-crisis - and 191 AIS-visible vessels were holding at 00:00 UTC (a floor, up from 140). UKMTO reported a tanker struck off Khor Fakkan on 06-December; a Romanian sailor was reported injured on the tanker Andromeda off Fujairah, which Iran says struck a sea mine; US forces disabled the Angola-flagged M/T Fogas in the Gulf of Oman after it allegedly ignored blockade warnings, and CENTCOM says 166 vessels have been redirected since July. Iran's claim that five tankers caught fire remains uncorroborated."},
 {"theme":"Premiums","horizon":"0-3 months","impact":"Bearish","url":S_MJ,
  "headline":"Q1-2027 MJP STILL UNSETTLED (Reuters-sourced reports; search 07-December): global producers are offering $195-220/t for January-March shipments to Japan, against Q4's $255/t, with South32's first offer at $195/t; buyers cite recent spot transactions below $150/t. No settlement had been reported at compile."},
 {"theme":"China","horizon":"Immediate","impact":"Mixed","url":S_SM,
  "headline":"CHINA DOWNSTREAM INVENTORIES EDGE LOWER (SMM, 07-December): secondary aluminium alloy ingot inventory fell 115 t and 6063 billet inventory declined on 07-December. Trading Economics notes China's 2026 output is on track to exceed a record 46 Mt despite the 45 Mt capacity cap."},
 {"theme":"Energy","horizon":"Structural","impact":"Mixed","url":S_RE,
  "headline":"US POWER MIX SHIFTS TO RENEWABLES (AL Circle, 05-December): US renewable generation rose 10.9% in H1-2026 to 30.2% of electricity (27.8% a year earlier), with solar up 21.6% and hydro up 10.1% - relevant to smelter power-sourcing and low-carbon metal supply."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

d['sources'].insert(0,["Westmetall - LME official prices and stocks, 04-Dec-2026 session RE-VERIFIED 07-Dec pre-ring (EN and DE overviews agree; Al per-metal table newest row 04-Dec, no later row)",W])
for x in ([L_ST,S_ST],[L_MJ,S_MJ],[L_SM,S_SM],[L_RE,S_RE],[L_TE,S_TE]): d['sources'].append(x)
for x in ([L_ST,S_ST],[L_MJ,S_MJ]): d['outlook']['sources'].append(x)

for k in ('short_term','long_term'):
    w=d['ew'][k]['writeup']; assert w.startswith('REVIEWED 06-DECEMBER'),k
    d['ew'][k]['writeup']="REVIEWED 07-DECEMBER (MONDAY PRE-RING, NO NEW SESSION): " + w[len("REVIEWED 06-DECEMBER (WEEKEND, NO NEW SESSION): "):] if w.startswith("REVIEWED 06-DECEMBER (WEEKEND, NO NEW SESSION): ") else "REVIEWED 07-DECEMBER (MONDAY PRE-RING, NO NEW SESSION): count unchanged. "+w
d['ew']['updated']=RD

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-12-04',2997.5,2842.0,211600]
ph['updated']=RD
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok')
