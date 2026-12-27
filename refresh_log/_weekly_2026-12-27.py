# Weekly health check 2026-12-27: two data fixes, both verified at source.
# 1) Brent: $88.22 was the March contract (BRN1! had rolled) labelled "February". February (BRNG2027) closed at
#    $90.80, +0.17% from $90.65 (ICE via TradingView; Trading Economics shows the same 90.80, +0.17%).
# 2) Premium driver 3 still said no Q1 2027 Japan deal existed; SMM reported the South32 deal at $125/t on 25 Dec.
import json, datetime
P='/tmp/alu/engine/market_data.json'; d=json.load(open(P,encoding='utf-8'))
now=datetime.datetime.now(datetime.timezone.utc)
d['report_date']=now.strftime('%F')
if 'generated' in d: d['generated']=(now+datetime.timedelta(hours=3)).strftime('%Y-%m-%dT%H:%M')
b=next(m for m in d['macro'] if m['name'].startswith('Brent')); assert b['value']=='88.22'
b['value']='90.80'; b['day_pct']=0.17; b['day']='+0.17% on 24 December'
b['note']="ICE Brent February futures closed at $90.80 on 24 December, up 0.17% from $90.65. The March contract was lower, at $88.22. As of 24 Dec 2026, ICE via TradingView."
S="https://news.metal.com/newscontent/SKNUYFM45FGII4RZMHKCISDLOW2J7JUPWJFOZUI-smm-flash-news-s32-concludes-q1-2027-cif-mjp-deal-at-usd-125t"
p=d['premium_drivers'][2]; assert p['t'].startswith('Q1 2027 Japan talks')
p['t']="The first Q1 2027 Japan deal is well below Q4"
p['d']="South32 agreed $125/t, against $255/t in Q4 and its opening offer of $195/t. Rio Tinto had cut its offer to $190/t from $220/t on 18 December. Other producers had not settled. As of 25 Dec 2026, SMM."
p['src']=["SMM - South32 Q1 2027 MJP deal (25 Dec 2026)",S]
assert len(b['note'])<=240 and len(p['d'])<=240
RT="https://news.metal.com/newscontent/SRPKOMDVPOAYNT6LXS2QUS4OPFBDR726TQRNECI-smm-flash-news-rta-revises-q1-2027-cif-mjp-premium-offer-to-usd-190t"
u={s[1] for s in d['sources']}
if RT not in u: d['sources'].append(["SMM - Rio Tinto cuts Q1 2027 MJP offer to $190/t (18 Dec 2026)",RT])
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=2); print('ok',d.get('generated'))
