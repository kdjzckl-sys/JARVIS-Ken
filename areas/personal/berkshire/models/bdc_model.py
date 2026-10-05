# BDC (Belden Inc.) model, Berkshire, 2026-10-05. All $M except per-share. Deterministic; run with `python bdc_model.py`.
# Framework matches strl_model.py / iesc / tpl: scenario DCF, probability-weighted at 10/12/14% hurdles, buy tiers.
# DIFFERENCE vs STRL/IESC/TPL (all net cash): BDC is levered (~4.3x my calc post-RUCKUS). To stay comparable and
# conservative, UNLEVERED FCF is discounted at the EQUITY hurdle and net debt is subtracted at face. That is what an owner
# buying the whole business for cash at a 10% hurdle would pay. A WACC-style cross-check (~8.5%) is printed separately.
#
# SOURCES (primary unless noted): Q2-26 8-K Ex.99.1 + 10-Q (filed 2026-07-30); 8-K 2026-04-29 (purchase agreement, $1.846B);
# 8-K 2026-07-01 (TLB $1,850M, SOFR+2.25%, 0.25%/qtr amort, matures 2033); 8-K/A 2026-09-11 (RUCKUS audited FY25, Q1-26,
# pro forma); Q2-26 call prepared remarks (IR transcript PDF); FY25 10-K / XBRL; earnings 8-Ks Q3-20..Q2-26.

PRICE = 111.35          # BDC close 2026-10-05 (Yahoo chart API, scraped; 10-02 close was $112.46)
SH = 39.4               # diluted shares, Q3-26 guide (call)
G_TERM = 0.03
R = 0.10

# ---------- Balance sheet at valuation date (est. 2026-09-30) ----------
NOTES = 1248.5          # EUR 1,100M sub notes (2028 3.875% / 2031 3.375% / 2033 4.25%), carrying at 6/28/26 (10-Q Note 8)
TLB = 1850.0            # term loan B, closed 2026-07-01
REVOLVER = 50.0         # drawn 2026-06-29 (10-Q Note 14)
CASH_CLOSE = 348.7 + 50.0 + 1806.6 - 1870.0 - 8.0   # Q2 cash + revolver + TLB net proceeds (8-K/A note A/I) - price net of acquired cash (8-K) - costs
Q3_FCF = 50.0           # est. combined Q3-26 levered FCF (Belden Q3-25 ~$66M + RUCKUS ~$20M - TLB interest ~$27M - integration ~$10M)
PENSION = 61.9          # postretirement benefits liability, 6/28/26 balance sheet
NET_DEBT = NOTES + TLB + REVOLVER - CASH_CLOSE - Q3_FCF + PENSION

# ---------- 2026E base year (full-year, pro forma combined) ----------
LEG_REV26 = 2990.0      # Belden standalone: H1 $1,446.5M actual + H2 ~$1,545M (Q3 ~$775M seasonal)
LEG_EBITDA26 = 532.0    # standalone adj EBITDA ex the ~$12M Q2 IEEPA tariff-refund benefit (H1 $264.0M actual)
RUK_REV26 = 740.0       # RUCKUS: FY25 $686.8M (audited) x ~1.08 (Q1-26 +13.7% y/y)
RUK_EBITDA26_TRAIL = 107.0  # RUCKUS FY25 on Belden's definition: OI 50.1 + D&A 52.2 + restructuring 4.6 (SBC NOT added back)
DEP = 75.0              # Q3 guide depreciation $18.8M/qtr
TAX = 0.20              # Q3 guide tax rate 20%
DEDUCT_AMORT = 50.0     # legacy tax-deductible amortization (assumption; RUCKUS step-up assumed non-deductible: DTL booked)

def interest(debt_gross, cash=300.0):
    # implied from Q3 guide ($40.5M/qtr): TLB ~5.75% all-in, notes ~3.9%, revolver 4.9%, cash ~3%
    tlb = min(debt_gross - NOTES, TLB)
    return max(tlb, 0) * 0.0575 + NOTES * 0.039 + max(debt_gross - NOTES - TLB, 0) * 0.049 - cash * 0.03 + 7.0

def run(leg_g, leg_m, ruk_g, ruk_m, restr=(45, 25, 15, 12), capex_leg=0.045, verbose=False, paths=False):
    leg, ruk = LEG_REV26, RUK_REV26
    revs, ebitdas, ufcfs, rows = [LEG_REV26 + RUK_REV26], [], [], []
    for i in range(4):  # 2027-2030 explicit
        pl, pr = leg, ruk
        leg *= 1 + leg_g[i]; ruk *= 1 + ruk_g[i]
        e = leg * leg_m[i] + ruk * ruk_m[i]
        capex = leg * capex_leg + ruk * 0.007
        dnwc = 0.18 * (leg - pl) + 0.10 * (ruk - pr)
        tax = TAX * max(e - DEP - DEDUCT_AMORT, 0)
        u = e - capex - tax - dnwc - restr[i]
        revs.append(leg + ruk); ebitdas.append(e); ufcfs.append(u)
        rows.append((2027 + i, leg + ruk, e, e / (leg + ruk), u))
    # fade 2031-2035: revenue growth fades to 3%, margin held, UFCF scales with revenue at 2030 conversion
    conv = ufcfs[-1] / revs[-1]
    g_last = revs[-1] / revs[-2] - 1
    for j in range(1, 6):
        g = g_last + (G_TERM - g_last) * j / 5
        revs.append(revs[-1] * (1 + g)); ufcfs.append(revs[-1] * conv)
    pv = sum(u / (1 + R) ** (t + 0.75) for t, u in enumerate(ufcfs))   # 2027 FCF ~0.75y mid-point from 2026-10
    tv = ufcfs[-1] * (1 + G_TERM) / (R - G_TERM) / (1 + R) ** (len(ufcfs) + 0.25)
    q4 = 140.0 / (1 + R) ** 0.1   # est. Q4-26 unlevered FCF (Belden Q4 is the seasonal cash quarter: Q4-25 FCF $121M)
    ev = pv + tv + q4
    val = (ev - NET_DEBT) / SH
    if paths:
        m30 = ebitdas[-1] / revs[4]
        return ufcfs, [e for e in ebitdas] + [r * m30 for r in revs[5:]]
    if verbose:
        for r in rows: print(f"  {r[0]} rev {r[1]:6.0f}  adjEBITDA {r[2]:5.0f} ({r[3]*100:4.1f}%)  UFCF {r[4]:5.0f}")
        print(f"  EV {ev:6.0f} (TV share {tv/ev*100:.0f}%)  less net debt {NET_DEBT:.0f}  -> equity/share {val:6.1f}")
    return val, rows

S = {
 'Bull: DC/AI + automation upcycle (legacy +7%, RUCKUS +9%, margins 20%/23%)':
    dict(leg_g=[.08, .07, .07, .06], leg_m=[.185, .19, .20, .20], ruk_g=[.10, .09, .09, .08], ruk_m=[.20, .22, .23, .23]),
 'Base: mgmt framework, haircut (legacy +5%, RUCKUS +7%, 18.3->19% / 18->20%)':
    dict(leg_g=[.05, .05, .05, .045], leg_m=[.183, .186, .19, .19], ruk_g=[.07, .07, .06, .05], ruk_m=[.18, .19, .20, .20]),
 'Bear: soft cycle (legacy +2%, RUCKUS +3%, margins 17%/16%)':
    dict(leg_g=[.02, .01, .03, .03], leg_m=[.172, .17, .17, .17], ruk_g=[.03, .02, .03, .03], ruk_m=[.16, .16, .16, .16]),
 'Severe: 2023-24 destock repeat (legacy -10%, RUCKUS -15%, margins 15%/12%)':
    dict(leg_g=[-.10, -.03, .05, .05], leg_m=[.15, .15, .16, .16], ruk_g=[-.15, .0, .05, .05], ruk_m=[.12, .13, .15, .15], restr=(60, 35, 15, 12)),
}
W = [0.20, 0.45, 0.25, 0.10]

def fcfe_value(scn, r, target_lev=1.5):
    # ROUND 5: levered-equity view. Cash to equity = UFCF - after-tax interest - net debt repayment.
    # All cash repays debt until net debt/EBITDA <= target_lev; afterwards net debt is held at target_lev x EBITDA
    # (re-levering as EBITDA grows adds to FCFE). Terminal: FCFE perpetuity at G_TERM. Discounted at the EQUITY rate r.
    u, e = run(**scn, paths=True)
    nd = NET_DEBT - 140.0          # Q4-26 cash (unlevered ~$140M less interest ~$40M) ~ -100 net; simplified: Q4 FCF repays debt
    pv = 0.0; f = 0.0
    for t in range(len(u)):
        intr = (nd * 0.052 + 7.0) * (1 - TAX)   # ~5.2% blended pre-tax on net debt (TLB 5.75%, notes 3.9%, cash 3%)
        avail = u[t] - intr
        if nd / e[t] > target_lev:
            pay = min(avail, nd - target_lev * e[t]); f = avail - pay; nd -= pay
        else:
            new_nd = target_lev * e[t]; f = avail + (new_nd - nd); nd = new_nd
        pv += f / (1 + r) ** (t + 0.75)
    tv = f * (1 + G_TERM) / (r - G_TERM) / (1 + r) ** (len(u) + 0.25)
    return (pv + tv) / SH

if __name__ == '__main__':
    print(f"Net debt + pension at 9/30/26 (est.): {NET_DEBT:,.0f}   cash at close est. {CASH_CLOSE:,.0f}")
    print(f"Interest run-rate check vs Q3 guide $40.5M/qtr: {interest(NOTES+TLB+REVOLVER, CASH_CLOSE)/4:.1f}/qtr")
    mcap = PRICE * SH; ev_mkt = mcap + NET_DEBT
    print(f"Market cap {mcap:,.0f}  EV {ev_mkt:,.0f}")
    res = {}
    for k, v in S.items():
        print(k); res[k] = run(**v, verbose=True)[0]
    pw = sum(a * b for a, b in zip(res.values(), W)); print(f"prob-weighted (20/45/25/10) @10%: {pw:.0f}")

    # ---- Street check: 2027 adjusted EPS (adds back ALL amortization + integration, as Belden defines it) ----
    print("\nSTREET CHECK 2027 adj EPS (consensus $10.03, stockanalysis 2026-09-23, scraped)")
    for k, v in S.items():
        rows = run(**v)[1]; e27 = rows[0][2]
        debt27 = NOTES + TLB + REVOLVER - 300  # avg 2027 gross debt after ~$300M paydown (approx)
        pre = e27 - DEP - 14.0 - interest(debt27)   # 14 = capitalized-software amortization Belden does NOT add back
        eps = pre * (1 - TAX) / SH
        amort = 243.0  # pro forma intangibles amortization run-rate (8-K/A: Q1-26 PF $60.7M/qtr)
        gaap = (pre - amort - 40) * (1 - TAX) / SH
        print(f"  {k.split(':')[0]:7s} adjEBITDA27 {e27:5.0f}  adj EPS {eps:5.2f}  GAAP EPS ~{gaap:5.2f}  -> P/E adj {PRICE/eps:4.1f}x GAAP {PRICE/gaap if gaap>0 else float('nan'):4.1f}x")

    # ---- Leverage path vs management (<=3.6x YE26, ~2.9x YE27, 1.5x YE29; >$500M FCF over 18 months) ----
    print("\nLEVERAGE PATH (all levered FCF to paydown; EBITDA = LTM; my definition, no synergy add-backs)")
    base = S[list(S)[1]]; rows = run(**base)[1]
    nd = NOTES + TLB + REVOLVER - CASH_CLOSE
    h2_26 = 50.0 + 120.0   # Q3 + Q4 levered FCF est.
    nd -= h2_26
    ltm26 = LEG_EBITDA26 + RUK_EBITDA26_TRAIL * 1.15
    print(f"  YE26 net debt {nd:,.0f}  LTM EBITDA {ltm26:.0f}  leverage {nd/ltm26:.1f}x  (mgmt <=3.6x)")
    cum = h2_26
    for r in rows:
        gross = nd + 300
        lfcf = r[4] - interest(gross) * (1 - TAX)
        nd -= lfcf
        if r[0] == 2027: cum += lfcf
        print(f"  YE{r[0]} levered FCF {lfcf:4.0f}  net debt {nd:6.0f}  EBITDA {r[2]:4.0f}  leverage {nd/r[2]:.1f}x")
    print(f"  18-month levered FCF (H2-26 + 2027): {cum:.0f}  (mgmt: '>$500M')")

    # ---- Hurdle table ----
    print("\nHURDLE TABLE (weights 20/45/25/10)")
    for r in [0.085, 0.10, 0.12, 0.14]:
        globals()['R'] = r
        v = [run(**x)[0] for x in S.values()]
        pw = sum(a * b for a, b in zip(v, W))
        tag = ' (WACC-style cross-check, not the hurdle)' if r == 0.085 else ''
        print(f"  {r*100:4.1f}%: bull {v[0]:4.0f} base {v[1]:4.0f} bear {v[2]:4.0f} severe {v[3]:4.0f} | prob-wtd {pw:4.0f}{tag}")
    for target in (PRICE, 100, 90, 80):
        lo, hi = 0.05, 0.20
        for _ in range(50):
            mid = (lo + hi) / 2; globals()['R'] = mid
            if run(**S[list(S)[1]])[0] > target: lo = mid
            else: hi = mid
        print(f"  base case = ${target:.0f} at hurdle {mid*100:.1f}%")
    globals()['R'] = 0.10

    # ---- Sensitivity grid at 10%: 2030 legacy EBITDA margin x legacy revenue CAGR (RUCKUS at base) ----
    print("\nGRID @10%: rows = legacy EBITDA margin (2027-30), cols = legacy revenue CAGR")
    cg = [-0.02, 0.0, 0.02, 0.04, 0.06, 0.08]
    print("margin | " + " ".join(f"{c*100:+5.0f}%" for c in cg))
    for m in [0.15, 0.16, 0.17, 0.18, 0.19, 0.20, 0.21]:
        line = [run(leg_g=[c]*4, leg_m=[m]*4, ruk_g=base['ruk_g'], ruk_m=base['ruk_m'])[0] for c in cg]
        print(f" {m*100:4.0f}% | " + " ".join(f"{x:6.0f}" for x in line))

    # ---- ROUND 5: levered-equity (FCFE) cross-check at equity hurdles ----
    print("\nFCFE VIEW (debt repaid to 1.5x, then held; discounted at equity rate)")
    for r in [0.10, 0.12, 0.14]:
        v = [fcfe_value(x, r) for x in S.values()]
        print(f"  {r*100:4.1f}%: bull {v[0]:4.0f} base {v[1]:4.0f} bear {v[2]:4.0f} severe {v[3]:4.0f} | prob-wtd {sum(a*b for a,b in zip(v,W)):4.0f}")

    # ---- ROUND 3 MODEL AUDIT: sensitivities on the base case @10% ----
    print("\nAUDIT SENSITIVITIES (base @10%)")
    b = dict(base)
    print(f"  base as built:                          {run(**b)[0]:6.1f}")
    print(f"  legacy capex 5.0% (FY25 actual) not 4.5%: {run(**b, capex_leg=0.050)[0]:6.1f}")
    print(f"  legacy capex 5.9% (H1-26 run-rate):       {run(**b, capex_leg=0.059)[0]:6.1f}")
    mg = dict(leg_g=[.05]*4, leg_m=[.185, .19, .195, .20], ruk_g=[.08]*4, ruk_m=[.21, .22, .23, .23])
    print(f"  MANAGEMENT CASE (MSD growth, 25-30% incrementals, RUCKUS >20%): {run(**mg)[0]:6.1f}")
    globals()['R'] = 0.12; print(f"  management case @12%:                   {run(**mg)[0]:6.1f}"); globals()['R'] = 0.10
    # net-debt sensitivity: every $100M of net debt = $100M/39.4 = ~$2.5/sh; EUR +10% adds ~$125M of debt
    print(f"  EUR/USD +10% (notes +$125M):             {run(**b)[0]-125/SH:6.1f}")

    # ---- Guidance track record (quarterly guide issued one quarter ahead; actual as first reported) ----
    # (quarter, rev_lo, rev_hi, adj_lo, adj_hi, rev_act, adj_act)
    G = [('Q4-20', 460, 485, .63, .78, 498.5, .90), ('Q1-21', 490, 505, .60, .70, 536.4, .94), ('Q2-21', 535, 550, .88, .98, 602.0, 1.21),
         ('Q3-21', 590, 605, 1.11, 1.21, 630.8, 1.31), ('Q4-21', 615, 630, 1.21, 1.31, 637.0, 1.32), ('Q1-22', 558, 573, 1.03, 1.13, 610.4, 1.31),
         ('Q2-22', 625, 640, 1.35, 1.45, 667.0, 1.60), ('Q3-22', 625, 640, 1.50, 1.60, 670.0, 1.77), ('Q4-22', 635, 650, 1.60, 1.70, 659.0, 1.75),
         ('Q1-23', 615, 630, 1.50, 1.60, 642.0, 1.68), ('Q2-23', 675, 690, 1.70, 1.80, 692.0, 1.91), ('Q3-23', 675, 690, 1.75, 1.85, 627.0, 1.78),
         ('Q4-23', 510, 530, 1.05, 1.20, 551.0, 1.46), ('Q1-24', 505, 520, 1.00, 1.10, 536.0, 1.24), ('Q2-24', 565, 580, 1.30, 1.40, 604.0, 1.51),
         ('Q3-24', 635, 650, 1.55, 1.65, 655.0, 1.70), ('Q4-24', 645, 660, 1.62, 1.72, 666.0, 1.92), ('Q1-25', 605, 620, 1.43, 1.53, 625.0, 1.60),
         ('Q2-25', 645, 660, 1.67, 1.77, 672.0, 1.89), ('Q3-25', 670, 685, 1.85, 1.95, 698.2, 1.97), ('Q4-25', 690, 700, 1.90, 2.00, 720.1, 2.08),
         ('Q1-26', 675, 690, 1.65, 1.75, 696.4, 1.77), ('Q2-26', 735, 750, 1.95, 2.05, 750.2, 2.34)]
    print("\nGUIDANCE TRACK RECORD (adj EPS vs top of range; revenue vs top of range)")
    above_eps = sum(1 for g in G if g[6] > g[4]); above_rev = sum(1 for g in G if g[5] > g[2])
    below_rev = [g[0] for g in G if g[5] < g[1]]; below_eps = [g[0] for g in G if g[6] < g[3]]
    print(f"  {len(G)} quarters: adj EPS above top of range {above_eps}/{len(G)}; revenue above top {above_rev}/{len(G)}")
    print(f"  revenue below bottom of range: {below_rev}; adj EPS below bottom: {below_eps}")
    beats = [(g[6] / ((g[3] + g[4]) / 2) - 1) * 100 for g in G]
    print(f"  median adj EPS vs guide midpoint: {sorted(beats)[len(beats)//2]:+.1f}%  (Q2-26 ex $0.25 tariff refund: {(2.09/2.00-1)*100:+.1f}%)")
    # Multi-period targets
    print("  FY23 guide (Feb-23) adj EPS 6.60-7.00, raised to 7.15-7.35 (Aug-23) -> actual 6.83 (MISS after raise)")
    print("  FY23 revenue guide 2.67-2.72B -> actual 2.512B (MISS)")
    print("  '$8.00 adj EPS by 2025' (set Aug-22, reaffirmed through Aug-23 and at Sep-24 Investor Day) -> actual 7.54 (MISS -5.8%)")
