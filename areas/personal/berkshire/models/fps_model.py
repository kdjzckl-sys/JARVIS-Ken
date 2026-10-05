# FPS (Forgent Power Solutions) end-market model, Berkshire rounds 1-3, 2026-10-05 (R3 audit changes commented inline). All $M except per-share.
# Same common hurdle framework as STRL/IESC/TPL: unlevered FCF DCF, 4 scenarios, prob-weighted @10/12/14%,
# 10%+ margin of safety, tiered buy price. Deterministic; run with `python fps_model.py`.
#
# PRIMARY INPUTS (FY26 10-K filed 2026-09-15; Q4 8-K Ex.99.1 2026-09-15; Q4 call 2026-09-15):
#   FY26 (Jun-26) revenue $1,420.1M; end-market mix Data Center 59% / Grid 21% / Industrial+other 20% (10-K Item 1).
#   FY26 adj EBITDA $322.9M (22.7%); Q4 24.4%. FY27 guide: rev $2.4-2.6B, adj EBITDA $575-625M (~24%), adj EPS $1.26-1.40.
#   Q1 FY27 guide: rev $445-465M, adj EBITDA $90-100M (~21%). FY27 capex ~$87M; FY27 OCF ">$300M" (call).
#   Balance sheet 6/30/26: term loan $598.5M (SOFR+2.25%, ~6.39%), cash $97.5M -> net debt $501M.
#   TRA liability $338.9M vs deferred tax asset $281.0M (see TRA_NET note). Deferred revenue (customer deposits) $263.9M.
#   Shares: 274,527,094 Class A + 29,901,795 Class B (exchangeable 1:1) at 2026-09-08 (10-K cover) + ~0.67M RSUs.
#   IMPORTANT: the IPO and all three follow-ons bought Opco units from Neos; A+B share count did NOT change -> no economic
#   dilution from the secondaries. The overhang is a supply problem, not a dilution problem.
R = 0.10; G_TERM = 0.03
SH = 274.527 + 29.902 + 0.67          # fully exchanged diluted shares, M
PRICE = 38.93                          # 2026-10-05 close (MarketBeat 15:59 close; Yahoo showed 38.98 at the bell); 2026-10-02 close $40.35
NET_DEBT = 598.5 - 97.5                # 6/30/26 (unlevered DCF -> subtract)
# TRA_NET: company keeps 15% of the step-up tax savings. Book TRA $338.9M = 85% of nominal savings -> savings ~$399M nominal,
# PV ~55% (paid over ~15y) -> 15% retained ~ +$33M. The DCF taxes at a full 24% (ignores the step-up), so add only the 15%.
TRA_NET = 0.15 * 0.55 * (338.9 / 0.85)
TAX = 0.24
SBC_PCT = 0.010                        # adj EBITDA excludes SBC; treat as real cost (FY26 $10.0M = 0.7%; RSU run-rate rising)
DEP_PCT = 0.014                        # FY26 depreciation $19.0M = 1.3% of rev, rising with the new campuses
BASE_REV = 1420.06
MIX = (0.59, 0.21, 0.20)               # DC / Grid / Industrial+other, FY26
NWC0 = 0.144                           # FY26 (AR+inv+prepaid-AP-accrued-deferred rev)=$203.8M / $1,420M
CAPACITY = 5800.0                      # revenue capacity after Tijuana PTS expansion (Q4 FY27); $5.0B before

def run(dc_g, grid_g, ind_g, ebitda_m, term_m, nwc_path=None, verbose=False):
    """dc_g/grid_g/ind_g: FY27-FY30 growth lists; ebitda_m: FY27-30 adj EBITDA margin; term_m: through-cycle margin
    reached by FY35 (linear fade FY31-35); nwc_path: NWC/revenue FY27-30 (deposit unwind in bear cases)."""
    dc, gr, ind = (BASE_REV * m for m in MIX)
    revs = [BASE_REV]; margins = []
    for i in range(4):
        dc *= 1 + dc_g[i]; gr *= 1 + grid_g[i]; ind *= 1 + ind_g[i]
        revs.append(min(dc + gr + ind, CAPACITY)); margins.append(ebitda_m[i])
    g_last = revs[-1] / revs[-2] - 1
    for j in range(1, 6):                                  # FY31-35 growth fades to terminal, margin fades to term_m
        g = g_last + (G_TERM - g_last) * j / 5
        revs.append(revs[-1] * (1 + g)); margins.append(margins[3] + (term_m - margins[3]) * j / 5)
    nwc_prev = NWC0 * revs[0]; pv = 0.0; rows = []
    for t in range(1, len(revs)):
        rev = revs[t]; m = margins[t - 1]
        ebitda = rev * m
        ebit = ebitda - SBC_PCT * rev - DEP_PCT * rev          # intangible amortization ignored for tax (conservative)
        nopat = ebit * (1 - TAX)
        nwc_pct = nwc_path[min(t - 1, len(nwc_path) - 1)] if nwc_path else 0.12
        if t > 4 and nwc_path: nwc_pct = nwc_path[-1]
        nwc = nwc_pct * rev; dnwc = nwc - nwc_prev; nwc_prev = nwc
        if t == 1: capex = 87.0                                  # FY27 guide
        else: capex = 0.012 * rev + 0.06 * max(0.0, rev - revs[t - 1])   # maintenance ~1% (guide) + growth capex
        fcf = nopat + DEP_PCT * rev - capex - dnwc
        # adj EPS (company definition: adds back SBC + amortization, taxes at ~23.4%); interest on ~$590M debt @6.4%
        interest = 38.0 if t <= 2 else 30.0
        adj_eps = (ebitda - DEP_PCT * rev - interest) * (1 - 0.234) / SH
        rows.append((2026 + t, rev, m, adj_eps, dnwc, fcf))
        pv += fcf / (1 + R) ** (t - 0.76)                        # FY(2026+t) mid-year = Jan of that FY; val date 2026-10-05
    tv = fcf * (1 + G_TERM) / (R - G_TERM) / (1 + R) ** (len(revs) - 1 - 0.26)   # FY35 year-end (Jun-35) = 8.74y
    val = (pv + tv - NET_DEBT + TRA_NET) / SH
    if verbose:
        for r_ in rows[:5]:
            cap = 5000.0 if r_[0] <= 2027 else CAPACITY       # PTS expansion online Q4 FY27
            print(f"  FY{r_[0]} rev {r_[1]:7.0f} util {r_[1]/cap*100:4.0f}% adjEBITDA% {r_[2]*100:5.1f} adjEPS {r_[3]:5.2f} dNWC {r_[4]:6.0f} uFCF {r_[5]:6.0f}")
        print(f"  PV explicit+fade {pv:.0f}  TV {tv:.0f}  value/share {val:.2f}  (TV share {tv/(pv+tv)*100:.0f}%)")
    return val, rows

S = {
 'Bull: supercycle (WoodMac ~34% market + share gains; nears $5.8B capacity by FY30; margin 27%)':
   dict(dc_g=[1.15, .50, .32, .20], grid_g=[.55, .35, .22, .14], ind_g=[.18, .15, .12, .10],
        ebitda_m=[.245, .26, .27, .27], term_m=.25),
 'Base: FY27 = guide/consensus; FY28 = FY27 bookings flat y/y (~+28%); then fade to market as rival capacity lands':
   dict(dc_g=[1.05, .32, .16, .08], grid_g=[.50, .25, .14, .08], ind_g=[.16, .12, .08, .06],
        ebitda_m=[.24, .25, .245, .235], term_m=.20),   # R3: 21%->20% (POWL base rate)
 'Bear: FY27 at guide low, FY28 flat, price normalizes (-10%) as Siemens/Eaton/Hitachi capacity lands; deposits unwind':
   dict(dc_g=[.95, .00, -.10, .03], grid_g=[.40, .03, .00, .03], ind_g=[.10, .00, -.03, .03],
        ebitda_m=[.235, .21, .185, .175], term_m=.155, nwc_path=[.13, .15, .16, .16]),   # R3: 16.5%->15.5%
 'Severe bear: AI capex bust FY28-29 (rev -22%/-25%), margin to 10% (POWL FY11/FY17 analog), deposits unwind':
   dict(dc_g=[.95, -.28, -.35, .05], grid_g=[.40, -.05, -.05, .04], ind_g=[.10, -.10, -.08, .04],
        ebitda_m=[.235, .18, .11, .10], term_m=.10, nwc_path=[.14, .19, .22, .22]),   # R3: trough 13%->10-11% (POWL FY11/FY17)
}
W = [0.20, 0.45, 0.25, 0.10]

if __name__ == '__main__':
    print(f"FPS model | price ${PRICE} | shares {SH:.1f}M | mkt cap ${PRICE*SH/1000:.2f}B | EV ${(PRICE*SH+NET_DEBT)/1000:.2f}B")
    print(f"  EV/FY26 adj EBITDA {(PRICE*SH+NET_DEBT)/322.9:.1f}x | EV/FY27 guide-mid EBITDA {(PRICE*SH+NET_DEBT)/600:.1f}x | P/FY27 adj EPS mid {PRICE/1.33:.1f}x")
    res = {}
    for k, v in S.items():
        print(k); val, rows = run(**v, verbose=True); res[k] = val
    pw = sum(a * b for a, b in zip(res.values(), W))
    print(f"prob-weighted (20/45/25/10) @10%: {pw:.2f}")

    print("\nGRID value/share @10%: rows = through-cycle (FY35) adj EBITDA margin, cols = FY26-30 revenue CAGR")
    cagrs = [0.0, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35]
    print("margin | " + " ".join(f"{c*100:+5.0f}%" for c in cagrs))
    for m in [0.13, 0.16, 0.19, 0.21, 0.23, 0.25, 0.27]:
        line = []
        for c in cagrs:
            g = [c] * 4
            mp = [.24, (0.24 + m) / 2, m, m]
            line.append(run(dc_g=g, grid_g=g, ind_g=g, ebitda_m=mp, term_m=m)[0])
        print(f" {m*100:4.0f}% | " + " ".join(f"{v:6.1f}" for v in line))

    print()
    for r in [0.08, 0.09, 0.10, 0.11, 0.12, 0.13, 0.14]:
        globals()['R'] = r
        vals = [run(**x)[0] for x in S.values()]
        print(f"WACC {r*100:.0f}%: " + " | ".join(f"{k.split(':')[0]} {v:.1f}" for k, v in zip(S, vals)))
    globals()['R'] = 0.10

    # exit-multiple cross-check on FY28 adj EPS (value at end-FY27, discounted 0.74y)
    for k, v in S.items():
        e28 = run(**v)[1][1][3]
        print(f"{k.split(':')[0]}: FY28 adj EPS {e28:.2f} -> x15 {e28*15/1.1**0.74:.1f} x20 {e28*20/1.1**0.74:.1f} x25 {e28*25/1.1**0.74:.1f} x30 {e28*30/1.1**0.74:.1f} (PV)")

    # R4: STREET path (Yahoo earningsTrend 2026-10-05, 12 analysts, scraped): FY27 $2,545M / $1.35; FY28 $3,401M / $2.01.
    # Back-solved FY28 adj EBITDA margin ~25.8%. Then the same fade as base (FY29 +15%, FY30 +8%, through-cycle 20%).
    st_v, st_rows = run(dc_g=[.792, .336, .15, .08], grid_g=[.792, .336, .15, .08], ind_g=[.792, .336, .15, .08],
                        ebitda_m=[.24, .258, .25, .24], term_m=.20)
    print(f"\nSTREET path: FY27 rev {st_rows[0][1]:.0f} EPS {st_rows[0][3]:.2f} | FY28 rev {st_rows[1][1]:.0f} EPS {st_rows[1][3]:.2f} | DCF @10% ${st_v:.1f} | FY28 EPS x24 = ${st_rows[1][3]*24:.1f}")

    # BAM 12-month lens: price ~Oct-2027 = FY28 adj EPS x forward P/E (peer fwd P/E 22-32x: HUBB 22, ETN 29, NVT 29, POWL 31, VRT 32;
    # stockanalysis 2026-10-05, scraped). Multiples are judgment: bull holds 30x, base 24x, bear 18x, severe 14x.
    print("\n12-MONTH PRICE (FY28 adj EPS x fwd P/E at Oct-2027)")
    pe = [30, 24, 18, 14]; tgt = []
    for (k, v), m in zip(S.items(), pe):
        e28 = run(**v)[1][1][3]; tgt.append(e28 * m)
        print(f"  {k.split(':')[0]}: {e28:.2f} x {m} = ${e28*m:.1f} ({(e28*m/PRICE-1)*100:+.0f}%)")
    pt = sum(a * b for a, b in zip(tgt, W))
    print(f"  prob-weighted 12-mo value ${pt:.1f} ({(pt/PRICE-1)*100:+.0f}% vs ${PRICE})")

    print("\nHURDLE TABLE (weights 20/45/25/10)")
    for r in [0.10, 0.12, 0.14]:
        globals()['R'] = r
        v = [run(**x)[0] for x in S.values()]
        pwr = sum(a * b for a, b in zip(v, W))
        print(f"  {r*100:.0f}%: bull {v[0]:.1f} base {v[1]:.1f} bear {v[2]:.1f} severe {v[3]:.1f} | prob-wtd {pwr:.1f}")
    for target in (PRICE, 30.0, 25.0, 20.0):
        lo, hi = 0.05, 0.25
        for _ in range(50):
            mid = (lo + hi) / 2; globals()['R'] = mid
            if run(**S[list(S)[1]])[0] > target: lo = mid
            else: hi = mid
        print(f"  base case = ${target:.2f} at hurdle {mid*100:.1f}%")
    globals()['R'] = 0.10
