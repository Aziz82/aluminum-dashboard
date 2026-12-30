# Second pass 2026-12-30: owner asked to re-check stale rows. Platts Q1 2027 MJP settled at $125 (assessed 28 Dec); CIF Japan spot $100; SMM bauxite index and magnesium (24 Dec); Alcoa Hillside status (27 Dec); Westmetall table confirms 29 Dec; TE shows March Brent.
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8')); assert d['report_date']=='2026-12-30'
SP="https://spglobal.com/energy/en/news-research/latest-news/metals/122926-japanese-q1-aluminum-premium-falls-51-to-125mt-cif-japan"
BX="https://news.metal.com/newscontent/P3EQGIMPDCDAYMFAEYKPPG7AVIZXUYOGTUDYQGQ-ex-china-market-transactions-slow-down-during-holidays-2027-long-term-contracts-shift-to-monthly-pricing-smm-bauxite-weekly-review"
MG="https://news.metal.com/newscontent/RN3GLXMHB3VTKY4U42UGGQSPIPSWIIA2DKSUMMQ-demand-overdraft-and-high-inventory-pressure-cost-support-fails-to-reverse-the-stagewise-weakness-in-the-magnesium-market-smm-magnesium-weekly-review"
AL="https://news.metal.com/newscontent/5WI6PC67WRF3FA43NCBMY6JNXMKKTB7W5MZSWSA-south-africa-approves-alcoas-56b-acquisition-of-south32s-aluminium-assets"
WA="https://news.metal.com/newscontent/PBBJI3XBQJLQHXLHMJ4X2FESTL7BTTB2QAYXETQ-western-australia-fob-alumina-price-at-usd-405ton-higher-than-domestic-index-by-76912-yuanton"
p0=d['premiums'][0]; assert p0['name']=='MJP Q4 (Main Japanese Port)' and p0['cur']==255
p0.update(name="MJP Q1 (Main Japanese Port)",cur=125,prev=255,url=SP,
  src="Quarterly contract premium for Japan, Q1 2027, down 51% from $255/t in Q4. Platts based it on 10 trades at $125/t from 24 to 28 December. As of 28 Dec 2026, S&P Global.")
for p in d['premiums']:
    if p['name'].startswith('CIF Japan spot'):
        assert p['cur']==130; p.update(cur=100,prev=130,url=SP,
          src="Platts spot premium on 28 December; the change is against $130/t on 1 December. It was $237/t when the Q4 premium settled on 13 October. As of 28 Dec 2026, S&P Global.")
pq=d['premium_quarters']; assert pq[-1]['q']=='Q1-27'; pq[-1]={"q":"Q1-27","v":125}
d['premium_settlement_src']=["S&P Global - Japanese Q1 aluminum premium falls 51% to $125/mt CIF Japan (29 Dec 2026)",SP]
dr=d['premium_drivers'][2]; assert 'Japan' in dr['t']
dr.update(t="The Q1 2027 Japan premium settled well below Q4",
  d="Platts assessed it at $125/t on 28 December, from 10 trades, against $255/t in Q4 and offers of $190-220/t. Spot fell to $100/t. As of 28 Dec 2026, S&P Global.",
  src=["S&P Global - Japanese Q1 aluminum premium falls 51% to $125/mt CIF Japan (29 Dec 2026)",SP])
for c in d['outlook']['catalysts']:
    if 'MJP' in c['event']:
        c.update(date="Resolved Mon 28-Dec-2026",date_iso="2026-12-28",url=SP,
          event="Q1 2027 Japan (MJP) premium settled at $125/t, down 51% from $255/t in Q4, Platts assessed on 28 December.")
for r in d['outlook']['risks']:
    if r['title']=='Lower Asian premiums':
        r.update(risk="The Q1 2027 Japan premium settled at $125/t, 51% below Q4, and the spot premium fell to $100/t on 28 December. As of 28 Dec 2026, S&P Global.",url=SP,as_of="2026-12-28")
d['news']=[n for n in d['news'] if not n['headline'].startswith('South32 agreed a Q1 2027')]
d['news'].append({"theme":"Premiums","horizon":"0-3 months","impact":"Bearish","ts":"2026-12-29","source":"S&P Global","url":SP,
  "headline":"Platts assessed the Q1 2027 Japan aluminum premium at $125/t, down 51% from Q4, based on 10 trades; spot fell to $100/t."})
d['news']=sorted(d['news'],key=lambda n:n['ts'],reverse=True)
assert 10<=len(d['news'])<=14 and all(len(n['headline'])<=180 for n in d['news'])
for r in d['raw_materials']:
    if r['name'].startswith('Bauxite'):
        assert r['val']=='71.55'; r.update(val="71.06",asof="24-Dec-26",trend="down",url=BX,
          src="SMM index for bauxite imported into China, down from $71.55 on 27 November. Guinea ore was $70-72.5/t delivered to China and $32-42/t at the loading port. As of 24 Dec 2026, SMM.")
for i in d['inputs']:
    if i['name'].startswith('Magnesium'):
        assert i['hist'][-1]==['10-Dec',15850]; i['hist']=i['hist'][1:]+[["24-Dec",15950]]
        i.update(val="15,950",trend="down",url=MG,
          src="Fugu 99.90% ingot at 15,900-16,000 yuan, down 50 yuan on the week; value and chart show the midpoint. As of 24 Dec 2026, SMM.")
for a in d['alumina']:
    if a['name'].startswith('Alumina FOB East Australia'):
        a['src']="A 30,000 t cargo for January shipment sold at $403/t FOB Western or $400/t FOB Eastern Australia. Western Australia was $405/t on 24 December. As of 19 Nov 2026, SMM."
for r in d['producer_status']:
    if r['name']=='Alcoa (AA)':
        r.update(asof="2026-12-27",src=["SMM - South Africa Competition Commission recommends approval of Alcoa's South32 deal (27 Dec 2026)",AL],
          update="The deal changes ownership, not near-term supply. South Africa's Competition Commission recommended approval of the Hillside purchase; the Tribunal decides. As of 27 Dec 2026, SMM.")
for r in d['macro']:
    if r['name'].startswith('Brent'):
        r['note']="ICE Brent February 2027 futures closed at $89.37 on 29 December, down 0.87% from $90.15. Trading Economics already shows March, at $87.18. As of 29 Dec 2026, ICE via TradingView."
d['so_what']['points'][2]="Premiums: the Q1 2027 Japan premium settled at $125/t, against $255 in Q4, and spot fell to $100/t, Platts said. The US Midwest premium was about 86 cents/lb on 10 December."
assert all(len(p.split())<=45 for p in d['so_what']['points'])
for x in [p['src'] for p in d['premiums']]+[r['risk'] for r in d['outlook']['risks']]+[r['note'] for r in d['macro']]+[dr['d'],d['producer_status'][0]['update']]:
    assert len(x)<=240,(len(x),x)
srcs={s[1] for s in d['sources']}
for t_,u in (("S&P Global - Japanese Q1 aluminum premium falls 51% to $125/mt CIF Japan (29 Dec 2026)",SP),("SMM - Bauxite weekly review (24 Dec 2026)",BX),
             ("SMM - Magnesium weekly review (24 Dec 2026)",MG),("SMM - Alcoa South32 deal recommended for approval (27 Dec 2026)",AL)):
    if u not in srcs: d['sources'].append([t_,u])
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=2); print('ok')
