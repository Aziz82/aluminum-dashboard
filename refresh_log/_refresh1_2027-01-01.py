# Daily data refresh 2027-01-01 (Fri, LME holiday). Westmetall EN overview shows Thu 31-Dec-2026; per-metal Al table still served a 30-Dec copy (fetched twice).
# Month roll: December 2026 complete (21 sessions). Macro: 31 Dec closes via TradingView; Brent front month now March 2027 (BRNH2027), matches Trading Economics 90.33.
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
assert d['report_date']=='2026-12-31'; d['report_date']='2027-01-01'
W="https://www.westmetall.com/en/markdaten.php"
BR2="https://www.brecorder.com/news/40456096/aluminium-carves-out-fresh-lows-after-me-smelter-returns"
OIL="https://www.brecorder.com/news/40456135/oil-prices-up-6-after-report-that-us-is-weighing-new-iran-strikes"
GN="https://gulfnews.com/uae/usisrael-iran-war-what-uae-residents-need-to-know-today-dec-31-2026-1.500801256"
SMMD="https://news.metal.com/newscontent/7CLKFJIJDPIARHPEASNGZZSHS6FY3JW2QHYIRMA-december-aluminum-prices-plunge-loss-pressure-gradually-emerges-smm-analysis"
EUT="https://www.alcircle.com/news/us-tariffs-on-50-of-eu-metal-exports-breach-15-cap-putting-transatlantic-aluminum-and-steel-trade-deal-under-pressure-122181"
B={b['name']:b for b in d['benchmark']}
assert B['LME 3-month']['cur']==2532.0
pc,pm,ps=2538.0,2532.0,221975
cash,m3,stk=2485.0,2465.5,221425
fx,pfx=1.0588,1.0607
# December 2026 sessions (Westmetall LME_Al_cash table 1-30 Dec + overview 31 Dec)
AL=[(2905.0,2818.0,213025),(2961.0,2845.0,212050),(2910.5,2807.5,211825),(2997.5,2842.0,211600),(2960.5,2816.5,211350),
    (2949.0,2814.0,210700),(2980.0,2811.0,209700),(3080.0,2812.0,210000),(2975.0,2757.0,209425),(3071.0,2714.5,208675),
    (2770.0,2669.0,215275),(2925.0,2690.5,218400),(2872.5,2706.0,218025),(2925.0,2713.0,218350),(2895.0,2702.0,218700),
    (2780.0,2695.5,218325),(2770.0,2669.0,223925),(2657.0,2639.0,223825),(2560.0,2560.0,223325),(2538.0,2532.0,221975),(cash,m3,stk)]
FXS=[1.0909,1.0864,1.0830,1.0803,1.0864,1.0847,1.0882,1.0856,1.0828,1.0758,1.0734,1.0707,1.0719,1.0706,1.0710,1.0691,1.0677,1.0693,1.0664,1.0607,1.0588]
assert len(AL)==21 and len(FXS)==21
r2=lambda x:round(x,2)
dec_c=r2(sum(a[0] for a in AL)/21); dec_m=r2(sum(a[1] for a in AL)/21); dec_s=round(sum(a[2] for a in AL)/21)
dec_sp=r2(sum(a[0]-a[1] for a in AL)/21); dec_fx=round(sum(FXS)/21,5)
print('DEC',dec_c,dec_m,dec_s,dec_sp,dec_fx)
spr=cash-m3; psp=pc-pm
ytd=(m3/3010.5-1)*100; dpct=(m3/pm-1)*100; fxp=(fx/pfx-1)*100
D="Official for Thu 31-Dec-2026"; S="Source: LME via Westmetall."
d['benchmark']=[
 {"name":"LME Cash settlement","cur":cash,"prev":pc,"avg":dec_c,"note":f"{D}, down $53.00 from 30 December. It is ${dec_c-cash:,.2f} below the December average of ${dec_c:,.2f}. {S}"},
 {"name":"LME 3-month","cur":m3,"prev":pm,"avg":dec_m,"note":f"{D}, down $66.50 ({dpct:.2f}%), a new 2026 low below the $2,532 of 30 December. It is {abs(ytd):.2f}% below the first 2026 session. {S}"},
 {"name":"LME warehouse stock (t)","cur":stk,"prev":ps,"avg":dec_s,"note":f"{D}, down 550 t on the day and 12,750 t above the 14 December low. The December average was {dec_s:,} t. {S}"},
 {"name":"Cash-to-3M spread","cur":spr,"prev":psp,"avg":dec_sp,"note":f"{D}: cash $19.50 above three-month, a backwardation, from $6.00 on 30 December. The December average was ${dec_sp:,.2f}. {S}"},
 {"name":"EUR/USD LME fixing","cur":fx,"prev":pfx,"avg":round(dec_fx,4),"note":f"{D}, down {abs(fxp):.2f}% from 1.0607 on 30 December. The December average was {dec_fx:.4f}. Source: LME fixing via Westmetall."},
]
for b in d['benchmark']: assert len(b['note'])<=240,b['note']
ls=d['lme_series']; assert ls[-1][0]=='30-Dec' and ls[0][0]=='08-Dec' and len(ls)==15
d['lme_series']=ls[1:]+[["31-Dec",cash,m3,stk]]
d['chart_price_axis']=[2400,3450]
ax=d['chart_price_axis']; sx=d['chart_stock_axis']
assert all(sx[0]<r[3]<sx[1] and ax[0]<r[1]<ax[1] and ax[0]<r[2]<ax[1] for r in d['lme_series'])

CU=(12280.0,12100.0,347125); NI=(14535.0,14725.0,251508); ZN=(3679.0,3637.0,128350); PB=(1878.0,1880.0,219400)
P0={'Copper':(11985.0,12016.5,350525),'Nickel':(14395.0,14575.0,251532),'Zinc':(3660.0,3624.0,131500),'Lead':(1884.0,1885.5,219400),'Aluminium':(pc,pm,ps)}
NEW={'Aluminium':(cash,m3,stk),'Copper':CU,'Nickel':NI,'Zinc':ZN,'Lead':PB}
for m in d['metals_board']:
    c=NEW[m['name']]; prev=m['price']; assert prev==P0[m['name']][1],(m['name'],prev)
    m['price']=c[1]; m['day']=round((c[1]/prev-1)*100,2); m['ytd']=round((c[1]/m['ytd_base']-1)*100,2)
ms=d['metals_series']; R=ms['rows']
first={'CU':[12292.0,12296.5,12276.5,12106.5,12075.5],'NI':[16030.0,15650.0,15625.0,15430.0,15270.0],'ZN':[3707.0,3711.0,3525.5,3538.5,3506.0],'PB':[1843.0,1856.0,1837.5,1860.0,1857.0]}
nm={'CU':'Copper','NI':'Nickel','ZN':'Zinc','PB':'Lead'}
decser={'al':[a[0] for a in AL]}
for k,n in nm.items():
    assert R[k][-1]==P0[n][0] and len(R[k])==15
    decser[k.lower()]=first[k]+R[k]+[NEW[n][0]]; assert len(decser[k.lower()])==21
    R[k]=R[k][1:]+[NEW[n][0]]
ms['asof']='2026-12-31'
ms['basis']="Official LME cash settlement, last 15 sessions, 9 to 31 December 2026. Source: LME via Westmetall."
ms['src']=["LME official cash settlements via Westmetall (31 Dec 2026)",W]
DAV={n:r2(sum(decser[k.lower()])/21) for k,n in nm.items()}
def mv(a,b):
    return "unchanged" if a==b else f"{'up' if a>b else 'down'} ${abs(a-b):,.2f}".replace('.00','')
for m in d['metals_detail']:
    n=m['name']; c=NEW[n]; c0=P0[n]; assert m['cash']==c0[0]
    s=c[1]-c[0]; ds=c[2]-c0[2]
    st=(f"Three-month is ${abs(s):,.2f} above cash" if s>0 else (f"Cash is ${abs(s):,.2f} above three-month" if s<0 else "Cash and three-month are level")).replace('.00','')
    m['cash'],m['m3'],m['avg']=c[0],c[1],DAV[n]
    m['src']=f"{D}: cash {mv(c[0],c0[0])}, three-month {mv(c[1],c0[1])}. {st}. LME stock {c[2]:,} t ({ds:+,} t). December average cash ${m['avg']:,.2f}. {S}"
    assert len(m['src'])<=240,len(m['src'])
mh=d['metals_history']; L=mh['labels']; assert L[-1]=='Dec-26 MTD'
det={m['name']:m for m in d['metals_detail']}
navg={'al':3106.79,'cu':None}
out={}
for k in ('al','cu','ni','zn','pb'):
    v=decser[k]; old=mh[k][-1]
    # base from stored MTD (1-30 Dec, 20 sessions)
    base=(sum(v[:20])/20)/(old/100)
    mh[k][-1]=round(sum(v)/21/base*100,1); out[k]=(old,mh[k][-1])
L[-1]='Dec-26'
mh['basis']="Monthly average of LME official cash, June 2025 = 100, same basis for all five metals. December 2026 is the full month of 21 sessions. Source: LME via Westmetall."
print('MH',out)
for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1]==['30-Dec',11985.0]
        i['hist']=i['hist'][1:]+[["31-Dec",CU[0]]]; assert [v for _,v in i['hist']]==R['CU']
        i['val']="12,280.00"; i['trend']='up'
        i['src']="LME official cash settlement; value and chart use the same cash basis. As of 31 Dec 2026, LME via Westmetall."
for r in d['macro']:
    n=r['name']
    if n.startswith('Brent'):
        r.update(value="90.33",day="+7.13% on 31 December",day_pct=7.13,
          note="ICE Brent March 2027 futures, now the front month, closed at $90.33, up 7.13% from $84.32, after reports the US is weighing new Iran strikes. As of 31 Dec 2026, ICE via TradingView.")
    elif n.startswith('European gas'):
        r.update(value="66.65",day="+4.27% on 31 December",day_pct=4.27,
          note="Dutch gas February futures closed at EUR 66.65/MWh, from EUR 63.92. Gas prices drive European smelter power costs. As of 31 Dec 2026, ICE via TradingView.")
    elif n.startswith('US dollar'):
        r.update(value="107.45",day="+0.43% on 31 December",day_pct=0.43,
          note="The dollar index closed at 107.45, from 106.98. A stronger dollar makes dollar-priced metal dearer for buyers in other currencies. As of 31 Dec 2026, TradingView.")
    elif n=='EUR/USD':
        r.update(value="1.0588",day=f"{fxp:+.2f}% on 31 December",day_pct=round(fxp,2),
          note=f"LME euro fixing, down from 1.0607 on 30 December and below the December average of {dec_fx:.4f}. As of 31 Dec 2026, LME via Westmetall.")
    elif n.startswith('US 10-year'):
        r.update(value="5.20",day="+12.4 bp on 31 December",day_pct=2.44,change_bp=12.4,
          note="The yield closed at 5.200%, from 5.076%. High yields raise the cost of financing metal stocks. As of 31 Dec 2026, TradingView.")
    assert len(r['note'])<=240,r['note']
for p in d['premiums']:
    if p['name'].startswith('European Duty Unpaid'):
        assert p['cur']==200.0; p['name']="European Duty Unpaid (EDU), CME January futures"; p['prev']=None; p['cur']=200.0
        p['src']="January futures settled at $200/t with no trades; December futures, settled on the month's Fastmarkets Rotterdam average, closed at $192.17. As of 31 Dec 2026, CME via TradingView."
    elif p['name'].startswith('US Midwest (Platts basis)'):
        assert p['cur']==1940.0; p['name']="US Midwest (Platts basis), CME January futures"; p['prev']=None; p['cur']=round(0.89*2204.62,1)
        p['src']="January futures at 89.00 US cents/lb, converted to $/t. December futures, settled on the month's average, closed at 85.96 cents. As of 31 Dec 2026, CME via TradingView."
    assert len(p['src'])<=240,p['src']
for a in d['alumina']:
    if a['name'].startswith('Platts FOB Australia'):
        a['val']=400.0; a['asof']='31-Dec-26'; a['trend']='flat'
        a['src']="January futures settled at $400/t with no trades. December futures, settled on the month's average Platts price, closed at $403.62. As of 31 Dec 2026, CME via TradingView."
for r in d['logistics']:
    if r['name']=='Strait of Hormuz transit':
        r['note']="Heavily restricted, about 80% below pre-war. A tanker inbound through the strait was hit by a projectile on 31 December; Orbital Risk counted 49 ships struck in December. As of 31 Dec 2026, Gulf News."
        r['src']=r['src']+f"; Gulf News (31 Dec 2026) {GN}"
    if r['name'].startswith('Red Sea'):
        r['note']="Q3 crossings were 4,050, up from 3,580 in Q2 but below 2023. A tanker was hit near Jazan on 30 December and the Houthis threatened seven Saudi ports. As of 31 Dec 2026, Gulf News."
        r['src']=r['src']+f"; Gulf News (31 Dec 2026) {GN}"
    assert len(r['note'])<=240,r['note']
cats=d['outlook']['catalysts']
cats[:]=[c for c in cats if not c['event'].startswith('EGA said its Al Taweelah restoration was 75%')]
for c in cats:
    if c['event'].startswith('EU trigger date'):
        c.update(date="Resolved Thu 31-Dec-2026",status="resolved",url=EUT,
          event="The EU trigger date on US duties above 15% for steel and aluminum derivatives passed; no public report of an EU suspension of concessions was found by 1 January.")
for r in d['outlook']['risks']:
    if r['title']=='Strait of Hormuz attacks':
        r.update(risk="Orbital Risk counted 49 ships struck in December, against 35 in November; a tanker inbound through Hormuz was hit on 31 December. Gulf smelter supplies remain at risk. As of 31 Dec 2026, Gulf News.",
                 url=GN,as_of="2026-12-31",trend="up")
    if r['title']=='LME squeeze and benchmark trust':
        r.update(risk="After four LME rule changes in a month, cash settled $19.50 above three-month on 31 December, from a backwardation above $400/t in November. Sucden sees nearby tightness possibly returning in January. As of 31 Dec 2026, Reuters.",
                 url=BR2,as_of="2026-12-31",trend="flat")
    assert len(r['risk'])<=240,len(r['risk'])
new=[
 {"theme":"LME","horizon":"Immediate","impact":"Bearish","ts":"2026-12-31","source":"Westmetall","url":W,
  "headline":"LME three-month aluminum settled at $2,465.50 on 31 December, down $66.50 to a new 2026 low; cash was $2,485 and stock fell 550 t to 221,425 t."},
 {"theme":"China","horizon":"0-3 months","impact":"Bearish","ts":"2026-12-31","source":"SMM","url":SMMD,
  "headline":"SMM A00 aluminum fell 22.2% in December to 17,850 yuan/t on 31 December; SMM said about 2% of Chinese capacity was loss-making at that price."},
 {"theme":"Macro","horizon":"Immediate","impact":"Mixed","ts":"2026-12-31","source":"Reuters via Business Recorder","url":OIL,
  "headline":"Oil jumped about 6% on 31 December after a report that the US is weighing new strikes on Iran; ICE Brent March futures closed at $90.33."},
 {"theme":"Shipping","horizon":"Immediate","impact":"Bullish","ts":"2026-12-31","source":"Gulf News","url":GN,
  "headline":"A tanker inbound through the Strait of Hormuz was hit by a projectile on 31 December, a day after a tanker was struck near Saudi Arabia's Jazan refinery."},
 {"theme":"LME","horizon":"0-3 months","impact":"Mixed","ts":"2026-12-31","source":"Reuters via Business Recorder","url":BR2,
  "headline":"Reuters said cash aluminum's premium over three-month fell to $5 from over $400 last month; Sucden Financial expects nearby tightness could return in January."},
]
urls={n['url'] for n in new}
news=[n for n in d['news'] if n['ts']>='2026-12-25' and n['url'] not in urls]
d['news']=sorted(new+news,key=lambda n:n['ts'],reverse=True)[:14]
assert 10<=len(d['news'])<=14 and all(len(n['headline'])<=180 for n in d['news']),[len(n['headline']) for n in d['news']]
fd=d['feed']
fd.insert(0,{"when":"Thu 31-Dec-2026","impact":"Negative","text":"Oil: Brent jumped about 7% after a report that the US is weighing new Iran strikes (Reuters via Business Recorder).","url":OIL})
fd.insert(1,{"when":"Thu 31-Dec-2026","impact":"Negative","text":"Strait of Hormuz: an inbound tanker was hit by a projectile; UKMTO said the crew was safe (Gulf News).","url":GN})
d['feed']=fd[:10]
sw=d['so_what']
sw['line']="LME aluminum fell to a new 2026 low of $2,465.50 on 31 December, closing the year near its weakest since mid-2025 as Gulf supply returns."
sw['points'][0]="Price: three-month settled at $2,465.50, down $66.50 or 2.63%, and cash at $2,485. The December average cash price was $"+f"{dec_c:,.2f}"+", against $3,106.79 in November."
sw['points'][1]="Supply: EGA is back at full output at Al Taweelah. LME stock fell 550 t to 221,425 t, and cash was $19.50 above three-month. SMM A00 in China fell 22.2% in December."
sw['points'][2]="Premiums: the Q1 2027 Japan premium settled at $125/t, against $255 in Q4. CME US Midwest January futures closed at 89 cents/lb."
sw['points'][3]="Watch: Brent rose 7.13% to $90.33 on reports of possible new US strikes on Iran, and a tanker was hit in Hormuz on 31 December. The LME reopens on 4 January."
assert len(sw['line'].split())<=30 and all(len(p.split())<=45 for p in sw['points']),[len(p.split()) for p in sw['points']]
d['lme_commentary']="Three-month aluminum settled at $2,465.50 on 31 December, down 2.63% to a new 2026 low, and cash fell $53 to $2,485, a $19.50 backwardation. Stock fell 550 t. December's average cash price was "+f"${dec_c:,.0f}"+", down from $3,107 in November. Copper and zinc rose; nickel and lead fell."
assert len(d['lme_commentary'].split())<=60
cv=d['caveats']
cv[0]="LME prices and stocks are the official figures for Thu 31 Dec 2026, from Westmetall. The LME is closed on 1 January and reopens on 4 January."
cv[1]="LME averages are monthly means of official prices for December 2026, the last complete month, with 21 sessions."
assert cv[5].startswith('A dash') and cv[7].startswith('All information')
cv[5]="A dash means no public source was found, and missing figures are not estimated. All information is public; nothing here is investment advice."
del cv[7]
assert 6<=len(cv)<=8
for x in [r['risk'] for r in d['outlook']['risks']]+[r['note'] for r in d['macro']]+d['caveats']:
    assert len(x)<=240,(len(x),x)
srcs={s[1] for s in d['sources']}
for t_,u in (("Reuters via Business Recorder - Aluminium carves out fresh lows after ME smelter returns (31 Dec 2026)",BR2),
             ("Reuters via Business Recorder - Oil prices up 6% after report that US is weighing new Iran strikes (31 Dec 2026)",OIL),
             ("Gulf News - US/Israel-Iran war: what UAE residents need to know (31 Dec 2026)",GN),
             ("SMM - December aluminum prices plunge, loss pressure gradually emerges (31 Dec 2026)",SMMD),
             ("AL Circle - US tariffs on 50% of EU metal exports breach 15% cap",EUT)):
    if u not in srcs: d['sources'].append([t_,u])
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
ph=json.load(open('price_history.json'))
assert ph['rows'][-1]==['2026-12-30',2538.0,2532.0,221975]
ph['rows'][-1]=['2026-12-31',cash,m3,stk]; ph['updated']='2027-01-01'
json.dump(ph,open('price_history.json','w'),ensure_ascii=False,indent=2)
print("ok")
