# J (Jacobs Solutions) segment model, Berkshire, 2026-10-05. All $M except per-share. Deterministic; run with python.
# Same common hurdle framework as STRL/IESC/TPL: scenario DCF, prob-weighted value @10/12/14%, weights 20/45/25/10.
#
# BASE YEAR FY26E (53 weeks; FY ends Fri closest to Sep-30 = 2026-10-02, per FY25 10-K calendar note) reconstructs guidance
# midpoints from the Q3-FY26 8-K (2026-08-04): adj net revenue (ANR) +9.5-10.0% on FY25 $8,695M -> $9,543M;
# adj EBITDA margin 14.7-14.8%; adj EPS $7.20-7.30; adj FCF margin ~8%.
# Segments are modelled on ANR (pass-through revenue carries ~zero margin and is excluded, as Jacobs does):
#   AI  = "direct AI build-out" (data center + semis + related advisory/program delivery), 11% of ANR in Q3-FY26 (Q3-FY26 earnings deck slide 6, company primary; incl. E&P/water/digital tied to DCs)
#   CORE= rest of Infrastructure & Advanced Facilities (water, transport, life sciences, energy, cities)
#   PA  = PA Consulting (100% owned since 2026-03-20). 9M-FY26 revenue $1,042.5M, segment margin 22.9%.
# Segment margins are SEGMENT operating profit / ANR, before corporate costs, restructuring and amortization (8-K definitions).
R = 0.10; G_TERM = 0.03
SH = 118.0          # diluted shares: Q3-FY26 diluted 118.9M, 117.13M outstanding at 6/26; Q4 buybacks partly offset by dilution
# Net claims at valuation date (2026-10): 6/26/26 balance sheet (Q3 8-K): LTD $3,579.4M - cash $1,172.9M = $2,406.5M
# + pension/retirement liability $258.0M x (1-25%) tax shield = $193.5M
# + deferred PA consideration GBP75M ~ $100M (payable FY28 in shares or cash)
# - est. Q4-FY26 adj FCF after dividends ~$90M (FY ~8% x $9,543M = $763M less 9M $633M = $130M; less ~$42M dividend)
NET_CLAIMS = 2406.5 + 193.5 + 100.0 - 90.0
TAX = 0.265         # adj ETR: FY24 19.6%, FY25 25.1%, 9M-FY26 25.8%, Q4 guide ~27.5% (call). ROUND 3: 26.5% long-run (was 26%).
FY26 = dict(ai=0.105*9543.0, core=9543.0 - 0.105*9543.0 - 1390.0, pa=1390.0)   # PA FY26E ~ 9M $1,042.5M + Q4 ~$348M
CORP_PCT = 0.003    # Jacobs allocates corporate cost INTO segment OP (segment OP -> GAAP OP bridges only restructuring + amortization).
                    # 9M-FY26: segment OP $946.5M + depreciation $67.6M = $1,014M vs adj EBITDA $996.6M; the ~0.25% gap is NCI/misc.
# FY26E segment margins implied by guidance (adj EBITDA 14.75% = segment 14.1% + dep 0.95% - 0.3%): AI ~13.0%, CORE ~12.4%, PA ~22.5%.
# (9M-FY26 actuals: I&AF 11.9%, Q3 12.8%; PA 22.9%. The AI/CORE split is NOT disclosed; AI assumed ~60bp above CORE.)
DEP_PCT = 0.0095    # depreciation / ANR (9M-FY26 $67.6M on $6,997M ANR = 0.97%)
CAPEX_PCT = 0.0090  # capex / ANR (9M-FY26 $61.7M = 0.88%; FY25 $79.2M = 0.91%)
NWC_PCT = 0.10      # ROUND 3 AUDIT FIX (was 0.06): incremental net trade WC per $ of incremental ANR. Net trade WC (receivables +
                    # contract assets - contract liabilities - AP) was $962M at 6/26/26 = ~10% of annualized ANR ($9.67B); 6% understated
                    # the working capital that growth consumes and flattered the implied terminal RONIC.
RESTR = 60.0        # recurring "non-recurring" cash restructuring/other charges, $M/yr (FY24-26 run ~$40-80M ex-PA deal)
MID = 0.0           # ROUND 3 AUDIT FIX (was 0.25): FY27 runs Oct-2026..Sep-2027, so its cash flows centre ~0.5y from the 2026-10
                    # valuation date -> discount at t-0.5; terminal value sits at FY35 year-end = 9.0y (was 9.25y, double-penalized).

def run(g_ai, g_core, g_pa, m_ai, m_core, m_pa, years=4, verbose=False, r=None):
    r = R if r is None else r
    ai, core, pa = FY26['ai'], FY26['core'], FY26['pa']
    anr_prev = ai + core + pa
    rows = []; pv = 0.0; fcf = 0.0; anr = anr_prev
    for t in range(1, 10):                        # FY27..FY35
        if t <= years:
            i = t - 1
            ai *= 1 + g_ai[i]; core *= 1 + g_core[i]; pa *= 1 + g_pa[i]
            anr = ai + core + pa
            seg = ai * m_ai[i] + core * m_core[i] + pa * m_pa[i]
            ebitda_m = (seg + DEP_PCT * anr) / anr - CORP_PCT
        else:                                     # FY31-35: fade growth from last explicit to G_TERM, hold margin
            g_last = rows[years - 1][2]
            g = g_last + (G_TERM - g_last) * (t - years) / 5
            anr = anr_prev * (1 + g)
        g_tot = anr / anr_prev - 1
        ebitda = anr * ebitda_m
        ebit = ebitda - DEP_PCT * anr
        nopat = ebit * (1 - TAX)
        fcf = nopat + DEP_PCT * anr - CAPEX_PCT * anr - NWC_PCT * (anr - anr_prev) - RESTR * (1 - TAX)
        pv += fcf / (1 + r) ** (t - 0.5 + MID)
        rows.append((2026 + t, anr, g_tot, ebitda_m, ebitda, fcf))
        anr_prev = anr
    tv = fcf * (1 + G_TERM) / (r - G_TERM) / (1 + r) ** (9 + MID)
    ev = pv + tv
    val = (ev - NET_CLAIMS) / SH
    if verbose:
        for x in rows[:5]:
            print(f"  FY{x[0]} ANR {x[1]:7.0f} g {x[2]*100:5.1f}% adjEBITDA m {x[3]*100:5.1f}% EBITDA {x[4]:6.0f} uFCF {x[5]:6.0f}")
        print(f"  PV explicit+fade {pv:.0f}  TV {tv:.0f}  EV {ev:.0f}  value/share {val:.0f}  (TV share {tv/ev*100:.0f}%)")
    return val, rows

# ROUND 5: AI growth raised after Q2-FY26 call colour (AI-related ~10% of business 'growing in excess of 40%'; data centers
# alone only 3-4% of the business, +100% y/y; Construction Dive 2026-05-06, trade). CORE trimmed: Water & Environmental ANR
# grew only ~2% (Q2) and ~1% (Q3) vs the +7-9% FY25-29 target ('softness in the environmental sector').
# Growth vectors are FY27..FY30. FY27 carries a ~-1.9pt 53-week comp headwind (FY26 Q4 = 14 weeks).
S = {
 'Bull: AI build-out + LS&AM compound, AI raises Jacobs productivity (ANR CAGR ~10%, EBITDA m -> ~18.5%)':
   dict(g_ai=[.40,.30,.22,.15], g_core=[.06,.07,.07,.06], g_pa=[.08,.10,.10,.09],
        m_ai=[.145,.155,.165,.172], m_core=[.136,.144,.151,.157], m_pa=[.235,.240,.244,.246]),
 'Base: FY27 ~ consensus, FY29 targets ~met (ANR CAGR ~7.5%, EBITDA m -> ~16.8%)':
   dict(g_ai=[.30,.20,.15,.10], g_core=[.04,.055,.055,.05], g_pa=[.03,.07,.07,.06],
        m_ai=[.140,.145,.150,.153], m_core=[.133,.139,.144,.148], m_pa=[.230,.234,.236,.236]),
 'Bear: AI deflates cost-plus design hours + DC capex plateau (ANR CAGR ~2.5%, EBITDA m ~14.5%)':
   dict(g_ai=[.10,.00,-.05,.00], g_core=[.02,.03,.03,.03], g_pa=[-.03,.00,.02,.03],
        m_ai=[.130,.125,.120,.120], m_core=[.125,.124,.122,.122], m_pa=[.215,.205,.195,.190]),
 'Severe: AI deflation + capex bust + PA de-rates (ANR ~-1%/yr, EBITDA m ~12.5%)':
   dict(g_ai=[.00,-.25,-.20,.00], g_core=[.00,-.02,-.01,.02], g_pa=[-.08,-.08,-.03,.02],
        m_ai=[.125,.110,.105,.105], m_core=[.122,.112,.108,.108], m_pa=[.200,.180,.170,.165]),
}
W = [0.20, 0.45, 0.25, 0.10]

if __name__ == '__main__':
    PRICE = 138.67   # 2026-10-05 close (Yahoo chart API, latest close); 2026-10-02 close was $138.06 (sibling-brief basis)
    print(f"Net claims ${NET_CLAIMS:.0f}M; shares {SH}M; price ${PRICE}")
    base_rows = run(**S[list(S)[1]])[1]
    fy26_m = (FY26["ai"]*.130 + FY26["core"]*.124 + FY26["pa"]*.225)/9543.0 + DEP_PCT - CORP_PCT
    print(f"FY26E check: implied adj EBITDA margin {fy26_m*100:.2f}% (guide 14.7-14.8%); base FY27 margin {base_rows[0][3]*100:.1f}%")
    res = {}
    for k, v in S.items():
        print(k); val, _ = run(**v, verbose=True); res[k] = val
    pw = sum(a * b for a, b in zip(res.values(), W))
    print(f"prob-weighted (20/45/25/10) @10%: {pw:.0f}  vs price {PRICE} -> {PRICE/pw:.2f}x")

    print("\nHURDLE TABLE (weights 20/45/25/10)")
    for r in (0.10, 0.12, 0.14):
        v = [run(**x, r=r)[0] for x in S.values()]
        print(f"  {r*100:.0f}%: bull {v[0]:.0f} base {v[1]:.0f} bear {v[2]:.0f} severe {v[3]:.0f} | prob-wtd {sum(a*b for a,b in zip(v,W)):.0f}")
    def solve(target, which=1):
        lo, hi = 0.05, 0.25
        for _ in range(50):
            mid = (lo + hi) / 2
            if run(**S[list(S)[which]], r=mid)[0] > target: lo = mid
            else: hi = mid
        return mid
    for target in (PRICE, 125, 110, 105, 90):
        print(f"  base case = ${target:.0f} at hurdle {solve(target)*100:.1f}%")
    def solve_pw(target):
        lo, hi = 0.05, 0.25
        for _ in range(50):
            mid = (lo + hi) / 2
            v = sum(a * b for a, b in zip([run(**x, r=mid)[0] for x in S.values()], W))
            if v > target: lo = mid
            else: hi = mid
        return mid
    print(f"  prob-weighted = price ${PRICE} at hurdle {solve_pw(PRICE)*100:.1f}%")

    print("\nGRID @10%: value/share; rows = FY30 adj EBITDA margin target, cols = FY26-30 ANR CAGR (all segments)")
    cagrs = [-0.02, 0.0, 0.03, 0.05, 0.075, 0.10, 0.12]
    print("margin | " + " ".join(f"{c*100:+6.1f}%" for c in cagrs))
    base_m = 0.1475
    for m in (0.13, 0.14, 0.15, 0.16, 0.17, 0.18):
        line = []
        for c in cagrs:
            # translate a consolidated EBITDA margin path into uniform segment-margin uplift
            path = [base_m + (m - base_m) * k / 4 for k in range(1, 5)]
            d = [p - base_m for p in path]
            v = run(g_ai=[c]*4, g_core=[c]*4, g_pa=[c]*4,
                    m_ai=[.130 + x for x in d], m_core=[.124 + x for x in d], m_pa=[.225 + x for x in d])[0]
            line.append(v)
        print(f"  {m*100:4.0f}% | " + " ".join(f"{v:7.0f}" for v in line))

    # FY27 EPS bridge vs consensus (Street FY27 EPS $8.27, gross revenue $15.73B; stockanalysis/S&P Global, scraped 2026-10-05)
    print("\nFY27 adj EPS bridge (base):")
    r27 = run(**S[list(S)[1]])[1][0]
    anr27, ebitda27 = r27[1], r27[4]
    dep27 = DEP_PCT * anr27
    net_int = 175.0          # adj interest exp ~$214M run-rate (Q3 $53.6M x4) less ~$33M interest income, less deleveraging
    nci = 5.0
    sh27 = 115.6             # ~$600M/yr buybacks at ~$140 (-4.3M sh) less ~1.2M SBC dilution, avg-of-year, plus GBP75M not yet issued
    for tax in (0.26, 0.275):
        ni = (ebitda27 - dep27 - net_int) * (1 - tax) - nci
        print(f"  tax {tax*100:.1f}%: ANR {anr27:.0f} adj EBITDA {ebitda27:.0f} ({ebitda27/anr27*100:.1f}%) -> adj NI {ni:.0f} / {sh27}M = ${ni/sh27:.2f}  (Street $8.27)")

    print("\nExit-multiple cross-check: FY28 adj EPS x multiple, discounted 1.25y @10%")
    for k, v in S.items():
        rows = run(**v)[1]; anr28, e28 = rows[1][1], rows[1][4]
        eps28 = ((e28 - DEP_PCT * anr28 - 165.0) * (1 - 0.265) - 5.0) / 112.0
        print(f"  {k.split(':')[0]}: FY28 adj EPS {eps28:.2f} -> x12 {eps28*12/1.1**1.25:.0f} x15 {eps28*15/1.1**1.25:.0f} x18 {eps28*18/1.1**1.25:.0f} x21 {eps28*21/1.1**1.25:.0f}")

    # ROUND 2: FY27 adj EPS sensitivity (base scenario segment margins) to PA growth and adj tax rate.
    # 53-week effect: FY26 Q4 = 14 weeks (~$180M ANR, ~$0.15 EPS). Base FY27 growth vectors are REPORTED (include the -1.9pt drag).
    print("\nROUND 2: FY27 adj EPS sensitivity (rows = PA FY27 growth, cols = adj tax rate)")
    base = S[list(S)[1]]
    print("  PA g  | " + " ".join(f"{t*100:5.1f}%" for t in (0.25, 0.26, 0.275, 0.29)))
    for gpa in (-0.08, -0.03, 0.03, 0.08):
        v = dict(base); v['g_pa'] = [gpa] + base['g_pa'][1:]
        r27 = run(**v)[1][0]
        line = []
        for tax in (0.25, 0.26, 0.275, 0.29):
            ni = (r27[4] - DEP_PCT * r27[1] - 175.0) * (1 - tax) - 5.0
            line.append(ni / 115.6)
        print(f"  {gpa*100:+4.0f}%  | " + " ".join(f"{x:6.2f}" for x in line))
    # What the 53rd week does to reported FY27 growth: FY26 ANR $9,543M incl ~$180M extra week
    print(f"  52-week FY26 ANR ~ {9543-180:.0f}; base FY27 ANR {run(**base)[1][0][1]:.0f} -> 52-wk growth "
          f"{run(**base)[1][0][1]/(9543-180)*100-100:.1f}% vs reported {run(**base)[1][0][2]*100:.1f}%")

    # ROUND 5: hurdle reconciliation + 12-month scenario return (BAM framing)
    print("\nROUND 5: hurdle reconciliation")
    rf, beta, erp = 0.0529, 0.68, 0.05     # 10y UST 5.29% (FRED 9/30/26); 5y beta 0.68 (stockanalysis, scraped); ERP 5%
    capm = rf + beta * erp
    v = [run(**x, r=capm)[0] for x in S.values()]
    print(f"  CAPM hurdle {capm*100:.1f}%: bull {v[0]:.0f} base {v[1]:.0f} bear {v[2]:.0f} severe {v[3]:.0f} | prob-wtd {sum(a*b for a,b in zip(v,W)):.0f}")
    for target in (110, 90):
        print(f"  buy tier ${target}: base case equals it at hurdle {solve(target)*100:.1f}%; prob-wtd equals it at {solve_pw(target)*100:.1f}%")
    print("  12-month (Oct-2027) scenario price = FY28 adj EPS x exit fwd P/E (undiscounted), + ~$1.40 dividend")
    exits = [19.0, 17.2, 14.0, 12.0]
    tot = 0.0
    for (k, x), pe, w in zip(S.items(), exits, W):
        rows = run(**x)[1]; anr28, e28 = rows[1][1], rows[1][4]
        eps28 = ((e28 - DEP_PCT * anr28 - 165.0) * (1 - 0.265) - 5.0) / 112.0
        px = eps28 * pe; tot += w * px
        print(f"    {k.split(':')[0]:7s} w {w:.2f}: EPS28 {eps28:5.2f} x {pe:4.1f} = ${px:5.0f} ({(px/PRICE-1)*100:+4.0f}%)")
    print(f"    weighted ${tot:.0f} -> {(tot+1.40)/PRICE*100-100:+.1f}% total 12-mo return (incl. dividend)")

    # ROUND 7: implied AI-deflation stress. Mechanism: AI cuts billable hours per unit of scope by d% a year. On the 68% of
    # revenue that is cost-reimbursable (FY25 10-K) the saving passes to the client, so CORE and PA ANR growth fall by 0.68*d
    # each year FY27-30 (AI build-out segment untouched: demand-driven). Margins held at base (conservative: fixed-price work
    # would keep some productivity). Terminal growth trimmed by half the haircut to reflect partial persistence.
    print("\nROUND 7: AI-deflation stress on the BASE case (value/share @10%)")
    base = S[list(S)[1]]
    def run_ai(d, r=0.10):
        global G_TERM
        hc = 0.68 * d
        v = dict(base)
        v['g_core'] = [g - hc for g in base['g_core']]
        v['g_pa'] = [g - hc for g in base['g_pa']]
        old = G_TERM; G_TERM = old - hc / 2
        try:
            return run(**v, r=r)[0]
        finally:
            G_TERM = old
    for d in (0.0, 0.01, 0.02, 0.03, 0.05):
        print(f"  hours deflation {d*100:.0f}%/yr -> base value ${run_ai(d):.0f}")
    def solve_d(target):
        lo, hi = -0.05, 0.15
        for _ in range(50):
            mid = (lo + hi) / 2
            if run_ai(mid) > target: lo = mid
            else: hi = mid
        return mid
    for target in (PRICE, 110, 90):
        print(f"  price ${target:.0f} implies ~{solve_d(target)*100:.1f}%/yr AI hours-deflation (base case, 10% hurdle)")
