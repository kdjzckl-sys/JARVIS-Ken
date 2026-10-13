"""Re-solve DCF!D128 (breakeven WACC, PGM) for the current price from recalculated values, write it back."""
import openpyxl
P = 'C:/Users/lionelke/Downloads/JARVIS/os/career/strl-valuation/STRL_PE_Comps_DCF_v7.xlsx'
v = openpyxl.load_workbook(P, data_only=True)['DCF']
ufcf = [v[f'{c}56'].value for c in 'IJKLM']
per = [v[f'{c}57'].value for c in 'IJKLM']
n = sum(v[f'{c}55'].value for c in 'IJKLM')
D122, D123, g = v['D122'].value, v['D123'].value, v['D8'].value
debt, cash, inv, s, sh, tgt = v['D70'].value, v['D71'].value, v['D73'].value, v['I9'].value, v['D75'].value, v['D119'].value


def price(w):
    pv = sum(u / (1 + w) ** t for u, t in zip(ufcf, per))
    tv = (D122 * (1 + g) - D123 * g) / (w - g) / (1 + w) ** n
    return ((pv + tv - debt + cash + inv) * (1 - s)) / sh


lo, hi = g + 0.001, 0.30
for _ in range(200):
    mid = (lo + hi) / 2
    if price(mid) > tgt:
        lo = mid
    else:
        hi = mid
w = round((lo + hi) / 2, 10)
print('target', tgt, 'breakeven WACC', w, 'price at w', price(w), 'check', price(w) - tgt)
wb = openpyxl.load_workbook(P)
old = wb['DCF']['D128'].value
wb['DCF']['D128'].value = w
cl = wb['Change Log v7']
r = cl.max_row + 1
for col, val in zip('BCDEFG', ['DCF', 'D128', 'Breakeven WACC, PGM (solved)', f'{old:.10f} (for $513)', f'{w:.10f} (for ${tgt:.2f})',
                               'Re-solved by bisection (work/strl-model/solve_wacc.py) on the recalculated v7']):
    cl[f'{col}{r}'].value = val
    cl[f'{col}{r}']._style = cl[f'{col}{r - 1}']._style
wb.save(P)
print('written; old', old)
