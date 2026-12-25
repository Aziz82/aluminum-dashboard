# Daily data refresh 2026-12-25 (Fri, UK bank holiday). LME published a 24-Dec official (shortened day), but
# Westmetall EN/DE overviews still showed the 23-Dec session at their latest copies (24-Dec 22:37 UTC), so the board
# stays on Wed 23-Dec. Macro refreshed to 24-Dec closes from TradingView. News and Hormuz risk refreshed.
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
assert d['report_date']=='2026-12-24'; d['report_date']='2026-12-25'

M={m['name']:m for m in d['macro']}
TV="https://www.tradingview.com/symbols/"
b=M['Brent crude ($/bbl)']
b.update(value="88.22", day="little changed on 24 December", day_pct=None,
 note="ICE Brent February futures settled at $88.22 on 24 December, from $88.45. Trading Economics quotes about $90.5-90.8 on another basis. As of 24 Dec 2026, ICE via TradingView.")
t=M['European gas TTF (EUR/MWh)']
t.update(value="63.84", day="-4.01% on 24 December", day_pct=-4.01,
 note="Dutch gas front-month futures closed 4.0% lower at EUR 63.84/MWh, from EUR 66.51. Lower gas prices ease European smelter power costs. As of 24 Dec 2026, ICE via TradingView.")
x=M['US dollar index (DXY)']
x.update(value="106.12", day="-0.22% on 24 December", day_pct=-0.22,
 note="The dollar index closed at 106.12, from 106.35. A stronger dollar makes dollar-priced metal dearer for buyers in other currencies. As of 24 Dec 2026, TradingView.")
y=M['US 10-year Treasury yield (%)']
y.update(value="5.03", day="+1.0 bp on 24 December", day_pct=0.2, change_bp=1.0,
 note="The yield rose 1 bp to 5.03%, from 5.02%. High yields raise the cost of financing metal stocks. As of 24 Dec 2026, TradingView.")
e=M['EUR/USD']; assert e['value']=="1.0677"   # stays the 23-Dec LME fixing, same as the benchmark row

for p in d['premiums']:
    if p['name'].startswith('MJP Q4'):
        p['src']="Quarterly contract premium for Japan, Q4 2026, against $395/t in Q3. Q1 2027 is not settled; offers are $195-220/t. As of 25 Dec 2026, S&P Global and SMM."

for c in d['outlook']['catalysts']:
    if c['event'].startswith('Q1 2027 Japan (MJP)'):
        c['event']="Q1 2027 Japan (MJP) premium: offers of $195-220/t against $255/t in Q4. No settlement found as of 25 December."

HZ="https://www.aljazeera.com/news/2026/12/24/two-indian-crew-missing-after-tankers-struck-off-oman-coast"
for r in d['outlook']['risks']:
    if r['title']=='Strait of Hormuz attacks':
        r.update(risk="UKMTO reported two attacks on or near tankers off Oman on 24 December; two crew of the MT Al Tarf are missing. As of 24 Dec 2026, Al Jazeera.",
                 url=HZ, as_of="2026-12-24", trend="up")

SMM="https://news.metal.com/newscontent/Q2SFP5KOE2EH2DIHLUX2RHAMQW7B2WHYHDGD6HI-december-24-2026-aluminum-ingot-smm-data"
VED="https://www.alcircle.com/news/vedanta-aluminium-clears-34bn-buyback-for-primary-aluminium-production-122499"
MNE="https://www.alcircle.com/news/montenegro-plans-2-4b-ai-data-centre-at-former-aluminium-smelter-site-with-240-mw-capacity-122507"
IND="https://www.alcircle.com/news/india-retains-countervailing-duty-on-malaysian-aluminium-wire-till-june-2027-122503"
news=[n for n in d['news'] if n['ts']>='2026-12-19' and not n['headline'].startswith("China's aluminum ingot social inventory")]
new=[
 {"theme":"Hormuz","horizon":"Immediate","impact":"Bullish","ts":"2026-12-24","source":"Al Jazeera","url":HZ,
  "headline":"UKMTO reported two attacks on tankers off Oman on 24 December; two Indian crew are missing. Gulf supply risk stays high."},
 {"theme":"China","horizon":"Near-term","impact":"Bearish","ts":"2026-12-24","source":"SMM","url":SMM,
  "headline":"China's aluminum ingot social inventory rose 12,000 t in a week to 429,000 t on 24 December, SMM data show."},
 {"theme":"India","horizon":"0-6 months","impact":"Mixed","ts":"2026-12-24","source":"AL Circle","url":VED,
  "headline":"Vedanta Aluminium Metal approved a buyback of up to INR 34 billion at INR 425 a share, its first since listing in June."},
 {"theme":"Europe","horizon":"1-3 years","impact":"Mixed","ts":"2026-12-24","source":"AL Circle","url":MNE,
  "headline":"Montenegro plans a EUR 2.4 billion, 240 MW data center on the former KAP smelter site in Podgorica."},
]
d['news']=(new+news)[:14]
assert 10<=len(d['news'])<=14 and all(len(n['headline'])<=180 for n in d['news']),[len(n['headline']) for n in d['news']]

d['feed']=[{"when":"Thu 24-Dec-2026","impact":"Positive","text":"Gulf of Oman: UKMTO reported two attacks on tankers off Oman; two crew missing (Al Jazeera).","url":HZ}]+d['feed']
d['feed']=d['feed'][:10]

sw=d['so_what']
sw['line']="LME aluminum's latest published official is still 23 December: three-month $2,669, level with its 2026 low, with warehouse stock up 5,600 t."
sw['points'][3]="Watch: a three-month official below $2,669 would be a new 2026 low. The LME is closed on 25 and 28 December. Two tankers were attacked off Oman on 24 December."
assert len(sw['line'].split())<=30 and all(len(p.split())<=45 for p in sw['points'])

C=d['caveats']
C[0]="LME prices and stocks are the official figures for Wed 23 Dec 2026, from Westmetall. The LME set 24 December prices, but Westmetall had not posted them when checked on 25 December."
C[1]="LME averages are monthly means of official prices for November 2026, the last complete month. The LME is closed on 25 and 28 December and on 1 January."

srcs={s[1] for s in d['sources']}
for t_,u in (("Al Jazeera - Tankers struck off Oman (24 Dec 2026)",HZ),("SMM - Aluminum ingot social inventory (24 Dec 2026)",SMM),
            ("AL Circle - Vedanta Aluminium buyback (24 Dec 2026)",VED),("AL Circle - Montenegro data center at former smelter (24 Dec 2026)",MNE),
            ("TradingView - ICE Brent futures",TV+"ICEEUR-BRN1!/"),("TradingView - Dutch TTF futures",TV+"ICEENDEX-TFM1!/")):
    if u not in srcs: d['sources'].append([t_,u])
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=2)

ph=json.load(open('price_history.json')); ph['updated']='2026-12-25'
json.dump(ph,open('price_history.json','w'),ensure_ascii=False,indent=2)
print("ok")
# fix-up: premiums bullet date
d=json.load(open(P,encoding='utf-8')); sp=d['so_what']['points']
sp[2]=sp[2].replace("No settlement was found by 24 December.","No settlement was found by 25 December.")
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
