# LUMN levered-stub model, Berkshire, 2026-10-05. All $M except per-share. Deterministic; run with `python lumn_model.py`.
# Method: flow-to-equity. Each scenario projects 2027-2030 all-in cash flow to equity (after interest, special-item cash,
# PCF build capex and SBC), applies it to debt paydown, then values equity at end-2030 as
#   exit EV/EBITDA multiple x CASH EBITDA(2030) - net debt(2030) - after-tax pension/OPEB deficit,
# discounted at the equity hurdle (10/12/14%). Same hurdle framework as strl/iesc/tpl models (prob-weighted, 10%+ MoS, tiers).
#
# PRIMARY INPUTS (cited):
#  - Price $5.75 = 2026-10-02 close (Yahoo chart API, scraped). Shares 1,031.4M (Yahoo; DEF 14A shows 1,029.9M at 2026-03-11).
#  - Debt principal $13,350M at 2026-06-30 (10-Q Q2-26 Note 5 maturity table). Cash $1,876M (10-Q) less $487M Alkira paid 2026-07-01.
#  - Maturities: 2026 H2 $46M, 2027 $23M, 2028 $209M, 2029 $675M, 2030 $144M, 2031+ $12,253M (10-Q Q2-26).
#  - FY26 guide (8-K 2026-08-04 Ex.99.1): adj EBITDA ex-SI $3.1-3.3B; FCF ex-SI $1.9-2.1B INCLUDING $729M of AT&T sale proceeds
#    classified as operating cash (deck p.17 fn4) and a $400M tax refund; capex ex-SI $3.2-3.4B; net cash interest $650-750M.
#  - H1-26 actuals (Ex.99.1): adj EBITDA ex-SI $1,651M; FCF ex-SI $1,083M; special-item cash $634M (incl. $206M M&S capex, $99M RDOF).
#  - PCF: ~$13B contract value, ~90% cash upfront, revenue recognized as fiber is lit (Q4-25 call, scraped); Q2-26 PCF revenue $91M
#    (deck p.13, incl. a $36M one-time California milestone), PCF cash $476M, PCF capex ~$300M (Q2-26 call, scraped); ~$1B PCF
#    capex in 2026 (Q4-25 call, scraped); mgmt PCF revenue marker $400-500M by YE2028, $500-600M by 2030 (aggregator, unverified).
#  - Pension unfunded $559M + OPEB unfunded $1,698M + non-qualified $29M at YE25 (FY25 10-K Note 11). Federal NOLs $982M (10-K).
PRICE=5.75; SH=1031.4; TAX=0.21
DEBT0=13350.0; CASH0=1876.0-487.0
# H2-2026 bridge: FCF ex-SI guide mid $2,000M - H1 $1,083M = $917M; less est. H2 special-item cash ~$450M (judgment: H1 ran $634M,
# M&S program runs through 2027) = ~$467M reported H2 FCF, which accrues to equity via lower net debt at YE26.
H2_FCF=2000.0-1083.0-450.0
PENS_DEBTLIKE=(559+1698+29)*(1-TAX)   # after-tax deficit, treated as debt-like; its cash cost is therefore EXCLUDED from FCF below
# ROUND 2: accrued-but-unpaid income tax on the FTTH sale. 'Income and other taxes' current liability rose $279M (YE25) -> $587M (Q1)
# -> $755M (Q2) while H1 tax expense was $323M with a -$484M deferred benefit (current expense ~$807M) and the $400M refund was
# RECEIVED in Q2 (10-Q). The FY26 FCF guide 'excludes the taxes related to the Mass Markets FTTH divestiture' (Ex.99.1 fn2).
# Treat the +$476M liability build as debt-like (estimate; timing of payment undisclosed).
TAX_DEBTLIKE=755.0-279.0
R=0.10
# Core capex logic (estimate): FY25 capex $4,367M less ~$1B FTTH, ~$1B PCF, ~$0.25B special-item capex = ~$2.1B core;
# FY26 guide ex-SI $3.2-3.4B less ~$1B PCF = ~$2.3B core. Base drifts to $2.1B by 2030 (~20% capital intensity).
# 2026E revenue base (my build from Q1/Q2-26 actuals; consensus FY26 $11.12B per Yahoo/stockanalysis, scraped):
STRAT_OTHER26=4650.0; DIGITAL26=160.0; PCF_REV26=320.0; LEGACY26=4550.0; MASS26=1360.0  # MASS = H2-26 run-rate (FTTH gone)
EBITDA26=3200.0

def run(g_strat, g_dig, pcf_rev, g_leg, g_mass, margin, core_capex, pcf_cash, pcf_capex, si_cash, mult,
        rate_add=(0,0,0,0), taxes=(25,50,100,150), sbc=70.0, verbose=False, noncash_share=0.85, residual=0.0, pens_cash=160.0, basis='cash'):
    s,d,l,m=STRAT_OTHER26,DIGITAL26,LEGACY26,MASS26
    net_debt=DEBT0-CASH0-H2_FCF          # YE2026 est.
    pv=H2_FCF*0  # H2 FCF already netted into YE26 net debt (arrives within ~0.25y of valuation date; discount effect immaterial)
    rows=[]
    for i,y in enumerate((2027,2028,2029,2030)):
        s*=1+g_strat[i]; d*=1+g_dig[i]; l*=1+g_leg[i]; m*=1+g_mass[i]
        p=pcf_rev[i]
        rev=s+d+p+l+m; bus=s+d+p+l
        ebitda=rev*margin[i]
        noncash=p*noncash_share                    # PCF revenue amortized from upfront cash already received -> not cash
        cash_ebitda=ebitda-noncash
        # net cash interest: 5.4% gross-less-capitalized on debt, minus 3.5% on ~$1.0B operating cash; severe adds refi spread
        interest=(0.054+rate_add[i])*(net_debt+1000.0)-0.035*1000.0
        # ROUND 3 AUDIT FIX: OPEB/pension cash (~$181M/yr company-paid OPEB per 10-K 'current portion of unfunded status', net of
        # small tax shield) was omitted from FCFE while the exit deficit was also shrunk 15% -> double-favorable. Now paid in FCFE.
        fcfe=cash_ebitda+pcf_cash[i]-core_capex[i]-pcf_capex[i]-si_cash[i]-interest-taxes[i]-sbc-pens_cash
        net_debt-=fcfe
        lev=net_debt/ebitda
        rows.append((y,rev,bus,ebitda,ebitda/rev,cash_ebitda,interest,fcfe,net_debt,lev))
        # ROUND-1 FIX: no distributions to equity; every dollar of FCFE (positive or negative) already moves exit net debt,
        # so it must NOT also be discounted as a separate equity cash flow (that double-counted it).
    ev_exit=mult*(rows[-1][5] if basis=='cash' else rows[-1][3])   # ROUND 3: basis='reported' = Street convention (PCF amortization capitalized)
    # Exit deficit: payments ~$180M/yr vs ~5% interest accretion on ~$2.29B -> deficit ~0.89x today's by 2030 (ROUND 3 audit).
    eq_exit=ev_exit-net_debt-PENS_DEBTLIKE*0.89-TAX_DEBTLIKE  # FTTH-sale tax still owed (or already paid from cash = same thing)
    # ROUND 3 AUDIT: limited liability + long-dated maturities (only $1.1B due pre-2031) mean underwater equity keeps option value
    # (LUMN itself traded ~$1 in 2023 pre-TSA). 'residual' = per-share option value at 2030 when exit equity <= 0.
    tv=max(eq_exit,residual*SH)/(1+R)**4.25
    val=tv/SH
    if verbose:
        for r_ in rows: print(f"  {r_[0]} rev {r_[1]:6.0f} bus {r_[2]:6.0f} EBITDA {r_[3]:5.0f} ({r_[4]*100:4.1f}%) cashEBITDA {r_[5]:5.0f} int {r_[6]:4.0f} FCFE {r_[7]:5.0f} netdebt {r_[8]:6.0f} lev {r_[9]:.2f}x")
        print(f"  exit {mult}x cash EBITDA = EV {ev_exit:.0f}; equity {eq_exit:.0f}; PV equity {tv:.0f}; value/share ${val:.2f}")
    return val, rows

S={
 'Bull: digital pivot works, legacy decay slows, re-rates toward infrastructure (8.0x)':dict(
   g_strat=[.09,.09,.08,.08], g_dig=[.60,.50,.40,.30], pcf_rev=[380,470,540,600], g_leg=[-.11,-.10,-.09,-.08], g_mass=[-.15,-.15,-.15,-.15],
   margin=[.305,.325,.345,.36], core_capex=[2200,2100,2000,1950], pcf_cash=[1500,600,200,100], pcf_capex=[900,400,100,0],
   si_cash=[400,120,40,40], mult=8.0),
 'Base: mgmt-lite (business flat 2028, margin 33.5% by 2030 vs mgmt mid-30s), stays a telecom multiple (6.25x)':dict(
   g_strat=[.06,.06,.06,.05], g_dig=[.40,.35,.30,.25], pcf_rev=[350,450,500,550], g_leg=[-.13,-.12,-.11,-.10], g_mass=[-.15,-.15,-.15,-.15],
   margin=[.30,.315,.325,.335], core_capex=[2250,2200,2150,2100], pcf_cash=[700,300,50,50], pcf_capex=[500,200,0,0],
   si_cash=[450,150,50,50], mult=6.25),
 'Bear: legacy -15%/yr outruns strategic +3%, savings reinvested, margin stuck ~28.5% (5.25x)':dict(
   g_strat=[.03,.03,.03,.03], g_dig=[.25,.20,.15,.10], pcf_rev=[330,420,470,500], g_leg=[-.15,-.15,-.15,-.15], g_mass=[-.18,-.18,-.18,-.18],
   margin=[.285,.285,.285,.285], core_capex=[2400,2400,2400,2400], pcf_cash=[500,200,0,0], pcf_capex=[450,200,0,0],
   si_cash=[550,300,100,50], mult=5.25, residual=0.75),
 'Severe: FTR/WIN path, strategic stalls, margin erodes, refi +150bp (4.5x)':dict(
   g_strat=[0,0,-.02,-.02], g_dig=[.15,.10,.05,.05], pcf_rev=[320,400,450,480], g_leg=[-.17,-.17,-.16,-.15], g_mass=[-.20,-.20,-.20,-.20],
   margin=[.27,.26,.25,.25], core_capex=[2400,2400,2400,2400], pcf_cash=[400,100,0,0], pcf_capex=[450,150,0,0],
   si_cash=[600,350,150,100], mult=4.5, rate_add=(0,.005,.01,.015), residual=0.20),
}
def dcf(scn, wacc, g_term, fade_years=5, maint_pct=None):
    # ROUND 3: unlevered DCF cross-check. Unlevered FCF = cash EBITDA + PCF cash - all capex - SI cash - taxes - SBC - pension cash.
    # 2027-30 from the scenario; 2031-35 hold 2030 margin, revenue grows at g_term, capex at 2030 share of revenue; Gordon TV.
    rows=run(**scn)[1]; x=dict(scn)
    ufcf=[]
    for i,r_ in enumerate(rows):
        u=r_[5]+x['pcf_cash'][i]-x['core_capex'][i]-x['pcf_capex'][i]-x['si_cash'][i]-(25,50,100,150)[i]-70-160
        ufcf.append(u)
    rev,ce=rows[-1][1],rows[-1][5]; capx=x['core_capex'][-1]/rev if maint_pct is None else maint_pct  # maint_pct: steady-state capex/revenue in fade years
    for j in range(fade_years):
        rev*=1+g_term; ce=rev*(rows[-1][5]/rows[-1][1]); ufcf.append(ce-capx*rev-150-70-160)
    pv=sum(u/(1+wacc)**(k+0.75) for k,u in enumerate(ufcf))
    tv=ufcf[-1]*(1+g_term)/(wacc-g_term)/(1+wacc)**(len(ufcf)-0.25)
    ev=pv+tv; nd=DEBT0-CASH0-H2_FCF
    return ev, ev-nd-PENS_DEBTLIKE-TAX_DEBTLIKE, ufcf


def sotp(l3_mult, rem_mult=4.5, basis='reported', l3_pcf_noncash=300.0):
    # ROUND 10: Level 3 sale sum-of-the-parts (10-Q Q2-26 'Summarized financial information', Level 3 Parent, LLC, pre-eliminations).
    # L3 EBITDA proxy = revenue - COS - SG&A - affiliate opex: Q2 1,699-690-276-309 = 424; H1 3,372-1,400-575-591 = 806 -> ~1,650/yr.
    # L3 debt 10,055 (LT 10,001 + current 54); cash 1,061; note receivable from Lumen affiliates 1,468; noncurrent deferred revenue 7,349
    # (the PCF obligations live at L3). RemainCo EBITDA = 3,200 guide - 1,650. RemainCo debt = 13,350 - 10,055.
    l3_e=1650.0-(l3_pcf_noncash if basis=='cash' else 0.0)
    l3_eq=l3_mult*l3_e-10055.0+1061.0+1468.0-0.01*7000   # ~1% change-of-control premium on ~$7B of L3 notes
    rem_e=3200.0-1650.0
    rem_cash=1876.0-1061.0-487.0                          # Alkira $487M paid 7/1 (by a Level 3 sub, conservatively charged to RemainCo)
    rem_eq=rem_mult*rem_e-(13350.0-10055.0)+rem_cash-1468.0-PENS_DEBTLIKE-TAX_DEBTLIKE
    return l3_eq, rem_eq, (max(l3_eq,0)+max(rem_eq,0))/SH

W=[0.15,0.45,0.25,0.15]   # levered-telecom base rates (FTR/WIN bankruptcies, CNSL near-misses) justify a fat left tail

def hurdle_table():
    global R
    out={}
    for r in (0.10,0.12,0.14):
        R=r; v=[run(**x)[0] for x in S.values()]
        out[r]=(v,sum(a*b for a,b in zip(v,W)))
    R=0.10
    return out

if __name__=='__main__':
    print(f"Price ${PRICE}  shares {SH}M  mkt cap ${PRICE*SH:,.0f}M")
    nd_pf=DEBT0-CASH0
    print(f"Pro forma net debt 6/30/26 (post-Alkira) ${nd_pf:,.0f}M; EV ${PRICE*SH+nd_pf:,.0f}M; EV/2026E EBITDA {(PRICE*SH+nd_pf)/EBITDA26:.2f}x;"
          f" incl. after-tax pension/OPEB {(PRICE*SH+nd_pf+PENS_DEBTLIKE)/EBITDA26:.2f}x; net debt/EBITDA {nd_pf/EBITDA26:.2f}x")
    print(f"Debt-like: after-tax pension/OPEB ${PENS_DEBTLIKE:,.0f}M + accrued FTTH sale tax ${TAX_DEBTLIKE:,.0f}M (est.)")
    print(f"Covenant cushion: 5.25x max net leverage -> EBITDA could fall to ${nd_pf/5.25:,.0f}M ({(nd_pf/5.25/EBITDA26-1)*100:.0f}%) at today's net debt; "
          f"gross interest est ~$930M -> 2.0x coverage floor needs EBITDA >= $1,860M")
    print(f"YE26 est net debt ${DEBT0-CASH0-H2_FCF:,.0f}M -> {(DEBT0-CASH0-H2_FCF)/EBITDA26:.2f}x 2026E EBITDA")
    # FY26 FCF quality decomposition (guide midpoints). ROUND 2: PCF cash is now BACK-SOLVED from the guide instead of assumed:
    # FCF = EBITDA - capex - net cash interest + tax refund + AT&T-in-CFO + (PCF cash - PCF revenue recognized) + other WC.
    eb,cx,it,rf,att,pcfrev,pcfcx,si=3200,3300,700,400,729,320,1000,1100
    pcf_cash=2000-(eb-cx-it+rf+att)+pcfrev     # assumes other working capital/pension net ~0 (Q1 had a $101M pension contribution)
    # FACT-CHECK (round 6): corroborated by the Feb-26 primary OCF guide $4.4-4.8B (Q4-25 Ex.99.1): 4.6 = 3.2 - 0.7 + 0.4 + ~1.7 WC/deferred
    # revenue inflow (pre-AT&T reclass) -> ~1.7 + 0.32 PCF revenue = ~$2.0B PCF cash. Two independent primary schedules agree.
    rec=2000-att-rf-(pcf_cash-pcfcx)
    print()
    print("FY26 FCF ex-SI guide mid $2,000M decomposed (back-solve):")
    print(f"  implied PCF cash ~{pcf_cash:,.0f} (vs ~{pcfcx:,} PCF capex) | AT&T-in-CFO {att} | tax refund {rf} (received Q2-26 per 10-Q)")
    print(f"  cross-check vs Feb OCF guide mid $4,600M: implied WC/deferred inflow {4600-(eb-it+rf):,} -> PCF cash ~{4600-(eb-it+rf)+pcfrev:,}")
    print(f"  recurring FCF ex-SI, ex-PCF, ex-one-offs ~ {rec:,.0f}; after special-item cash (~{si:,} FY est.) ~ {rec-si:,.0f}")
    print(f"  Q2-26 check: FCF ex-SI 327 - refund 400 - PCF cash 476 + PCF capex 300 = {327-400-476+300}; after SI cash 258 = {327-400-476+300-258}")
    res={}
    print()
    for k,v in S.items():
        print(k); val,rows=run(**v,verbose=True); res[k]=val
    print("\nprob-weighted @10% (15/45/25/15):", round(sum(a*b for a,b in zip(res.values(),W)),2))
    print("\nHURDLE TABLE (weights 15/45/25/15)")
    ht=hurdle_table()
    for r,(v,pw) in ht.items():
        print(f"  {r*100:.0f}%: bull {v[0]:.2f} base {v[1]:.2f} bear {v[2]:.2f} severe {v[3]:.2f} | prob-wtd {pw:.2f}")
    # ROUND 8: final tiers anchor on the credit-implied 14% hurdle (Lumen-guaranteed Qwest 2051/52 notes yield ~11.2% at $15.20/$15.60).
    pw14=ht[0.14][1]; base14=ht[0.14][0][1]
    print(f"  TIERS (R8): starter <= $2.50 (~prob-wtd @14% ${pw14:.2f}); full <= $2.25 (~base @14% ${base14:.2f}, ~12% below prob-wtd @14%)")
    # hurdle at which base = price / tiers
    for target in (PRICE,4.50,4.00,3.50):
        lo,hi=0.03,0.40
        for _ in range(50):
            mid=(lo+hi)/2; R=mid
            if run(**S[list(S)[1]])[0]>target: lo=mid
            else: hi=mid
        print(f"  base case = ${target:.2f} at hurdle {mid*100:.1f}%")
    R=0.10
    print()
    print("STREET-CONVENTION CHECK: same scenarios, exit multiple on REPORTED EBITDA (PCF amortization capitalized)")
    for r in (0.10,0.12):
        R=r; v=[run(**x,basis='reported')[0] for x in S.values()]
        print(f"  {r*100:.0f}%: bull {v[0]:.2f} base {v[1]:.2f} bear {v[2]:.2f} severe {v[3]:.2f} | prob-wtd {sum(a*b for a,b in zip(v,W)):.2f}")
    R=0.10
    print("WEIGHT SENSITIVITY @10% (cash basis): 20/45/25/10 ->", round(sum(a*b for a,b in zip([run(**x)[0] for x in S.values()],[.2,.45,.25,.1])),2),
          "| 10/45/25/20 ->", round(sum(a*b for a,b in zip([run(**x)[0] for x in S.values()],[.1,.45,.25,.2])),2))
    # ROUND 7: PCF cash-timing sensitivity. CFO (GS Communacopia 2026-09-10, scraped): "90% of the contract value of the cash is
    # received in the first three years"; "cash contribution is roughly 30%". Vintages: ~$8.5B signed 2024, ~$2B 2025, $2.5B Q4-25.
    # Gross cash still to come could be ~$4-6B over H2-26..2028, but it arrives WITH build capex; a ~30% lifetime cash contribution on
    # ~$13B (~$3.9B) is roughly already banked (est. ~$5.9B received vs ~$1.9B PCF capex to date). Base assumes +$0.3B net 2027-30.
    print("PCF FRONT-LOADED SENSITIVITY (base, @10%): gross cash 1.8/1.2/0.3/0.1B vs capex 1.0/0.9/0.3/0B (net +$1.2B vs base +$0.3B)")
    x=dict(S[list(S)[1]]); x['pcf_cash']=[1800,1200,300,100]; x['pcf_capex']=[1000,900,300,0]
    v_fl=run(**x)[0]; print(f"  base value ${v_fl:.2f} vs ${run(**S[list(S)[1]])[0]:.2f}; prob-wtd with this base: ${sum(a*b for a,b in zip([run(**S[list(S)[0]])[0],v_fl,run(**S[list(S)[2]])[0],run(**S[list(S)[3]])[0]],W)):.2f}")
    # ROUND 7b: downside tail. If the CFO's ~30% lifetime cash contribution (~$3.9B on ~$13B) is mostly banked by YE26 (est. ~$4.0B
    # net through H1-26 because cash leads capex), remaining PCF capex can EXCEED remaining PCF cash in 2027-28.
    x=dict(S[list(S)[1]]); x['pcf_cash']=[800,400,100,50]; x['pcf_capex']=[1000,600,200,50]
    v_lag=run(**x)[0]
    print(f"PCF CAPEX-CATCH-UP SENSITIVITY (base @10%, net -$0.5B 2027-30): base ${v_lag:.2f}; prob-wtd ${sum(a*b for a,b in zip([run(**S[list(S)[0]])[0],v_lag,run(**S[list(S)[2]])[0],run(**S[list(S)[3]])[0]],W)):.2f}")
    print()
    print("SOTP: LEVEL 3 SALE (undiscounted, before sale taxes/fees; RemainCo at 4.5x)")
    for bas in ('reported','cash'):
        for m_ in (7.0,8.0,9.0,10.0):
            a,b_,ps=sotp(m_,basis=bas)
            print(f"  L3 @ {m_:4.1f}x {bas:8s} EBITDA: L3 equity {a:6.0f} + RemainCo equity {b_:6.0f} -> ${ps:.2f}/sh")
    print()
    print("DCF CROSS-CHECK (unlevered; EV vs YE26 net debt ~$11.5B + debt-like ~$2.3B)")
    for k,g in zip(list(S),(0.015,0.0,-0.02,-0.03)):
        for w in (0.08,0.09):
            ev,eq,u=dcf(S[k],w,g)
            print(f"  {k.split(':')[0]:7s} WACC {w*100:.0f}% g {g*100:+.1f}%: UFCF 2027 {u[0]:6.0f} 2030 {u[3]:6.0f} 2035 {u[-1]:6.0f} | EV {ev:7.0f} ({ev/run(**S[k])[1][0][3]:.1f}x 2027 EBITDA) | equity {eq:7.0f} = ${max(eq,0)/SH:.2f}/sh")
    print("  Generous variant: fade-year capex drops to MAINTENANCE 14% / 12% of revenue (no growth capex):")
    for k,g in zip(list(S)[:2],(0.015,0.0)):
        for mp in (0.14,0.12):
            ev,eq,u=dcf(S[k],0.08,g,maint_pct=mp)
            print(f"  {k.split(':')[0]:7s} WACC 8% g {g*100:+.1f}% maint {mp*100:.0f}%: UFCF 2035 {u[-1]:6.0f} | EV {ev:7.0f} | equity {eq:7.0f} = ${max(eq,0)/SH:.2f}/sh")
    # Re-rating math: equity value per share today at EV/EBITDA multiples on 2027E EBITDA (base), net debt YE26
    print("\nRE-RATE MATH (base 2027E EBITDA, YE26 net debt, after-tax pension/OPEB and FTTH tax deducted; undiscounted, 'if the market paid X today')")
    e27=S[list(S)[1]]; rows=run(**e27)[1]; eb27=rows[0][3]; ce27=rows[0][5]; nd=DEBT0-CASH0-H2_FCF
    for mlt in (4.5,5.0,5.5,6.0,6.5,7.0,8.0,9.0,10.0):
        print(f"  {mlt:4.1f}x reported EBITDA {eb27:.0f}: ${(mlt*eb27-nd-PENS_DEBTLIKE-TAX_DEBTLIKE)/SH:5.2f}/sh | on cash EBITDA {ce27:.0f}: ${(mlt*ce27-nd-PENS_DEBTLIKE-TAX_DEBTLIKE)/SH:5.2f}/sh")
    print(f"  one EV/EBITDA turn = ${eb27/SH:.2f}/share = {eb27/SH/PRICE*100:.0f}% of the share price (the levered-stub effect)")
    # Deleveraging speed: years for each scenario to reach 3.0x and 2.5x
    print("\nDELEVERAGING (net debt / EBITDA by year)")
    for k,v in S.items():
        rows=run(**v)[1]
        print(f"  {k.split(':')[0]:7s}: "+"  ".join(f"{r_[0]} {r_[9]:.2f}x" for r_ in rows)+f" | cum FCFE 27-30 ${sum(r_[7] for r_ in rows):,.0f}M")
    # Sensitivity grid (base structure): value/share vs 2030 EBITDA margin and exit multiple, @12%
    R=0.12
    print("\nGRID @12%: rows = 2030 EBITDA margin (linear path from 30%), cols = exit multiple on cash EBITDA")
    mults=[4.5,5.25,6.0,6.75,7.5,8.5]
    print(" margin | "+" ".join(f"{m:5.2f}x" for m in mults))
    for mg in (0.27,0.29,0.31,0.335,0.35,0.37):
        line=[]
        for mlt in mults:
            x=dict(S[list(S)[1]]); x['mult']=mlt; x['margin']=[.30,.30+(mg-.30)/3,.30+2*(mg-.30)/3,mg]
            line.append(run(**x)[0])
        print(f"  {mg*100:4.1f}% | "+" ".join(f"{v:6.2f}" for v in line))
    R=0.10
