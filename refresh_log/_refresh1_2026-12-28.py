# Daily data refresh 2026-12-28 (Mon, UK holiday; LME closed). Westmetall EN/DE still show Wed 23-Dec as latest session, board stays on 23-Dec.
# Macro: latest completed closes still 24 Dec (ICE Brent Feb 90.80; 28 Dec bars still forming). CME futures last settle 23 Dec, unchanged.
# New: Yunnan smelter potline leak and fire on 27 Dec (SMM), JMIC "severe" Hormuz advisory and tanker struck off Khasab on 27 Dec, China ingot stocks up on 28 Dec.
# Monday re-check: producers (China row updated; others no newer source) and trade corridors (no newer source than rows' dates).
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
assert d['report_date']=='2026-12-27'; d['report_date']='2026-12-28'

YUN="https://news.metal.com/newscontent/ROO3TZZUL66OUDWNNSXLBF3CCQEH2WEZJFM5VOI-market-sources-say-an-aluminum-plant-in-yunnan-experienced-a-pot-leakage-incident-in-its-electrolysis-series"
MORN="https://news.metal.com/newscontent/DROJKOR3WGNT52IPLJVW4ZRS3AHVY4JTWJE2RHA-supply-disruptions-combined-with-low-inventory-limit-short-term-downside-for-aluminum-prices-smm-aluminum-morning-meeting-summary"
JMIC="https://gulfnews.com/world/mena/251-maritime-incidents-jmic-warns-of-more-attacks-on-tankers-in-strait-of-hormuz-1.500797724"
KHASAB="https://tafs.uz/en/2026/12/28/tanker-struck-by-unidentified-projectile-in-the-strait-of-hormuz-off-oman"
SCRAP="https://alcircle.com/news/press-release/china-s-aluminium-scrap-imports-surge-in-november-2026-thailand-and-uk-lead-sources-122526"
MELT="https://meltvalue.com/lme-prices"

# producers (Monday re-check)
for r in d['producer_status']:
    if r['name'].startswith('China operators'):
        r['update']="November output fell 0.6% on the year (NBS). A Yunnan smelter shut one potline series after a molten-metal leak and fire on 27 December; restart timing is unknown. As of 28 Dec 2026, SMM."
        r['src']=["SMM - Yunnan smelter pot leakage incident (27 Dec 2026)",YUN]
        r['asof']="2026-12-28"

# logistics: Hormuz
for r in d['logistics']:
    if r['name']=='Strait of Hormuz transit':
        r['note']="Heavily restricted, about 80% below pre-war. JMIC kept the threat level at severe on 27 December after six attacks in 79 hours; 16 vessels were struck in the strait since 1 December. As of 28 Dec 2026, Gulf News."
        r['src']="JMIC via Gulf News (28 Dec 2026) "+JMIC+"; UKMTO via Gulf News (20 Dec 2026) https://gulfnews.com/world/mena/irgc-harassment-persists-in-hormuz-shipping-remains-subdued-maritime-monitor-says-1.500790651"

# trade flows: Gulf corridor gets the newer security fact
for f in d['trade_flows']['flows']:
    if f['from']=='Gulf (GCC)':
        f['note']="Gulf metal faces delay and high insurance: traffic is about 80% below pre-war and JMIC rated the threat severe on 27 December after six attacks in 79 hours. As of 28 Dec 2026, JMIC via Gulf News."
        f['src']=["JMIC via Gulf News (28 Dec 2026)",JMIC]
d['trade_flows']['asof']="2026-12-28"
d['trade_flows']['note']="China data are for November, Indonesia for October; Gulf shipping is as of 28 December and the Red Sea as of 15 December 2026."

# risks
for r in d['outlook']['risks']:
    if r['title']=='Strait of Hormuz attacks':
        r.update({"risk":"JMIC kept the Hormuz threat level at severe on 27 December after six attacks in 79 hours; a tanker was struck off Khasab that day. Further attacks are highly likely, it said. As of 28 Dec 2026, Gulf News.","url":JMIC,"as_of":"2026-12-28","trend":"up"})

# news
new=[
 {"theme":"China / Supply","horizon":"Immediate","impact":"Bullish","ts":"2026-12-27","source":"SMM","url":YUN,
  "headline":"A Yunnan aluminum smelter shut one potline series after a molten-metal leak and fire on 27 December; restart timing is under assessment, SMM said."},
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish","ts":"2026-12-28","source":"Gulf News","url":JMIC,
  "headline":"JMIC kept the Strait of Hormuz threat level at severe on 27 December after six attacks in 79 hours, and said more tanker attacks are highly likely."},
 {"theme":"China","horizon":"Immediate","impact":"Bearish","ts":"2026-12-28","source":"SMM","url":MORN,
  "headline":"China's aluminum ingot social inventory rose 4,500 t from 24 December to about 430,000 t on 28 December; SMM A00 fell 440 yuan to 18,640 yuan/t on 26 December."},
 {"theme":"China / Scrap","horizon":"0-3 months","impact":"Mixed","ts":"2026-12-26","source":"AL Circle","url":SCRAP,
  "headline":"China imported 180,000 t of aluminum scrap in November, up 10.7% on the year; January-November imports fell 4.4% to 1.745 Mt."},
]
urls={n['url'] for n in new}
drop={"https://news.metal.com/newscontent/Q2SFP5KOE2EH2DIHLUX2RHAMQW7B2WHYHDGD6HI-december-24-2026-aluminum-ingot-smm-data"}
news=[n for n in d['news'] if n['ts']>='2026-12-21' and n['url'] not in urls and n['url'] not in drop]
d['news']=(new+news)[:14]
assert 10<=len(d['news'])<=14 and all(len(n['headline'])<=180 for n in d['news']),[len(n['headline']) for n in d['news']]

# feed
d['feed']=[{"when":"Sun 27-Dec-2026","impact":"Positive","text":"Strait of Hormuz: JMIC kept the threat level at severe after six attacks in 79 hours (Gulf News).","url":JMIC}]+d['feed']
d['feed']=d['feed'][:10]
assert 6<=len(d['feed'])<=10

# so_what
sw=d['so_what']
sw['line']="LME aluminum's latest published official is still 23 December: three-month $2,669, level with its 2026 low. A Yunnan potline outage and Hormuz attacks add supply risk."
sw['points'][3]="Watch: LME trading resumes on 29 December under a 0.25% backwardation cap. A Yunnan smelter shut a potline series after a fire on 27 December. JMIC rates the Hormuz threat severe."
assert len(sw['line'].split())<=30 and all(len(p.split())<=45 for p in sw['points'])

d['caveats'][0]="LME prices and stocks are the official figures for Wed 23 Dec 2026, from Westmetall. Westmetall had not posted 24 December prices when checked on 28 December; MeltValue listed 24 December cash at $2,657."

for x in [r['update'] for r in d['producer_status']]+[r['risk'] for r in d['outlook']['risks']]+[r['note'] for r in d['logistics']]+[f['note'] for f in d['trade_flows']['flows']]+d['caveats']:
    assert len(x)<=240,(len(x),x)

srcs={s[1] for s in d['sources']}
for t_,u in (("SMM - Yunnan smelter pot leakage incident (27 Dec 2026)",YUN),("SMM - Aluminum morning meeting summary (28 Dec 2026)",MORN),
             ("Gulf News - JMIC warns of more attacks on tankers in Hormuz (28 Dec 2026)",JMIC),("AL Circle - China aluminium scrap imports in November (26 Dec 2026)",SCRAP),
             ("MeltValue - LME prices (24 Dec 2026)",MELT)):
    if u not in srcs: d['sources'].append([t_,u])
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=2)

ph=json.load(open('price_history.json')); ph['updated']='2026-12-28'
json.dump(ph,open('price_history.json','w'),ensure_ascii=False,indent=2)
print("ok")
