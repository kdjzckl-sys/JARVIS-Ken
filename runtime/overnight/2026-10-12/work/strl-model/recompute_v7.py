"""Independent recompute of STRL v7 from TYPED INPUTS ONLY (no formula outputs used as inputs).
Recomputes: peer multiples and stats, our 2026E/2027E adj. EPS (full operating build), Ke, the target and upside,
the DCF (both methods), the scenario expected value, the sensitivity grid; ties each to the workbook's
recalculated values; then the v6 -> v7 bridge and the segment-GM what-if.
"""
import statistics as st
import openpyxl

V7 = 'C:/Users/lionelke/Downloads/JARVIS/os/career/strl-valuation/STRL_PE_Comps_DCF_v7.xlsx'
V6 = 'C:/Users/lionelke/Downloads/JARVIS/os/career/strl-valuation/STRL_PE_Comps_DCF_v6.xlsx'
wb = openpyxl.load_workbook(V7, data_only=True)
PB, MD, CO, WA, DC, SU, SC = (wb[s] for s in ['Peer Build', 'Market Data', 'Comps', 'WACC', 'DCF', 'Summary', 'Scenarios'])
fails = []


def tie(name, mine, book, tol=0.005):
    ok = abs(mine - book) <= tol
    if not ok:
        fails.append(name)
    print(f"{'OK ' if ok else 'XX '} {name:<52} recompute {mine:>14,.6f}  workbook {book:>14,.6f}  diff {mine - book:+.2e}")


def xl_quartile(vals, q):  # Excel QUARTILE (inclusive)
    v = sorted(vals); n = len(v); pos = (n - 1) * q / 4; lo = int(pos); fr = pos - lo
    return v[lo] + (v[min(lo + 1, n - 1)] - v[lo]) * fr


def g(ws, ref):
    return ws[ref].value


# ---------------- inputs: peers (typed cells only)
peers = {'EME': (18, 43, 29), 'FIX': (19, 44, 30), 'IESC': (20, 45, 31), 'MYRG': (22, 47, 33), 'MTZ': (23, 48, 34)}
pe26, pe27, evx26, evx27, ev_model, beta_u = {}, {}, {}, {}, {}, {}
for t, (rb, rd, rc) in peers.items():
    px, sh, debt, cash, nci, inv = (g(PB, f'{c}{rb}') for c in 'CDFGHI')
    pe1, pe2, ev_bbg, m1, m2 = g(PB, f'F{rd}'), g(PB, f'G{rd}'), g(PB, f'D{rd}'), g(PB, f'I{rd}'), g(PB, f'J{rd}')
    w = g(PB, f'R{rc}')
    eps1, eps2 = px / pe1, px / pe2
    eps26 = w * eps1 + (1 - w) * eps2
    pe26[t], pe27[t] = px / eps26, px / eps2
    ebitda1, ebitda2 = ev_bbg / m1, ev_bbg / m2
    eb26 = w * ebitda1 + (1 - w) * ebitda2
    ev = px * sh + debt - cash + (nci - inv)
    ev_model[t] = ev
    evx26[t], evx27[t] = ev / eb26, ev / ebitda2
    beta_u[t] = g(PB, f'L{rb}') / (1 + (1 - 0.25) * debt / (px * sh))
pe27_mean = st.mean(pe27.values())
tie('Peer mean P/E 2027E (Comps P18)', pe27_mean, g(CO, 'P18'))
tie('Peer median P/E 2027E (Comps P19)', st.median(pe27.values()), g(CO, 'P19'))
tie('Peer 25th pct P/E 2027E (Comps P20)', xl_quartile(list(pe27.values()), 1), g(CO, 'P20'))
tie('Peer 75th pct P/E 2027E (Comps P17)', xl_quartile(list(pe27.values()), 3), g(CO, 'P17'))
tie('Peer mean P/E 2026E (Comps O18)', st.mean(pe26.values()), g(CO, 'O18'))
tie('Peer mean EV/EBITDA 2026E (Comps W18)', st.mean(evx26.values()), g(CO, 'W18'))
tie('Peer mean EV/EBITDA 2027E (Comps X18, DCF exit)', st.mean(evx27.values()), g(CO, 'X18'))

# ---------------- STRL market inputs
price = g(MD, 'C6'); basic = g(MD, 'C12'); rsu = g(MD, 'C17'); shares = basic + rsu
debt = g(MD, 'C23') + g(MD, 'C24') + g(MD, 'C25')
cash = g(MD, 'C50') - g(MD, 'C51') + g(MD, 'C23')
inv = g(MD, 'C29')
s = g(MD, 'C55') / (g(MD, 'C55') + (g(MD, 'C57') + g(MD, 'C58')) / 2)
tie('Diluted shares (Market Data F20)', shares, g(MD, 'F20'))
tie('NCI share s (Market Data C59)', s, g(MD, 'C59'), 1e-9)

# ---------------- Ke
eq = price * shares
de = debt / eq
beta = st.mean(beta_u.values()) * (1 + (1 - g(WA, 'D19')) * de)
ke = g(WA, 'D24') + beta * g(WA, 'D25') + g(WA, 'D27')
tie('Relevered beta (WACC D20)', beta, g(WA, 'D20'), 1e-9)
tie('Cost of equity (WACC D28)', ke, g(WA, 'D28'), 1e-9)
wacc = eq / (eq + debt) * ke + debt / (eq + debt) * g(WA, 'D31') * (1 - g(WA, 'D19'))
tie('WACC (WACC D43)', wacc, g(WA, 'D43'), 1e-9)

# ---------------- operating build 2026-2030 from typed DCF inputs
cols = 'IJKLM'
seg = {}
for rr_rev, rr_g in ((17, 18), (19, 20), (21, 22)):
    v = g(DC, f'H{rr_rev}'); out = []
    for c in cols:
        v = v * (1 + g(DC, f'{c}{rr_g}')); out.append(v)
    seg[rr_rev] = out
rev = [seg[17][i] + seg[19][i] + seg[21][i] for i in range(5)]
m_e, m_t, m_b = g(DC, 'D143'), g(DC, 'D144'), g(DC, 'D145')


def gm_path(me, mt, mb):
    mix = [(seg[17][i] * me + seg[19][i] * mt + seg[21][i] * mb) / rev[i] for i in range(5)]
    base = g(DC, 'I28')
    return [base] + [base + mix[i] - mix[0] for i in range(1, 5)]


def build(gm):
    ebit = [rev[i] * gm[i] - rev[i] * g(DC, f'{c}30') - g(DC, f'{c}31') for i, c in enumerate(cols)]
    da = [rev[i] * g(DC, f'{c}35') for i, c in enumerate(cols)]
    tax = [g(DC, f'{c}42') for c in cols]
    capex = [rev[i] * g(DC, f'{c}46') for i, c in enumerate(cols)]
    nwc = [rev[i] * g(DC, f'{c}49') for i, c in enumerate(cols)]
    prev = [g(DC, 'H48')] + nwc[:-1]
    ufcf = [ebit[i] * (1 - tax[i]) + da[i] - capex[i] + (prev[i] - nwc[i]) for i in range(5)]
    return ebit, da, tax, capex, nwc, ufcf


gm = gm_path(m_e, m_t, m_b)
ebit, da, tax, capex, nwc, ufcf = build(gm)
tie('2027E revenue (DCF J23)', rev[1], g(DC, 'J23'))
tie('2027E GM (DCF J28)', gm[1], g(DC, 'J28'), 1e-12)
tie('2027E EBIT (DCF J32)', ebit[1], g(DC, 'J32'))
tie('2026E UFCF (DCF I50)', ufcf[0], g(DC, 'I50'))


def adj_eps(ebit, ufcf):
    gaap = [ebit[i] * (1 - tax[i]) * (1 - s) / shares for i in range(2)]
    gap = (g(CO, 'C66') + g(CO, 'C67')) / 2 - (g(MD, 'C57') + g(MD, 'C58')) / 2 / shares
    netcash = -(debt - cash)
    stub_share = 1 - g(MD, 'E39') / rev[0]
    y = g(CO, 'C70')
    ni26 = netcash * y * (1 - tax[0]) * (1 - s) / shares
    ni27 = (netcash + ufcf[0] * stub_share + ufcf[1] / 2) * y * (1 - tax[1]) * (1 - s) / shares
    return gaap[0] + gap + ni26, gaap[1] + gap + ni27


eps26, eps27 = adj_eps(ebit, ufcf)
tie('Our 2026E adj. EPS (Comps C60)', eps26, g(CO, 'C60'), 1e-9)
tie('Our 2027E adj. EPS (Comps C61)', eps27, g(CO, 'C61'), 1e-9)

# ---------------- target
rnd = g(SU, 'D40')
pe_today = pe27_mean * eps27
target = round(pe_today * (1 + ke) / rnd) * rnd
tie('P/E 2027E point today (Comps H61)', pe_today, g(CO, 'H61'))
tie('12-month target (Summary D18)', target, g(SU, 'D18'), 0)
tie('Upside vs. price (Summary D19)', target / price - 1, g(SU, 'D19'), 1e-12)
print(f'    unrounded target {pe_today * (1 + ke):.4f}; median-P/E target {round(st.median(pe27.values()) * eps27 * (1 + ke) / rnd) * rnd}')

# ---------------- DCF
from datetime import datetime
val = g(MD, 'C7'); fye = g(DC, 'I6')
stub = (fye - val).days / 365
cash_share = 1 - g(MD, 'E39') / rev[0]
cf = [ufcf[0] * cash_share] + ufcf[1:]
per = [stub / 2] + [stub + k - 0.5 for k in range(1, 5)]
n = stub + 4
pv = sum(c / (1 + wacc) ** t for c, t in zip(cf, per))
gr = g(DC, 'D8')
tv_pgm = (ebit[4] * (1 - tax[4]) + da[4] - capex[4] - nwc[4] * gr / (1 + gr)) * (1 + gr) / (wacc - gr)
exitm = st.mean(evx27.values())
tv_exit = (ebit[4] + da[4]) * exitm


def to_px(tv):
    ev = pv + tv / (1 + wacc) ** n
    eqv = (ev - debt + cash + inv) * (1 - s)
    return eqv / shares


pgm, ext = to_px(tv_pgm), to_px(tv_exit)
tie('DCF PGM price (DCF D76)', pgm, g(DC, 'D76'))
tie('DCF exit price (DCF E76)', ext, g(DC, 'E76'))

# ---------------- scenarios
ph = g(SC, 'D17')
bear = round(pgm * (1 + ke) ** g(SC, 'D16') / rnd) * rnd
bull = round(ph * pe27_mean * (1 + ke) / rnd) * rnd
p = [g(SC, 'G6'), g(SC, 'G7'), g(SC, 'G8')]
ev_px = p[0] * bear + p[1] * target + p[2] * bull
tie('Scenario bear 12m price (Scenarios F6)', bear, g(SC, 'F6'), 0)
tie('Scenario bull 12m price (Scenarios F8)', bull, g(SC, 'F8'), 0)
tie('Expected 12m price (Scenarios F9)', ev_px, g(SC, 'F9'))
tie('Expected return (Scenarios H9)', ev_px / price - 1, g(SC, 'H9'), 1e-12)
bear_today = round(pgm / rnd) * rnd
print(f'    expected return with bear at today\'s value: {(p[0] * bear_today + p[1] * target + p[2] * bull) / price - 1:.4%}')
grid_min = round(eps27 * 0.9 * 20.0 * (1 + ke) / rnd) * rnd
tie('Grid corner (EPS -10%, 20.0x) (Scenarios D33)', grid_min, g(SC, 'D33'), 0)

# ---------------- bridge v6 -> v7 (sequential)
w6 = openpyxl.load_workbook(V6, data_only=True)
P6, C6_, W6, S6 = w6['Peer Build'], w6['Comps'], w6['WACC'], w6['Summary']
eps27_v6 = C6_['C61'].value
ke_v6 = W6['D28'].value
pe_v6 = C6_['P18'].value
t6_un = pe_v6 * eps27_v6 * (1 + ke_v6)
print('\nBRIDGE v6 -> v7 (12-month target)')
print(f'  v6: P/E mean {pe_v6:.4f} x EPS {eps27_v6:.4f} x (1 + Ke {ke_v6:.4%}) = {t6_un:.2f} -> ${S6["D18"].value}')
# step 1: peer prices 10/9 -> 10/7 on the v6 Yahoo EPS
v6eps = {t: P6[f'E{rc}'].value for t, (rb, rd, rc) in peers.items()}
pe_step1 = st.mean(g(PB, f'C{rb}') / v6eps[t] for t, (rb, rd, rc) in peers.items())
s1 = pe_step1 * eps27_v6 * (1 + ke_v6)
pe_step2 = pe27_mean
s2 = pe_step2 * eps27_v6 * (1 + ke_v6)
s3 = pe_step2 * eps27 * (1 + ke_v6)
s4 = pe_step2 * eps27 * (1 + ke)
print(f'  1. peer prices 10/9 -> 10/7 (Yahoo EPS held): P/E mean {pe_step1:.4f}  target {s1:.2f}  ({s1 - t6_un:+.2f})')
print(f'  2. peer EPS Yahoo 10/9 -> Bloomberg BEst 10/7: P/E mean {pe_step2:.4f}  target {s2:.2f}  ({s2 - s1:+.2f})')
print(f'  3. our 2027E EPS {eps27_v6:.4f} -> {eps27:.4f}: target {s3:.2f}  ({s3 - s2:+.2f})')
print(f'  4. Ke {ke_v6:.4%} -> {ke:.4%} (rf 5.24% -> 5.28%, relever at 10/7 caps): target {s4:.2f}  ({s4 - s3:+.2f})')
print(f'  total unrounded {s4 - t6_un:+.2f}; rounded ${S6["D18"].value} -> ${target}')
for t, (rb, rd, rc) in peers.items():
    print(f'    {t}: v6 P/E27 {C6_[f"P{ {"EME": 8, "FIX": 9, "IESC": 10, "MYRG": 11, "MTZ": 12}[t]}"].value:.2f} -> 10/7 px on Yahoo EPS {g(PB, f"C{rb}") / v6eps[t]:.2f} -> BEst {pe27[t]:.2f}')
print(f'  $/share per 0.1x of peer-mean P/E: {0.1 * eps27 * (1 + ke):.2f}; per $1.00 of 2027E EPS: {pe27_mean * (1 + ke):.2f}; per 1pt of Ke: {pe_today * 0.01:.2f}')

# ---------------- what-if: disclosed segment GM in the mix build (not applied)
gp = [g(DC, 'D150'), g(DC, 'D151'), g(DC, 'D152')]
gm_alt = gm_path(gp[0] / g(DC, 'H17'), gp[1] / g(DC, 'H19'), gp[2] / g(DC, 'H21'))
ebit_a, da_a, tax_a, capex_a, nwc_a, ufcf_a = build(gm_alt)
_, eps27_a = adj_eps(ebit_a, ufcf_a)
t_alt_un = pe27_mean * eps27_a * (1 + ke)
print('\nWHAT-IF segment GM mix build (not in v7):')
print(f'  GM 2027E {gm[1]:.4%} -> {gm_alt[1]:.4%}; 2030E {gm[4]:.4%} -> {gm_alt[4]:.4%}')
print(f'  2027E adj EPS {eps27:.4f} -> {eps27_a:.4f}; target {pe_today * (1 + ke):.2f} -> {t_alt_un:.2f} (rounded ${round(t_alt_un / rnd) * rnd})')
tie('Memo GM 2027E on segment GM (DCF J155)', gm_alt[1], g(DC, 'J155'), 1e-12)
cf_a = [ufcf_a[0] * cash_share] + ufcf_a[1:]
pv_a = sum(c / (1 + wacc) ** t for c, t in zip(cf_a, per))
tv_a = (ebit_a[4] * (1 - tax_a[4]) + da_a[4] - capex_a[4] - nwc_a[4] * gr / (1 + gr)) * (1 + gr) / (wacc - gr)
pgm_a = ((pv_a + tv_a / (1 + wacc) ** n - debt + cash + inv) * (1 - s)) / shares
print(f'  DCF PGM {pgm:.2f} -> {pgm_a:.2f}')

print('\nRESULT:', 'ALL TIE' if not fails else f'{len(fails)} FAIL: {fails}')
