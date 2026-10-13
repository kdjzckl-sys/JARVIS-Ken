"""STRL slides 9-12: every number the slides use, read from the model of record (v7) after its Excel recalc.

Model: os/career/strl-valuation/STRL_PE_Comps_DCF_v7.xlsx (Street inputs = Bloomberg as of 10/7/26).
Also read: Bloomberg Data.xlsx (BEst gross margin and EBITDA) and the EQRV premium (Comps sheet of the same workbook).
Outputs: numbers.json + numbers.md next to this file.   Run: py build_numbers.py
"""
import json
import os

import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = os.path.join(HERE, '..', 'STRL_PE_Comps_DCF_v7.xlsx')
BBG = r'C:\Users\lionelke\Downloads\STRL Bloomberg Data.xlsx'

m = openpyxl.load_workbook(MODEL, data_only=True)


def v(sheet, addr):
    val = m[sheet][addr].value
    if val is None:
        raise ValueError('empty cell %s!%s' % (sheet, addr))
    return val


price = v('Market Data', 'C6')
ke = v('WACC', 'D28')

# ---- comps (Comps rows: peers 8-12, STRL 23, mean 18, median 19, vs-mean 24; LTM block peers 29-33, mean 39, STRL 44)
TICKER_ROWS = [('STRL', 23, 44), ('EME', 8, 29), ('FIX', 9, 30), ('IESC', 10, 31), ('MYRG', 11, 32), ('MTZ', 12, 33)]
comps = []
for t, r, r2 in TICKER_ROWS:
    comps.append({'ticker': t, 'pe26': v('Comps', 'O%d' % r), 'pe27': v('Comps', 'P%d' % r), 'eps_g': v('Comps', 'Q%d' % r),
                  'peg': v('Comps', 'R%d' % r), 'ev26': v('Comps', 'W%d' % r), 'ev27': v('Comps', 'X%d' % r),
                  'ebitda_m': v('Comps', 'I%d' % r2), 'cells': 'Comps O/P/Q/R/W/X%d, I%d' % (r, r2)})
mean = {'pe26': v('Comps', 'O18'), 'pe27': v('Comps', 'P18'), 'eps_g': v('Comps', 'Q18'), 'peg': v('Comps', 'R18'),
        'ev26': v('Comps', 'W18'), 'ev27': v('Comps', 'X18'), 'ebitda_m': v('Comps', 'I39')}
vs_mean = {'pe26': v('Comps', 'O24'), 'pe27': v('Comps', 'P24'), 'ev26': v('Comps', 'W24'), 'ev27': v('Comps', 'X24')}
vs_mean['eps_g_pts'] = comps[0]['eps_g'] - mean['eps_g']
vs_mean['peg'] = comps[0]['peg'] / mean['peg'] - 1
pe_stats = {'p25': v('Comps', 'P20'), 'median': v('Comps', 'P19'), 'mean': v('Comps', 'P18'), 'p75': v('Comps', 'P17'),
            'min': v('Comps', 'P21'), 'max': v('Comps', 'P16')}

# ---- our estimates vs BEst
ours = {
    'eps26': v('Comps', 'C60'), 'eps27': v('Comps', 'C61'), 'rev25': v('DCF', 'H23'), 'rev26': v('DCF', 'I23'), 'rev27': v('DCF', 'J23'),
    'gm26': v('DCF', 'I28'), 'gm27': v('DCF', 'J28'), 'ga26': v('DCF', 'I30'), 'ga27': v('DCF', 'J30'),
    'ebit_m26': v('DCF', 'I33'), 'ebit_m27': v('DCF', 'J33'), 'ebitda26': v('DCF', 'I36'), 'ebitda27': v('DCF', 'J36'),
    'einfra_g26': v('DCF', 'I18'), 'einfra_g27': v('DCF', 'J18'), 'einfra26': v('DCF', 'I17'), 'einfra27': v('DCF', 'J17'),
    'gaap_ebitda25': v('Market Data', 'C43'), 'adj_ebitda25': v('Market Data', 'C44'), 'nci_s': v('Market Data', 'C59'),
    'net_debt': v('Market Data', 'C30'), 'eq_inv': v('Market Data', 'C29'), 'shares': v('Market Data', 'F20'),
    'rpo': v('Comps', 'L44'), 'rpo_x_ltm_rev': v('Comps', 'M44'),
    'gaap_eps27_ex_nii': v('DCF', 'J116'), 'adj_gap': v('Comps', 'C65'), 'nii27': v('Comps', 'C69'),
}
b = openpyxl.load_workbook(BBG, data_only=True)


def bbg_year(sheet, year):
    rows = list(b[sheet].iter_rows(min_row=1, max_row=30, values_only=True))
    col = None
    for r in rows:
        norm = [str(x).strip() if x is not None else '' for x in r]
        if str(year) in norm:
            col = norm.index(str(year))
            break
    for r in rows:
        if r and r[0] is not None and str(r[0]).strip() == 'Year':
            return float(r[col])
    raise KeyError((sheet, year))


best = {'rev26': v('Comps', 'E44'), 'rev27': v('Comps', 'F44'), 'eps26': v('Comps', 'L23'), 'eps27': v('Comps', 'M23'),
        'gm26': bbg_year('Gross Margin %', 2026) / 100, 'gm27': bbg_year('Gross Margin %', 2027) / 100,
        'ebitda26': bbg_year('EBITDA', 2026) / 1e6, 'ebitda27': bbg_year('EBITDA', 2027) / 1e6}
adj_ratio = ours['adj_ebitda25'] / ours['gaap_ebitda25']

# EQRV (Bloomberg Data.xlsx, Comps sheet)
eq = {}
for row in b['Comps'].iter_rows(min_row=1, max_row=120, values_only=True):
    cells = [x for x in row if x is not None]
    if cells and str(cells[0]).strip() == 'BF P/E' and len(cells) >= 7 and 'bf_pe_prem' not in eq:
        eq.update({'bf_pe_prem': float(cells[1]), 'bf_pe_prem_2y': float(cells[2])})
    if cells and str(cells[0]).strip().startswith('Sterling Inf') and len(cells) >= 5 and 'strl_bf_pe' not in eq:
        eq['strl_bf_pe'] = float(cells[3])
    if cells and str(cells[0]).strip().startswith('EMCOR') and len(cells) >= 5 and 'eme_bf_pe' not in eq:
        eq['eme_bf_pe'] = float(cells[4])

# ---- valuation and cross-checks (Summary football field rows 8-13; DCF base values)
target = v('Summary', 'D18')
today27 = v('Comps', 'H61')


def ev_value(mult, ebitda):
    return (mult * ebitda - ours['net_debt'] + ours['eq_inv']) * (1 - ours['nci_s']) / ours['shares']


cross = [
    {'key': 'pe27_today', 'label': 'P/E 2027E at peer mean, today', 'value': today27, 'cell': 'Comps H61'},
    {'key': 'pe26', 'label': 'P/E 2026E at peer mean (%.1fx)' % mean['pe26'], 'value': v('Comps', 'H60'), 'cell': 'Comps H60'},
    {'key': 'ev27', 'label': 'EV/EBITDA 2027E at peer mean (%.1fx)' % mean['ev27'], 'value': v('Comps', 'H63'), 'cell': 'Comps H63'},
    {'key': 'ev26', 'label': 'EV/EBITDA 2026E at peer mean (%.1fx)' % mean['ev26'], 'value': v('Comps', 'H62'), 'cell': 'Comps H62'},
    {'key': 'dcf_exit', 'label': 'DCF \u2013 exit multiple (%.1fx 2030E EBITDA)' % v('DCF', 'D9'), 'value': v('DCF', 'E76'), 'cell': 'DCF E76'},
    {'key': 'dcf_pgm', 'label': 'DCF \u2013 perpetuity growth (%.1f%% g, %.1f%% WACC)' % (v('DCF', 'D8') * 100, v('DCF', 'D7') * 100),
     'value': v('DCF', 'D76'), 'cell': 'DCF D76'},
    {'key': 'street', 'label': 'Bloomberg consensus target (9 Buy / 0 Hold / 0 Sell)', 'value': 822.0, 'cell': 'Summary D13:E13 note (ANR)'},
]
for c in cross:
    c['vs_price'] = c['value'] / price - 1
ev27_adj_basis = ev_value(mean['ev27'], ours['ebitda27'] * adj_ratio)

# ---- sensitivity grid (Scenarios D32:I37) and scenarios (Scenarios D6:H9)
grid_cols = [v('Scenarios', '%s32' % c) for c in 'DEFGHI']
grid_rows = []
for r in range(33, 38):
    grid_rows.append({'delta': v('Scenarios', 'B%d' % r), 'eps': v('Scenarios', 'C%d' % r),
                      'cells': [v('Scenarios', '%s%d' % (c, r)) for c in 'DEFGHI']})
grid_count_ok = sum(1 for g in grid_rows for x in g['cells'] if x >= price)
scen = []
for r, name in ((6, 'Bear'), (7, 'Base'), (8, 'Bull')):
    scen.append({'name': name, 'method': v('Scenarios', 'C%d' % r), 'today': v('Scenarios', 'D%d' % r),
                 'price': v('Scenarios', 'F%d' % r), 'prob': v('Scenarios', 'G%d' % r), 'ret': v('Scenarios', 'H%d' % r)})
exp_price, exp_ret = v('Scenarios', 'F9'), v('Scenarios', 'H9')
# D30: base and bull keep their 2:1 ratio as the bear weight rises (the slide 12 headline, per the 10/13 v2 review).
# D29: the bull held at 25% instead (Q&A backup).
bear_breakeven = v('Scenarios', 'D30')
bear_breakeven_bull_held = v('Scenarios', 'D29')
alt = []
for r in range(12, 29):
    lab = m['Scenarios']['B%d' % r].value
    c_, d_, e_, f_, h_ = (m['Scenarios']['%s%d' % (k, r)].value for k in 'CDEFH')
    if isinstance(lab, str) and isinstance(c_, (int, float)) and isinstance(f_, (int, float)):
        # return vs today's price (column H of this table is a different measure: the bear valued at today's DCF)
        alt.append({'label': lab, 'bear': c_, 'base': d_, 'bull': e_, 'price': f_, 'ret': f_ / price - 1})

dcf = {'tv_share_pgm': v('DCF', 'D69'), 'wacc_sens': v('DCF', 'D110'), 'gm_sens': v('DCF', 'D112'), 'wacc': v('DCF', 'D7'),
       'g': v('DCF', 'D8'), 'exit_mult': v('DCF', 'D9'), 'pgm_implied_pe_ours': v('DCF', 'D76') / ours['eps27']}

# ---- slide 8 wage shock, rebased to our 2027E (Kenneth 10/13: the deck flows from the model). Payroll inputs are slide 8's
# team estimates (ABC/BLS); revenue, tax, JV share and shares are model cells; EPS hit uses the model's own bridge (DCF J116).
PAYROLL_PCT, WAGE_K, BENEFITS, HEADCOUNT = 0.096, 63.2, 1.44, 3200
tax27, nci, dil = v('DCF', 'J42'), v('DCF', 'I9'), v('DCF', 'D75')
per_mm = (1 - tax27) * (1 - nci) / dil   # 2027E EPS per $1mm of pre-tax cost
wage = {'inputs': {'payroll_pct': PAYROLL_PCT, 'wage_k': WAGE_K, 'benefits': BENEFITS, 'headcount': HEADCOUNT,
                   'tax27': tax27, 'nci': nci, 'shares': dil, 'rev27': ours['rev27'], 'cells': 'DCF J23, J42, I9, D75; Comps C61'},
        'added_workers': PAYROLL_PCT * ours['rev27'] / (WAGE_K * BENEFITS / 1000) - HEADCOUNT, 'shocks': []}
for r in (0.05, 0.10, 0.15):
    cost = r * PAYROLL_PCT * ours['rev27']
    wage['shocks'].append({'rate': r, 'cost': cost, 'margin_pts': r * PAYROLL_PCT * 100, 'eps_hit': cost * per_mm,
                           'pct_eps': cost * per_mm / ours['eps27'], 'eps_after': ours['eps27'] - cost * per_mm})

out = {'price': price, 'ke': ke, 'target': target, 'upside': v('Summary', 'D19'), 'rec': v('Summary', 'D20'),
       'today27': today27, 'pe_on_our_eps_at_price': price / ours['eps27'], 'vs_street_target': target / 822.0 - 1,
       'comps': comps, 'mean': mean, 'vs_mean': vs_mean, 'pe_stats': pe_stats, 'ours': ours, 'best': best,
       'adj_ratio': adj_ratio, 'eqrv': eq, 'cross': cross, 'ev27_adj_basis': ev27_adj_basis, 'grid_cols': grid_cols,
       'grid_rows': grid_rows, 'grid_count_ok': grid_count_ok, 'scenarios': scen, 'expected_price': exp_price,
       'expected_return': exp_ret, 'bear_breakeven': bear_breakeven,
       'bear_breakeven_bull_held': bear_breakeven_bull_held, 'alt_probs': alt, 'dcf': dcf, 'wage': wage}
json.dump(out, open(os.path.join(HERE, 'numbers.json'), 'w', encoding='utf-8'), indent=1, default=float)

L = ['# STRL slides 9-12: numbers from the model of record (v7, recalculated)', '',
     'Target $%d (Summary D18) = $%.2f our 2027E EPS (Comps C61) x %.3fx peer-mean P/E 2027E (Comps P18) = $%.2f (Comps H61) x (1 + %.2f%% Ke, WACC D28). Upside %+.1f%% vs $%.2f.' % (
         target, ours['eps27'], mean['pe27'], today27, ke * 100, out['upside'] * 100, price), '',
     '| Ticker | P/E 26E | P/E 27E | EV/EBITDA 26E | EV/EBITDA 27E | EPS g | PEG | EBITDA m LTM |', '|---|---|---|---|---|---|---|---|']
for c in comps + [dict(mean, ticker='Mean')]:
    L.append('| %s | %.2f | %.2f | %.2f | %.2f | %.1f%% | %.2f | %.1f%% |' % (c['ticker'], c['pe26'], c['pe27'], c['ev26'], c['ev27'], c['eps_g'] * 100, c['peg'], c['ebitda_m'] * 100))
L.append('')
L += ['- %s: $%.2f (%+.1f%%) [%s]' % (c['label'], c['value'], c['vs_price'] * 100, c['cell']) for c in cross]
L.append('- EV/EBITDA 2027E on adjusted-basis EBITDA (x %.3f): $%.2f' % (adj_ratio, ev27_adj_basis))
L.append('')
L.append('Grid cols: ' + ', '.join('%.2fx' % x for x in grid_cols) + '; %d of 30 cells >= price' % grid_count_ok)
for g in grid_rows:
    L.append('- %+.0f%% ($%.2f): %s' % (g['delta'] * 100, g['eps'], ', '.join('$%d' % x for x in g['cells'])))
L.append('')
for s in scen:
    L.append('- %s: $%d (%+.1f%%), p=%.0f%% :: %s' % (s['name'], s['price'], s['ret'] * 100, s['prob'] * 100, s['method']))
L.append('- Expected $%.2f (%+.1f%%); return turns negative above a %.1f%% bear weight with base and bull at 2:1 '
         '(%.1f%% if the bull holds at 25%%)' % (exp_price, exp_ret * 100, bear_breakeven * 100, bear_breakeven_bull_held * 100))
for a in alt:
    L.append('  - %s (%.0f/%.0f/%.0f): $%.2f (%+.1f%%)' % (a['label'], a['bear'] * 100, a['base'] * 100, a['bull'] * 100, a['price'], a['ret'] * 100))
L.append('')
L.append('Estimates: rev %.1f/%.1f vs BEst %.1f/%.1f; EPS %.2f/%.2f vs %.2f/%.2f; GM %.2f%%/%.2f%% vs %.2f%%/%.2f%%; EBITDA GAAP %.1f/%.1f (adj-basis %.1f/%.1f) vs BEst %.1f/%.1f' % (
    ours['rev26'], ours['rev27'], best['rev26'], best['rev27'], ours['eps26'], ours['eps27'], best['eps26'], best['eps27'],
    ours['gm26'] * 100, ours['gm27'] * 100, best['gm26'] * 100, best['gm27'] * 100, ours['ebitda26'], ours['ebitda27'],
    ours['ebitda26'] * adj_ratio, ours['ebitda27'] * adj_ratio, best['ebitda26'], best['ebitda27']))
L.append('DCF: PGM $%.2f (TV %.0f%%, $%.0f per pt WACC, %.1fx our 2027E EPS); exit $%.2f at %.2fx' % (
    v('DCF', 'D76'), dcf['tv_share_pgm'] * 100, dcf['wacc_sens'], dcf['pgm_implied_pe_ours'], v('DCF', 'E76'), dcf['exit_mult']))
L.append('Wage shock (slide 8; our 2027E rev $%.1fmm, %.1f%% tax, %.2f%% JV share, %.2fmm shares; ~%d added workers): %s' % (
    ours['rev27'], tax27 * 100, nci * 100, dil, round(wage['added_workers'], -2), '; '.join(
        '%.0f%% = $%.0fM, -$%.2f, -%.1f%% of EPS, %.2f pts' % (s['rate'] * 100, s['cost'], s['eps_hit'], s['pct_eps'] * 100, s['margin_pts'])
        for s in wage['shocks'])))
L.append('EQRV: STRL BF P/E %.2fx (EME %.2fx); premium %.1f%% vs 2-yr avg %.1f%%' % (eq['strl_bf_pe'], eq['eme_bf_pe'], eq['bf_pe_prem'], eq['bf_pe_prem_2y']))
open(os.path.join(HERE, 'numbers.md'), 'w', encoding='utf-8').write(chr(10).join(L) + chr(10))
print(chr(10).join(L))
