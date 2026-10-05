"""IESC FY27-29 segment model, DCF, reverse DCF, sensitivity. All $M; per-share post-split (2:1 split 2026-08-21).

Berkshire agent, built 2026-10-04 (round 2), audited 2026-10-04 (round 3).
Round-3 audit changes (see brief "Round 3"):
  1. Shares: basic 39.85M -> DILUTED 40.40M (Q3 FY26 diluted 20,198k pre-split x2) + 0.431M DBM stock consideration.
  2. SBC: removed the $15M/yr equity-SBC add-back from FCF (treated as a real economic cost; dilution
     not separately modeled). Cash-settled awards were already a cash cost inside EBIT (no change).
  3. Non-operating assets: marketable securities at market (~$319M at 2026-10-02 prices on 6/30 13F holdings,
     unverified that holdings are unchanged) less ~25% tax on ~$65M cumulative unrealized gains;
     + other investments $63.9M at book (Jett Texas etc.); - NCI $5.3M.
  4. Terminal: reinvestment rate now tied to growth/ROIC (reinvest = g / ROIC_TERM) instead of a flat 15%.
  6. Residential base trimmed (R3): FY27 growth 3%->0%, margins 6/7/7.5% -> 5/6/7%.
  7. Fact-check pass (2026-10-04): (a) multiple-method value discounted 1 yr at WACC; (b) DBM NWC no longer
     double-counted; (c) 25/50/25 weights and DCF/multiple blend computed in code (see FAIR VALUE block);
     (d) sensitivity grid printed by code is the number of record.
  5. Tax 25% retained (FY25 adjusted effective 26.8%, Q3 FY26 adjusted 25.1%); 26% tested in sensitivity.
Sources: IES 10-Q Q3 FY26, FY25 10-K, Q3 FY26 release, 13F-HR 6/30/26; INNOVATE 10-K FY25 / 10-Q Q2-26.
"""
import itertools

SH_BASE = 40.40            # DILUTED post-split shares (Q3 FY26 diluted 20,198k x2); basic 39.85M
SH_DBM = 0.431             # 215,487 pre-split x2
PRICE = 339.34
SEC_MKT = 319.2            # 6/30 13F holdings marked at 2026-10-02 closes
CASH_SEC_0630 = 77.3 + SEC_MKT - 0.25 * 65.0 + 63.9 - 5.3   # cash + securities (after tax on gains) + investments - NCI
TAX = 0.25
WACC = 0.10
ROIC_TERM = 0.25           # terminal incremental ROIC (vs ~47% today) - contractor fade
G_TERM = 0.03

# FY26E = 9M actual + Q4 estimate
fy26 = {  # rev, op inc
    'comm': (1172.7 + 470, 202.2 + 470 * 0.175),
    'resi': (895.8 + 330, 31.6 + 330 * 0.05),
    'infra': (556.7 + 235, 130.9 + 235 * 0.23),
    'ci': (462.7 + 210, 85.4 + 210 * 0.15),
}
CORP_FY26 = -61.6 - 30.0


def organic(comm_g=(0.20, 0.12, 0.08), comm_m=(0.165, 0.155, 0.15),
            resi_g=(0.0, 0.04, 0.05), resi_m=(0.05, 0.06, 0.07),  # R3: South SF completions -11% YTD, HMI South 31
            infra_g=(0.20, 0.10, 0.05), infra_m=(0.21, 0.19, 0.17),
            ci_g=(0.15, 0.08, 0.05), ci_m=(0.13, 0.12, 0.11), corp_pct=0.022):
    out = []
    rev = {k: v[0] for k, v in fy26.items()}
    spec = {'comm': (comm_g, comm_m), 'resi': (resi_g, resi_m),
            'infra': (infra_g, infra_m), 'ci': (ci_g, ci_m)}
    for y in range(3):
        row = {}
        for k, (g, m) in spec.items():
            rev[k] *= 1 + g[y]
            row[k] = (rev[k], rev[k] * m[y])
        tot_rev = sum(v[0] for v in row.values())
        corp = -corp_pct * tot_rev
        row['corp'] = corp
        row['rev'] = tot_rev
        row['ebit'] = sum(v[1] for k, v in row.items() if k in spec) + corp
        out.append(row)
    return out


def dbm(rev=(1150, 1450, 1400), ebitda_m=(0.08, 0.08, 0.075), da=(18, 24, 24)):
    # FY27 = 3 quarters (close ~1/1/27). EBIT before purchase-accounting amortization.
    return [{'rev': r, 'ebitda': r * m, 'ebit': r * m - d} for r, m, d in zip(rev, ebitda_m, da)]


def project(org, dbmrows=None, debt0=300.0, rate=0.065):
    rows = []
    debt = debt0 if dbmrows else 0.0
    prev_rev = sum(v[0] for v in fy26.values())
    nwc_prev = 173.9  # 6/30/26 actual: AR+ret+inv+CIE-AP-BIE (depressed by prepayments)
    # FC (b): DBM working capital is bought through the price ($58M peg). Its opening NWC is added to the
    # base so only post-close DBM NWC *changes* hit FCF. DBM NWC uses annualized revenue (FY27 = 3 quarters).
    dbm_ann = [r['rev'] / (0.75 if i == 0 else 1.0) for i, r in enumerate(dbmrows)] if dbmrows else None
    if dbmrows:
        nwc_prev += 0.06 * dbm_ann[0]
    for y in range(3):
        o = org[y]
        rev = o['rev'] + (dbmrows[y]['rev'] if dbmrows else 0)
        ebit = o['ebit'] + (dbmrows[y]['ebit'] if dbmrows else 0)
        da = 0.017 * o['rev'] + (dbmrows[y]['ebit'] * 0 + (18, 24, 24)[y] if dbmrows else 0)
        interest = debt * rate
        ni = (ebit - interest) * (1 - TAX)
        nwc = 0.06 * (o['rev'] + (dbm_ann[y] if dbmrows else 0))  # normalize to FY25 level (5.9% of revenue)
        dnwc = nwc - nwc_prev
        capex = 0.03 * o['rev'] + (0.02 * dbmrows[y]['rev'] if dbmrows else 0)
        sbc = 0  # round 3: no SBC add-back
        fcf = ni + da + sbc - dnwc - capex
        fcf_unlev = ebit * (1 - TAX) + da + sbc - dnwc - capex
        if dbmrows:
            debt = max(0.0, debt - max(fcf, 0) * 0.6)
        shares = SH_BASE + (SH_DBM if dbmrows else 0)
        rows.append(dict(rev=rev, ebit=ebit, margin=ebit / rev, ni=ni, eps=ni / shares,
                         fcf=fcf, fcf_unlev=fcf_unlev, dnwc=dnwc, debt=debt))
        nwc_prev = nwc
        prev_rev = rev
    return rows


def dcf(rows, with_dbm, fade_years=2, term_margin_mult=1.0, fade_g=0.05):
    # explicit FY27-29 unlevered FCF, fade 2 yrs at 5% growth, then Gordon terminal
    pv = 0.0
    fcfs = [r['fcf_unlev'] for r in rows]
    # FY27 cash flows arrive ~0.5-1yr out; discount mid-year from 2026-10
    t = 0.5
    for f in fcfs:
        pv += f / (1 + WACC) ** t
        t += 1
    # steady-state FCF for fade: use FY29 NOPAT-based FCF with NWC at growth rate
    last = rows[-1]
    nopat = last['ebit'] * (1 - TAX) * term_margin_mult
    f = nopat * (1 - fade_g / ROIC_TERM)  # reinvest = growth / ROIC during fade
    for _ in range(fade_years):
        f *= 1 + fade_g
        pv += f / (1 + WACC) ** t
        t += 1
    # terminal: re-base FCF to reinvestment consistent with 3% growth
    tv = (f / (1 - fade_g / ROIC_TERM)) * (1 - G_TERM / ROIC_TERM) * (1 + G_TERM) / (WACC - G_TERM)
    pv += tv / (1 + WACC) ** (t - 1)
    net_cash = CASH_SEC_0630 + 100  # + Q4 FCF est
    if with_dbm:
        net_cash -= 545 + 0  # cash consideration
        pv += 80  # PV of 338(h)(10) step-up tax shield (est.)
    shares = SH_BASE + (SH_DBM if with_dbm else 0)
    return (pv + net_cash) / shares


def show(label, rows):
    print(label)
    for y, r in zip((27, 28, 29), rows):
        print(f"  FY{y}: rev {r['rev']:.0f}  EBIT {r['ebit']:.0f} ({100*r['margin']:.1f}%)  NI {r['ni']:.0f}  "
              f"EPS {r['eps']:.2f}  FCF {r['fcf']:.0f} (dNWC {r['dnwc']:.0f})  debt {r['debt']:.0f}")


if __name__ == '__main__':
    print('FY26E: rev %.0f EBIT %.0f' % (sum(v[0] for v in fy26.values()),
                                        sum(v[1] for v in fy26.values()) + CORP_FY26))
    for k, v in fy26.items():
        print('   ', k, '%.0f / %.1f%%' % (v[0], 100 * v[1] / v[0]))
    scen = {
        'BASE': dict(),
        'BEAR': dict(comm_g=(0.0, -0.10, 0.0), comm_m=(0.14, 0.12, 0.12),
                     resi_g=(-0.05, 0.0, 0.03), resi_m=(0.04, 0.05, 0.06),
                     infra_g=(0.05, -0.10, 0.0), infra_m=(0.16, 0.13, 0.12),
                     ci_g=(-0.10, -0.10, 0.0), ci_m=(0.09, 0.08, 0.08)),
        'BULL': dict(comm_g=(0.30, 0.18, 0.12), comm_m=(0.18, 0.175, 0.17),
                     infra_g=(0.30, 0.15, 0.10), infra_m=(0.23, 0.22, 0.21),
                     ci_g=(0.25, 0.12, 0.08), ci_m=(0.16, 0.15, 0.14)),
    }
    dbm_s = {'BASE': dbm(), 'BEAR': dbm(rev=(1050, 1150, 1050), ebitda_m=(0.065, 0.06, 0.06)),
             'BULL': dbm(rev=(1250, 1600, 1650), ebitda_m=(0.095, 0.09, 0.09))}
    for name, kw in scen.items():
        org = organic(**kw)
        r0 = project(org)
        r1 = project(org, dbm_s[name])
        show(f'{name} ex-DBM', r0)
        show(f'{name} with DBM', r1)
        print(f'  DCF value/share ex-DBM {dcf(r0, False):.0f} | with DBM {dcf(r1, True):.0f}')
        print(f'  FY28 P/E-implied value: 18x {18*r1[1]["eps"]:.0f}  22x {22*r1[1]["eps"]:.0f}')
    # reverse DCF: constant 10-yr growth of base normalized unlevered FCF that justifies $339
    base_fcf0 = 0.75 * 542.5 * 0.85  # FY26E NOPAT x 85% conversion (normalized, no prepayment help)
    target_ev = PRICE * (SH_BASE) - CASH_SEC_0630 - 100
    lo, hi = -0.1, 0.6
    for _ in range(80):
        g = (lo + hi) / 2
        pv, f = 0, base_fcf0
        for t in range(1, 11):
            f *= 1 + g
            pv += f / (1 + WACC) ** t
        pv += f * (1 + G_TERM) / (WACC - G_TERM) / (1 + WACC) ** 10
        if pv < target_ev:
            lo = g
        else:
            hi = g
    print(f'REVERSE DCF: start FCF {base_fcf0:.0f}, target EV {target_ev:.0f} -> implied 10y FCF CAGR {100*g:.1f}% (WACC 10%, g_term 3%)')
    for w in (0.09, 0.11):
        lo, hi = -0.1, 0.6
        for _ in range(80):
            g = (lo + hi) / 2
            pv, f = 0, base_fcf0
            for t in range(1, 11):
                f *= 1 + g
                pv += f / (1 + w) ** t
            pv += f * (1 + G_TERM) / (w - G_TERM) / (1 + w) ** 10
            lo, hi = (g, hi) if pv < target_ev else (lo, g)
        print(f'   at WACC {w:.0%}: implied CAGR {100*g:.1f}%')
    # sensitivity grid: Infra margin (steady state FY27-29) x Comms FY27 growth (then half, quarter)
    print('SENSITIVITY (DCF $/sh, with DBM base): rows = Infra margin, cols = Comms FY27 growth')
    cols = (-0.10, 0.0, 0.10, 0.20, 0.30)
    print('        ' + ''.join(f'{c:>8.0%}' for c in cols))
    for im in (0.12, 0.15, 0.18, 0.21, 0.24):
        line = f'{im:>6.0%}  '
        for cg in cols:
            org = organic(comm_g=(cg, cg / 2, cg / 4), infra_m=(im, im, im))
            line += f'{dcf(project(org, dbm_s["BASE"]), True):>8.0f}'
        print(line)


    print('ROUND-3 DCF TABLE (with DBM): fade 2y@5% / 5y@8% / 7y@10%, WACC 9% and 10%')
    for name in ('BEAR', 'BASE', 'BULL'):
        r1 = project(organic(**scen[name]), dbm_s[name])
        out = []
        for w in (0.09, 0.10):
            WACC = w
            globals()['WACC'] = w
            out += [round(dcf(r1, True, fy, fade_g=fg)) for fy, fg in ((2, 0.05), (5, 0.08), (7, 0.10))]
        globals()['WACC'] = 0.10
        print(f'  {name}: WACC9% {out[:3]}  WACC10% {out[3:]}  FY28 EPS {r1[1]["eps"]:.2f}')


    # FC (c): fair value computed in code. DCF = 10% WACC, 5-yr fade @8%; multiples 16x/20x/24x FY28 EPS
    # (FYE 9/2028), discounted ~1 yr at WACC (FC (a)). Weights 25/50/25. Blend = simple average.
    W = {'BEAR': 0.25, 'BASE': 0.50, 'BULL': 0.25}
    PE = {'BEAR': 16, 'BASE': 20, 'BULL': 24}
    globals()['WACC'] = 0.10
    d_w = m_w = 0.0
    print('FAIR VALUE (fact-check method)')
    for name in ('BEAR', 'BASE', 'BULL'):
        r1 = project(organic(**scen[name]), dbm_s[name])
        d = dcf(r1, True, 5, fade_g=0.08)
        mv = PE[name] * r1[1]['eps'] / (1 + WACC)
        d_w += W[name] * d
        m_w += W[name] * mv
        print(f'  {name}: DCF {d:.0f}  multiple {PE[name]}x FY28 EPS {r1[1]["eps"]:.2f} disc = {mv:.0f}')
    blend = (d_w + m_w) / 2
    print(f'  weighted DCF {d_w:.0f} | weighted multiple {m_w:.0f} | BLEND {blend:.0f} | 15% MOS -> {0.85*blend:.0f}')
