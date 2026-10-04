# TPL three-segment DCF on the NYMEX strip. Berkshire round 3 (audited), 2026-10-04.
# Deterministic: no network, no randomness. Run:  python tpl_model.py
# All inputs cited inline. $ in USD; volumes per day. Valuation date 2026-10-04.
#
# ROUND 3 AUDIT FIXES vs round-2 scratchpad model (dcf2.py):
#  F1 shares: 68.975M basic outstanding -> 69.035M diluted (Q2-26 10-Q diluted weighted avg, post 3:1 split 2025-12-22).
#  F2 tax: 21.0% -> 21.1% (FY25 effective: 128,953 / 610,329 = 21.1%, FY25 10-K). Cost depletion only: TPL is far above
#     the 1,000 bbl/d percentage-depletion cap, so no statutory-depletion shield is modeled beyond book DD&A ~$65M/yr.
#  F3 royalty terminal: perpetual -1% Gordon -> FINITE RUNOFF. After 2036 royalty cash declines ROY_RUNOFF/yr (base -6%)
#     for 30 years, then zero. A depleting royalty with ~10y sub-$40 inventory should not carry a perpetuity.
#  F4 water terminal: PW royalties perpetual +1% -> runoff -4%/yr x40y (produced water outlives oil as water-oil ratio
#     rises with well age, Midland deck WOR chart). Water sales (frac water) -2% perpetual -> -10%/yr x20y (ends with completions).
#  F5 easements terminal: +2% perpetual -> +1.5% perpetual (renewals at greater of 115%/CPI per 10y term, Q2-26 deck;
#     ~22% of SLEM is drilling-linked caliche/wellbore, so a haircut vs the escalator).
#  F6 missing Q3-26: round 2 started cash flows at Q4-26 but used 6/30/26 net cash, silently dropping Q3-26.
#     Add estimated Q3-26 FCF ($150M, estimate: Q2 $155.5M at $97.55 oil vs Q3 WTI avg ~$87) less the Sept-15 dividend
#     already paid ($0.60 x 68.97M = $41.4M).
#  F7 discount-rate logic documented (see DISC block). Zero debt => WACC = cost of equity.
#
SH_DIL = 69.035e6                         # Q2-26 10-Q diluted weighted average shares
TAX = 0.211                               # FY25 effective tax rate
NET_CASH_0630 = 248.6e6                   # 10-Q 6/30/26 cash; revolver undrawn
Q3_FCF_EST = 150e6; Q3_DIV = 0.60 * 68.975e6
OTHER = 50e6 + 20.4e6                     # Bolt equity at cost (8-K 2025-12-17) + Kilby financing receivable (10-Q)
# DISC: rf 10y UST 5.24% (FRED DGS10, 2026-10-01). Damodaran Jan-2026 E&P unlevered beta corrected for cash 0.58;
# TPL 5y beta 0.59 (stockanalysis). ERP 4.25-5.0% (assumption, Damodaran-style implied range). CAPM = 7.7-8.2%.
# Central 8.5% adds ~0.5% for single-basin / few-operator concentration and a commodity tail that market beta understates.
# 7.5% = below CAPM (generous); 9.5% = conservative.
DISCS = (0.075, 0.085, 0.095)

# Strip annual averages from NYMEX settles via Yahoo (2026-10-02/04). Q4-26 = avg(CLX26, CLZ26).
WTI = {2026: 90.6, 2027: 80.7, 2028: 71.6, 2029: 67.9, 2030: 63.0, 2031: 60.5}
HH  = {2026: 3.16, 2027: 3.29, 2028: 3.80, 2029: 3.81, 2030: 3.78, 2031: 3.60}
WAHA_BASIS = {2026: -3.5, 2027: -1.9, 2028: -1.0}   # assumption; Aegis May-26: summer-27 Waha basis ~ -$1.98

def prices(y, lr_wti, lr_hh=3.75):
    if y <= 2028:
        w = WTI[y]
    else:  # glide from 2028 strip to long-run by 2031, flat nominal after
        w = WTI[2028] + (lr_wti - WTI[2028]) * min(1, (y - 2028) / 3)
    gas = max(0.0, HH.get(y, lr_hh) + WAHA_BASIS.get(y, -0.8) - 0.1)  # realized ~ Waha +0.9 -1.0 deducts (conservative)
    return w, gas

BASE = dict(lr_wti=65, g_roy=(0.05, 0.0), g_pw=(0.08, 0.03), g_ws=(0.03, 0.0), g_sl=(0.05, 0.03),
            roy_runoff=-0.06, pw_runoff=-0.04, ws_runoff=-0.10, sl_term=0.015)
SCEN = {
 'BEAR': dict(lr_wti=55, g_roy=(0.0, -0.04), g_pw=(0.02, -0.02), g_ws=(-0.03, -0.05), g_sl=(0.0, -0.01),
              roy_runoff=-0.08, pw_runoff=-0.06, ws_runoff=-0.15, sl_term=0.0),
 'BASE': BASE,
 'BULL': dict(lr_wti=75, g_roy=(0.09, 0.03), g_pw=(0.11, 0.05), g_ws=(0.05, 0.02), g_sl=(0.10, 0.05),
              roy_runoff=-0.04, pw_runoff=-0.02, ws_runoff=-0.08, sl_term=0.02),
 'BLUE': dict(lr_wti=80, g_roy=(0.13, 0.06), g_pw=(0.15, 0.07), g_ws=(0.08, 0.03), g_sl=(0.18, 0.10),
              roy_runoff=-0.03, pw_runoff=-0.01, ws_runoff=-0.06, sl_term=0.025),
}
OPTION = {'BEAR': 0, 'BASE': 15, 'BULL': 40, 'BLUE': 60}   # $/sh, data-center/desal/power options (not modelable)
WEIGHT = {'BEAR': .20, 'BASE': .45, 'BULL': .25, 'BLUE': .10}

def runoff_factor(r, g, n):
    """PV multiple (at time of last explicit year) of a cash stream growing g for n years at discount r."""
    q = (1 + g) / (1 + r)
    return q * (1 - q ** n) / (1 - q)

def value(disc=0.085, lr_wti=65, g_roy=(0.05, 0.0), g_pw=(0.08, 0.03), g_ws=(0.03, 0.0), g_sl=(0.05, 0.03),
          roy_runoff=-0.06, pw_runoff=-0.04, ws_runoff=-0.10, sl_term=0.015, verbose=False):
    oil, ngl, gas = 14.07, 12.55, 78.7                 # Q2-26 PR: 1,280 MBbl / 1,142 MBbl / 7,161 MMcf over 91 days
    pw_mbd, pw_rate = 4.872, 37.075e6 / 443.337e6       # Q2-26 PW volume (mmbbl/d) and $/bbl
    ws_mbd, ws_px, ws_cost = 0.700, 0.61, 0.192         # FY25: $169.7M / 763 kbbl/d; water-service exp $53.5M / bbl
    sl, overhead, capex = 85e6, 104e6, 45e6             # SLEM run-rate; cash overhead incl SBC (H1-26 x2); water capex
    seg = {'roy': 0.0, 'water': 0.0, 'slem': 0.0}
    years = [2026.75] + list(range(2027, 2037))
    rows = []
    for i, y in enumerate(years):
        frac = 0.25 if i == 0 else 1.0
        t = 0.125 if i == 0 else (y - 2026.75) + 0.5
        yi = int(y)
        if i > 0:
            ph = 0 if yi <= 2031 else 1
            for _ in (0,):
                oil *= 1 + g_roy[ph]; ngl *= 1 + g_roy[ph]; gas *= 1 + g_roy[ph]
            pw_mbd *= 1 + g_pw[ph]; pw_rate *= 1.02; ws_mbd *= 1 + g_ws[ph]; sl *= 1 + g_sl[ph]
            overhead *= 1.04; capex *= 1.02
        w, gp = prices(yi, lr_wti)
        roy = 365e3 * frac * (oil * w * 0.99 + ngl * w * 0.30 + gas * gp)
        pw = 365e6 * frac * pw_mbd * pw_rate
        ws = 365e6 * frac * ws_mbd * ws_px
        wsc = 365e6 * frac * ws_mbd * ws_cost
        oh = overhead * frac
        dda = 65e6 * frac
        e = {'roy': roy * 0.98 - 0.45 * oh,                    # 2% ad valorem on royalties
             'water': pw + ws - wsc - 0.35 * oh,
             'slem': sl * frac - 0.20 * oh}
        df = (1 + disc) ** t
        for k in e:
            share = e[k] / sum(e.values())
            tax_k = TAX * (sum(e.values()) - dda) * share
            cap_k = capex * frac if k == 'water' else 0.0
            seg[k] += (e[k] - tax_k - cap_k) / df
        rows.append((y, w, gp, roy, pw + ws, sl * frac, sum(e.values()) + 0.0,
                     sum(e.values()) - TAX * (sum(e.values()) - dda) - capex * frac))
        last_e, last_t = e, t
    # terminal / runoff on 2036 after-tax segment cash
    tot = sum(last_e.values())
    at = {k: (last_e[k] - TAX * (tot - 65e6) * last_e[k] / tot - (capex if k == 'water' else 0)) for k in last_e}
    pw_share = pw / (pw + ws)
    tv = {
        'roy': at['roy'] * runoff_factor(disc, roy_runoff, 30),
        'water': at['water'] * (pw_share * runoff_factor(disc, pw_runoff, 40) + (1 - pw_share) * runoff_factor(disc, ws_runoff, 20)),
        'slem': at['slem'] * (1 + sl_term) / (disc - sl_term),
    }
    for k in tv:
        seg[k] += tv[k] / (1 + disc) ** last_t
    cash = NET_CASH_0630 + Q3_FCF_EST - Q3_DIV + OTHER
    total = sum(seg.values()) + cash
    if verbose:
        for r in rows:
            print(f"{r[0]:>7}: WTI {r[1]:5.1f} gas {r[2]:4.2f} | roy ${r[3]/1e6:5.0f}M water ${r[4]/1e6:4.0f}M slem ${r[5]/1e6:4.0f}M | seg EBITDA ${r[6]/1e6:5.0f}M FCF ${r[7]/1e6:5.0f}M")
        tvsum = sum(tv[k] / (1 + disc) ** last_t for k in tv)
        print("  per share: " + ", ".join(f"{k} ${v/SH_DIL:.1f}" for k, v in seg.items()) +
              f", cash+other ${cash/SH_DIL:.1f} | terminal/runoff share {tvsum/(total-cash):.0%}")
    return total / SH_DIL

def irr(price, **kw):
    lo, hi = 0.01, 0.25
    for _ in range(80):
        m = (lo + hi) / 2
        if value(disc=m, **kw) > price: lo = m
        else: hi = m
    return m

if __name__ == "__main__":
    print("BASE, 8.5%:"); b = value(verbose=True, **BASE); print(f"  => core ${b:,.0f}/sh (+${OPTION['BASE']} optionality)\n")
    print("Scenario x discount (incl. optionality) and probability-weighted:")
    for d in DISCS:
        v = {k: value(disc=d, **SCEN[k]) + OPTION[k] for k in SCEN}
        pwv = sum(WEIGHT[k] * v[k] for k in v)
        print(f"  {d:.1%}: " + "  ".join(f"{k} ${x:,.0f}" for k, x in v.items()) + f"  | prob-wtd ${pwv:,.0f}")
    print("\nImplied IRR (ex-optionality):")
    for p in (340.19, 225, 195, 175, 150):
        print(f"  ${p:>6}: BASE {irr(p - OPTION['BASE'], **BASE):.1%}  BULL {irr(p - OPTION['BULL'], **SCEN['BULL']):.1%}  BLUE {irr(p - OPTION['BLUE'], **SCEN['BLUE']):.1%}")
    print("\nSensitivity, 8.5%, value/sh: rows long-run WTI; cols PW growth 2027-31 (half through 2036)")
    cols = (0.0, 0.04, 0.08, 0.12, 0.16)
    print("  WTI\\PW  " + "  ".join(f"{c:>5.0%}" for c in cols))
    for lr in (55, 60, 65, 70, 75, 80, 85):
        print(f"  ${lr:<6} " + "  ".join(f"${value(**{**BASE, 'lr_wti': lr, 'g_pw': (c, c / 2)}):>4,.0f}" for c in cols))
    print("\nRoyalty runoff sensitivity (BASE, 8.5%):")
    for r in (-0.03, -0.04, -0.06, -0.08, -0.12):
        print(f"  runoff {r:.0%}/yr: ${value(**{**BASE, 'roy_runoff': r}):,.0f}")
    print("  (round-2 equivalent perpetual -1%: compare ~$133 core in round 2)")
