"""IESC FY27-29 segment model, DCF, reverse DCF, sensitivity. All $M; per-share post-split."""
import itertools

SH_BASE = 39.85            # post-split shares (stockanalysis 2026-10-02)
SH_DBM = 0.431             # 215,487 pre-split x2
PRICE = 339.34
CASH_SEC_0630 = 77.3 + 310.6
TAX = 0.25
WACC = 0.10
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
            resi_g=(0.03, 0.05, 0.05), resi_m=(0.06, 0.07, 0.075),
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
    for y in range(3):
        o = org[y]
        rev = o['rev'] + (dbmrows[y]['rev'] if dbmrows else 0)
        ebit = o['ebit'] + (dbmrows[y]['ebit'] if dbmrows else 0)
        da = 0.017 * o['rev'] + (dbmrows[y]['ebit'] * 0 + (18, 24, 24)[y] if dbmrows else 0)
        interest = debt * rate
        ni = (ebit - interest) * (1 - TAX)
        nwc = 0.06 * rev  # normalize to FY25 level (5.9% of revenue)
        dnwc = nwc - nwc_prev
        capex = 0.03 * o['rev'] + (0.02 * dbmrows[y]['rev'] if dbmrows else 0)
        sbc = 15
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


def dcf(rows, with_dbm, fade_years=2, term_margin_mult=1.0):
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
    f = nopat * 0.85  # reinvestment ~15% of NOPAT to grow ~4-5% at high ROIC
    for _ in range(fade_years):
        f *= 1.05
        pv += f / (1 + WACC) ** t
        t += 1
    tv = f * (1 + G_TERM) / (WACC - G_TERM)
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
