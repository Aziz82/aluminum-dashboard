# Daily data refresh 2026-12-27 (Sun). Westmetall EN/DE still show Wed 23-Dec as latest session, so the board stays on 23-Dec.
# Macro and CME futures unchanged (last closes 24 Dec / 23 Dec). New: first Q1 2027 MJP deal (South32 $125/t, SMM 25 Dec),
# LME backwardation cap cut to 0.25% (Reuters via Kitco 24 Dec), Iran reports of tankers hitting mines near Hormuz (26 Dec).
# Sunday re-check: inputs (fluoride salts 24 Dec, carbon 21 Dec unchanged) and shipping (BDI 24 Dec, Hormuz 26 Dec).
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
assert d['report_date']=='2026-12-26'; d['report_date']='2026-12-27'

MJP="https://news.metal.com/newscontent/SKNUYFM45FGII4RZMHKCISDLOW2J7JUPWJFOZUI-smm-flash-news-s32-concludes-q1-2027-cif-mjp-deal-at-usd-125t"
LMECAP="https://www.kitco.com/news/off-the-wire/2026-12-24/lme-further-cuts-aluminum-backwardation-cap-response-squeeze"
MINES="https://www.pakistantoday.com.pk/2026/12/26/four-tankers-caught-fire-after-hitting-mines-near-strait-of-hormuz"
FLU="https://news.metal.com/newscontent/QS4JAVAGC3ZT4TBJK2LNSXHJZPSGCDXFGTXBZIQ-raw-material-market-continues-to-weaken-while-tight-spot-cargo-supply-supports-stable-prices-smm-fluoride-salt-weekly-review"
BDI="https://tradingeconomics.com/commodity/baltic"

# premiums
m=d['premiums'][0]; assert m['name'].startswith('MJP Q4')
m['src']="Quarterly contract premium for Japan, Q4 2026, against $395/t in Q3. South32 agreed the first Q1 2027 deal at $125/t on 25 December. As of 25 Dec 2026, S&P Global and SMM."

# catalysts
for c in d['outlook']['catalysts']:
    if c['event'].startswith('Q1 2027 Japan (MJP)'):
        c.update({"date":"Resolved Fri 25-Dec-2026","date_iso":"2026-12-25","status":"resolved","url":MJP,
                  "event":"Q1 2027 Japan (MJP) premium: South32 agreed the first deal at $125/t, down from $255/t in Q4; other producers had not settled."})
d['outlook']['catalysts'].insert(1,{"date":"Tue 29-Dec-2026","date_iso":"2026-12-29","impact":"Medium","status":"upcoming","url":LMECAP,
  "event":"LME tom-next aluminum trading reopens under a backwardation cap cut to 0.25% of the cash price on 24 December."})
d['outlook']['catalysts']=[c for c in d['outlook']['catalysts'] if c['status']!='resolved' or c['date_iso']>='2026-11-27']

# risks
for r in d['outlook']['risks']:
    if r['title']=='Strait of Hormuz attacks':
        r.update({"risk":"Iran's military said four tankers hit mines near the strait on 25-26 December; Reuters could not verify. UKMTO reported attacks off Oman on 24 December. As of 26 Dec 2026, Pakistan Today.","url":MINES,"as_of":"2026-12-26","trend":"up"})
    if r['title']=='Lower Asian premiums':
        r.update({"risk":"South32 agreed a Q1 2027 Japan premium of $125/t, 51% below the $255/t paid in Q4; other producers had not settled. As of 25 Dec 2026, SMM.","url":MJP,"as_of":"2026-12-25"})
    if r['title']=='LME squeeze and benchmark trust':
        r.update({"risk":"The LME cut its aluminum backwardation cap to 0.25% of cash on 24 December, its fourth step in a month. Cash was $101/t over three-month on 23 December. As of 24 Dec 2026, Reuters via Kitco.","url":LMECAP,"as_of":"2026-12-24"})

# news
new=[
 {"theme":"Geopolitics","horizon":"Immediate","impact":"Bullish","ts":"2026-12-26","source":"Pakistan Today","url":MINES,
  "headline":"Iran's military said four tankers hit mines and caught fire near the Strait of Hormuz on 25-26 December; Reuters could not verify the reports."},
 {"theme":"Premiums","horizon":"0-3 months","impact":"Bearish","ts":"2026-12-25","source":"SMM","url":MJP,
  "headline":"South32 agreed a Q1 2027 Japan (MJP) premium of $125/t, down from $255/t in Q4; other producers had not settled, SMM said."},
 {"theme":"LME","horizon":"Immediate","impact":"Mixed","ts":"2026-12-24","source":"Reuters via Kitco","url":LMECAP,
  "headline":"The LME cut its aluminum backwardation cap and delivery deferral limit to 0.25% of cash on 24 December, its fourth step in a month."},
]
urls={n['url'] for n in new}
news=[n for n in d['news'] if n['ts']>='2026-12-20' and n['url'] not in urls]
d['news']=(new+news)[:14]
assert 10<=len(d['news'])<=14 and all(len(n['headline'])<=180 for n in d['news']),[len(n['headline']) for n in d['news']]

# feed
d['feed']=[{"when":"Sat 26-Dec-2026","impact":"Positive","text":"Strait of Hormuz: Iran's military said four tankers hit mines near the strait; Reuters could not verify (Pakistan Today).","url":MINES},
           {"when":"Thu 24-Dec-2026","impact":"Mixed","text":"LME measures: aluminum backwardation cap and deferral limit cut to 0.25% of cash, effective immediately (Reuters via Kitco).","url":LMECAP}]+d['feed']
assert 6<=len(d['feed'])<=10

# so_what
sw=d['so_what']
sw['line']="LME aluminum's latest published official is still 23 December: three-month $2,669, level with its 2026 low. Japan's first Q1 premium deal was 51% lower, at $125/t."
sw['points'][2]="Premiums: South32 agreed a Q1 2027 Japan premium of $125/t on 25 December, against $255 in Q4, SMM said. The US Midwest premium was about 86 cents/lb on 10 December."
sw['points'][3]="Watch: a three-month official below $2,669 would be a new 2026 low. LME tom-next trading reopens on 29 December under a 0.25% backwardation cap. Iran said four tankers hit mines near Hormuz on 25-26 December."
assert len(sw['line'].split())<=30 and all(len(p.split())<=45 for p in sw['points'])

d['caveats'][0]="LME prices and stocks are the official figures for Wed 23 Dec 2026, from Westmetall. The LME set 24 December prices, but Westmetall had not posted them when checked on 27 December."

# inputs (Sunday re-check)
for r in d['inputs']:
    if r['name']=='Aluminum fluoride (AlF3)':
        r['src']="China mainstream quote 13,400-13,800 yuan; value and chart show the low end. Spot supply is tight. As of 24 Dec 2026, SMM."
        r['url']=FLU; r['hist'].append(["24-Dec",13400])
    if r['name']=='Cryolite / bath makeup':
        r['src']="China spot quote 8,600-9,400 yuan; value and chart show the low end. Prices are stable. As of 24 Dec 2026, SMM."
        r['url']=FLU; r['hist'].append(["24-Dec",8600])

# logistics (Sunday re-check)
for r in d['logistics']:
    if r['name']=='Strait of Hormuz transit':
        r['note']="Heavily restricted: 174 corroborated crossings on 10-16 December, about 80% below pre-war. Iran said four tankers hit mines there on 25-26 December. As of 26 Dec 2026, UKMTO and Pakistan Today."
        r['src']="UKMTO via Gulf News (20 Dec 2026) https://gulfnews.com/world/mena/irgc-harassment-persists-in-hormuz-shipping-remains-subdued-maritime-monitor-says-1.500790651; Pakistan Today (26 Dec 2026) "+MINES
    if r['name']=='Baltic Dry Index (BDI)':
        r['val']="3,248"; r['trend']="flat"
        r['note']="The index fell 0.3% to 3,248 on 24 December, after 3,277 on 22 December. Higher rates raise bauxite and alumina freight costs. As of 24 Dec 2026, Trading Economics."
        r['src']="Trading Economics (24 Dec 2026) "+BDI

for x in [d['premiums'][0]['src']]+[r['risk'] for r in d['outlook']['risks']]+[r['note'] for r in d['logistics']]+[r['src'] for r in d['inputs']]:
    assert len(x)<=240,(len(x),x)

srcs={s[1] for s in d['sources']}
for t_,u in (("SMM - South32 Q1 2027 MJP deal (25 Dec 2026)",MJP),("Reuters via Kitco - LME backwardation cap cut (24 Dec 2026)",LMECAP),
             ("Pakistan Today - Tankers hit mines near Hormuz (26 Dec 2026)",MINES),("SMM - Fluoride salt weekly review (24 Dec 2026)",FLU)):
    if u not in srcs: d['sources'].append([t_,u])
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=2)

ph=json.load(open('price_history.json')); ph['updated']='2026-12-27'
json.dump(ph,open('price_history.json','w'),ensure_ascii=False,indent=2)
print("ok")

# fixup: no-source rows carry the check date (Sunday inputs/shipping re-check)
d=json.load(open(P,encoding='utf-8'))
fix={"Electricity (smelter power)":"No public source. Smelter power contracts are private. Checked 27 Dec 2026.",
     "Cathode / graphite blocks":"No public source. Cathode blocks are sold on private contracts. Checked 27 Dec 2026.",
     "Ti-B grain refiner (AlTi5B1)":"No public source. Grain refiner is sold on private contracts. Checked 27 Dec 2026."}
for r in d['inputs']:
    if r['name'] in fix: r['src']=fix[r['name']]
for r in d['logistics']:
    if r['name']=='Incoterms / demurrage':
        r['note']="These are contract terms, not a market price. No public source. Checked 27 Dec 2026."
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print("fixup ok")
