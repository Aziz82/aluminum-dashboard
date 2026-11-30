# Daily data refresh - 2026-11-30 (MONDAY, ~02:40 UTC = ~02:40 London, BEFORE the 13:20 ring). Latest PUBLISHED official = Friday 27-Nov.
# Re-verified this run: cache-busted EN + DE overviews agree on 27-Nov for all metals/stocks/MTLE 1.09660; Al per-metal table newest row 27-Nov.
# Refreshed: Hormuz (Straits 30-Nov: closed; 49 holding; JMIC via Asharq Al-Awsat 17 tankers struck in Nov; Iranian mine claims unconfirmed),
# SMM 30-Nov items (secondary alloy ingot inventory; anode seller Dec cut headline - different basis, NOT appended), OPEC+ 29-Nov outcome
# (not located), Q1-2027 MJP offers (not located), TE aluminium 27-Nov close + outlook. EW count unchanged (no new session).
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-11-30'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"
S_ST="https://straits.live/briefs/2026-11-30"; L_ST="Straits Daily Brief - Strait of Hormuz, 30-Nov-2026 (effectively closed; 1 transit on 22-Nov per IMF PortWatch vs 85/day pre-crisis; 49 AIS-visible vessels holding; JMIC via Asharq Al-Awsat: 17 tankers struck in the Strait in November; Iranian navy/IRGC mine-strike claims unconfirmed; Brent $95.44; AI-assisted)"
S_SM="https://news.metal.com/"; L_SM="SMM news (30-Nov-2026): China secondary aluminium alloy ingot inventory in three major consumption areas 3,522 t, -106 t day on day; headline that a major Chinese prebaked-anode seller lowered its December-2026 base price by Yuan 123/t (article not retrievable at compile)"
S_TE="https://tradingeconomics.com/commodity/aluminum"; L_TE="Trading Economics - Aluminum (page updated 30-Nov-2026; 27-Nov close about $2,782.70/t, -9.61% on the month; LME lending-guidance threshold cut to 30% from 50%; cited forecast shift from a 1.1 Mt 2026 deficit to an 830 kt 2027 surplus; TE model $2,764 end-quarter)"
S_MJ="https://www.spglobal.com/energy/en/news-research/latest-news/metals/101326-japanese-q4-aluminum-premium-falls-35-to-255mt-cif-japan"; L_MJ="S&P Global - Japanese Q4 aluminum premium falls 35% to $255/mt CIF Japan (participants expect premiums to stay under pressure into Q1-2027)"

def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==2983.0 and B['LME 3-month']['cur']==2835.5 and B['LME warehouse stock (t)']['cur']==215625
assert d['lme_series'][-1][0]=='27-Nov' and d['metals_series']['asof']=='2026-11-27'

O1="COMPILED SUNDAY 29-NOVEMBER-2026 (NO RING AT THE WEEKEND; LME BOARD CARRIED ON THE FRIDAY 27-NOVEMBER OFFICIAL, THE LAST TRADING SESSION, RE-VERIFIED THIS RUN)."
N1="COMPILED MONDAY 30-NOVEMBER-2026 BEFORE THE RING (LME BOARD ON THE FRIDAY 27-NOVEMBER OFFICIAL, THE LATEST PUBLISHED SESSION, RE-VERIFIED THIS RUN; MONDAY'S OFFICIAL PRINTS 13:20 LONDON)."
O2="COMPILED SUNDAY 29-NOVEMBER-2026 ABOUT 02:40 LONDON. THERE IS NO LME RING TODAY (WEEKEND), SO THE BOARD IS THE FRIDAY 27-NOVEMBER-2026 LME OFFICIAL - THE LAST TRADING SESSION AND THE CORRECT FIGURE TO CARRY THROUGH THE WEEKEND. The board was rolled to 27-November by the Saturday run (the Thursday 26-November official is the PREVIOUS column) and is UNCHANGED this run; it was re-verified against the public source. "
N2="COMPILED MONDAY 30-NOVEMBER-2026 ABOUT 02:40 LONDON, BEFORE THE RING. MONDAY'S OFFICIAL PRINTS AT 13:20 LONDON, SO THE BOARD IS THE FRIDAY 27-NOVEMBER-2026 LME OFFICIAL - THE LATEST PUBLISHED SESSION. The board was rolled to 27-November by the Saturday run (the Thursday 26-November official is the PREVIOUS column) and is UNCHANGED this run; it was re-verified against the public source. "
cnt={'1':0,'2':0,'rv':0}
def f(s):
    for k,a,b in (('1',O1,N1),('2',O2,N2)):
        if a in s: cnt[k]+=s.count(a); s=s.replace(a,b)
    for a,b in (("REVIEWED 29-NOVEMBER: no newer public disclosure","REVIEWED 30-NOVEMBER: no newer public disclosure"),("REVIEWED 29-NOVEMBER. NO NEW DATED","REVIEWED 30-NOVEMBER. NO NEW DATED")):
        if a in s: cnt['rv']+=s.count(a); s=s.replace(a,b)
    return s
for k in list(d.keys()):
    if k in ('report_date','ew','sources'): continue
    d[k]=walk(d[k],f)
print(cnt); assert cnt['1']>=8 and cnt['2']>=5, cnt

C=d['caveats']
assert C[0].startswith("THE BOARD ON THIS PAGE IS THE COMPLETE FRIDAY 27-NOVEMBER-2026") and C[1].startswith("SOURCE CHECK THIS RUN (29-NOVEMBER)")
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE FRIDAY 27-NOVEMBER-2026 LME OFFICIAL, the latest published session. THIS MONDAY 30-NOVEMBER RUN IS COMPILED AT ABOUT 02:40 LONDON, BEFORE THE RING; Monday's official prints at 13:20 London, so Friday's official is the correct figure to show - nothing was estimated or taken intraday. The board was rolled to 27-November by the Saturday run (26-November forms the previous column) and is unchanged this run. Next print: Monday 30-November, 13:20 London, captured by the Tuesday run.")
C[1]=("SOURCE CHECK THIS RUN (30-NOVEMBER): the cache-busted Westmetall ENGLISH AND GERMAN overviews were both fetched again and AGREE on every price, stock and FX figure for the 27-November session (aluminium cash 2,983.00, three-month 2,835.50, stock 215,625; copper 12,311.50/12,330.00; nickel 15,745.00/15,845.00; zinc 3,677.00/3,565.00; lead 1,840.00/1,871.00; tin 40,275.00/40,200.00; EUR/USD MTLE 1.09660); the aluminium per-metal daily table shows 27-November as its newest row with NO later row (26-November 2,980.00/2,820.50/216,650; 25-November 2,849.00/2,760.00/219,200; 24-November 3,120.50/2,789.00/220,350; 23-November 3,201.50/2,834.00/221,400 match the stored series).")
hit=0
for i,cv in enumerate(C):
    if cv.startswith("FETCH NOTE"):
        hit+=1
        C[i]=("FETCH NOTE 30-NOVEMBER (MONDAY, PRE-RING): no authorised fetch was blocked. The Westmetall EN and DE overviews and the aluminium per-metal table, AL Circle news (no items dated after 27-November), SMM news, Trading Economics aluminium and the Straits Daily Brief (30-November) were fetched. Copper, nickel, zinc and lead per-metal tables were not re-fetched because both overviews show the same 27-November session the Saturday run verified against those tables. Trading Economics macro rows are CARRIED from the Friday 27-November session. WebSearches located NO published outcome of the OPEC+ ministerial of 29-November and NO Q1-2027 Japanese premium offer. SMM's front page carries a headline that a major Chinese prebaked-anode seller cut its December-2026 base price by Yuan 123/t, but the article could not be retrieved and it is a seller list price, not the Shandong tender basis of the anode history, so it is noted in the anode row and NOT appended. No inputs hist mark was appended.")
    elif cv.startswith("MACRO ROWS ARE MIXED-SESSION"):
        hit+=1
        a="The Straits Daily Brief (29-November) is AI-assisted: it shows Brent settled $95.44 (+0.88%) at Friday's close, which differs in direction from the Trading Economics reading of about -2.5% on the day - the discrepancy is shown rather than resolved; its transit figure (22-November) is a week old, its AIS count likely undercounts, and IRGC claims of strikes on vessels are unconfirmed by any maritime authority."
        assert a in cv
        C[i]=cv.replace(a,"The Straits Daily Brief (30-November) is AI-assisted: it shows Brent at $95.44, unchanged from Friday's settle (its own header shows $95.63), which differs in direction from the Trading Economics Friday reading of about -2.5% - the discrepancy is shown rather than resolved; its transit figure (22-November) is eight days old, its AIS holding count (49) likely undercounts, and the Iranian navy and IRGC mine-strike claims come from different bodies with different counts and are not findings of a maritime authority.")
assert hit==2

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('STRAIT OF HORMUZ'):
        r['risk']+=(" UPDATE 30-NOVEMBER: Straits Daily Brief - still effectively CLOSED; the army chief's line that the Strait stays shut until Iran's conditions are met stands; 49 AIS-visible vessels holding (likely undercounted); Asharq Al-Awsat, citing JMIC, reports 17 tankers struck in the Strait in November, while Iranian navy and IRGC claims of tankers hitting mines (with differing counts) are unconfirmed by any maritime authority; CNBC reports a Saudi-led coalition struck Houthi targets. Trend held at UP.")
        r['trend']='up'; hit+=1
assert hit==1
hit=0
for cat in d['outlook']['catalysts']:
    if cat['date']=='Daily, from Mon 30-Nov':
        a="OPEC+ ministerial Sunday 29-November to set the 2027 production framework (outcome not yet published at the 29-November compile);"
        assert a in cat['event']
        cat['event']=cat['event'].replace(a,"OPEC+ ministerial of Sunday 29-November on the 2027 production framework (no published outcome located at the 30-November compile);",1); hit+=1
assert hit==1
d['outlook']['ai_analysis'].insert(0,"MONDAY 30-NOVEMBER (PRE-RING, BOARD ON THE 27-NOVEMBER OFFICIAL): no price change since Friday - three-month $2,835.50, cash $2,983.00, backwardation $147.50, stock a 215,625 t series low. Today's 13:20 London official is the first test of whether the $75.50 two-day rebound extends toward $2,894 or fades back under $2,760. Gulf supply risk is unchanged-to-firmer: Hormuz remains effectively closed and JMIC-cited reporting counts 17 tankers struck in November. Bearish counterweights persist in public commentary (Trading Economics cites a shift to an 830 kt surplus in 2027 and new Indonesian capacity). No OPEC+ 2027 outcome and no Q1-2027 Japanese premium offer had been published at compile.")

for p in d['producer_status']:
    p['asof']=RD

for r in d['inputs']:
    if r['name']=='Pre-baked anodes':
        r['src']=("NOTED 30-NOVEMBER (NOT APPENDED): SMM's front page (news.metal.com, 30-November) carries a headline that a major Chinese prebaked-anode SELLER lowered its December-2026 base selling price by Yuan 123/t month on month (regional selling prices about Yuan 6,497-6,547/t); the article could not be retrieved at compile and it is a seller list price, not the Shandong smelter tender basis of this row's history, so it is not appended. The December Shandong tender has not been located. ")+r['src']

d['so_what']={"line":"Monday pre-ring: LME aluminium enters the week on Friday's settings - three-month $2,835.50 after a $75.50 two-day rebound, a $147.50 backwardation and stocks at a 215,625 t low - with today's official the first test of the bounce while Hormuz stays shut.",
 "points":[
 "WHAT MOVED: nothing on the LME since Friday; today's official prints at 13:20 London. The board shows three-month $2,835.50 and cash $2,983.00, a $147.50 backwardation (cash above three-month), with visible stock down seven sessions in a row to 215,625 t.",
 "WHY IT MATTERS: nearby metal is scarce while the forward is weighed by a firm dollar, a hawkish Fed and public forecasts of a 2027 surplus as Indonesian capacity arrives; last week's bounce rode a broad short-covering rally and is unproven.",
 "48H DEVELOPMENTS: the Strait of Hormuz remains effectively closed (49 vessels holding; JMIC-cited reporting counts 17 tankers struck in November; Iranian mine claims unconfirmed). No outcome of Sunday's OPEC+ 2027 meeting and no Q1-2027 Japanese premium offer had been published by compile.",
 "WHAT TO WATCH: today's official against $2,894 and $2,994.50 (a settle above $2,994.50 would mark a low) versus a slip back under $2,760; whether the backwardation holds; the OPEC+ outcome; the Fed on 9-December; first Q1-2027 Japanese offers (Q4 settled $255/t)."]}

d['feed']=([
 {"when":"Mon 30-Nov","impact":"Bullish","text":"HORMUZ: still effectively closed; 49 vessels holding; JMIC-cited count of 17 tankers struck in November; Iranian mine-strike claims unconfirmed (Straits brief 30-Nov)."},
 {"when":"Mon 30-Nov","impact":"Mixed","text":"CHINA SCRAP ALLOY: SMM secondary alloy ingot inventory 3,522 t in three hubs, -106 t d/d (SMM 30-Nov)."},
]+d['feed'])[:12]

d['news']=[
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish","url":S_ST,
  "headline":"HORMUZ STAYS SHUT INTO THE NEW WEEK (Straits Daily Brief, 30-November): the Strait remains effectively closed; IMF PortWatch's latest count is one transit on 22-November against 85 a day pre-crisis, and 49 AIS-visible vessels were holding at 00:00 UTC (likely an undercount). Asharq Al-Awsat, citing the Joint Maritime Information Center, reports 17 tankers struck in the Strait in November; Iran's navy and Revolutionary Guard separately claim tankers hit mines, with differing counts that no maritime authority has confirmed. CNBC reports a Saudi-led coalition struck Houthi targets. Iran's army chief's position that the Strait stays closed until Tehran's conditions are met stands."},
 {"theme":"Market","horizon":"0-3 months","impact":"Bearish","url":S_TE,
  "headline":"BEARISH COMMENTARY FRAMES THE REBOUND (Trading Economics, updated 30-November): aluminium is shown down 9.61% on the month near its lowest since October 2025; the page attributes pressure to expected Indonesian supply including a new 480,000 t smelter and record Chinese output above 46 Mt against the 45 Mt cap, cites a forecast shift from a 1.1 Mt 2026 deficit to an 830 kt 2027 surplus, and notes the LME cut its aluminium lending-guidance threshold to 30% from 50% to ease the nearby squeeze. Its model points to about $2,764 at quarter-end."},
 {"theme":"China","horizon":"Immediate","impact":"Mixed","url":S_SM,
  "headline":"CHINA SECONDARY ALLOY STOCKS EDGE LOWER (SMM, 30-November): SMM's daily inventory of secondary aluminium alloy ingots in three major consumption areas was 3,522 t, down 106 t from the previous trading day. SMM's front page also headlines a December-2026 base-price cut of Yuan 123/t by a major prebaked-anode seller (article not retrievable at compile) - a small easing in a smelter carbon input."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

d['sources'].insert(0,["Westmetall - LME official prices and stocks, 27-Nov-2026 session RE-VERIFIED 30-Nov pre-ring (EN and DE overviews agree; Al per-metal table newest row 27-Nov, no later row)",W])
for x in ([L_ST,S_ST],[L_SM,S_SM],[L_TE,S_TE],[L_MJ,S_MJ]): d['sources'].append(x)
for x in ([L_ST,S_ST],[L_TE,S_TE]): d['outlook']['sources'].append(x)

for k in ('short_term','long_term'):
    w=d['ew'][k]['writeup']; assert w.startswith('REVIEWED 29-NOVEMBER'),k
    d['ew'][k]['writeup']="REVIEWED 30-NOVEMBER (MONDAY PRE-RING, NO NEW SESSION SINCE 27-NOVEMBER): count, targets, alternates and invalidation levels unchanged; today's 13:20 official is the next input. "+w[w.index('REVIEWED 28-NOVEMBER'):]
d['ew']['updated']=RD

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-11-27',2983.0,2835.5,215625]
ph['updated']=RD
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok')
