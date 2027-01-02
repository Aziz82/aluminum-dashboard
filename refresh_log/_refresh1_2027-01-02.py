import json
P='/tmp/alu/engine/market_data.json'
d=json.load(open(P))
d['report_date']='2027-01-02'
# catalysts
for c in d['outlook']['catalysts']:
    if c.get('date_iso')=='2027-01-01' and c.get('status')=='upcoming':
        c['status']='resolved'; c['date']='Resolved Fri 01-Jan-2027'
        c['event']='LME was closed on 25 and 28 December and on 1 January, with shortened hours on 24 and 31 December; it reopens on Mon 4 January.'
d['outlook']['catalysts'].insert(0,{'date':'Mon 04-Jan-2027','date_iso':'2027-01-04','impact':'Medium','status':'upcoming',
 'event':'LME reopens for the first 2027 session, after the 31 December close at $2,465.50 for three-month aluminum.',
 'url':'https://www.lme.com/-/media/files/news/notices/2026/09/calendar-and-market-holiday-26-231-nonbusiness-days-for-the-remainder-of-2026-and-for-2027.pdf'})
# news
drop={'https://news.metal.com/newscontent/DROJKOR3WGNT52IPLJVW4ZRS3AHVY4JTWJE2RHA-supply-disruptions-combined-with-low-inventory-limit-short-term-downside-for-aluminum-prices-smm-aluminum-morning-meeting-summary',
 'https://www.alcircle.com/news/rusal-signs-64-800-tonne-aluminium-sales-deals-worth-201m-with-shareholder-linked-kramz-122539'}
d['news']=[n for n in d['news'] if n['url'] not in drop]
d['news'].insert(0,{'theme':'LME','horizon':'Immediate','impact':'Bearish','ts':'2027-01-01','source':'AL Circle',
 'url':'https://www.alcircle.com/news/lme-closes-2026-with-over-2-drop-in-aluminium-price-inventory-dips-to-221-975t-122601',
 'headline':'AL Circle said LME cash aluminum fell 2.13% to $2,483-2,485 on 31 December; opening stock was 221,975 t, with 7,350 t of cancelled warrants.'})
d['news'].insert(3,{'theme':'China','horizon':'0-3 months','impact':'Mixed','ts':'2026-12-31','source':'SMM',
 'url':'https://news.metal.com/newscontent/XOYLVZ2NX2E6CUHB6RQZJFOZBSYRTOBPEUD4HGY-domestic-molten-aluminum-ratio-fell-more-than-expected-in-december-further-decline-expected-in-january',
 'headline':"SMM said China's molten aluminum ratio fell 4.6 points to 72.4% in December and expects 71.1% in January, adding ingot supply."})
# silicon
for r in d['inputs']:
    if r['name']=='Silicon metal (#553, East China)':
        r['val']='9,050-9,150'
        r['src']='Oxygen-blown #553 in East China at 9,050-9,150 yuan; value and chart show the low end. #441 is 9,150-9,250. As of 31 Dec 2026, SMM.'
        if r['hist'][-1][0]!='31-Dec': r['hist'].append(['31-Dec',9050])
        r['url']='https://news.metal.com/newscontent/535UUBNLRWYKRMCUJNYNFENJLAFSV24N3WKL5NI-weak-market-sentiment-drags-silicon-metal-futures-and-spot-prices-lower'
d['caveats'][0]='LME prices and stocks are the official figures for Thu 31 Dec 2026, the last session, from Westmetall. The LME was closed on 1 January and reopens on Mon 4 January.'
json.dump(d,open(P,'w'),indent=2,ensure_ascii=False)
ph=json.load(open('/tmp/alu/engine/price_history.json'))
ph['updated']='2027-01-02'
json.dump(ph,open('/tmp/alu/engine/price_history.json','w'),indent=2)
print('ok')
