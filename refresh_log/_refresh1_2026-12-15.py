# Daily data refresh - 2026-12-15 (TUESDAY, ~05:35 UTC). Monday 14-Dec official (13:20 London) NOT YET on public Westmetall pages:
# cache-busted EN + DE overviews both still show 11-Dec (Al 2,975.00/2,757.00/209,425; MTLE 1.08280); Al + Cu per-metal tables newest row 11-Dec.
# Extended WebSearch found no public 14-Dec official. Per owner rule (3): KEEP prior session on board, say so in caveats + so_what; refresh everything else.
# References only (not officials): AL Circle 14-Dec LME aluminium $2,729.20 (-0.71%), cash-3M premium $185 (from $212); TE ~$2,678.95 14-Dec (page inconsistent).
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
RD='2026-12-15'; d['report_date']=RD
W="https://www.westmetall.com/en/markdaten.php"
S_ST="https://straits.live/briefs/2026-12-15"; L_ST="Straits Daily Brief - Strait of Hormuz, 15-Dec-2026 (status 'Closed'; IMF PortWatch 2 transits on 6-Dec vs 85/day pre-crisis; 69 AIS-visible vessels holding at 23:00 UTC 14-Dec, a floor; Iranian navy claims of strike orders and IRGC mine-strike claims unverified, CENTCOM says no vessels struck mines; UKMTO reports a tanker hit by a projectile off Oman; Brent about $84.47; AI-assisted)"
S_PX="https://www.alcircle.com/news/aluminium-price-drops-0-71-as-lme-market-pressure-eases-and-indonesia-boosts-production-122342"; L_PX="AL Circle (14-Dec-2026) - LME aluminium about $2,729.20/t (-$19.55, -0.71%; a reference, not the official), cash-to-three-month premium $185/t from $212/t after the LME lowered its lending threshold from 50% to 30%; Indonesia October exports +31% y/y to over 130,000 t; IAI October global primary output -1% to 6.251 Mt, China +1.8% to 3.85 Mt"
S_OL="https://www.alcircle.com/news/global-aluminium-outlook-2027-all-about-a-2-million-tonne-surplus-a-400-000-tonne-deficit-and-a-2-500-2-825-t-aluminium-price-forecast-122339"; L_OL="AL Circle (14-Dec-2026) - 2027 outlook: SMM ~2 Mt surplus; S&P Global 273 kt surplus (from 995 kt 2026 deficit); ING ~600 kt surplus; Emkay ~400 kt deficit; price views S&P ~$2,778/t, ING $2,825/t avg, Citi $2,500/t 6-12 months; Japan CIF premium $130/t on 01-Dec (from $385/t in June); Middle East restarts: EGA Al Taweelah 75%, Alba ~80%, Qatalum ~70%"
S_CA="https://www.alcircle.com/news/aluminium-and-steel-tariffs-remain-key-obstacles-in-uncertain-us-canada-trade-negotiations-122347"; L_CA="AL Circle (14-Dec-2026) - US-Canada talks stuck on aluminium, steel and autos; Canada signals some Section 232 duties could remain at reduced rates in a deal; Trump threatens 50% on Canadian autos in January; Miami G20 deal now appears unlikely"
S_LB="https://leprivatebanker.com/2026/12/14/lme-halves-aluminum-lending-premiums-in-third-intervention-as-squeeze-persists/"; L_LB="The Private Banker (14-Dec-2026, citing CNBC, The Edge Singapore and others) - LME reported to halve the lending premiums holders must pay and cut its backwardation cap by 50% in a third intervention; December contract $3,028/t on 14-Dec ahead of Wednesday 16-Dec expiry; one-month borrowing cost about 10%. LME notice itself not located by this run"
S_WV="https://wisevoter.com/world/2026/12/14/lme-aluminium-contract-spikes-above-january-futures"; L_WV="Wisevoter (14-Dec-2026, citing Bloomberg) - LME December aluminium spiked as much as $300/t above January ahead of 16-Dec expiry; Hammerer Aluminium Industries CEO warns of closures and job losses by end-Q1 2027 if backwardation persists"

def walk(o,f):
    if isinstance(o,dict): return {k:walk(v,f) for k,v in o.items()}
    if isinstance(o,list): return [walk(v,f) for v in o]
    if isinstance(o,str): return f(o)
    return o
B={b['name']:b for b in d['benchmark']}
assert B['LME Cash settlement']['cur']==2975.0 and B['LME 3-month']['cur']==2757.0 and B['LME warehouse stock (t)']['cur']==209425
assert d['lme_series'][-1]==["11-Dec",2975.0,2757.0,209425] and d['metals_series']['asof']=='2026-12-11'

REPL=[
 ("COMPILED MONDAY 14-DECEMBER-2026 ABOUT 02:35 LONDON, BEFORE THE RING. MONDAY'S OFFICIAL PRINTS AT 13:20 LONDON, SO THE BOARD IS STILL THE FRIDAY 11-DECEMBER-2026 LME OFFICIAL - THE LATEST PUBLISHED SESSION; it was CARRIED UNCHANGED this run",
  "COMPILED TUESDAY 15-DECEMBER-2026 ABOUT 05:35 UTC. MONDAY 14-DECEMBER'S OFFICIAL HAD NOT YET APPEARED ON THE PUBLIC WESTMETALL PAGES (ENGLISH AND GERMAN) NOR IN ANY SEARCH-FOUND PUBLIC SOURCE, SO THE BOARD STAYS ON THE FRIDAY 11-DECEMBER-2026 LME OFFICIAL - THE LATEST PUBLICLY VERIFIABLE SESSION; it was CARRIED UNCHANGED this run and is ONE SESSION BEHIND THE MARKET"),
 ("(2) re-checked 14-December: the aluminium per-metal daily table shows 11-December as its newest row",
  "(2) re-checked 15-December: the aluminium and copper per-metal daily tables show 11-December as their newest row"),
 ("COMPILED MONDAY 14-DECEMBER-2026 BEFORE THE RING (LME BOARD CARRIED ON THE FRIDAY 11-DECEMBER OFFICIAL, THE LATEST PUBLISHED SESSION; AVERAGES = COMPLETED NOVEMBER MEANS).",
  "COMPILED TUESDAY 15-DECEMBER-2026 (LME BOARD CARRIED ON THE FRIDAY 11-DECEMBER OFFICIAL - MONDAY 14-DECEMBER'S OFFICIAL WAS NOT YET PUBLICLY AVAILABLE; AVERAGES = COMPLETED NOVEMBER MEANS)."),
 ("REVIEWED 14-DECEMBER","REVIEWED 15-DECEMBER"),
]
cnt={}
def f(s):
    for a,b in REPL:
        if a in s: cnt[a[:45]]=cnt.get(a[:45],0)+s.count(a); s=s.replace(a,b)
    return s
for k in list(d.keys()):
    if k in ('report_date','ew','sources'): continue
    d[k]=walk(d[k],f)
print(cnt); assert len(cnt)==4,cnt

ms=d['metals_series']
ms['basis']=("Last fifteen PUBLISHED LME official cash sessions per metal, ending FRIDAY 11-DECEMBER-2026 - the latest publicly verifiable session. CARRIED UNCHANGED ON 13, 14 AND 15-DECEMBER: the window (23-November to 11-December) rolled on 12-December from the Westmetall copper, nickel, zinc and lead per-metal tables; on 15-December the English and German overviews and the copper per-metal table still showed 11-December as the newest session (Monday 14-December's official was not yet publicly available), so no newer point was added - gaps are not estimated.")
for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1]==["11-Dec",12007.0] and len(i['hist'])==15
        i['src']=i['src'].replace("carried unchanged 13 and 14-December - no newer published official","carried unchanged 13, 14 and 15-December - Monday 14-December's official not yet publicly available")

# CIF Japan: new public mark $130/t on 01-Dec (AL Circle 2027 outlook)
for p in d['premiums']:
    if p['name'].startswith('CIF Japan'):
        assert p['cur']==230
        p['prev']=230; p['cur']=130
        p['src']=("UPDATED 15-DECEMBER: CIF JAPAN SPOT PREMIUM $130/t ABOVE LME CASH ON 01-DECEMBER-2026, down from $385/t in June (AL Circle 2027 outlook, 14-December: "+S_OL+"). The article does not name the assessor, so the step from the prior $230/t (SMM, 09-October) is indicative only. PREVIOUS COLUMN = the 09-October $230/t mark. "+p['src'])
h=d['premium_history']; assert h['labels_reg'][-1]=='Q4-26 sett. / spot 09-Oct'
h['labels_reg'][-1]='Q4-26 sett. / spot 01-Dec'; h['cif'][-1]=130

d['premium_outlook']=("UPDATE 15-DECEMBER: STILL NO Q1-2027 SETTLEMENT - an extended search on 15-December found only producer offers of $195-220/t (14-24% below Q4's $255/t); a Kedia Advisory line describing $195 as 'agreed' matches the offer wording and is not treated as a settlement. Spot CIF Japan was $130/t on 01-December (AL Circle), well below the offers, so a settlement below $195 is plausible. "+d['premium_outlook'])

NEW="HELD 15-DECEMBER AT 10/25/65: Monday 14-December's official was not yet publicly available, so the board stays on the 11-December official (three-month $2,757.00). Public references point lower - AL Circle quoted LME aluminium about $2,729 (-0.71%) on 14-December and Trading Economics shows UK futures at the lowest since October 2025 - consistent with the bear case, but weights move only on a published official. "
for s in d['outlook']['scenarios']:
    assert s['drivers'].startswith("HELD 14-DECEMBER AT 10/25/65"); s['drivers']=NEW+s['drivers']

hit=0
for r in d['outlook']['risks']:
    if r['risk'].startswith('STRAIT OF HORMUZ'):
        r['risk']+=" UPDATE 15-DECEMBER: still 'Closed' (Straits brief); 69 AIS-visible vessels holding (a floor); Iran's navy claims it ordered strikes on US ships enforcing the blockade and the IRGC claims two more mine strikes - both unverified, CENTCOM says no vessels struck mines; UKMTO reports a tanker hit by a projectile off Oman. Trend held at UP."; r['trend']='up'; hit+=1
    if r['risk'].startswith('THE CONTANGO RISK'):
        r['risk']+=" UPDATE 15-DECEMBER: the LME is reported (The Private Banker, 14-December) to have halved lending premiums and its backwardation cap in a third intervention, and AL Circle quotes the cash-to-three-month premium at $185/t from $212/t - easing, but still deep backwardation, so contango risk stays DOWN."; r['trend']='down'; hit+=1
assert hit==2,hit
cs=d['outlook']['catalysts']
for cat in cs:
    if cat['date']=='Dec 2026' and cat['event'].startswith('Q1-2027 JAPANESE'):
        cat['event']+=" UPDATE 15-DECEMBER: still no settlement found on an extended search; CIF Japan spot $130/t on 01-December (AL Circle)."
cs.insert(0,{"date":"Wed 16-Dec","impact":"High","event":"LME DECEMBER ALUMINIUM PROMPT EXPIRES: the December contract traded about $3,028/t on 14-December, as much as $300/t above January (Bloomberg via Wisevoter); the LME is reported to have halved lending premiums and its backwardation cap (The Private Banker, 14-December; LME notice not located). Short-covering into expiry could widen the spread again."})

d['outlook']['ai_analysis'].insert(0,"TUESDAY 15-DECEMBER: Monday's official was not yet publicly available, so the board stays on the 11-December official (three-month $2,757.00, cash $2,975.00, backwardation $218.00, stock 209,425 t). Public references show the forward slipping further - about $2,729 on 14-December (AL Circle) - while the LME reportedly eased lending rules a third time and the cash premium narrowed to about $185/t. 2027 balance views are split (SMM ~2 Mt surplus, ING ~0.6 Mt, S&P 0.27 Mt; Emkay a 0.4 Mt deficit) with price views $2,500-2,825/t. Weights held at 10/25/65 pending a published official; the December prompt expiry on 16-December is the near-term spread risk.")

EWP="REVIEWED 15-DECEMBER: no new published official (Monday 14-December not yet public), so the count is unchanged - base case (about 60%) wave (v) of C extending toward 2,700 then 2,633 after the 2,757.00 settle below 2,760; alternate (about 40%) reads the $3.00 undercut as a throw-over, favoured by a settled close above 2,850. Public reference marks near $2,729 on 14-December lean toward the base case but are not officials. Invalidation of the count 3,097.50; of the bearish C-wave count 3,289. Confidence low-to-moderate. "
EWL="REVIEWED 15-DECEMBER: the weekly count is unchanged - the w/c 07-December close of 2,757.00 sits $7.00 above the 2,750 weekly trigger inside the 2,700-2,850 completion zone; base case about 60%, alternate toward 2,633 about 40%. A weekly close below 2,750 (this Friday) makes the alternate preferred; above 2,994.50 favours a completed correction; the base case loses preference only on a weekly close above 3,110. Confidence moderate-to-low. "
for k,pfx in (('short_term',EWP),('long_term',EWL)):
    w=d['ew'][k]['writeup']; assert w.startswith('REVIEWED 14-DECEMBER'),k
    d['ew'][k]['writeup']=pfx+w
d['ew']['updated']=RD

for p in d['producer_status']:
    p['asof']=RD
    if p['name'].startswith('US / Canada'):
        p['update']=("15-DECEMBER: AL Circle (14-December) reports US-Canada talks remain stuck on aluminium, steel and autos; Canada has signalled some Section 232 duties could remain at reduced rates in a deal; a Miami G20 deal now appears unlikely. "+p['update'])
        p['src']=["AL Circle (14-Dec-2026) - US-Canada tariff talks stuck on aluminium/steel/autos",S_CA]

C=d['caveats']
C[0]=("THE BOARD ON THIS PAGE IS THE COMPLETE FRIDAY 11-DECEMBER-2026 LME OFFICIAL. THIS TUESDAY 15-DECEMBER RUN (ABOUT 05:35 UTC) COULD NOT SOURCE MONDAY 14-DECEMBER'S OFFICIAL: the cache-busted Westmetall English and German overviews and the aluminium and copper per-metal tables all still end at 11-December, and an extended search found no public 14-December official. THE BOARD IS THEREFORE ONE SESSION BEHIND THE MARKET and is carried, not estimated. The LME series, metals series, Copper input history and weekly price-history row are unchanged. "
 "Reference marks (NOT officials, cited in text only): AL Circle quoted LME aluminium about $2,729.20 (-0.71%) and a cash-to-three-month premium of $185/t on 14-December; Trading Economics shows about $2,678.95 for 14-December with an internally inconsistent change field.")
C[1]=("SOURCE CHECK THIS RUN (15-DECEMBER): the cache-busted Westmetall ENGLISH AND GERMAN overviews were both re-fetched and AGREE on the full 11-December session (aluminium cash 2,975.00, three-month 2,757.00, stock 209,425; copper 12,007.00/12,055.50; nickel 15,025.00/15,230.00; zinc 3,495.00/3,470.00; lead 1,872.50/1,886.00; EUR/USD MTLE 1.08280). The aluminium and copper per-metal tables were re-fetched and both show 11-December as the newest row (10-December rows match the stored series). Whether Westmetall is lagging or the 14-December data was delayed cannot be determined from public pages; the next run will roll the board once the session appears.")
hit=0
for i,cv in enumerate(C):
    if cv.startswith("MACRO ROWS ARE MIXED-SESSION"):
        C[i]=cv+" 15-DECEMBER NOTE: the Straits Daily Brief (15-December) shows Brent about $84.47 (-0.61%) at 23:46 UTC on 14-December; the dashboard keeps Trading Economics' 11-December $84.49 close."; hit+=1
    elif cv.startswith("FETCH NOTE"):
        C[i]=("FETCH NOTE 15-DECEMBER: Westmetall EN and DE overviews and the aluminium and copper per-metal tables, Trading Economics aluminium, AL Circle news and three AL Circle articles, and the Straits Daily Brief (15-December) were fetched without blocks. Monday 14-December's LME official could not be sourced (owner fallback rule 3: prior session kept on the board, everything else refreshed). Extended WebSearches for the 14-December official, the reported third LME intervention (only secondary reports found; LME notice not located) and a Q1-2027 Japanese premium settlement (none found). CIF Japan spot updated to $130/t (01-December, AL Circle). No inputs[].hist mark appended (no new session or settlement); no earnings_history back-fill this run."); hit+=1
assert hit==2,hit

d['so_what']={"line":"Aluminium's board is still on Friday's 2026 low - three-month $2,757, cash $2,975, a $218 backwardation, stock at a 209,425 t series low - because Monday's official was not yet public, while reference prices near $2,729 and a third reported LME rule easing point to a softer forward and a narrowing squeeze ahead of Wednesday's December expiry.",
 "points":[
 "WHAT MOVED: no new official on this board - Monday 14-December's LME official had not appeared on public sources by this run, so the Friday 11-December official is carried (one session behind). Reference marks (not officials) show the forward lower: about $2,729/t on 14-December (-0.71%, AL Circle), the lowest since October 2025.",
 "WHY: supply is returning - Indonesian exports up 31% in October, Middle East smelters restarting (EGA about 75%, Alba about 80%, Qatalum about 70%) - and 2027 forecasts lean to surplus (SMM about 2 Mt, ING about 0.6 Mt, S&P 0.27 Mt). The LME is reported to have halved lending premiums and its backwardation cap; the cash premium narrowed to about $185/t from $212/t.",
 "48H DEVELOPMENTS: Hormuz still listed closed with unverified Iranian strike and mine claims disputed by CENTCOM; CIF Japan spot premium at $130/t (01-December) while Q1-2027 offers of $195-220/t remain unsettled; US-Canada tariff talks stuck on aluminium.",
 "WHAT TO WATCH: the December prompt expiry on Wednesday 16-December (December traded up to $300/t over January); whether the first published official this week settles below $2,757 (targets about $2,700 then $2,633) or back above $2,850; the EU Circular Economy Act (15-December) and EU-India FTA signing (16-December)."]}

d['feed']=([
 {"when":"Mon 14-Dec","impact":"Bearish (spread)","text":"LME: reported third intervention - lending premiums and backwardation cap halved; December prompt up to $300/t over January before 16-Dec expiry (The Private Banker; Bloomberg via Wisevoter)."},
 {"when":"Mon 14-Dec","impact":"Bearish","text":"PRICE: LME aluminium reference about $2,729/t (-0.71%), cash premium $185/t from $212/t; Indonesia exports +31% (AL Circle). Not an official."},
 {"when":"Mon 14-Dec","impact":"Bearish","text":"OUTLOOK 2027: SMM ~2 Mt surplus, ING ~0.6 Mt, S&P 0.27 Mt; price views $2,500-2,825/t (AL Circle)."},
 {"when":"Tue 15-Dec","impact":"Bullish","text":"HORMUZ: still closed; Iranian strike and mine claims unverified, CENTCOM disputes; UKMTO reports tanker hit off Oman (Straits brief)."},
]+d['feed'])[:12]

d['news']=[
 {"theme":"LME market structure","horizon":"Immediate","impact":"Bearish (spread)","url":S_LB,
  "headline":"LME REPORTED TO EASE ALUMINIUM LENDING RULES A THIRD TIME AS DECEMBER PROMPT SPIKES (The Private Banker and Wisevoter citing Bloomberg, 14-December): the exchange is reported to have halved the lending premiums large holders must charge and cut its backwardation cap by 50%, after lowering the mandatory-lending threshold to 30% on 11-December. The December contract traded about $3,028/t on 14-December, as much as $300/t above January, ahead of its 16-December expiry; one-month borrowing cost about 10%. The LME notice itself was not located by this run."},
 {"theme":"Price","horizon":"0-3 months","impact":"Bearish","url":S_PX,
  "headline":"LME ALUMINIUM SLIPS AS SQUEEZE EASES AND INDONESIA ADDS SUPPLY (AL Circle, 14-December): LME aluminium about $2,729.20/t (-0.71%, a reference, not the official) with the cash-to-three-month premium at $185/t from $212/t; Indonesian October exports rose 31% y/y to over 130,000 t; IAI data show October global primary output -1% to 6.251 Mt and China +1.8% to 3.85 Mt."},
 {"theme":"Outlook","horizon":"6-12 months","impact":"Bearish","url":S_OL,
  "headline":"2027 OUTLOOK LEANS TO SURPLUS (AL Circle, 14-December): SMM sees about a 2 Mt surplus, ING about 600 kt and S&P Global 273 kt (from a 995 kt 2026 deficit), while Emkay sees a 400 kt deficit; price views include S&P about $2,778/t, ING $2,825/t and Citi $2,500/t over six to twelve months. Japan's CIF premium fell to $130/t on 01-December from $385/t in June."},
 {"theme":"Trade policy","horizon":"0-3 months","impact":"Mixed","url":S_CA,
  "headline":"US-CANADA TALKS STUCK ON ALUMINIUM (AL Circle, 14-December): USTR says differences remain on aluminium, steel and autos; Canada signals some Section 232 duties could remain at reduced rates in a deal; Trump has threatened 50% tariffs on Canadian autos in January; a deal at the Miami G20 now appears unlikely."},
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish","url":S_ST,
  "headline":"HORMUZ STILL CLOSED (Straits Daily Brief, 15-December): 69 AIS-visible vessels holding (a floor); Iran's navy says it ordered strikes on US ships enforcing the blockade and the IRGC claims two more tankers struck mines - both unverified, with CENTCOM saying no vessels struck mines; UKMTO reports a tanker hit by a projectile off Oman. Brent about $84.47."},
]+d['news']
d['news']=d['news'][:20]
assert all(n.get('impact') for n in d['news'])

d['sources'].insert(0,["Westmetall - LME official prices and stocks; 11-Dec-2026 session re-verified 15-Dec (EN and DE overviews agree; Al and Cu per-metal tables newest row 11-Dec; 14-Dec official not yet published)",W])
NEWS=([L_ST,S_ST],[L_PX,S_PX],[L_OL,S_OL],[L_CA,S_CA],[L_LB,S_LB],[L_WV,S_WV])
for x in NEWS: d['sources'].append(list(x)); d['outlook']['sources'].append(list(x))

ph=json.load(open('price_history.json',encoding='utf-8'))
assert ph['rows'][-1]==['2026-12-11',2975.0,2757.0,209425]
ph['updated']=RD
json.dump(ph,open('price_history.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok')
