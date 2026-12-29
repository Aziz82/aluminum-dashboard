# Daily data refresh 2026-12-29 (Tue, before the London ring). Westmetall EN and DE both show Thu 24-Dec as the newest full session; board rolls 23-Dec -> 24-Dec.
# Macro: latest completed closes are Mon 28 Dec (ICE Brent Feb 2027 90.15, TE implied prior close 90.15). CME futures settle 28 Dec via TradingView.
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
assert d['report_date']=='2026-12-28'; d['report_date']='2026-12-29'
W="https://www.westmetall.com/en/markdaten.php"
TRUCE="https://www.alcircle.com/news/us-china-extend-tariff-critical-minerals-truce-by-6-months-to-july-2027-122542"
RUSAL="https://www.alcircle.com/news/rusal-signs-64-800-tonne-aluminium-sales-deals-worth-201m-with-shareholder-linked-kramz-122539"
ADM="https://admiralmarkets.com/analytics/traders-blog/lme-aluminium-backwardation-cap-december-2026"

B={b['name']:b for b in d['benchmark']}
assert B['LME 3-month']['cur']==2669.0
nov_c,nov_m,nov_s,nov_sp,nov_fx=[B[k]['avg'] for k in ('LME Cash settlement','LME 3-month','LME warehouse stock (t)','Cash-to-3M spread','EUR/USD LME fixing')]
pc,pm,ps=2770.0,2669.0,223925
cash,m3,stk=2657.0,2639.0,223825
spr=cash-m3; psp=pc-pm
fx,pfx=1.0693,1.0677
ytd=(m3/3010.5-1)*100; dpct=(m3/pm-1)*100
D="Official for Thu 24-Dec-2026"; S="Source: LME via Westmetall."
d['benchmark']=[
 {"name":"LME Cash settlement","cur":cash,"prev":pc,"avg":nov_c,"note":f"{D}, down $113.00 from 23 December. It is ${nov_c-cash:,.2f} below the November average of ${nov_c:,.2f}. {S}"},
 {"name":"LME 3-month","cur":m3,"prev":pm,"avg":nov_m,"note":f"{D}, down $30.00 ({dpct:.2f}%), a new 2026 low below the $2,669 of 15 and 23 December. It is {abs(ytd):.2f}% below the first 2026 session. {S}"},
 {"name":"LME warehouse stock (t)","cur":stk,"prev":ps,"avg":nov_s,"note":f"{D}, down 100 t on the day and 15,150 t above the 14 December low. The November average was {nov_s:,} t. {S}"},
 {"name":"Cash-to-3M spread","cur":spr,"prev":psp,"avg":nov_sp,"note":f"{D}, down from $101.00 after the LME cut its backwardation cap. Cash above three-month (backwardation) means nearby metal is dearer. The November average was ${nov_sp:,.2f}. {S}"},
 {"name":"EUR/USD LME fixing","cur":fx,"prev":pfx,"avg":nov_fx,"note":f"{D}, up 0.15% from 1.0677 on 23 December. The November average was {nov_fx:.4f}. Source: LME fixing via Westmetall."},
]
ls=d['lme_series']; assert ls[-1][0]=='23-Dec' and len(ls)==15
d['lme_series']=ls[1:]+[["24-Dec",cash,m3,stk]]
ax=d['chart_price_axis']; sx=d['chart_stock_axis']
assert all(sx[0]<r[3]<sx[1] and ax[0]<r[1]<ax[1] and ax[0]<r[2]<ax[1] for r in d['lme_series'])

CU=(11946.0,12000.0,351200); NI=(14805.0,14985.0,258390); ZN=(3688.0,3644.0,139225); PB=(1892.0,1890.0,221275)
P0={'Copper':(11843.0,11911.0,349800),'Nickel':(14740.0,14950.0,260472),'Zinc':(3622.0,3587.0,140650),'Lead':(1872.5,1882.0,222925)}
NEW={'Aluminium':(cash,m3,stk),'Copper':CU,'Nickel':NI,'Zinc':ZN,'Lead':PB}
for m in d['metals_board']:
    c=NEW[m['name']]; prev=m['price']
    if m['name']!='Aluminium': assert prev==P0[m['name']][1]
    m['price']=c[1]; m['day']=round((c[1]/prev-1)*100,2); m['ytd']=round((c[1]/m['ytd_base']-1)*100,2)
def mv(a,b):
    return "unchanged" if a==b else f"{'up' if a>b else 'down'} ${abs(a-b):,.2f}".replace('.00','')
for m in d['metals_detail']:
    n=m['name']; c=NEW[n]; c0=P0[n]; assert m['cash']==c0[0]
    s=c[1]-c[0]; ds=c[2]-c0[2]
    st=(f"Three-month is ${abs(s):,.2f} above cash" if s>0 else f"Cash is ${abs(s):,.2f} above three-month").replace('.00','')
    m['cash'],m['m3']=c[0],c[1]
    m['src']=f"{D}: cash {mv(c[0],c0[0])}, three-month {mv(c[1],c0[1])}. {st}. LME stock {c[2]:,} t ({ds:+,} t). November average cash ${m['avg']:,.2f}. {S}"
    assert len(m['src'])<=240,len(m['src'])
ms=d['metals_series']; R=ms['rows']
for k,n in (('CU','Copper'),('NI','Nickel'),('ZN','Zinc'),('PB','Lead')):
    assert R[k][-1]==P0[n][0]; R[k]=R[k][1:]+[NEW[n][0]]; assert len(R[k])==15
ms['asof']='2026-12-24'
ms['basis']="Official LME cash settlement, last 15 sessions, 4 to 24 December 2026. Source: LME via Westmetall."
ms['src']=["LME official cash settlements via Westmetall (24 Dec 2026)",W]

# metals_history: exact December MTD averages (1-24 Dec, 17 sessions); Jun-25 base derived from the stored November index and November average
mh=d['metals_history']; L=mh['labels']; assert L[-1]=='Dec-26 MTD' and L[-2]=='Nov-26'
dec_al=[2905.0,2961.0]+[r[1] for r in d['lme_series'][-15:]]   # 01,02 Dec + 04..24 Dec? fix below
# lme_series now runs 04-Dec..24-Dec; 03-Dec was 2910.5
dec_al=[2905.0,2961.0,2910.5]+[r[1] for r in d['lme_series']]
assert d['lme_series'][0][0]=='04-Dec' and len(dec_al)==18
first={'cu':[12292.0,12296.5,12276.5],'ni':[16030.0,15650.0,15625.0],'zn':[3707.0,3711.0,3525.5],'pb':[1843.0,1856.0,1837.5]}
navg={'al':nov_c}; navg.update({k[:2].lower():m['avg'] for m in d['metals_detail'] for k in [m['name']]})
navg={'al':nov_c,'cu':[m for m in d['metals_detail'] if m['name']=='Copper'][0]['avg'],'ni':[m for m in d['metals_detail'] if m['name']=='Nickel'][0]['avg'],
      'zn':[m for m in d['metals_detail'] if m['name']=='Zinc'][0]['avg'],'pb':[m for m in d['metals_detail'] if m['name']=='Lead'][0]['avg']}
series={'al':dec_al,'cu':first['cu']+R['CU'],'ni':first['ni']+R['NI'],'zn':first['zn']+R['ZN'],'pb':first['pb']+R['PB']}
out={}
for k,v in series.items():
    assert len(v)==18,k
    base=navg[k]/(mh[k][-2]/100)
    old=mh[k][-1]; mh[k][-1]=round(sum(v)/len(v)/base*100,1); out[k]=(old,mh[k][-1])
mh['basis']="Monthly average of LME official cash, June 2025 = 100, same basis for all five metals. December covers 1-24 December 2026. Source: LME via Westmetall."
print('MTD',out)

for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1]==['23-Dec',11843.0]
        i['hist']=i['hist'][1:]+[["24-Dec",CU[0]]]; assert [v for _,v in i['hist']]==R['CU']
        i['val']="11,946.00"; i['trend']='up'
        i['src']="LME official cash settlement; value and chart use the same cash basis. As of 24 Dec 2026, LME via Westmetall."

# macro
for r in d['macro']:
    n=r['name']
    if n.startswith('Brent'):
        r.update(value="90.15",day="-0.72% on 28 December",day_pct=-0.72,
          note="ICE Brent February 2027 futures closed at $90.15 on 28 December, down 0.72% from $90.80. The March contract settled lower, at $87.99. As of 28 Dec 2026, ICE via TradingView and Trading Economics.")
    elif n.startswith('European gas'):
        r.update(value="66.75",day="+4.56% on 28 December",day_pct=4.56,
          note="Dutch gas front-month futures closed 4.6% higher at EUR 66.75/MWh, from EUR 63.84. Higher gas prices raise European smelter power costs. As of 28 Dec 2026, ICE via TradingView.")
    elif n.startswith('US dollar'):
        r.update(value="106.42",day="+0.28% on 28 December",day_pct=0.28,
          note="The dollar index closed at 106.42, from 106.12. A stronger dollar makes dollar-priced metal dearer for buyers in other currencies. As of 28 Dec 2026, TradingView.")
    elif n=='EUR/USD':
        r.update(value="1.0693",day="+0.15% on 24 December",day_pct=0.15,
          note="LME euro fixing, up from 1.0677 on 23 December and below the November average of 1.1065. As of 24 Dec 2026, LME via Westmetall.")
    elif n.startswith('US 10-year'):
        r.update(value="5.03",day="-0.2 bp on 28 December",day_pct=-0.04,change_bp=-0.2,
          note="The yield closed at 5.026%, from 5.028%. High yields raise the cost of financing metal stocks. As of 28 Dec 2026, TradingView.")
    assert len(r['note'])<=240

# premiums and alumina futures (CME settles 28 Dec)
for p in d['premiums']:
    if p['name'].startswith('European Duty Unpaid'):
        assert p['cur']==205.0; p['prev']=205.0; p['cur']=199.1
        p['src']="December futures, which settle on the month's average of the Fastmarkets Rotterdam premium. The last public spot range was $390-420/t on 13 November. As of 28 Dec 2026, CME via TradingView."
    elif p['name'].startswith('US Midwest (Platts basis)'):
        assert p['cur']==1910.0; p['prev']=1910.0; p['cur']=1897.0
        p['src']="December futures at 86.0 US cents/lb, converted to $/t. The change is against 23 December. As of 28 Dec 2026, CME via TradingView."
for a in d['alumina']:
    if a['name'].startswith('Platts FOB Australia'):
        a['val']=402.81; a['asof']='28-Dec-26'; a['trend']='flat'
        a['src']="December futures, which settle on the month's average Platts price, so they track the LME alumina row closely. As of 28 Dec 2026, CME via TradingView."

# risks
for r in d['outlook']['risks']:
    if r['title']=='LME squeeze and benchmark trust':
        r.update(risk="The LME cut its aluminum backwardation cap to 0.25% of cash on 24 December, its fourth step in a month. Cash's premium over three-month fell to $18 that day from $101. As of 24 Dec 2026, LME via Westmetall.",
                 url=W,as_of="2026-12-24",trend="down")
    if r['title']=='US Section 232 tariffs':
        pass
    assert len(r['risk'])<=240

# news
new=[
 {"theme":"LME","horizon":"Immediate","impact":"Bearish","ts":"2026-12-24","source":"Westmetall","url":W,
  "headline":"LME three-month aluminum settled at $2,639 on 24 December, a new 2026 low; cash fell $113 to $2,657, cutting its premium over three-month to $18."},
 {"theme":"Trade policy","horizon":"0-6 months","impact":"Mixed","ts":"2026-12-28","source":"AL Circle","url":TRUCE,
  "headline":"The US and China extended their tariff and critical-minerals truce by six months, from 10 January to 10 July 2027, AL Circle reported."},
 {"theme":"Russia","horizon":"2027","impact":"Mixed","ts":"2026-12-28","source":"AL Circle","url":RUSAL,
  "headline":"RUSAL signed contracts to sell about 64,800 t of aluminum in 2027 to KRAMZ, an En+ associate, for about $201 million."},
]
urls={n['url'] for n in new}
dropt=("Montenegro plans","Vedanta Aluminium Metal approved","LME aluminum stocks rose to 223,925 t","LME three-month aluminum touched")
news=[n for n in d['news'] if n['ts']>='2026-12-22' and n['url'] not in urls and not n['headline'].startswith(dropt)]
d['news']=sorted(new+news,key=lambda n:n['ts'],reverse=True)[:14]
assert 10<=len(d['news'])<=14 and all(len(n['headline'])<=180 for n in d['news']),[len(n['headline']) for n in d['news']]

# feed
d['feed']=[{"when":"Mon 28-Dec-2026","impact":"Mixed","text":"US-China trade truce: tariff and critical-minerals arrangements extended to 10 July 2027 (AL Circle).","url":TRUCE}]+d['feed']
d['feed']=d['feed'][:10]

# so_what, commentary, caveats
sw=d['so_what']
sw['line']="LME three-month aluminum fell to a new 2026 low of $2,639 on 24 December as the cash premium collapsed to $18 after the LME cut its backwardation cap."
sw['points'][0]="Price: cash settled at $2,657 and three-month at $2,639, down $113 and $30 on the day. Aluminum fell while copper, nickel, zinc and lead all rose."
sw['points'][1]="Supply: LME stock eased 100 t to 223,825 t. The cash premium over three-month shrank to $18 from $101, far below the November average of $160.57."
sw['points'][3]="Watch: LME trading resumes on 29 December under the 0.25% backwardation cap. A Yunnan smelter shut a potline series after a fire on 27 December. JMIC rates the Hormuz threat severe."
assert len(sw['line'].split())<=30 and all(len(p.split())<=45 for p in sw['points'])
d['lme_commentary']="Three-month aluminum settled at $2,639 on 24 December, down 1.12% to a new 2026 low. Cash fell $113 to $2,657, so its premium over three-month shrank to $18 after the LME cut its backwardation cap. Stock eased 100 t. Copper, nickel, zinc and lead all gained."
assert len(d['lme_commentary'].split())<=60
d['caveats'][0]="LME prices and stocks are the official figures for Thu 24 Dec 2026, from Westmetall. The LME was closed on 25 and 28 December; the next official is due on 29 December."
d['caveats'][1]="LME averages are monthly means of official prices for November 2026, the last complete month. The LME is closed on 1 January."

for x in [r['risk'] for r in d['outlook']['risks']]+[r['note'] for r in d['macro']]+d['caveats']+[b['note'] for b in d['benchmark']]:
    assert len(x)<=240,(len(x),x)

srcs={s[1] for s in d['sources']}
for t_,u in (("AL Circle - US, China extend tariff and critical minerals truce to July 2027 (28 Dec 2026)",TRUCE),
             ("AL Circle - RUSAL signs 64,800 t aluminium sales deals with KRAMZ (28 Dec 2026)",RUSAL)):
    if u not in srcs: d['sources'].append([t_,u])
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=2)

ph=json.load(open('price_history.json'))
assert ph['rows'][-1]==['2026-12-23',2770.0,2669.0,223925]
ph['rows'][-1]=['2026-12-24',cash,m3,stk]; ph['updated']='2026-12-29'
json.dump(ph,open('price_history.json','w'),ensure_ascii=False,indent=2)
print("ok")
# wording fix: timing, not causation
d=json.load(open(P,encoding='utf-8'))
s=json.dumps(d,ensure_ascii=False)
s=s.replace("collapsed to $18 after the LME cut its backwardation cap","collapsed to $18 on the day the LME cut its backwardation cap")
s=s.replace("down from $101.00 after the LME cut its backwardation cap","down from $101.00 on the day the LME cut its backwardation cap")
s=s.replace("shrank to $18 after the LME cut its backwardation cap","shrank to $18 on the day the LME cut its backwardation cap")
d=json.loads(s); assert len(d['so_what']['line'].split())<=30 and len(d['lme_commentary'].split())<=60
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=2); print('fix ok')
