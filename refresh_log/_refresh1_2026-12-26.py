# Daily data refresh 2026-12-26 (Sat, UK bank holiday). Westmetall EN/DE overviews and the aluminum table still show
# the Wed 23-Dec session as latest, so the board stays on 23-Dec. Macro closes are 24 Dec (no trading 25 Dec);
# TradingView futures rows still at 23-Dec. News refreshed with SMM 25-Dec items; MJP Q1 2027 still unsettled.
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
assert d['report_date']=='2026-12-25'; d['report_date']='2026-12-26'

for p in d['premiums']:
    if p['name'].startswith('MJP Q4'):
        p['src']="Quarterly contract premium for Japan, Q4 2026, against $395/t in Q3. Q1 2027 is not settled; offers are $195-220/t. As of 26 Dec 2026, S&P Global and SMM."
for c in d['outlook']['catalysts']:
    if c['event'].startswith('Q1 2027 Japan (MJP)'):
        c['event']="Q1 2027 Japan (MJP) premium: offers of $195-220/t against $255/t in Q4. No settlement found as of 26 December."

SHF="https://news.metal.com/newscontent/TEDX7Z4EALJ65IYIEMJSQJPE4SJ6OTMHB3POV2Y-futures-break-previous-low-again-market-confidence-remains-subdued-smm-south-china-spot-aluminum-daily-review"
JYN="https://news.metal.com/newscontent/DMURIY7PJG6ATZMXABCLXG4LDCFAT2FZGKLVGYA-jiangyin-jiangsu-to-approve-aluminum-semis-safety-and-environmental-upgrade-project-aluminum-billet-capacity-cut"
new=[
 {"theme":"China","horizon":"Immediate","impact":"Bearish","ts":"2026-12-25","source":"SMM","url":SHF,
  "headline":"SHFE aluminum's January contract broke below its previous low on 25 December; Foshan spot traded at a 90-130 yuan/t premium, SMM said."},
 {"theme":"China","horizon":"0-6 months","impact":"Mixed","ts":"2026-12-25","source":"SMM","url":JYN,
  "headline":"Jiangyin Donghua plans to cut its aluminum billet capacity to 85,000 t/yr from 105,000 t/yr under an equipment upgrade, SMM reported."},
]
news=[n for n in d['news'] if n['ts']>='2026-12-19' and n['url'] not in (SHF,JYN)]
d['news']=(new+news)[:14]
assert 10<=len(d['news'])<=14 and all(len(n['headline'])<=180 for n in d['news']),[len(n['headline']) for n in d['news']]

sp=d['so_what']['points']
sp[2]=sp[2].replace("No settlement was found by 25 December.","No settlement was found by 26 December.")
assert "26 December" in sp[2]

C=d['caveats']
C[0]="LME prices and stocks are the official figures for Wed 23 Dec 2026, from Westmetall. The LME set 24 December prices, but Westmetall had not posted them when checked on 26 December."

srcs={s[1] for s in d['sources']}
for t_,u in (("SMM - South China spot aluminum review (25 Dec 2026)",SHF),("SMM - Jiangyin billet capacity cut (25 Dec 2026)",JYN)):
    if u not in srcs: d['sources'].append([t_,u])
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=2)

ph=json.load(open('price_history.json')); ph['updated']='2026-12-26'
json.dump(ph,open('price_history.json','w'),ensure_ascii=False,indent=2)
print("ok")
