# Daily data refresh 2026-12-31 (Thu, before the shortened London ring). Westmetall DE overview and EN table index both show Wed 30-Dec; the per-metal Al table still served a 29-Dec copy.
# Macro: completed closes Wed 30 Dec via TradingView (ICE Brent Feb 2027 BRNG2027 expired at 87.03 from 89.37). CME futures settle 30 Dec via TradingView.
import json
P='market_data.json'; d=json.load(open(P,encoding='utf-8'))
assert d['report_date']=='2026-12-30'; d['report_date']='2026-12-31'
W="https://www.westmetall.com/en/markdaten.php"
BR="https://www.brecorder.com/news/40456031/aluminium-carves-out-fresh-lows-after-middle-east-smelter-returns"
EGA="https://www.thenationalnews.com/business/economy/2026/12/30/ega-restores-al-taweelah-complex-to-full-production-below-budget/"
PMI="https://www.fxstreet.com/news/chinas-nbs-manufacturing-pmi-rises-to-495-in-december-non-manufacturing-pmi-improves-to-50-202612310132"
B={b['name']:b for b in d['benchmark']}
assert B['LME 3-month']['cur']==2560.0
nov_c,nov_m,nov_s,nov_sp,nov_fx=[B[k]['avg'] for k in ('LME Cash settlement','LME 3-month','LME warehouse stock (t)','Cash-to-3M spread','EUR/USD LME fixing')]
pc,pm,ps=2560.0,2560.0,223325
cash,m3,stk=2538.0,2532.0,221975
spr=cash-m3; psp=pc-pm
fx,pfx=1.0607,1.0664
ytd=(m3/3010.5-1)*100; dpct=(m3/pm-1)*100; fxp=(fx/pfx-1)*100
D="Official for Wed 30-Dec-2026"; S="Source: LME via Westmetall."
d['benchmark']=[
 {"name":"LME Cash settlement","cur":cash,"prev":pc,"avg":nov_c,"note":f"{D}, down $22.00 from 29 December. It is ${nov_c-cash:,.2f} below the November average of ${nov_c:,.2f}. {S}"},
 {"name":"LME 3-month","cur":m3,"prev":pm,"avg":nov_m,"note":f"{D}, down $28.00 ({dpct:.2f}%), a new 2026 low below the $2,560 of 29 December. It is {abs(ytd):.2f}% below the first 2026 session. {S}"},
 {"name":"LME warehouse stock (t)","cur":stk,"prev":ps,"avg":nov_s,"note":f"{D}, down 1,350 t on the day and 13,300 t above the 14 December low. The November average was {nov_s:,} t. {S}"},
 {"name":"Cash-to-3M spread","cur":spr,"prev":psp,"avg":nov_sp,"note":f"{D}: cash $6.00 above three-month, a small backwardation, from level on 29 December. The November average was ${nov_sp:,.2f}. {S}"},
 {"name":"EUR/USD LME fixing","cur":fx,"prev":pfx,"avg":nov_fx,"note":f"{D}, down {abs(fxp):.2f}% from 1.0664 on 29 December. The November average was {nov_fx:.4f}. Source: LME fixing via Westmetall."},
]
for b in d['benchmark']: assert len(b['note'])<=240,b['note']
ls=d['lme_series']; assert ls[-1][0]=='29-Dec' and ls[0][0]=='07-Dec' and len(ls)==15
dec_al_prev=[2905.0,2961.0,2910.5,2997.5]+[r[1] for r in ls]   # 1-29 Dec, 19 sessions
d['lme_series']=ls[1:]+[["30-Dec",cash,m3,stk]]
ax=d['chart_price_axis']; sx=d['chart_stock_axis']
assert all(sx[0]<r[3]<sx[1] and ax[0]<r[1]<ax[1] and ax[0]<r[2]<ax[1] for r in d['lme_series'])

CU=(11985.0,12016.5,350525); NI=(14395.0,14575.0,251532); ZN=(3660.0,3624.0,131500); PB=(1884.0,1885.5,219400)
P0={'Copper':(11926.0,11995.0,350750),'Nickel':(14625.0,14790.0,256608),'Zinc':(3696.0,3630.0,137775),'Lead':(1879.0,1883.0,219750),'Aluminium':(pc,pm,ps)}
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
first={'cu':[12292.0,12296.5,12276.5,12106.5],'ni':[16030.0,15650.0,15625.0,15430.0],'zn':[3707.0,3711.0,3525.5,3538.5],'pb':[1843.0,1856.0,1837.5,1860.0]}
prevser={'al':dec_al_prev}
for k,n in (('CU','Copper'),('NI','Nickel'),('ZN','Zinc'),('PB','Lead')):
    assert R[k][-1]==P0[n][0] and len(R[k])==15
    prevser[k.lower()]=first[k.lower()]+R[k]
    R[k]=R[k][1:]+[NEW[n][0]]; assert len(R[k])==15
ms['asof']='2026-12-30'
ms['basis']="Official LME cash settlement, last 15 sessions, 8 to 30 December 2026. Source: LME via Westmetall."
ms['src']=["LME official cash settlements via Westmetall (30 Dec 2026)",W]

mh=d['metals_history']; L=mh['labels']; assert L[-1]=='Dec-26 MTD' and L[-2]=='Nov-26'
det={m['name']:m for m in d['metals_detail']}
navg={'al':nov_c,'cu':det['Copper']['avg'],'ni':det['Nickel']['avg'],'zn':det['Zinc']['avg'],'pb':det['Lead']['avg']}
newc={'al':cash,'cu':CU[0],'ni':NI[0],'zn':ZN[0],'pb':PB[0]}
out={}
for k,v in prevser.items():
    assert len(v)==19,k
    base=navg[k]/(mh[k][-2]/100)
    chk=round(sum(v)/len(v)/base*100,1); assert abs(chk-mh[k][-1])<=0.15,(k,chk,mh[k][-1])
    v2=v+[newc[k]]; old=mh[k][-1]; mh[k][-1]=round(sum(v2)/len(v2)/base*100,1); out[k]=(old,mh[k][-1])
mh['basis']="Monthly average of LME official cash, June 2025 = 100, same basis for all five metals. December covers 1-30 December 2026. Source: LME via Westmetall."
print('MTD',out)

for i in d['inputs']:
    if i['name'].startswith('Copper'):
        assert i['hist'][-1]==['29-Dec',11926.0]
        i['hist']=i['hist'][1:]+[["30-Dec",CU[0]]]; assert [v for _,v in i['hist']]==R['CU']
        i['val']="11,985.00"; i['trend']='up'
        i['src']="LME official cash settlement; value and chart use the same cash basis. As of 30 Dec 2026, LME via Westmetall."

for r in d['macro']:
    n=r['name']
    if n.startswith('Brent'):
        r.update(value="87.03",day="-2.62% on 30 December",day_pct=-2.62,
          note="ICE Brent February 2027 futures expired on 30 December at $87.03, down 2.62% from $89.37. March, which Trading Economics shows, closed at $84.32. As of 30 Dec 2026, ICE via TradingView.")
    elif n.startswith('European gas'):
        r.update(value="63.92",day="-0.15% on 30 December",day_pct=-0.15,
          note="Dutch gas front-month futures closed at EUR 63.92/MWh, from EUR 64.01. Gas prices drive European smelter power costs. As of 30 Dec 2026, ICE via TradingView.")
    elif n.startswith('US dollar'):
        r.update(value="106.98",day="+0.19% on 30 December",day_pct=0.19,
          note="The dollar index closed at 106.98, from 106.77. A stronger dollar makes dollar-priced metal dearer for buyers in other currencies. As of 30 Dec 2026, TradingView.")
    elif n=='EUR/USD':
        r.update(value="1.0607",day=f"{fxp:+.2f}% on 30 December",day_pct=round(fxp,2),
          note="LME euro fixing, down from 1.0664 on 29 December and below the November average of 1.1065. As of 30 Dec 2026, LME via Westmetall.")
    elif n.startswith('US 10-year'):
        r.update(value="5.08",day="+1.2 bp on 30 December",day_pct=0.24,change_bp=1.2,
          note="The yield closed at 5.076%, from 5.064%. High yields raise the cost of financing metal stocks. As of 30 Dec 2026, TradingView.")
    assert len(r['note'])<=240

for p in d['premiums']:
    if p['name'].startswith('European Duty Unpaid'):
        assert p['cur']==195.6; p['prev']=195.6; p['cur']=200.0
        p['src']="December futures, which settle on the month's average of the Fastmarkets Rotterdam premium. The last public spot range was $390-420/t on 13 November. As of 30 Dec 2026, CME via TradingView."
    elif p['name'].startswith('US Midwest (Platts basis)'):
        assert p['cur']==1896.0; p['prev']=1896.0; p['cur']=1940.0
        p['src']="December futures at 88.00 US cents/lb, converted to $/t. The change is against 29 December. As of 30 Dec 2026, CME via TradingView."
for a in d['alumina']:
    if a['name'].startswith('Platts FOB Australia'):
        a['val']=403.62; a['asof']='30-Dec-26'; a['trend']='flat'
        a['src']="December futures, which settle on the month's average Platts price, so they track the LME alumina row closely. As of 30 Dec 2026, CME via TradingView."

for c in d['outlook']['catalysts']:
    if c['event'].startswith('China official manufacturing PMI'):
        c.update(date="Resolved Thu 31-Dec-2026",status="resolved",url=PMI,
          event="China official manufacturing PMI for December was 49.5, from 49.4 in November, in line with forecasts and still below 50.")
for r in d['producer_status']:
    if r['name']=='EGA (Al Taweelah)':
        r.update(status="All 1,262 cells restarted; full production since 28 December",asof="2026-12-30",
          src=["The National - EGA restores Al Taweelah to full production below budget (30 Dec 2026)",EGA],
          update="Full output adds supply and weighs on prices. The last cell restarted on 28 December, ahead of the Q1 2027 target; capex is about $275 million, not $400 million. As of 30 Dec 2026, The National.")
        assert len(r['update'])<=240
for r in d['outlook']['risks']:
    if r['title']=='Gulf smelters returning':
        r.update(risk="EGA restarted all 1,262 Al Taweelah cells by 28 December, ahead of its Q1 2027 target; Qatalum targets full output in Q1 2027. Both add supply. As of 30 Dec 2026, The National.",
                 url=EGA,as_of="2026-12-30",likelihood="High",trend="up")
    if r['title']=='LME squeeze and benchmark trust':
        r.update(risk="After the LME's fourth rule change in a month, cash settled only $6 above three-month on 30 December, from a backwardation above $400/t in November. As of 30 Dec 2026, LME via Westmetall and Reuters.",
                 url=W,as_of="2026-12-30",trend="down")
    assert len(r['risk'])<=240

new=[
 {"theme":"LME","horizon":"Immediate","impact":"Bearish","ts":"2026-12-30","source":"Westmetall","url":W,
  "headline":"LME three-month aluminum settled at $2,532 on 30 December, down $28 to a new 2026 low; cash was $2,538 and stock fell 1,350 t to 221,975 t."},
 {"theme":"Supply","horizon":"0-3 months","impact":"Bearish","ts":"2026-12-30","source":"The National","url":EGA,
  "headline":"EGA said Al Taweelah is back at full production after the last of 1,262 cells restarted on 28 December, ahead of plan and below budget."},
 {"theme":"LME","horizon":"0-3 months","impact":"Bearish","ts":"2026-12-30","source":"Reuters via Business Recorder","url":BR,
  "headline":"Three-month aluminum touched $2,511 on 30 December, its lowest since June 2025, after EGA's restart; SHFE closed 2.2% lower at 17,645 yuan, Reuters said."},
 {"theme":"Macro","horizon":"0-3 months","impact":"Mixed","ts":"2026-12-31","source":"FXStreet","url":PMI,
  "headline":"China's official manufacturing PMI rose to 49.5 in December from 49.4, in line with forecasts and a third month below 50."},
]
urls={n['url'] for n in new}
news=[n for n in d['news'] if n['ts']>='2026-12-24' and n['url'] not in urls and not n['headline'].startswith('Three-month aluminum touched $2,523')]
d['news']=sorted(new+news,key=lambda n:n['ts'],reverse=True)[:14]
assert 10<=len(d['news'])<=14 and all(len(n['headline'])<=180 for n in d['news']),[len(n['headline']) for n in d['news']]

fd=d['feed']
fd.insert(0,{"when":"Thu 31-Dec-2026","impact":"Mixed","text":"China official manufacturing PMI: 49.5 in December, from 49.4 (FXStreet).","url":PMI})
fd.insert(1,{"when":"Wed 30-Dec-2026","impact":"Negative","text":"EGA: Al Taweelah smelter back at full production, ahead of the Q1 2027 target (The National).","url":EGA})
d['feed']=fd[:10]

sw=d['so_what']
sw['line']="LME aluminum fell to a new 2026 low of $2,532 on 30 December as EGA's Al Taweelah smelter returned to full production."
sw['points'][0]="Price: three-month settled at $2,532, down $28 or 1.09%, and cash at $2,538, down $22. Nickel and zinc also fell; copper and lead rose."
sw['points'][1]="Supply: EGA restarted all 1,262 Al Taweelah cells by 28 December, ahead of plan. LME stock fell 1,350 t to 221,975 t; cash was $6 above three-month."
sw['points'][2]="Premiums: the Q1 2027 Japan premium settled at $125/t, against $255 in Q4, and spot fell to $100/t, Platts said. CME US Midwest December futures settled at 88 cents/lb."
sw['points'][3]="Watch: the LME closes early on 31 December and shuts on 1 January. China's December manufacturing PMI was 49.5. JMIC rates the Hormuz threat severe."
assert len(sw['line'].split())<=30 and all(len(p.split())<=45 for p in sw['points'])
d['lme_commentary']="Three-month aluminum settled at $2,532 on 30 December, down 1.09% to a new 2026 low, and cash fell $22 to $2,538, a $6 backwardation. Reuters tied the drop to EGA's full restart at Al Taweelah. Stock fell 1,350 t. Copper and lead rose; nickel and zinc fell."
assert len(d['lme_commentary'].split())<=60
d['caveats'][0]="LME prices and stocks are the official figures for Wed 30 Dec 2026, from Westmetall. The LME closes early on 31 December and is shut on 1 January."
for x in [r['risk'] for r in d['outlook']['risks']]+[r['note'] for r in d['macro']]+d['caveats']:
    assert len(x)<=240,(len(x),x)
srcs={s[1] for s in d['sources']}
for t_,u in (("Reuters via Business Recorder - Aluminium carves out fresh lows after Middle East smelter returns (30 Dec 2026)",BR),
             ("The National - EGA restores Al Taweelah to full production below budget (30 Dec 2026)",EGA),
             ("FXStreet - China NBS manufacturing PMI rises to 49.5 in December (31 Dec 2026)",PMI)):
    if u not in srcs: d['sources'].append([t_,u])
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
ph=json.load(open('price_history.json'))
assert ph['rows'][-1]==['2026-12-29',2560.0,2560.0,223325]
ph['rows'][-1]=['2026-12-29',cash,m3,stk] if False else ['2026-12-30',cash,m3,stk]; ph['updated']='2026-12-31'
json.dump(ph,open('price_history.json','w'),ensure_ascii=False,indent=2)
print("ok")
