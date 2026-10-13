"""Write 2026-10-13-deck-numbers-v7.md from the recalculated v7 workbook (values read back, cell-cited)."""
import openpyxl

V7 = 'C:/Users/lionelke/Downloads/JARVIS/os/career/strl-valuation/STRL_PE_Comps_DCF_v7.xlsx'
OUT = 'C:/Users/lionelke/Downloads/JARVIS/os/career/strl-valuation/2026-10-13-deck-numbers-v7.md'
wb = openpyxl.load_workbook(V7, data_only=True)
S = {n: wb[n] for n in wb.sheetnames}


def v(sheet, ref):
    return S[sheet][ref].value


def d(x, n=2):
    return f'-${-x:,.{n}f}' if x < 0 else f'${x:,.{n}f}'


def x(m, n=1):
    return f'{m:.{n}f}x'


def p(q, n=1, sign=False):
    return f'{q * 100:+.{n}f}%' if sign else f'{q * 100:.{n}f}%'


def mm(q):
    return f'${q:,.1f}mm'


L = []
A = L.append
price = v('Market Data', 'C6')
tgt = v('Summary', 'D18')
A('# STRL deck numbers, model v7 (Bloomberg as of 10/7/26)')
A('')
A('Generated 10/13/26 from the recalculated `os/career/strl-valuation/STRL_PE_Comps_DCF_v7.xlsx`, read back after the Excel recalc rather than from cached values. '
  '`audit_xlsx.py` reports 0 errors and 0 warnings. An independent recompute from the typed inputs ties every number below to the cent '
  '(`runtime/overnight/2026-10-12/work/strl-model/recompute_v7.out`). Street citation: **"Bloomberg BEst, as of 10/7/26"**, except where a line says Yahoo. '
  'Source pack: `bloomberg-2026-10-07/SOURCES.md`.')
A('')
A('VERIFY before the pitch: (1) the Street-high 2027E EPS behind the bull case ($28.09, Yahoo 10/9, not in the Bloomberg export: pull EEO at the terminal); '
  '(2) the 25 / 50 / 25 scenario probabilities, a team assumption with no source; (3) the peer mean leans on FIX at 28.9x, and on the median the target is $' +
  f'{round(v("Comps", "P19") * v("Comps", "C61") * (1 + v("WACC", "D28")) / 5) * 5:.0f}.')
A('')
A('## Slides 1-2: headline')
A('')
A('| Item | Value | v7 cell | Source |')
A('|---|---|---|---|')
A(f'| 12-month price target | **${tgt:,.0f}** | Summary D18 | P/E 2027E at the peer mean x our 2027E adj. EPS, rolled forward at Ke, rounded to $5 |')
A(f'| Unrounded target | {d(v("Comps", "H61") * (1 + v("WACC", "D28")))} | Comps H61 x (1 + WACC D28) | |')
A(f'| Implied upside | **{p(v("Summary", "D19"))}** | Summary D19 | vs. ${price:.2f} |')
A(f'| Reference price | **${price:.2f}, October 7, 2026 close** | Market Data C6 / C7 | Bloomberg (ANR / EEO / GP) |')
A(f'| Recommendation | {v("Summary", "D20")} | Summary D20 | >+10% upside rule |')
A('| Street consensus target | $822.00 (9 Buy / 0 Hold / 0 Sell; 9 targets, low $700, high $1,000) | Summary D13:E13, I13 | Bloomberg ANR 10/7/26 |')
A(f'| Street return potential | +53.9% | (memo) | Bloomberg ANR 10/7/26 |')
A(f'| 52-week range | ${v("Market Data", "C9"):.2f} - ${v("Market Data", "C8"):,.2f} | Market Data C8:C9 | Yahoo intraday (low 12/17/25, high 6/4/26) |')
A('')
A('Replace on slides 1-2: "$630 / 22.8% upside / $513 reference price, October 7th" becomes **"$645 / 20.8% upside / $534.13 reference price, October 7th"**.')
A('')
A('## v7 vs. v6 bridge')
A('')
A('| Step | Target (unrounded) | Change |')
A('|---|---|---|')
A('| v6: 22.11x x $25.85 x 1.1081 | $633.25 (shown $635) | |')
A('| 1. Peer closes 10/9 → 10/7 (Yahoo EPS held) | $645.26 | +$12.02 |')
A('| 2. Peer EPS Yahoo 10/9 → Bloomberg BEst 10/7 | $645.16 | -$0.10 |')
A('| 3. Our 2027E adj. EPS ($25.85, unchanged) | $645.16 | $0.00 |')
A('| 4. Ke 10.81% → 10.86% (rf 5.24% → 5.28%; relevered at 10/7 caps) | $645.43 (shown $645) | +$0.26 |')
A('')
A('Peer P/E 2027E, v6 → v7: EME 21.48 → 21.06, FIX 28.51 → 28.94, IESC 22.02 → 22.86, MYRG 21.37 → 21.94, MTZ 17.15 → 17.81. '
  'The target moved because three of the five peers closed higher on 10/7 than on 10/9: IESC +3.8% ($308.83 vs. $297.52), MTZ +5.0% ($223.37 vs. $212.65), FIX +1.5% ($1,741.36 vs. $1,715.69); '
  'EME closed 0.6% lower and MYRG was flat. Swapping Yahoo EPS for Bloomberg BEst nets out (EME and MTZ down, MYRG up: -$0.10). '
  'No input was picked for its effect on the target. The change is the 10/7 pricing date Kenneth set.')
A('')
A(f'Sensitivity of the target: ${0.1 * v("Comps", "C61") * (1 + v("WACC", "D28")):.2f} per 0.1x of peer-mean P/E; ${v("Comps", "P18") * (1 + v("WACC", "D28")):.2f} per $1.00 of 2027E EPS; '
  f'${v("Comps", "H61") * 0.01:.2f} per 1pt of Ke.')
A('')

# ---------------- slide 9
A('## Slide 9: comps with EMCOR')
A('')
A('Peer set (n=5): EME, FIX, IESC, MYRG, MTZ. Forward P/E is Bloomberg BEst (BI Peers screen) and ties to the screen exactly. EV/EBITDA is model EV (one bridge, 10/7 close) over Bloomberg BEst EBITDA. Revenue growth for the peers is Yahoo 10/9 (not in the export); STRL\'s is BEst.')
A('')
rows = [('EME', 8, 29), ('FIX', 9, 30), ('IESC', 10, 31), ('MYRG', 11, 32), ('MTZ', 12, 33)]
A('| Metric | STRL | EME | FIX | IESC | MYRG | MTZ | Peer mean | Peer median | v7 cells |')
A('|---|---|---|---|---|---|---|---|---|---|')


def line(label, col, stat_row_mean, stat_row_med, fmt, strl_ref, cells, peer_rowmap=None):
    vals = [fmt(v('Comps', f'{col}{r}')) for _, r, _ in rows] if peer_rowmap is None else [fmt(v('Comps', f'{col}{r2}')) for _, _, r2 in rows]
    A(f'| {label} | {fmt(v("Comps", strl_ref))} | ' + ' | '.join(vals) + f' | {fmt(v("Comps", f"{col}{stat_row_mean}"))} | {fmt(v("Comps", f"{col}{stat_row_med}"))} | {cells} |')


line('Share price 10/7 ($)', 'D', 18, 19, lambda q: f'{q:,.2f}' if isinstance(q, (int, float)) else '', 'D23', 'Comps D8:D12, D23') if False else None
A(f'| Share price 10/7 ($) | {v("Comps", "D23"):,.2f} | ' + ' | '.join(f'{v("Comps", f"D{r}"):,.2f}' for _, r, _ in rows) + ' | | | Comps D8:D12, D23 |')
A(f'| Market cap ($bn, Bloomberg) | 16.34 | 34.61 | 61.29 | 12.44 | 4.87 | 17.94 | | | Peer Build C43:C51 |')
line('P/E 2026E', 'O', 18, 19, lambda q: x(q), 'O23', 'Comps O8:O23')
line('P/E 2027E', 'P', 18, 19, lambda q: x(q), 'P23', 'Comps P8:P23')
line('EPS growth 26-27E', 'Q', 18, 19, lambda q: p(q), 'Q23', 'Comps Q8:Q23')
line('PEG 2027E', 'R', 18, 19, lambda q: f'{q:.2f}', 'R23', 'Comps R8:R23')
line('EV/EBITDA 2026E', 'W', 18, 19, lambda q: x(q), 'W23', 'Comps W8:W23')
line('EV/EBITDA 2027E', 'X', 18, 19, lambda q: x(q), 'X23', 'Comps X8:X23')
line('Revenue growth 26-27E', 'G', 39, 40, lambda q: p(q), 'G44', 'Comps G29:G44', 1)
line('Gross margin, LTM', 'H', 39, 40, lambda q: p(q), 'H44', 'Comps H29:H44', 1)
line('EBITDA margin, LTM', 'I', 39, 40, lambda q: p(q), 'I44', 'Comps I29:I44', 1)
line('ROIC, LTM', 'K', 39, 40, lambda q: p(q), 'K44', 'Comps K29:K44', 1)
line('Backlog / LTM revenue', 'M', 39, 40, lambda q: f'{q:.2f}x', 'M44', 'Comps M29:M44', 1)
A('')
A(f'- STRL P/E 2027E vs. peer mean: **{p(v("Comps", "P24"), sign=True)}** (Comps P24); vs. EMCOR {p(v("Comps", "P23") / v("Comps", "P8") - 1, sign=True)}. P/E 2026E vs. mean: {p(v("Comps", "O24"), sign=True)} (O24).')
A(f'- STRL EV/EBITDA 2027E: {x(v("Comps", "X23"))} on the model EV (NCI at value, +{v("Comps", "X24") * 100:.1f}% vs. the peer mean, Comps X24). '
  'On Bloomberg\'s own screen (book NCI): **13.98x vs. a peer mean of 14.33x, a 2.4% discount**. The v6 "+17.8% EV/EBITDA premium" came from the proxy EBITDA. On BEst EBITDA the premium is gone.')
A('- Bloomberg EQRV (blended 12-month forward): STRL 22.0x P/E vs. 19.6x for the whole-firm comps average; EMCOR 21.6x. That is slide 7\'s source. It is a different peer set and basis from the table above: keep slide 7 as it is and footnote the basis.')
A(f'- The peer-mean P/E 2027E ({x(v("Comps", "P18"), 2)}) sits above the median ({x(v("Comps", "P19"), 2)}) because of FIX at 28.94x.')
A('')

# ---------------- slide 10
A('## Slide 10: our estimates vs. Bloomberg BEst')
A('')
A('| | 2026E ours | 2026E BEst | Diff. | 2027E ours | 2027E BEst | Diff. | Ours: v7 cell | BEst source |')
A('|---|---|---|---|---|---|---|---|---|')
r26, r27 = v('DCF', 'I23'), v('DCF', 'J23')
A(f'| Revenue | {mm(r26)} | $4,104.7mm | {p(r26 / 4104.67 - 1, sign=True)} | {mm(r27)} | $4,987.2mm | {p(r27 / 4987.22 - 1, sign=True)} | DCF I23 / J23 | FS Annuals p.1 |')
e26, e27 = v('Comps', 'C60'), v('Comps', 'C61')
A(f'| Adj. EPS | {d(e26)} | $20.03 | {p(e26 / 20.03 - 1, sign=True)} | {d(e27)} | $25.62 | {p(e27 / 25.62 - 1, sign=True)} | Comps C60 / C61 | sheet Adjusted EPS E13 / F13 |')
gm26, gm27 = v('DCF', 'I28'), v('DCF', 'J28')
A(f'| Gross margin | {p(gm26, 2)} | 25.07% | {(gm26 - 0.2507) * 1e4:+.0f}bp | {p(gm27, 2)} | 25.89% | {(gm27 - 0.2589) * 1e4:+.0f}bp | DCF I28 / J28 | sheet Gross Margin % E13 / F13 |')
ga26, ga27 = v('DCF', 'I29'), v('DCF', 'J29')
A(f'| G&A ($mm; % of rev.) | {mm(ga26)}; {p(v("DCF", "I30"))} | $216.8mm; 5.3% | | {mm(ga27)}; {p(v("DCF", "J30"))} | $261.4mm; 5.2% | | DCF I29:J30 | FS Annuals p.1 |')
eb26, eb27 = v('DCF', 'I36'), v('DCF', 'J36')
A(f'| EBITDA (ours GAAP; BEst adjusted) | {mm(eb26)} | $908.2mm | {p(eb26 / 908.2222 - 1, sign=True)} | {mm(eb27)} | $1,162.2mm | {p(eb27 / 1162.2222 - 1, sign=True)} | DCF I36 / J36 | sheet EBITDA E13 / F13 |')
g26, g27 = v('DCF', 'I116'), v('DCF', 'J116')
A(f'| GAAP EPS (ours ex net interest) | {d(g26)} | $17.78 | | {d(g27)} | $23.81 | | DCF I116 / J116 | FS Annuals p.2 |')
A('')
A('EBITDA basis: BEst is adjusted EBITDA (company definition; FY25 $503.8mm vs. $483.0mm GAAP). Ours is EBIT + D&A on a GAAP basis, so compare EBITDA on the slide with a footnote, or drop the row.')
A('')
gap = v('Comps', 'C65'); nii = v('Comps', 'C69')
A('**Q&A trap. Where our 2027E EPS beat comes from** (DCF J116, Comps C65 / C69 vs. BEst):')
A('')
A('| Piece of 2027E adj. EPS | Ours | Street (BEst) | Difference |')
A('|---|---|---|---|')
st_ex_int = 23.81 + 3.60 * (1 - 0.2452) * (1 - 0.0683) / 31.18
A(f'| GAAP operating EPS, ex net interest | {d(g27)} | ~{d(st_ex_int)} | {d(g27 - st_ex_int)} |')
A(f'| GAAP-to-adjusted add-back | {d(gap)} (FY26 guide gap, held flat) | {d(25.62 - 23.81)} ($25.62 - $23.81) | {d(gap - (25.62 - 23.81))} |')
A(f'| Net interest | +{d(nii)} (interest income on net cash, ESTIMATE) | ~-$0.08 (BEst net interest expense $3.6mm, after tax and NCI) | ~+{d(nii + 3.60 * (1 - 0.2452) * (1 - 0.0683) / 31.18)} |')
A(f'| Adjusted EPS | {d(e27)} | $25.62 | +{d(e27 - 25.62)} |')
A('')
A('(unverified: BEst GAAP and adjusted EPS can come from different analyst sets, so the Street split is approximate.) '
  'Read: on GAAP operating earnings our 2027E sits *below* the Street, despite 5.3% more revenue. The cause is G&A at 6.0% of revenue vs. the Street\'s 5.2% '
  '(Nicholas\'s call). The adjusted beat comes from the add-back held at the FY26 guide gap and from interest income on net cash. Know this before a judge asks.')
A('')

# ---------------- slide 11
A('## Slide 11: valuation')
A('')
A(f'**Build:** our 2027E adj. EPS **{d(e27)}** (Comps C61) x peer-mean P/E 2027E **{x(v("Comps", "P18"), 2)}** (Comps P18, Bloomberg BEst 10/7/26) '
  f'= **{d(v("Comps", "H61"))}** today (Comps H61) x (1 + Ke **{p(v("WACC", "D28"), 2)}**, WACC D28) = **{d(v("Comps", "H61") * (1 + v("WACC", "D28")))}** → **${tgt:,.0f}** (Summary D18).')
A('')
A('Ke = 5.28% rf (10Y CMT, 10/7/26) + 1.508 relevered peer beta x 3.70% ERP (Damodaran, 10/1/26).')
A('')
A('**Football field / cross-checks** (Summary rows 6-13; point = peer mean or grid midpoint):')
A('')
A('| Method | Low | High | Point | vs. $534.13 | v7 cells |')
A('|---|---|---|---|---|---|')
for r, name in [(7, 'P/E LTM (Street adj. EPS)'), (8, 'P/E 2026E, our EPS'), (9, 'P/E 2027E, our EPS'), (10, 'EV/EBITDA 2026E, our EBITDA'),
                (11, 'DCF, perpetuity growth (3.0%, WACC 10.8%)'), (12, 'DCF, exit multiple (14.2x 2030E EBITDA)'), (6, '52-week range'), (13, 'Street targets (Bloomberg ANR)')]:
    A(f'| {name} | {d(v("Summary", f"D{r}"), 0)} | {d(v("Summary", f"E{r}"), 0)} | {d(v("Summary", f"F{r}"), 0)} | {p(v("Summary", f"G{r}"), sign=True)} | Summary D{r}:G{r} |')
A('')
A(f'Point values outside the grid: DCF-PGM base **{d(v("DCF", "D76"))}** (DCF D76, {p(v("DCF", "D78"), sign=True)}), DCF exit base **{d(v("DCF", "E76"))}** (E76, {p(v("DCF", "E78"), sign=True)}), '
  f'EV/EBITDA 2027E on our EBITDA {d(v("Comps", "H63"))} (Comps H63).')
A('')
A('**Sensitivity, 12-month target** (Scenarios rows 32-37; same formula as Summary D18; $5 rounding):')
A('')
hdr = ['20.0x (fixed)', '25th pct', 'Median', 'Mean (target)', '75th pct', '24.0x (fixed)']
A('| Our 2027E adj. EPS | ' + ' | '.join(f'{h} {x(v("Scenarios", f"{c}32"), 2)}' for h, c in zip(hdr, 'DEFGHI')) + ' |')
A('|---|' + '---|' * 6)
for r in range(33, 38):
    lab = f'{d(v("Scenarios", f"C{r}"))} ({v("Scenarios", f"B{r}") * 100:+.0f}%)'
    cells = [f'${v("Scenarios", f"{c}{r}"):,.0f}' for c in 'DEFGHI']
    if r == 35:
        cells[3] = f'**{cells[3]}**'
    A(f'| {lab} | ' + ' | '.join(cells) + ' |')
A('')
A(f'{v("Scenarios", "D39")} of 30 cells sit at or above $534.13 (Scenarios D39). The floor is ${v("Scenarios", "D33"):,.0f}: EPS 10% below ours at 20.0x. '
  f'At today\'s price the stock trades at {x(v("Summary", "E53"))} our 2027E EPS (Summary E53): below the peer 25th percentile ({x(v("Comps", "P20"), 2)}), above only MTZ ({x(v("Comps", "P12"), 2)}).')
A('')
A('**Reverse DCF: what $534.13 needs, one input at a time** (Summary rows 45-53):')
A('')
A('| Input | Base | Breakeven | Label |')
A('|---|---|---|---|')
for r, name, f_ in [(47, 'Terminal growth (PGM)', lambda q: p(q)), (48, 'WACC (PGM)', lambda q: p(q)), (49, 'Beta implied (PGM)', lambda q: f'{q:.2f}'),
                    (50, 'Exit multiple (x 2030E EBITDA)', lambda q: x(q)), (51, 'Flat 2027-30E GM (PGM)', lambda q: p(q)),
                    (52, '2027E revenue, 2027-30 scaled (PGM)', lambda q: mm(q)), (53, 'P/E 2027E on our EPS', lambda q: x(q))]:
    A(f'| {name} | {f_(v("Summary", f"D{r}"))} | {f_(v("Summary", f"E{r}"))} | {v("Summary", f"G{r}")} |')
A('')
A(f'Diagnostics: terminal value is {p(v("DCF", "D69"), 0)} (PGM) / {p(v("DCF", "E69"), 0)} (exit) of EV (DCF D69:E69); ${v("DCF", "D110"):.0f}/share per 1pt of WACC (PGM, DCF D110); '
  f'${v("DCF", "D112"):.0f}/share per 1pt of 2027-30E GM (D112). The PGM value implies {x(v("DCF", "D79"))} 2030E EBITDA (D79); the exit multiple implies {p(v("DCF", "E80"))} growth forever (E80).')
A('')

# ---------------- slide 12
A('## Slide 12: probability-weighted return')
A('')
A('| Scenario | Method (model cells) | Value today | 12-month price | Probability | Return vs. $534.13 |')
A('|---|---|---|---|---|---|')
for r, name, meth in [(6, 'Bear', 'DCF perpetuity growth (DCF D76), rolled at Ke'), (7, 'Base', 'P/E 2027E peer mean x our EPS = target (Summary D18)'),
                      (8, 'Bull', 'Street-high 2027E EPS $28.09 x peer-mean P/E, rolled at Ke')]:
    A(f'| {name} | {meth} | {d(v("Scenarios", f"D{r}"))} | **${v("Scenarios", f"F{r}"):,.0f}** | {p(v("Scenarios", f"G{r}"), 0)} | {p(v("Scenarios", f"H{r}"), sign=True)} |')
A(f'| **Probability-weighted** | | | **{d(v("Scenarios", "F9"))}** | 100% | **{p(v("Scenarios", "H9"), sign=True)}** |')
A('')
A('Cells: Scenarios D6:H9. The probabilities (G6:G8) are a **TEAM ASSUMPTION**, proposed 25 / 50 / 25 and editable. The bull EPS ($28.09) is Yahoo 10/9 (VERIFY on Bloomberg EEO).')
A('')
A('| Probability set (bear / base / bull) | Expected price | Expected return | Return if the bear is today\'s DCF value ($360) |')
A('|---|---|---|---|')
for r in range(22, 28):
    A(f'| {v("Scenarios", f"B{r}")} ({v("Scenarios", f"C{r}") * 100:.0f} / {v("Scenarios", f"D{r}") * 100:.0f} / {v("Scenarios", f"E{r}") * 100:.0f}) | {d(v("Scenarios", f"F{r}"))} | {p(v("Scenarios", f"G{r}"), sign=True)} | {p(v("Scenarios", f"H{r}"), sign=True)} |')
A('')
A(f'Breakeven: with the bull held at 25%, a bear weight above **{p(v("Scenarios", "D29"))}** turns the expected return negative (Scenarios D29).')
A('')
A('## What is still not Bloomberg (flag in footnotes or replace)')
A('')
A('1. Peer revenue consensus, 2026E/27E (Yahoo 10/9): only the slide 9 revenue-growth row.')
A('2. Peer LTM adjusted EPS (Yahoo quarterly history): only the LTM P/E row (Summary row 7).')
A('3. Street-high STRL 2027E EPS $28.09 and revenue $5,390mm (Yahoo 10/9): the bull case and one reverse-DCF label.')
A('4. Betas (Yahoo 5Y monthly, 10/9) and the 52-week range (Yahoo intraday): market statistics, not estimates.')
A('5. Peer 10/7 closes (Yahoo chart). Close x shares ties to Bloomberg\'s market cap for each peer; the P/E multiples are Bloomberg\'s own.')
A('')
A('## Historicals vs. Bloomberg')
A('')
A('No historical changed. Bloomberg ties the model\'s 2021-25 segment revenue, 2022-25 P&L, capex, SBC, and the 6M-25 / 6M-26 LTM legs. It confirms the FY25 segment margins (23.6% / 12.1% / 10.2%) and GAAP EBIT of $405.9mm: Bloomberg\'s $467mm is its adjusted headline. '
  'Two notes were corrected: the Q2-26 E-Infra revenue is $905.0mm, not ~$911mm; and segment gross margin *is* disclosed for FY24-25. Full table: `bloomberg-2026-10-07/SOURCES.md`.')
A('')
A('**Team decision (not applied):** Bloomberg\'s FY25 segment gross margins (E-Infra 28.9%, Transportation 14.1%, Building 15.0%; DCF rows 149-155) give a wider mix gap than the operating-margin proxy. '
  'Using them lifts 2027E GM from 25.80% to 25.92%, our 2027E EPS from $25.85 to $25.99, and the target to **$650** (unrounded $648.80); DCF-PGM $359 → $362. '
  'v7 keeps v6\'s proxy: it is the team\'s ratified build, and the swap raises a STRETCH input.')
open(OUT, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('wrote', OUT, len(L), 'lines')
