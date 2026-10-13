"""STRL slides 9-12: every number the slides use, computed in one place.

Inputs:
  - Bloomberg as of 10/7/26: BI Peers screen (typed below from the screenshot in STRL Bloomberg Data.xlsx, Comps sheet,
    image12), BEst annual estimates and quarterly revenue (same workbook), EQRV premium table (Comps sheet).
  - Our estimates: model cached values (STRL_PE_Comps_DCF_v6.xlsx; v7 swaps Street inputs only, not our estimates).
Outputs: numbers.json + numbers.md next to this file.
Run: py build_numbers.py
"""
import json
import math
import os
import statistics

import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = os.path.join(HERE, '..', 'STRL_PE_Comps_DCF_v6.xlsx')
BBG = r'C:\Users\lionelke\Downloads\STRL Bloomberg Data.xlsx'

PRICE = 534.13          # 10/7/26 close (Bloomberg EEO / ERN screen)
ROUND_TO = 5            # the model rounds the 12-month target to the nearest $5

# Bloomberg BI Peers, 10/7/26 (FY1 = 2026E, FY2 = 2027E; IESC fiscal year ends Sep).
# name, ticker, mkt cap $B, EV $B, EV/EBITDA FY1, FY2, P/E FY1, FY2
BI = [
    ('Sterling Infrastructure', 'STRL', 16.34, 16.24, 17.89, 13.98, 26.67, 20.85),
    ('EMCOR', 'EME', 34.61, 34.24, 15.63, 13.99, 23.80, 21.06),
    ('Comfort Systems', 'FIX', 61.29, 59.80, 25.16, 20.65, 35.79, 28.94),
    ('IES Holdings', 'IESC', 12.44, 12.13, 20.32, 14.64, 26.69, 22.86),
    ('MYR Group', 'MYRG', 4.87, 4.80, 14.05, 11.87, 25.99, 21.94),
    ('MasTec', 'MTZ', 17.94, 20.98, 13.18, 10.48, 24.02, 17.81),
]


def pct_inc(vals, p):
    """Excel PERCENTILE.INC / QUARTILE.INC."""
    s = sorted(vals)
    k = (len(s) - 1) * p
    f = math.floor(k)
    c = math.ceil(k)
    return s[f] + (s[c] - s[f]) * (k - f)


def rnd(x, step=ROUND_TO):
    return int(math.floor(x / step + 0.5) * step)


m = openpyxl.load_workbook(MODEL, data_only=True)
cv = lambda sh, a: m[sh][a].value

ours = {
    'eps26': cv('Comps', 'C60'), 'eps27': cv('Comps', 'C61'),
    'rev26': cv('DCF', 'I23'), 'rev27': cv('DCF', 'J23'),
    'ebitda26': cv('DCF', 'I36'), 'ebitda27': cv('DCF', 'J36'),
    'gm26': cv('DCF', 'I28'), 'gm27': cv('DCF', 'J28'),
    'ga26': cv('DCF', 'I30'), 'ga27': cv('DCF', 'J30'),
    'ebit_m26': cv('DCF', 'I33'), 'ebit_m27': cv('DCF', 'J33'),
    'einfra_g26': cv('DCF', 'I18'), 'einfra_g27': cv('DCF', 'J18'),
    'einfra26': cv('DCF', 'I17'), 'einfra27': cv('DCF', 'J17'),
    'rev25': cv('DCF', 'H23'), 'einfra25': cv('DCF', 'H17'),
    'ke': cv('WACC', 'D28'),
    'net_debt': cv('Market Data', 'C30'), 'eq_inv': cv('Market Data', 'C29'),
    'nci_s': cv('Market Data', 'C59'), 'shares': cv('Market Data', 'F20'),
    'gaap_ebitda25': cv('Market Data', 'C43'), 'adj_ebitda25': cv('Market Data', 'C44'),
    'dcf_pgm': cv('DCF', 'D76'), 'dcf_exit_lo': cv('Summary', 'D12'), 'dcf_exit_hi': cv('Summary', 'E12'),
    'dcf_exit': cv('Summary', 'F12'), 'dcf_pgm_lo': cv('Summary', 'D11'), 'dcf_pgm_hi': cv('Summary', 'E11'),
    'wacc': cv('DCF', 'D7'), 'g': cv('DCF', 'D8'), 'exit_mult_v6': cv('DCF', 'D9'),
    'tv_share_pgm': cv('Summary', 'D37'),
}

b = openpyxl.load_workbook(BBG, data_only=True)


def bbg_year(sheet, year):
    """Annual BEst value: find the header row holding the years, then the row labelled 'Year'."""
    rows = list(b[sheet].iter_rows(min_row=1, max_row=30, values_only=True))
    col = None
    for r in rows:
        norm = [str(v).strip() if v is not None else '' for v in r]
        if str(year) in norm:
            col = norm.index(str(year))
            break
    if col is None:
        raise KeyError((sheet, year))
    for r in rows:
        if r and r[0] is not None and str(r[0]).strip() == 'Year':
            return float(r[col])
    raise KeyError((sheet, 'Year'))


best = {
    'eps26': bbg_year('Adjusted EPS', 2026), 'eps27': bbg_year('Adjusted EPS', 2027),
    'ebitda26': bbg_year('EBITDA', 2026) / 1e6, 'ebitda27': bbg_year('EBITDA', 2027) / 1e6,
    'ebitda25': bbg_year('EBITDA', 2025) / 1e6,
    'gm26': bbg_year('Gross Margin %', 2026) / 100, 'gm27': bbg_year('Gross Margin %', 2027) / 100,
}


def money(s):
    s = str(s).strip()
    mult = 1e3 if s.endswith('B') else 1.0
    return float(s.rstrip('BM')) * mult


ws = b['ERN Revenue']
q = {}
for row in ws.iter_rows(min_row=3, max_row=20, values_only=True):
    per = row[1]
    if per in ('Q1 26', 'Q2 26'):
        q[per] = money(row[3])
    elif per in ('Q3 26', 'Q4 26', 'Q1 27', 'Q2 27'):
        q[per] = money(row[5])
best['rev26'] = q['Q1 26'] + q['Q2 26'] + q['Q3 26'] + q['Q4 26']
best['rev27'] = 4990.0  # $4.99B: BEst 2027E revenue as quoted on slides 8 and 13 (annual figure not in the export)
best['rev_q'] = q

# EQRV premium (Comps sheet, full precision)
eq = {}
for row in b['Comps'].iter_rows(min_row=1, max_row=120, values_only=True):
    cells = [v for v in row if v is not None]
    if cells and str(cells[0]).strip() == 'BF P/E' and len(cells) >= 7 and not eq:
        # Metric | Current premium % | 2Y hist avg % | Diff | # SD | Implied multiple @ hist avg | Implied price
        eq = {'bf_pe_prem': float(cells[1]), 'bf_pe_prem_2y': float(cells[2]),
              'implied_mult_at_avg': float(cells[5]), 'implied_price_at_avg': float(cells[6])}
    if cells and str(cells[0]).strip().startswith('Sterling Inf') and len(cells) >= 5 and 'strl_bf_pe' not in eq:
        eq['strl_bf_pe'] = float(cells[3])
    if cells and str(cells[0]).strip().startswith('EMCOR') and len(cells) >= 5 and 'eme_bf_pe' not in eq:
        eq['eme_bf_pe'] = float(cells[4])

# ---- comps ----
peers = BI[1:]
stats = {}
for key, i in (('ev_fy1', 4), ('ev_fy2', 5), ('pe_fy1', 6), ('pe_fy2', 7)):
    vals = [p[i] for p in peers]
    stats[key] = {'mean': statistics.mean(vals), 'median': statistics.median(vals), 'p25': pct_inc(vals, 0.25),
                  'p75': pct_inc(vals, 0.75), 'min': min(vals), 'max': max(vals)}
rows = []
for name, t, mc, ev, e1, e2, p1, p2 in BI:
    g = p1 / p2 - 1
    rows.append({'name': name, 'ticker': t, 'mktcap_b': mc, 'ev_fy1': e1, 'ev_fy2': e2, 'pe_fy1': p1, 'pe_fy2': p2,
                 'eps_growth': g, 'peg': p2 / (g * 100)})
peer_rows = rows[1:]
mean_row = {'name': 'Peer mean (5)', 'mktcap_b': statistics.mean(r['mktcap_b'] for r in peer_rows)}
for k in ('ev_fy1', 'ev_fy2', 'pe_fy1', 'pe_fy2', 'eps_growth', 'peg'):
    mean_row[k] = statistics.mean(r[k] for r in peer_rows)
strl = rows[0]
vs_mean = {k: strl[k] / mean_row[k] - 1 for k in ('ev_fy1', 'ev_fy2', 'pe_fy1', 'pe_fy2', 'peg')}
vs_mean['eps_growth_pts'] = strl['eps_growth'] - mean_row['eps_growth']

# ---- valuation ----
pe_mean27 = stats['pe_fy2']['mean']
ke = ours['ke']
today27 = ours['eps27'] * pe_mean27
target_raw = today27 * (1 + ke)
target = rnd(target_raw)
adj_ratio = ours['adj_ebitda25'] / ours['gaap_ebitda25']


def ev_value(mult, ebitda):
    eq_val = (mult * ebitda - ours['net_debt'] + ours['eq_inv']) * (1 - ours['nci_s'])
    return eq_val / ours['shares']


cross = [
    {'method': 'P/E 2027E: our EPS x peer mean, rolled 12 months at Ke (target)', 'value': target},
    {'method': 'P/E 2027E: our EPS x peer mean (today)', 'value': today27},
    {'method': 'P/E 2026E: our EPS x peer mean', 'value': ours['eps26'] * stats['pe_fy1']['mean']},
    {'method': 'EV/EBITDA 2027E: our adj.-basis EBITDA x peer mean', 'value': ev_value(stats['ev_fy2']['mean'], ours['ebitda27'] * adj_ratio)},
    {'method': 'EV/EBITDA 2026E: our adj.-basis EBITDA x peer mean', 'value': ev_value(stats['ev_fy1']['mean'], ours['ebitda26'] * adj_ratio)},
    {'method': 'DCF, exit multiple (v6 base)', 'value': ours['dcf_exit']},
    {'method': 'DCF, perpetuity growth (v6 base)', 'value': ours['dcf_pgm']},
    {'method': 'Bloomberg consensus 12-month target (13 sources; 9 Buy / 0 Hold / 0 Sell)', 'value': 822.0},
]
for c in cross:
    c['vs_price'] = c['value'] / PRICE - 1

# sensitivity: EPS rows x P/E columns anchored on the Bloomberg peer set
cols = [('Peer low (MTZ)', stats['pe_fy2']['min']), ('STRL today', strl['pe_fy2']), ('Peer mean', pe_mean27),
        ('Re-rate', 25.0), ('Peer high (FIX)', stats['pe_fy2']['max'])]
eps_rows = [(-0.10, '-10%'), (-0.05, '-5%'), (0.0, 'Base'), (0.05, '+5%'), (0.10, '+10%')]
grid = []
for d, lab in eps_rows:
    e = ours['eps27'] * (1 + d)
    grid.append({'label': lab, 'eps': e, 'cells': [rnd(e * pe * (1 + ke)) for _, pe in cols]})

# scenarios (team-assigned probabilities: an editable assumption, not data)
scen = [
    {'name': 'Bear', 'eps_delta': -0.10, 'pe': stats['pe_fy2']['min'], 'prob': 0.25},
    {'name': 'Base', 'eps_delta': 0.0, 'pe': pe_mean27, 'prob': 0.50},
    {'name': 'Bull', 'eps_delta': 0.05, 'pe': 25.0, 'prob': 0.25},
]
for s in scen:
    s['eps'] = ours['eps27'] * (1 + s['eps_delta'])
    s['price'] = rnd(s['eps'] * s['pe'] * (1 + ke))
    s['ret'] = s['price'] / PRICE - 1
exp_price = sum(s['prob'] * s['price'] for s in scen)
exp_ret = exp_price / PRICE - 1

out = {
    'price': PRICE, 'ours': ours, 'best': best, 'eqrv': eq, 'comps_rows': rows, 'peer_mean': mean_row,
    'strl_vs_mean': vs_mean, 'stats': stats,
    'valuation': {'pe_mean27': pe_mean27, 'ke': ke, 'today27': today27, 'target_raw': target_raw, 'target': target,
                  'upside': target / PRICE - 1, 'pe_on_our_eps_at_price': PRICE / ours['eps27'],
                  'adj_ebitda_ratio_fy25': adj_ratio, 'vs_street_target': target / 822.0 - 1},
    'cross_checks': cross, 'sens_cols': [{'label': l, 'pe': p} for l, p in cols], 'sens_rows': grid,
    'scenarios': scen, 'expected_price': exp_price, 'expected_return': exp_ret,
    'est_table': {
        'rev': [ours['rev26'], best['rev26'], ours['rev27'], best['rev27']],
        'gm': [ours['gm26'], best['gm26'], ours['gm27'], best['gm27']],
        'ebitda_gaap': [ours['ebitda26'], ours['ebitda27']],
        'ebitda_adjbasis': [ours['ebitda26'] * adj_ratio, ours['ebitda27'] * adj_ratio],
        'ebitda_best': [best['ebitda26'], best['ebitda27']],
        'eps': [ours['eps26'], best['eps26'], ours['eps27'], best['eps27']],
    },
}
json.dump(out, open(os.path.join(HERE, 'numbers.json'), 'w', encoding='utf-8'), indent=1, default=float)

L = []
L.append('# STRL slides 9-12: numbers (Bloomberg 10/7/26 Street inputs; our estimates from the model)')
L.append('')
L.append('Price $%.2f (10/7/26). Target $%d = $%.2f our 2027E adj. EPS x %.2fx peer-mean 2027E P/E x (1 + %.2f%% Ke) = $%.2f, rounded to $5. Upside %.1f%%.' % (
    PRICE, target, ours['eps27'], pe_mean27, ke * 100, target_raw, (target / PRICE - 1) * 100))
L.append('')
L.append('| Company | Mkt cap $B | P/E 26E | P/E 27E | EV/EBITDA 26E | EV/EBITDA 27E | EPS g 26-27E | PEG 27E |')
L.append('|---|---|---|---|---|---|---|---|')
for r in rows + [mean_row]:
    L.append('| %s | %.2f | %.2f | %.2f | %.2f | %.2f | %.1f%% | %.2f |' % (r['name'], r['mktcap_b'], r['pe_fy1'], r['pe_fy2'], r['ev_fy1'], r['ev_fy2'], r['eps_growth'] * 100, r['peg']))
L.append('')
L.append('STRL vs mean: ' + ', '.join('%s %+.1f%%' % (k, v * 100) for k, v in vs_mean.items() if k != 'eps_growth_pts') + ', EPS growth %+.1f pts' % (vs_mean['eps_growth_pts'] * 100))
L.append('')
L.append('Cross-checks:')
for c in cross:
    L.append('- %s: $%.0f (%+.1f%%)' % (c['method'], c['value'], c['vs_price'] * 100))
L.append('')
L.append('Sensitivity (cols: ' + ', '.join('%s %.2fx' % (l, p) for l, p in cols) + ')')
for g in grid:
    L.append('- EPS %s ($%.2f): %s' % (g['label'], g['eps'], ', '.join('$%d' % c for c in g['cells'])))
L.append('')
for s in scen:
    L.append('- %s: EPS $%.2f x %.2fx x (1+Ke) = $%d (%+.1f%%), p=%.0f%%' % (s['name'], s['eps'], s['pe'], s['price'], s['ret'] * 100, s['prob'] * 100))
L.append('- Expected price $%.2f, expected return %+.1f%%' % (exp_price, exp_ret * 100))
L.append('')
t = out['est_table']
L.append('Estimates: rev 26E %.0f vs %.0f (%+.1f%%), 27E %.0f vs %.0f (%+.1f%%); EPS 26E %.2f vs %.2f (%+.1f%%), 27E %.2f vs %.2f (%+.1f%%); GM 26E %.2f%% vs %.2f%%, 27E %.2f%% vs %.2f%%; EBITDA GAAP %.0f/%.0f, adj-basis %.0f/%.0f vs BEst %.0f/%.0f' % (
    t['rev'][0], t['rev'][1], (t['rev'][0] / t['rev'][1] - 1) * 100, t['rev'][2], t['rev'][3], (t['rev'][2] / t['rev'][3] - 1) * 100,
    t['eps'][0], t['eps'][1], (t['eps'][0] / t['eps'][1] - 1) * 100, t['eps'][2], t['eps'][3], (t['eps'][2] / t['eps'][3] - 1) * 100,
    t['gm'][0] * 100, t['gm'][1] * 100, t['gm'][2] * 100, t['gm'][3] * 100,
    t['ebitda_gaap'][0], t['ebitda_gaap'][1], t['ebitda_adjbasis'][0], t['ebitda_adjbasis'][1], t['ebitda_best'][0], t['ebitda_best'][1]))
L.append('')
L.append('EQRV: STRL BF P/E premium to whole-firm comps %.1f%% vs 2-yr avg %.1f%%.' % (eq.get('bf_pe_prem', float('nan')), eq.get('bf_pe_prem_2y', float('nan'))))
L.append('DCF (v6): PGM $%.1f (WACC %.2f%%, g %.1f%%, TV %.0f%% of EV), exit $%.1f (range $%.0f-$%.0f).' % (
    ours['dcf_pgm'], ours['wacc'] * 100, ours['g'] * 100, ours['tv_share_pgm'] * 100, ours['dcf_exit'], ours['dcf_exit_lo'], ours['dcf_exit_hi']))
open(os.path.join(HERE, 'numbers.md'), 'w', encoding='utf-8').write(chr(10).join(L) + chr(10))
print(chr(10).join(L))
