# Daily data refresh 2026-12-30 (Wed, before the London ring). Westmetall EN and DE both show Tue 29-Dec as the newest full session; board rolls 24-Dec -> 29-Dec.
# Macro: completed closes Tue 29 Dec via TradingView (ICE Brent Feb 2027 BRNG2027 89.37 from 90.15). CME futures settle 29 Dec via TradingView.
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
assert d['report_date']=='2026-12-29'; d['report_date']='2026-12-30'
W="https://www.westmetall.com/en/markdaten.php"
BR="https://www.brecorder.com/news/40455841/aluminium-hits-18-month-low-as-squeeze-fades-surplus-looms"
SMM="https://news.metal.com/newscontent/4MEJRKFQAZYUNQXFROCTQWSJWBB6LBV7N3CLCSY-us-dollar-and-off-season-demand-weigh-on-shfe-aluminum-short-term-trend-rise-unlikely-smm-aluminum-morning-meeting-summary"

B={b['name']:b for b in d['benchmark']}
assert B['LME 3-month']['cur']==2639.0
nov_c,nov_m,nov_s,nov_sp,nov_fx=[B[k]['avg'] for k in ('LME Cash settlement','LME 3-month','LME warehouse stock (t)','Cash-to-3M spread','EUR/USD LME fixing')]
pc,pm,ps=2657.0,2639.0,223825
cash,m3,stk=2560.0,2560.0,223325
spr=cash-m3; psp=pc-pm
fx,pfx=1.0664,1.0693
ytd=(m3/3010.5-1)*100; dpct=(m3/pm-1)*100; fxp=(fx/pfx-1)*100
D="Official for Tue 29-Dec-2026"; S="Source: LME via Westmetall."
d['benchmark']=[
 {"name":"LME Cash settlement","cur":cash,"prev":pc,"avg":nov_c,"note":f"{D}, down $97.00 from 24 December. It is ${nov_c-cash:,.2f} below the November average of ${nov_c:,.2f}. {S}"},
 {"name":"LME 3-month","cur":m3,"prev":pm,"avg":nov_m,"note":f"{D}, down $79.00 ({dpct:.2f}%), a new 2026 low below the $2,639 of 24 December. It is {abs(ytd):.2f}% below the first 2026 session. {S}"},
 {"name":"LME warehouse stock (t)","cur":stk,"prev":ps,"avg":nov_s,"note":f"{D}, down 500 t on the day and 14,650 t above the 14 December low. The November average was {nov_s:,} t. {S}"},
 {"name":"Cash-to-3M spread","cur":spr,"prev":psp,"avg":nov_sp,"note":f"{D}: cash and three-month settled level, from an $18.00 backwardation on 24 December. The November average was ${nov_sp:,.2f}. {S}"},
 {"name":"EUR/USD LME fixing","cur":fx,"prev":pfx,"avg":nov_fx,"note":f"{D}, down {abs(fxp):.2f}% from 1.0693 on 24 December. The November average was {nov_fx:.4f}. Source: LME fixing via Westmetall."},
]
ls=d['lme_series']; assert ls[-1][0]=='24-Dec' and len(ls)==15
dec_al_prev=[2905.0,2961.0,2910.5]+[r[1] for r in ls]   # 1-24 Dec, 18 sessions
d['lme_series']=ls[1:]+[["29-Dec",cash,m3,stk]]
ax=d['chart_price_axis']; sx=d['chart_stock_axis']
assert all(sx[0]<r[3]<sx[1] and ax[0]<r[1]<ax[1] and ax[0]<r[2]<ax[1] for r in d['lme_series'])

CU=(11926.0,11995.0,350750); NI=(14625.0,14790.0,256608); ZN=(3696.0,3630.0,137775); PB=(1879.0,1883.0,219750)
P0={'Copper':(11946.0,12000.0,351200),'Nickel':(14805.0,14985.0,258390),'Zinc':(3688.0,3644.0,139225),'Lead':(1892.0,1890.0,221275),'Aluminium':(pc,pm,ps)}
NEW={'Aluminium':(cash,m3,stk),'Copper':CU,'Nickel':NI,'Zinc':ZN,'Lead':PB}
for m in d['metals_board']:
    c=NEW[m['name']]; prev=m['price']; assert prev==P0[m['name']][1]
    m['price']=c[1]; m['day']=round((c[1]/prev-1)*100,2); m['ytd']=round((c[1]/m['ytd_base']-1)*100,2)
def mv(a,b):
    return "unchanged" if a==b else f"{'up' if a>b else 'down'} ${abs(a-b):,.2f}".replace('.00','')
for m in d['metals_detail']:
    n=m['name']; c=NEW[n]; c0=P0[n]; assert m['cash']==c0[0]
    s=c[1]-c[0]; ds=c[2]-c0[2]
    st=(f"Three-month is ${abs(s):,.2f} above cash" if s>0 else (f"Cash is ${abs(s):,.2f} above three-month" if s<0 else "Cash and three-month are level")).replace('.00','')
    m['cash'],m['m3']=c[0],c[1]
    m['src']=f"{D}: cash {mv(c[0],c0[0])}, three-month {mv(c[1],c0[1])}. {st}. LME stock {c[2]:,} t ({ds:+,} t). November average cash ${m['avg']:,.2f}. {S}"
    assert len(m['src'])<=240,len(m['src'])
ms=d['metals_series']; R=ms['rows']
first={'cu':[12292.0,12296.5,12276.5],'ni':[16030.0,15650.0,15625.0],'zn':[3707.0,3711.0,3525.5],'pb':[1843.0,1856.0,1837.5]}
prevser={'al':dec_al_prev}
for k,n in (('CU','Copper'),('NI','Nickel'),('ZN','Zinc'),('PB','Lead')):
    assert R[k][-1]==P0[n][0] and len(R[k])==15
    prevser[k.lower()]=first[k.lower()]+R[k]
    R[k]=R[k][1:]+[NEW[n][0]]; assert len(R[k])==15
ms['asof']='2026-12-29'
ms['basis']="Official LME cash settlement, last 15 sessions, 7 to 29 December 2026. Source: LME via Westmetall."
ms['src']=["LME official cash settlements via Westmetall (29 Dec 2026)",W]

mh=d['metals_history']; L=mh['labels']; assert L[-1]=='Dec-26 MTD' and L[-2]=='Nov-26'
det={m['name']:m for m in d['metals_detail']}
navg={'al':nov_c,'cu':det['Copper']['avg'],'ni':det['Nickel']['avg'],'zn':det['Zinc']['avg'],'pb':det['Lead']['avg']}
newc={'al':cash,'cu':CU[0],'ni':NI[0],'zn':ZN[0],'pb':PB[0]}
out={}
for k,v in prevser.items():
    assert len(v)==18,k
    base=navg[k]/(mh[k][-2]/100)
    chk=round(sum(v)/len(v)/base*100,1); assert abs(chk-mh[k][-1])<=0.15,(k,chk,mh[k][-1])
    v2=v+[newc[k]]; old=mh[k][-1]; mh[k][-1]=round(sum(v2)/len(v2)/base*100,1); out[k]=(old,mh[k][-1])
mh['basis']="Monthly average of LME official cash, June 2025 = 100, same basis for all five metals. December covers 1-29 December 2026. Source: LME via Westmetall."
print('MTD',out)

for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1]==['24-Dec',11946.0]
        i['hist']=i['hist'][1:]+[["29-Dec",CU[0]]]; assert [v for _,v in i['hist']]==R['CU']
        i['val']="11,926.00"; i['trend']='down'
        i['src']="LME official cash settlement; value and chart use the same cash basis. As of 29 Dec 2026, LME via Westmetall."

for r in d['macro']:
    n=r['name']
    if n.startswith('Brent'):
        r.update(value="89.37",day="-0.87% on 29 December",day_pct=-0.87,
          note="ICE Brent February 2027 futures closed at $89.37 on 29 December, down 0.87% from $90.15. The March contract settled lower, at $87.18. As of 29 Dec 2026, ICE via TradingView.")
    elif n.startswith('European gas'):
        r.update(value="64.01",day="-4.10% on 29 December",day_pct=-4.10,
          note="Dutch gas front-month futures closed 4.1% lower at EUR 64.01/MWh, from EUR 66.75. Gas prices drive European smelter power costs. As of 29 Dec 2026, ICE via TradingView.")
    elif n.startswith('US dollar'):
        r.update(value="106.77",day="+0.33% on 29 December",day_pct=0.33,
          note="The dollar index closed at 106.77, from 106.42. A stronger dollar makes dollar-priced metal dearer for buyers in other currencies. As of 29 Dec 2026, TradingView.")
    elif n=='EUR/USD':
        r.update(value="1.0664",day=f"{fxp:+.2f}% on 29 December",day_pct=round(fxp,2),
          note="LME euro fixing, down from 1.0693 on 24 December and below the November average of 1.1065. As of 29 Dec 2026, LME via Westmetall.")
    elif n.startswith('US 10-year'):
        r.update(value="5.06",day="+3.8 bp on 29 December",day_pct=0.76,change_bp=3.8,
          note="The yield closed at 5.064%, from 5.026%. High yields raise the cost of financing metal stocks. As of 29 Dec 2026, TradingView.")
    assert len(r['note'])<=240

for p in d['premiums']:
    if p['name'].startswith('European Duty Unpaid'):
        assert p['cur']==199.1; p['prev']=199.1; p['cur']=195.6
        p['src']="December futures, which settle on the month's average of the Fastmarkets Rotterdam premium. The last public spot range was $390-420/t on 13 November. As of 29 Dec 2026, CME via TradingView."
    elif p['name'].startswith('US Midwest (Platts basis)'):
        assert p['cur']==1897.0; p['prev']=1897.0; p['cur']=1896.0
        p['src']="December futures at 85.99 US cents/lb, converted to $/t. The change is against 28 December. As of 29 Dec 2026, CME via TradingView."
for a in d['alumina']:
    if a['name'].startswith('Platts FOB Australia'):
        a['val']=403.21; a['asof']='29-Dec-26'; a['trend']='flat'
        a['src']="December futures, which settle on the month's average Platts price, so they track the LME alumina row closely. As of 29 Dec 2026, CME via TradingView."

for c in d['outlook']['catalysts']:
    if c['date_iso']=='2026-12-29' and c['status']=='upcoming':
        c.update(date="Resolved Tue 29-Dec-2026",status="resolved",url=W,
          event="LME aluminum reopened under the 0.25% backwardation cap; cash and three-month both settled at $2,560 on 29 December.")
assert not [c for c in d['outlook']['catalysts'] if c['status']=='upcoming' and c['date_iso']<'2026-12-30']

for r in d['outlook']['risks']:
    if r['title']=='LME squeeze and benchmark trust':
        r.update(risk="After the LME's fourth rule change in a month, cash and three-month settled level at $2,560 on 29 December, from a backwardation above $400/t in November. As of 29 Dec 2026, LME via Westmetall and Reuters.",
                 url=W,as_of="2026-12-29",trend="down")
    assert len(r['risk'])<=240

new=[
 {"theme":"LME","horizon":"Immediate","impact":"Bearish","ts":"2026-12-29","source":"Westmetall","url":W,
  "headline":"LME aluminum cash and three-month both settled at $2,560 on 29 December, a new 2026 low; cash fell $97 and the backwardation disappeared."},
 {"theme":"LME","horizon":"0-3 months","impact":"Bearish","ts":"2026-12-29","source":"Reuters via Business Recorder","url":BR,
  "headline":"Three-month aluminum touched $2,523 on 29 December, its weakest since June 2025, as long positions were liquidated and a surplus looms, Reuters reported."},
 {"theme":"China","horizon":"Immediate","impact":"Bearish","ts":"2026-12-29","source":"SMM","url":SMM,
  "headline":"SMM A00 aluminum spot fell 130 yuan/t to 18,510 yuan/t, while the SHFE 2702 contract closed the 28 December night session at 18,125 yuan/t."},
]
urls={n['url'] for n in new}
dropt=("LME three-month aluminum settled at $2,639",)
news=[n for n in d['news'] if n['ts']>='2026-12-23' and n['url'] not in urls and not n['headline'].startswith(dropt)]
d['news']=sorted(new+news,key=lambda n:n['ts'],reverse=True)[:14]
assert 10<=len(d['news'])<=14 and all(len(n['headline'])<=180 for n in d['news']),[len(n['headline']) for n in d['news']]

sw=d['so_what']
sw['line']="LME aluminum fell to a new 2026 low of $2,560 on 29 December, and cash lost its premium over three-month as the squeeze unwound."
sw['points'][0]="Price: cash settled at $2,560, down $97, and three-month at $2,560, down $79 or 2.99%. Copper, nickel and lead also fell; zinc cash rose."
sw['points'][1]="Supply: LME stock eased 500 t to 223,325 t. Cash and three-month settled level, from an $18 backwardation on 24 December and a November average of $160.57."
sw['points'][3]="Watch: the LME closes early on 31 December and shuts on 1 January. A Yunnan smelter shut a potline series after a fire on 27 December. JMIC rates the Hormuz threat severe."
assert len(sw['line'].split())<=30 and all(len(p.split())<=45 for p in sw['points'])
d['lme_commentary']="Three-month aluminum settled at $2,560 on 29 December, down 2.99% to a new 2026 low, and cash fell $97 to the same level, ending the backwardation. Reuters said long positions were liquidated as a surplus looms. Stock eased 500 t. Copper, nickel and lead also fell."
assert len(d['lme_commentary'].split())<=60
d['caveats'][0]="LME prices and stocks are the official figures for Tue 29 Dec 2026, from Westmetall. The next official is due on 30 December; the LME closes early on 31 December."

for x in [r['risk'] for r in d['outlook']['risks']]+[r['note'] for r in d['macro']]+d['caveats']+[b['note'] for b in d['benchmark']]:
    assert len(x)<=240,(len(x),x)

srcs={s[1] for s in d['sources']}
for t_,u in (("Reuters via Business Recorder - Aluminium hits 18-month low as squeeze fades, surplus looms (29 Dec 2026)",BR),
             ("SMM - Aluminum morning meeting summary (29 Dec 2026)",SMM)):
    if u not in srcs: d['sources'].append([t_,u])
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=2)

ph=json.load(open('price_history.json'))
assert ph['rows'][-1]==['2026-12-24',2657.0,2639.0,223825]
# 29 Dec starts a new week (Mon 28 Dec was a holiday)
ph['rows'].append(['2026-12-29',cash,m3,stk]); ph['updated']='2026-12-30'
json.dump(ph,open('price_history.json','w'),ensure_ascii=False,indent=2)
print("ok")
