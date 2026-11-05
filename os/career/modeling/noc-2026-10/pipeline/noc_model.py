from datetime import date
B=dict(rev0=41954, g=[.0488,.06,.07,.055,.045], m=[.107,.109,.111,.113,.114],
       da=[.035,.035,.036,.036,.037], cx=[.042,.045,.045,.042,.04], sbc=[.0028]*5, wc=[.05]*5,
       t=[.125,.15,.16,.17,.175], px=550.30, sh=142.4, debt=15197, cash=3744,
       rf=.0495, erp=.0441, beta=1.0, kd=.0605, tm=.21, tg=.025, mult=14.5)
stub=(date(2026,12,31)-date(2026,11,3)).days/365
def run(**o):
    p={**B,**o}
    ke=p['rf']+p['beta']*p['erp']; E=p['px']*p['sh']; we=E/(E+p['debt'])
    wacc=p.get('wacc_override') or we*ke+(1-we)*p['kd']*(1-p['tm'])
    rev=p['rev0']; pv=0
    for i in range(5):
        r=rev*(1+p['g'][i]+p.get('dg',0)); ebit=r*(p['m'][i]+p.get('dm',0))
        ufcf=ebit*(1-p['t'][i])+r*p['da'][i]-r*p['cx'][i]-r*p['sbc'][i]-(r-rev)*p['wc'][i]
        ebitda=ebit+r*p['da'][i]
        pv+=ufcf*(stub if i==0 else 1)/(1+wacc)**(stub/2 if i==0 else stub+i-.5); rev=r
    n=stub+4; tg=p['tg']
    tvp=ufcf*(1+tg)/(wacc-tg); tvx=ebitda*p['mult']
    eq=lambda tv:(pv+tv/(1+wacc)**n-p['debt']+p['cash'])/p['sh']
    return dict(wacc=wacc,ke=ke,vp=eq(tvp),vx=eq(tvx),impl_g=(tvx*wacc-ufcf)/(tvx+ufcf),impl_x=tvp/ebitda,
                tvpct_p=(tvp/(1+wacc)**n)/(pv+tvp/(1+wacc)**n),tvpct_x=(tvx/(1+wacc)**n)/(pv+tvx/(1+wacc)**n),pv=pv)
def solve(key,target,lo,hi,field='vp'):
    for _ in range(80):
        mid=(lo+hi)/2; v=run(**{key:mid})[field]
        lo,hi=(mid,hi) if v<target else (lo,mid)
    return (lo+hi)/2
if __name__=='__main__':
    for lbl,kw in (('as filed (kd 5.65%)',dict(kd=.0565)),('sourced (kd 6.05%)',{})):
        r=run(**kw); print(f"{lbl}: WACC {r['wacc']:.4%} Ke {r['ke']:.4%} perp ${r['vp']:.2f} ({r['vp']/550.3-1:+.1%}) exit ${r['vx']:.2f} ({r['vx']/550.3-1:+.1%}) impl_g {r['impl_g']:.2%} impl_x {r['impl_x']:.2f}x TV% {r['tvpct_p']:.1%}/{r['tvpct_x']:.1%}")
    px=550.30
    print("Perpetuity breakevens to $550.30, one at a time:")
    print(f"  perpetual growth  {solve('tg',px,0,.06):.2%}")
    b=solve('beta',px,0.05,1.0); print(f"  beta              {b:.3f}  (WACC {run(beta=b)['wacc']:.2%})")
    print(f"  EBIT margin +pts  {solve('dm',px,0,.06):.2%} each year")
    print(f"  revenue growth +pts {solve('dg',px,0,.08):.2%} each year")
    print(f"Exit method breakeven multiple to $550.30: {solve('mult',px,5,20,'vx'):.2f}x")
    for m in (12.5,13.5,14.5,15.5): r=run(mult=m); print(f"  exit {m}x -> ${r['vx']:.0f} ({r['vx']/px-1:+.1%}), implied g {r['impl_g']:.2%}")
