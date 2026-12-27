# 2026-12-27, owner-approved: rows now show Source links, so name the linked source in the note.
# US tariff facts re-read on the Almexa page updated 7 Dec 2026; macro closes also seen on Trading Economics.
import json, datetime
P='/tmp/alu/engine/market_data.json'; d=json.load(open(P,encoding='utf-8'))
d['report_date']=datetime.datetime.now(datetime.timezone.utc).strftime('%F')
t=d['premium_tariff']; assert t['us_note'].endswith('As of 7 Dec 2026.')
t['us_note']=t['us_note'][:-1]+', Almexa summary of US proclamations.'
for m in d['macro']:
    if 'EUR/USD' in m['name']: continue
    n=m['note']; assert n.count('TradingView.')==1,n
    m['note']=n.replace('TradingView.','Trading Economics and TradingView.' if 'via' not in n else 'TradingView and Trading Economics.')
    assert len(m['note'])<=240,len(m['note']); print(m['note'])
assert len(t['us_note'])<=240; print(t['us_note'])
s=["Almexa - Section 232 aluminum tariffs (7 Dec 2026)",t['us_url']]
c=["CRU - Aluminum price assessment methodology (June 2026)",t['eu_url']]
u={x[1] for x in d['sources']}
for x in (s,c):
    if x[1] not in u: d['sources'].append(x)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
