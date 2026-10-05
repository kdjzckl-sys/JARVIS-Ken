# STRL segment model, Berkshire round 2, 2026-10-04. All $M except per-share.
# Base year 2026E reconstructs FY26 guidance midpoint (rev $4,075M, GAAP EPS ~$17.5).
R=0.10; G_TERM=0.03; SH=31.1
# ROUND 3 AUDIT FIX: use generally-available net cash ($306.9M GA cash - $283.9M debt = $23M; JV cash $157.6M is partly partners'),
# less max earn-outs ($95M), PLUS est. H2-2026 FCF (~$288M: NI ~$293M + D&A ~$60M - capex ~$65M, NWC flat) which round 2 omitted.
# FACT-CHECK PASS (2026-10-04): H2-26 FCF is now DISCOUNTED (arrives Jul-Dec 2026; mid-point ~0.0-0.25y from the 2026-10 valuation
# date, discounted 0.2y). Capex check: FY26 guide $130-140M minus H1 actual $69.6M = $60-70M for H2, so the ~$65M H2 capex
# assumption IS consistent with the full-year guide (defended, not changed).
H2_26_FCF=288.0
def net_cash(): return 23.0-95.0+H2_26_FCF/(1+R)**0.2
TAX=0.245; K_COVER=0.96   # backlog / next-year revenue (6/30/26: $4.33B vs ~NTM $4.5B)
AR_PCT=0.131              # (AR + contract assets - AP) / annualized revenue, Q2-26: (770.7+156.3-316.0)/(4*1168.2)
CL_PCT=0.181              # contract liabilities / TTM bookings: 802.6 / ~4,440
def run(legacy_g, cec_g, trans_g, build_g, einfra_m, cec_m=None, years=(2027,2028,2029,2030), verbose=False, trans_m=0.15, build_m=0.09, cl_path=None):
    # cl_path: optional explicit contract-liabilities/revenue path for 2027-2030 (held flat after). Overrides the bookings-tied CL
    # model to force a realistic float unwind. History (XBRL, YE): 2019 5.2%, 2020 8.0%, 2021 7.5%, 2022 13.5%, 2023 22.5%,
    # 2024 24.0%, 2025 26.2%; Q2-26 23.3% of TTM revenue.
    # 2026E base
    leg, cec, tr, bd = 2194.0, 916.0, 585.0, 380.0
    rev_prev=4075.0
    # NWC at 2026E end: assume bookings = rev + K*(rev27-rev26) computed after first step
    out=[]; fcfs=[]
    revs=[rev_prev]; segs=[(leg,cec,tr,bd)]
    for i,y in enumerate(years):
        leg*=1+legacy_g[i]; cec*=1+cec_g[i]; tr*=1+trans_g[i]; bd*=1+build_g[i]
        segs.append((leg,cec,tr,bd)); revs.append(leg+cec+tr+bd)
    # extend 2031-2035 fade growth from last to 3%
    g_last=revs[-1]/revs[-2]-1
    for j in range(1,6):
        g=g_last+(G_TERM-g_last)*j/5; revs.append(revs[-1]*(1+g))
    revs.append(revs[-1]*(1+G_TERM))  # 2036 for bookings calc
    nwc_prev=None; pv=0; rows=[]
    for t in range(1,len(revs)-1):
        rev=revs[t]
        if t<len(segs):
            leg,cec,tr,bd=segs[t]
            m=einfra_m[t-1] if isinstance(einfra_m,(list,tuple)) else einfra_m
            ein=leg+cec
            seg_oi=ein*m + tr*trans_m + bd*build_m
            oi_m=seg_oi/rev
        else:
            seg_oi=rev*oi_m
        corp=53.0*(rev/4075)**0.5   # corporate G&A incl SBC (amortization already inside segment OI)
        oi=seg_oi-corp
        nci=0.0098*rev
        ni=oi*(1-TAX)-nci
        eps=ni/SH
        bookings=rev+K_COVER*(revs[t+1]-rev)
        if cl_path is not None:
            clp=cl_path[min(t-1,len(cl_path)-1)]
            nwc=AR_PCT*rev-clp*rev
        else:
            nwc=AR_PCT*rev-CL_PCT*bookings
        if nwc_prev is None:
            b26=revs[0]+K_COVER*(rev-revs[0]); nwc_prev=AR_PCT*revs[0]-CL_PCT*b26
        dnwc=nwc-nwc_prev; nwc_prev=nwc
        capex=0.033*rev; da=0.018*rev+40.0
        fcf=ni+da-capex-dnwc
        rows.append((2026+t,rev,oi/rev,eps,bookings/rev,dnwc,fcf))
        pv+=fcf/(1+R)**(t-0.25)   # valuation date ~2026-10; mid-year-ish
    # FACT-CHECK PASS: terminal value now discounted from YEAR-END 2035 (9.25y from the 2026-10 valuation date), not mid-2035 (8.75y).
    tv=fcf*(1+G_TERM)/(R-G_TERM)/(1+R)**(len(revs)-2+0.25)
    val=(pv+tv+net_cash())/SH
    if verbose:
        for r_ in rows[:6]: print(f"  {r_[0]} rev {r_[1]:7.0f} opm {r_[2]*100:5.1f}% EPS {r_[3]:6.2f} B:B {r_[4]:4.2f} dNWC {r_[5]:7.0f} FCF {r_[6]:6.0f}")
        print(f"  PV explicit+fade {pv:.0f}  TV {tv:.0f}  value/share {val:.0f}  (TV share {tv/(pv+tv)*100:.0f}%)")
    return val, rows
S={
 'Bull: supercycle (rev CAGR ~19%, E-Infra 26%)':dict(legacy_g=[.25,.20,.15,.10],cec_g=[.35,.25,.20,.12],trans_g=[-.05,0,.02,.03],build_g=[.03,.05,.05,.04],einfra_m=[.245,.255,.26,.26]),
 'Base: 2027 = consensus ($4.92B), then fade (rev CAGR ~13%, E-Infra 23.5%->22%)':dict(legacy_g=[.22,.12,.08,.06],cec_g=[.35,.15,.10,.06],trans_g=[-.05,0,.02,.03],build_g=[.03,.04,.04,.03],einfra_m=[.235,.23,.225,.22]),
 'Bear: growth stalls, revisions normalize (flat rev, E-Infra 18%; CL/rev drifts to 15%)':dict(cl_path=[.19,.17,.15,.15],legacy_g=[.02,-.05,-.03,.02],cec_g=[.10,0,0,.02],trans_g=[-.08,0,.02,.03],build_g=[0,.02,.03,.03],einfra_m=[.21,.19,.18,.18]),
 'Severe bear: capex bust (rev -30%, E-Infra 15%; CL/rev unwinds to 2020-21 ~8%)':dict(cl_path=[.16,.10,.08,.08],legacy_g=[.0,-.30,-.20,.05],cec_g=[.05,-.25,-.15,.05],trans_g=[-.05,.03,.03,.03],build_g=[0,.02,.03,.03],einfra_m=[.20,.16,.15,.15]),
}
res={}
for k,v in S.items():
    print(k); val,rows=run(**v,verbose=True); res[k]=val
w=[0.20,0.40,0.25,0.15]
print("prob-weighted (20/40/25/15):", round(sum(a*b for a,b in zip(res.values(),w))))
print("prob-weighted round-3 weights (20/45/25/10):", round(sum(a*b for a,b in zip(res.values(),[0.20,0.45,0.25,0.10]))))
# Sensitivity grid: value/share vs steady-state E-Infra margin and 2026-30 revenue CAGR (all segments scaled)
print("\nGRID value/share: rows = E-Infra op margin (2028+), cols = 2026-30 revenue CAGR")
cagrs=[-0.10,-0.05,0.0,0.05,0.10,0.15,0.20,0.25]
print("margin | "+" ".join(f"{c*100:+5.0f}%" for c in cagrs))
for m in [0.15,0.18,0.20,0.22,0.24,0.26,0.28]:
    line=[]
    for c in cagrs:
        g=[c]*4
        mpath=[(0.235+m)/2,m,m,m]
        val,_=run(legacy_g=g,cec_g=g,trans_g=g,build_g=g,einfra_m=mpath)
        line.append(val)
    print(f" {m*100:4.0f}% | "+" ".join(f"{v:6.0f}" for v in line))

# market-implied discount rate for base case
print()
for r in [0.07,0.075,0.08,0.085,0.09,0.10,0.11,0.12,0.13,0.14]:
    R=r
    import types
    vals={}
    for k,v in S.items():
        globals()['R']=r
        vals[k]=run(**v)[0]
    print(f"WACC {r*100:.1f}%: "+" | ".join(f"{k.split(':')[0]} {v:.0f}" for k,v in vals.items()))
globals()['R']=0.10
# exit-multiple cross-check on 2028 EPS
for k,v in S.items():
    rows=run(**v)[1]; e28=rows[1][3]
    print(f"{k.split(':')[0]}: 2028 GAAP EPS {e28:.2f} -> x12 {e28*12/1.1**1.25:.0f} x15 {e28*15/1.1**1.25:.0f} x20 {e28*20/1.1**1.25:.0f} x25 {e28*25/1.1**1.25:.0f} (PV)")

# FACT-CHECK PASS: reproducible hurdle table (round-3/5 weights 20/45/25/10)
print("\nHURDLE TABLE (weights 20/45/25/10)")
for r in [0.10,0.12,0.14]:
    globals()['R']=r
    v=[run(**x)[0] for x in S.values()]
    pw=sum(a*b for a,b in zip(v,[0.20,0.45,0.25,0.10]))
    print(f"  {r*100:.0f}%: bull {v[0]:.0f} base {v[1]:.0f} bear {v[2]:.0f} severe {v[3]:.0f} | prob-wtd {pw:.0f}")
for target in (300,250):
    lo,hi=0.06,0.20
    for _ in range(40):
        mid=(lo+hi)/2; globals()['R']=mid
        if run(**S[list(S)[1]])[0]>target: lo=mid
        else: hi=mid
    print(f"  base case = ${target} at hurdle {mid*100:.1f}%")
globals()['R']=0.10
