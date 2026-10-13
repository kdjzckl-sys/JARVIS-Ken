"""Build STRL_PE_Comps_DCF_v7.xlsx from v6: Street inputs to Bloomberg BEst as of 10/7/26.
Method unchanged (P/E-led 12-month target on our EPS; DCF cross-check; G&A 6%; mix-driven GM).
Every input change is recorded to the 'Change Log v7' sheet with old value, new value and source.
"""
import datetime as dt
from copy import copy
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

BASE = 'C:/Users/lionelke/Downloads/JARVIS/os/career/strl-valuation/'
SRC = BASE + 'STRL_PE_Comps_DCF_v6.xlsx'
DST = BASE + 'STRL_PE_Comps_DCF_v7.xlsx'
PACK = 'os/career/strl-valuation/bloomberg-2026-10-07/'

wb = openpyxl.load_workbook(SRC)
PB, MD, CO, WA, DC, SU, CV, NO = (wb[s] for s in ['Peer Build', 'Market Data', 'Comps', 'WACC', 'DCF', 'Summary', 'Cover', 'Notes'])

LOG = []  # (sheet, cell, item, old, new, source)


def setv(ws, ref, new, source, item=None):
    old = ws[ref].value
    ws[ref].value = new
    if item is None:
        item = str(ws['B' + ''.join(ch for ch in ref if ch.isdigit())].value or '')[:70]
    LOG.append((ws.title, ref, item, old, new, source))


def repl(ws, ref, old_sub, new_sub, source='Text sweep (v7)', log=True):
    v = ws[ref].value
    assert isinstance(v, str) and old_sub in v, (ws.title, ref, old_sub)
    ws[ref].value = v.replace(old_sub, new_sub)
    if log:
        LOG.append((ws.title, ref, 'note text', old_sub, new_sub, source))


def clone(dst, src, fmt=None):
    dst.font = copy(src.font); dst.fill = copy(src.fill); dst.border = copy(src.border)
    dst.alignment = copy(src.alignment); dst.number_format = fmt or src.number_format


BBG_BI = 'Bloomberg BI Peers screen · 10/7/26 (STRL Bloomberg Data.xlsx, sheet Comps, image12/13; ' + PACK + 'peer_multiples_bi_peers.csv)'
BBG_EQRV = 'Bloomberg EQRV · 10/7/26 (xlsx sheet Comps rows 64-92; peer_eqrv_blended_forward.csv)'
YCLOSE = 'Yahoo chart API · 10/7/26 close, pulled 10/12/26 (no peer price in the Bloomberg export; close x shares ties to the EQRV market cap)'

# ---------------------------------------------------------------- Market Data
setv(MD, 'C6', 534.13, 'Bloomberg ANR / EEO / GP · 10/7/26 close (xlsx Random Stats image2-4); Yahoo 10/7 close ties')
MD['H6'].value = 'Bloomberg · ANR / EEO / GP screens · 10/7/26 close (STRL Bloomberg Data.xlsx, Random Stats image2-4; ' + PACK + 'strl_market.csv). Yahoo chart 10/7 close ties ($534.13).'
setv(MD, 'C7', dt.datetime(2026, 10, 7), 'Bloomberg export date 10/7/26 (one pricing date for every price, incl. rf)')
MD['H8'].value = 'Yahoo · chart API · 52-week intraday high (6/4/26) and low (12/17/25); unchanged on a 10/7/26 window. Bloomberg GP (YTD closes): $993.74 / $297.62.'
repl(MD, 'H47', '(Yahoo)', '(Bloomberg Adjusted EPS sheet / ERN "Comp" column)')
repl(MD, 'B68', 'vs. Yahoo Quarters', 'vs. Bloomberg Quarters')
repl(MD, 'H68', '(Yahoo)', '(Bloomberg Adjusted EPS sheet, 10/7/26)')

# ---------------------------------------------------------------- WACC
setv(WA, 'D24', 0.0528, 'U.S. Treasury daily par yield curve, 10Y CMT, 10/7/26 (5.28%); v6 used 5.24% at 10/9')
WA['K24'].value = 'U.S. Treasury · daily par yield curve, 10Y CMT · 10/7/26: 5.28% (pricing date; 10/8 5.22%, 10/9 5.24%). ' + PACK + 'market_inputs_non_bloomberg.csv.'
repl(WA, 'K7', 'Yahoo · 5Y monthly beta vs. S&P 500 · 10/9/26 (Peer Build col L).',
     'Yahoo · 5Y monthly beta vs. S&P 500 · 10/9/26 (Peer Build col L; not in the Bloomberg export; a monthly beta does not move 10/7-10/9).')

# ---------------------------------------------------------------- Peer Build: section B prices
setv(PB, 'C17', 'Price 10/7 ($)', 'header', 'Section B header')
closes = {18: ('EME', 784.66), 19: ('FIX', 1741.36), 20: ('IESC', 308.83), 21: ('PWR', 701.07),
          22: ('MYRG', 313.08), 23: ('MTZ', 223.37), 24: ('DY', 282.46), 25: ('GVA', 114.67)}
for r, (t, px) in closes.items():
    setv(PB, f'C{r}', px, YCLOSE, f'{t} share price')
    repl(PB, f'V{r}', 'Price and beta: Yahoo · 10/9/26.', 'Price: 10/7/26 close (Yahoo chart API; ties to the Bloomberg EQRV market cap, Peer Build col O). Beta: Yahoo 5Y monthly · 10/9/26.', log=False)

# ---------------------------------------------------------------- Peer Build: section D Bloomberg multiples
hdr_sec, hdr_col = PB['B27'], PB['B28']
in9, f9, n9 = PB['D18'], PB['E18'], PB['V18']
r0 = 41
PB.cell(r0, 2).value = 'D. Bloomberg BEst Multiples, as of 10/7/26 (BI Peers Screen): Drive the Forward P/E and EV/EBITDA'
for c in range(2, 23):
    clone(PB.cell(r0, c), hdr_sec)
heads = ['Ticker', 'Mkt Cap ($mm)', 'EV ($mm)', 'P/E LTM (x)', 'P/E FY1 (x)', 'P/E FY2 (x)', 'EV/EBITDA LTM (x)',
         'EV/EBITDA FY1 (x)', 'EV/EBITDA FY2 (x)', 'BEst EBITDA FY1 ($mm)', 'BEst EBITDA FY2 ($mm)',
         'BEst EPS FY1 ($)', 'BEst EPS FY2 ($)', 'Memo: Close x Dil. Shs vs. Mkt Cap (%)',
         'BEst EBITDA CY26 ($mm)', 'BEst EBITDA CY27 ($mm)']
for i, h in enumerate(heads):
    PB.cell(r0 + 1, 2 + i).value = h
    clone(PB.cell(r0 + 1, 2 + i), hdr_col)
PB.cell(r0 + 1, 22).value = 'Notes / Source'
clone(PB.cell(r0 + 1, 22), hdr_col)
# ticker: (EQRV mkt cap $mm full precision, BI EV $bn, pe ltm, fy1, fy2, ev/ebitda ltm, fy1, fy2)
bbg = [
    ('EME', 34611.27491866, 34.24, 26.54, 23.80, 21.06, 17.22, 15.63, 13.99),
    ('FIX', 61285.99674744, 59.80, 42.00, 35.79, 28.94, 25.64, 25.16, 20.65),
    ('IESC', 12439.57542738, 12.13, 36.96, 26.69, 22.86, 25.35, 20.32, 14.64),
    ('PWR', 105401.24253051, 111.60, 74.91, 41.95, 35.54, 35.13, 27.09, 23.20),
    ('MYRG', 4874.42079, 4.80, 30.34, 25.99, 21.94, 15.48, 14.05, 11.87),
    ('MTZ', 17937.71623476, 20.98, 34.39, 24.02, 17.81, 7.76, 13.18, 10.48),
    ('DY', 8519.26391422, 11.23, 24.89, 16.55, 13.72, 11.43, 10.34, 9.02),
    ('GVA', 5018.4763617, 5.85, 22.35, 16.13, 14.24, 10.34, 8.77, 7.85),
]
fmt_x = '0.00"x"'
fmt_mm = PB['E18'].number_format
for i, (t, mc, ev, pl, p1, p2, el, e1, e2) in enumerate(bbg):
    r = r0 + 2 + i            # 43..50
    rb = 18 + i               # section B row (same ticker order)
    rc = 29 + i               # section C row
    PB.cell(r, 2).value = t; clone(PB.cell(r, 2), PB['B18'])
    vals = [mc, ev * 1000, pl, p1, p2, el, e1, e2]
    fm = [fmt_mm, fmt_mm, fmt_x, fmt_x, fmt_x, fmt_x, fmt_x, fmt_x]
    for j, (v, f_) in enumerate(zip(vals, fm)):
        c = PB.cell(r, 3 + j); c.value = v; clone(c, in9, f_)
        LOG.append(('Peer Build', c.coordinate, f'{t} {heads[1 + j]}', None, v, BBG_EQRV if j == 0 else BBG_BI))
    PB.cell(r, 11).value = f'=D{r}/I{r}'; clone(PB.cell(r, 11), f9, fmt_mm)
    PB.cell(r, 12).value = f'=D{r}/J{r}'; clone(PB.cell(r, 12), f9, fmt_mm)
    PB.cell(r, 13).value = f'=$C{rb}/F{r}'; clone(PB.cell(r, 13), f9, '$0.00')
    PB.cell(r, 14).value = f'=$C{rb}/G{r}'; clone(PB.cell(r, 14), f9, '$0.00')
    PB.cell(r, 15).value = f'=$C{rb}*$D{rb}/C{r}-1'; clone(PB.cell(r, 15), f9, '0.0%')
    PB.cell(r, 16).value = f'=R{rc}*K{r}+(1-R{rc})*L{r}'; clone(PB.cell(r, 16), f9, fmt_mm)
    PB.cell(r, 17).value = f'=L{r}'; clone(PB.cell(r, 17), f9, fmt_mm)
    note = (f'{t}: Mkt cap EQRV (full precision); EV, P/E and EV/EBITDA LTM / FY1 / FY2: BI Peers screen · 10/7/26. '
            'BEst EBITDA = Bloomberg EV / EV/EBITDA; BEst EPS = 10/7 close / P/E (both implied: the export has multiples, not levels). '
            'CY26 EBITDA uses the section C weight (col R).')
    if t == 'IESC':
        note += ' Sep FYE: FY1 = FY Sep-26 ($308.83 / 26.69x = $11.57, the v6 Yahoo FY26 mean), FY2 = FY Sep-27.'
    if t == 'DY':
        note += ' Jan FYE: FY1 = FY ending 1/31/27 (CY26), FY2 = FY ending 1/31/28 (CY27).'
    if t in ('PWR', 'DY', 'GVA'):
        note += ' Removed from the peer set 10/11/26: memo only, outside the stats.'
    PB.cell(r, 22).value = note; clone(PB.cell(r, 22), n9)
# STRL row 51
r = r0 + 10
PB.cell(r, 2).value = 'STRL'; clone(PB.cell(r, 2), PB['B26'])
strl = [16338.24511934, 16240.0, 37.80, 26.67, 20.85, 22.34, 17.89, 13.98]
fm = [fmt_mm, fmt_mm, fmt_x, fmt_x, fmt_x, fmt_x, fmt_x, fmt_x]
for j, (v, f_) in enumerate(zip(strl, fm)):
    c = PB.cell(r, 3 + j); c.value = v; clone(c, in9, f_)
    LOG.append(('Peer Build', c.coordinate, f'STRL {heads[1 + j]} (memo)', None, v, BBG_EQRV if j == 0 else BBG_BI))
for col, v, src_ in [(11, 908.22222222, 'xlsx sheet EBITDA E13'), (12, 1162.22222222, 'xlsx sheet EBITDA F13'),
                     (13, 20.03, 'xlsx sheet Adjusted EPS E13'), (14, 25.62, 'xlsx sheet Adjusted EPS F13')]:
    c = PB.cell(r, col); c.value = v; clone(c, in9, fmt_mm if col < 13 else '$0.00')
    LOG.append(('Peer Build', c.coordinate, 'STRL ' + heads[col - 2], None, v, 'Bloomberg BEst · 10/7/26 · ' + src_))
PB.cell(r, 15).value = f'=$C26*$D26/C{r}-1'; clone(PB.cell(r, 15), f9, '0.0%')
PB.cell(r, 16).value = f'=R37*K{r}+(1-R37)*L{r}'; clone(PB.cell(r, 16), f9, fmt_mm)
PB.cell(r, 17).value = f'=L{r}'; clone(PB.cell(r, 17), f9, fmt_mm)
PB.cell(r, 22).value = ('STRL: BEst adjusted EBITDA $908.2mm / $1,162.2mm (xlsx sheet EBITDA E13:F13) and adjusted EPS $20.03 / $25.62 '
                        '(sheet Adjusted EPS E13:F13), 10/7/26. P/E FY1 / FY2 tie: $534.13 / $20.03 = 26.67x, / $25.62 = 20.85x. '
                        "Bloomberg's STRL EV ($16.24B) carries book NCI; the model EV carries NCI at value (Market Data row 60), so Comps W23:X23 sit above Bloomberg's 17.89x / 13.98x. "
                        'The multiples screen (image1) shows 26.46x / 20.69x on a different EPS set: memo only.')
clone(PB.cell(r, 22), n9)
PB.cell(r0 + 11, 2).value = ('Peer forward P/E (Comps O:P) = 10/7 close / BEst EPS here = the Bloomberg P/E FY1 / FY2 exactly (IESC blended to December). '
                             'Peer EV/EBITDA (Comps W:X) = model EV (one bridge, 10/7 close) / BEst EBITDA here: within 1% of the Bloomberg screen for EME, FIX, IESC and MYRG; '
                             'MTZ sits ~6% below (model EV $19.8B vs. Bloomberg $20.98B: weighted diluted shares 78.9mm vs. ~80.3mm implied by the EQRV cap, and $367mm of equity investments netted).')
clone(PB.cell(r0 + 11, 2), PB['B39'])

# section C: EPS now Bloomberg-implied; revenue: STRL Bloomberg, peers Yahoo
setv(PB, 'D28', 'EPS FY1 ($, BEst)', 'header', 'Section C header')
setv(PB, 'E28', 'EPS FY2 ($, BEst)', 'header', 'Section C header')
setv(PB, 'H28', '# Est. (Yahoo, Memo)', 'header', 'Section C header')
for i in range(8):
    rc, rd = 29 + i, 43 + i
    t = bbg[i][0]
    for col, src_col in (('D', 'M'), ('E', 'N')):
        setv(PB, f'{col}{rc}', f"={src_col}{rd}", 'Bloomberg BEst implied EPS (Peer Build section D) replaces Yahoo 10/9 consensus', f'{t} EPS')
        clone(PB[f'{col}{rc}'], f9, '$0.00')
    PB[f'V{rc}'].value = (PB[f'V{rc}'].value.replace('Yahoo · earningsTrend / earningsHistory · 10/9/26: consensus mean, analyst count, last-4 adjusted EPS.',
                                                     'EPS FY1 / FY2: Bloomberg BEst, implied from the BI Peers P/E (section D row ' + str(rd) + ') · 10/7/26. '
                                                     'Revenue FY0 / FY1, analyst count and last-4 adjusted EPS: Yahoo · earningsTrend / earningsHistory · 10/9/26 (not in the Bloomberg export).'))
for col, v in (('D', '=M51'), ('E', '=N51')):
    setv(PB, f'{col}37', v, 'Bloomberg BEst adjusted EPS (Peer Build row 51) · 10/7/26; same values as the v6 Yahoo mean', 'STRL EPS')
    clone(PB[f'{col}37'], f9, '$0.00')
setv(PB, 'F37', 4104.67, 'Bloomberg BEst · Financial Statements Annuals PDF p.1 · 10/7/26 (FY26E revenue)', 'STRL revenue 2026E')
setv(PB, 'G37', 4987.22, 'Bloomberg BEst · Financial Statements Annuals PDF p.1 · 10/7/26 (FY27E revenue)', 'STRL revenue 2027E')
setv(PB, 'H37', 'BEst', 'Bloomberg export carries no STRL estimate count; ANR: 13 sources, 9 ratings (9/0/0)', 'STRL # est.')
PB['V37'].value = ('Dec FYE. Bloomberg BEst · 10/7/26: adjusted EPS $20.03 / $25.62 (row 51), revenue $4,104.7mm / $4,987.2mm (Financial Statements Annuals p.1). '
                   'Last-4 adjusted EPS from the Bloomberg Adjusted EPS sheet (Q3-25 $3.48, Q4-25 $3.08, Q1-26 $3.59, Q2-26 $5.80 = $15.95). '
                   'Analyst count not in the export (ANR: 9 Buy / 0 Hold / 0 Sell). Street range (Yahoo 10/9, n=8): 2027E EPS $22.77-28.09, revenue $4,589-5,390mm.')
PB['V28'].value = 'Notes / Source'

# ---------------------------------------------------------------- Comps
for i, r in enumerate(range(8, 13)):
    rd = {0: 43, 1: 44, 2: 45, 3: 47, 4: 48}[i]   # EME FIX IESC MYRG MTZ
    t = CO[f'C{r}'].value
    setv(CO, f'T{r}', f"='Peer Build'!$P{rd}", 'Bloomberg BEst EBITDA (implied, Peer Build section D) replaces the consensus revenue x LTM margin proxy', f'{t} EBITDA 2026E')
    setv(CO, f'U{r}', f"='Peer Build'!$Q{rd}", 'Bloomberg BEst EBITDA (implied, Peer Build section D) replaces the consensus revenue x LTM margin proxy', f'{t} EBITDA 2027E')
    CO[f'Z{r}'].value = (f'{t}: Peer Build rows {CO[f"Z{r}"].value.split("rows ")[1].split(" ·")[0]} / {rd} · 10/7/26 close · '
                         'forward P/E and EBITDA: Bloomberg BEst (BI Peers, 10/7/26); LTM EPS: Yahoo last-4 quarters.')
setv(CO, 'T23', "='Peer Build'!$P51", 'Bloomberg BEst adjusted EBITDA 2026E $908.2mm (xlsx sheet EBITDA E13) replaces proxy $830.3mm', 'STRL EBITDA 2026E')
setv(CO, 'U23', "='Peer Build'!$Q51", 'Bloomberg BEst adjusted EBITDA 2027E $1,162.2mm (xlsx sheet EBITDA F13) replaces proxy $994.4mm', 'STRL EBITDA 2027E')
CO['Z23'].value = ('STRL (memo): Market Data + Peer Build rows 37 / 51 (Bloomberg BEst · 10/7/26: EPS $20.03 / $25.62, adj. EBITDA $908.2mm / $1,162.2mm). '
                   "EV includes NCI at value, so W:X sit above Bloomberg's 17.89x / 13.98x (book-NCI EV $16.24B).")
CO['Z44'].value = 'STRL: BEst revenue $4,104.7mm / $4,987.2mm (Peer Build row 37, Bloomberg 10/7/26); peers: Yahoo 10/9 revenue consensus (not in the Bloomberg export). ROIC and RPO: Peer Build row 15 (Q2-26 10-Q).'
repl(CO, 'Z62', 'The model build in place of the consensus-revenue x LTM-margin proxy (rows 53-54).',
     'Rows 53-54 now run on Bloomberg BEst adjusted EBITDA (v7; the v6 proxy is gone). Our EBITDA is GAAP (EBIT + D&A), ~$20-25mm below an adjusted figure, so rows 62-63 lean low.')

# ---------------------------------------------------------------- DCF notes
repl(DC, 'O6', '(10/9/26)', '(10/7/26)')
repl(DC, 'O55', 'after the 10/9 valuation date', 'after the 10/7 valuation date')
repl(DC, 'O56', 'v1 used the 10/9 stub and dropped Jul 1-Oct 9 cash.', 'v1 used the post-valuation-date stub and dropped Jul 1-Oct 9 cash.')
repl(DC, 'O18', '(~$911mm = 78% of $1,168.2mm revenue)',
     '($905.0mm = 77.5% of $1,168.2mm revenue; Bloomberg Financial Statements Quarters p.1, corrected in v7 from "~$911mm = 78%")',
     source='Bloomberg FS Quarters p.1 / Segments Quarterly p.1: Q2-26 E-Infra revenue $905.00mm')
repl(DC, 'O18', 'is 6.4% above the $4,935mm consensus and inside the Street range ($4,589-5,390mm, Summary D57)',
     'is 5.3% above the $4,987mm Bloomberg BEst mean (10/7/26) and inside the Yahoo 10/9 Street range ($4,589-5,390mm, Summary D57)',
     source='Bloomberg FS Annuals p.1: BEst 2027E revenue $4,987.22mm')
DC['O28'].value = DC['O28'].value + ' Bloomberg BEst (10/7/26): 2026E 25.07%, 2027E 25.89% (xlsx sheet Gross Margin % E13:F13).'
DC['O32'].value = DC['O32'].value + (' v7: confirmed against Bloomberg. Segments Annual p.1 prints FY25 operating income $405.92mm, and the Financial Statements Annuals '
                                     'line items (572.31 - 154.81 - 22.19 - 8.33 + 18.93) sum to $405.91mm; $467.37mm is its adjusted headline.')
repl(DC, 'O143', '(via JARVIS berkshire initiation 10/4/26, segment table).',
     '(via JARVIS berkshire initiation 10/4/26, segment table). v7: confirmed against Bloomberg Segments Annual p.1 (346.04 / 1,466.78 = 23.59%; 77.81 / 640.67 = 12.15%; 39.07 / 382.60 = 10.21%).')
repl(DC, 'O147', 'Proxy: segment operating-margin gaps stand in for gross-margin gaps (segment GM is not disclosed).',
     'Proxy: segment operating-margin gaps stand in for gross-margin gaps. v7 correction: segment GM IS disclosed for FY24-25 '
     '(Bloomberg Segments Annual p.1-2; memo rows 149-155). The base keeps the team\'s v6 operating-margin build; the GM build is a team decision.',
     source='Bloomberg Segments Annual p.1-2: FY25 segment gross profit')
DC['O128'].value = 'Solved by bisection in the independent recompute for the 10/7/26 price ($534.13). To re-solve: Goal Seek D129 to 0 by changing D128.'

# DCF memo rows 149-155: disclosed segment GM (not in the base)
sec, lab, inp, fml, note = DC['B142'], DC['B143'], DC['D143'], DC['H146'], DC['O143']
DC['B149'].value = 'Memo (Not in the Base Case): Mix Uplift on Disclosed FY25 Segment Gross Margins (Bloomberg Segments Annual)'
for c in range(2, 16):
    clone(DC.cell(149, c), sec)
memo = [(150, 'E-Infrastructure Gross Profit, FY25 ($mm)', 424.55, 17), (151, 'Transportation Gross Profit, FY25 ($mm)', 90.30, 19),
        (152, 'Building Gross Profit, FY25 ($mm)', 57.46, 21)]
for r, l, v, rr in memo:
    DC[f'B{r}'].value = l; clone(DC[f'B{r}'], lab)
    DC[f'D{r}'].value = v; clone(DC[f'D{r}'], inp, '#,##0.0_);\\(#,##0.0\\);"-"_)')
    DC[f'E{r}'].value = f'=D{r}/$H${rr}'; clone(DC[f'E{r}'], fml, '0.0%_);\\(0.0%\\);"-"_)')
    LOG.append(('DCF', f'D{r}', l + ' (memo)', None, v, 'Bloomberg Segments Annual p.2 · Gross Profit - Company Basis · FY25'))
DC['O150'].value = ('Bloomberg Segments Annual p.1-2 · 10/7/26: FY25 segment GP (company basis) $424.55mm / $90.30mm / $57.46mm on revenue of $1,466.78 / $640.67 / $382.60mm '
                    '(col E: 28.9% / 14.1% / 15.0%; sums to the $572.31mm consolidated GP). FY24: 27.6% / 12.9% / 17.2%.')
clone(DC['O150'], note)
for r in (151, 152):
    DC[f'O{r}'].value = 'Bloomberg Segments Annual p.2 · Gross Profit - Company Basis · FY25 (see row 150).'
    clone(DC[f'O{r}'], note)
DC['B153'].value = 'Mix-Weighted Segment GM (%)'; clone(DC['B153'], lab)
DC['B154'].value = 'Mix Uplift vs. 2026E on Segment GM (pt)'; clone(DC['B154'], lab)
DC['B155'].value = 'Memo: 2027-30E GM on Segment GM Uplift (%)'; clone(DC['B155'], lab)
for col in 'HIJKLM':
    DC[f'{col}153'].value = f'=({col}17*$E$150+{col}19*$E$151+{col}21*$E$152)/{col}23'
    clone(DC[f'{col}153'], fml)
for col in 'JKLM':
    DC[f'{col}154'].value = f'={col}153-$I$153'; clone(DC[f'{col}154'], fml, '0.00%_);\\(0.00%\\);"-"_)')
    DC[f'{col}155'].value = f'=$I$28+{col}154'; clone(DC[f'{col}155'], fml)
DC['O154'].value = ('The GM gap between E-Infra and the other two segments is wider than the operating-margin gap (14-15pt vs. 11-13pt), so this uplift exceeds row 147. '
                    'Not linked to row 28: it raises a STRETCH input, and the mix build is the team\'s v6 call. $/share effect: deck-numbers file.')
clone(DC['O154'], note)

# ---------------------------------------------------------------- Summary
SU['D13'].value = 700; SU['E13'].value = 1000
LOG.append(('Summary', 'D13:E13', 'Street price targets low / high', '700 / 1,000 (Yahoo 10/9, n=7)', '700 / 1,000 (Bloomberg ANR, n=9)', 'Bloomberg ANR · 10/7/26 (image3)'))
SU['I13'].value = ('Bloomberg ANR · 10/7/26: 9 broker targets in consensus (9 Buy / 0 Hold / 0 Sell), low $700, high $1,000, mean $822 '
                   '(Zacks $592 and Baptista $811.80 greyed out of consensus). ' + PACK + 'strl_analyst_targets.csv.')
SU['I6'].value = 'Yahoo · chart API · 52-week intraday range to 10/7/26 (high 6/4/26, low 12/17/25).'
setv(SU, 'B45', '="Reverse DCF: What $"&TEXT(D15,"0.00")&" Implies (One Input at a Time, Rest at Base)"', 'Live text: was hard-coded $513', 'Reverse DCF title')
setv(SU, 'E46', '="Breakeven for $"&TEXT(D15,"0.00")', 'Live text: was hard-coded $513', 'Reverse DCF header')
repl(SU, 'I53', '$513 / our 2027E', 'Current price / our 2027E')
SU['I57'].value = 'Yahoo · earningsTrend +1y · 10/9/26: high $5.390B (7 analysts; low $4.589B). Not in the Bloomberg export; BEst mean $4,987mm (10/7/26).'
v = SU['C61'].value
assert 'P/E reaches $513 on our EPS (' in v
SU['C61'].value = v.replace('P/E reaches $513 on our EPS (', 'P/E reaches $"&TEXT(D15,"0.00")&" on our EPS (')
LOG.append(('Summary', 'C61', 'live text', 'P/E reaches $513', 'P/E reaches $"&TEXT(D15,"0.00")&"', 'Live text: was hard-coded $513'))
SU['B4'].value = ('VERIFY: (1) NCI share of earnings 6.8% (JV NCI ~$40mm FY26 guide; H1-26 actual $20.6mm; Bloomberg BEst FY26 $40.0mm); '
                  '(2) 2027-30 GM driven by the E-Infra mix (25.8% to 26.2%, above the 25.0-25.5% FY26 guide; DCF rows 142-147; BEst 2027E 25.89%) and NWC at -8.5% of revenue '
                  '(team review 10/11/26), the two largest DCF operating drivers; (3) Street inputs are Bloomberg BEst as of 10/7/26 (price $534.13; peer P/E and EV/EBITDA from the BI Peers screen; '
                  'STRL BEst EBITDA replaces the v6 proxy). Still Yahoo 10/9 (not in the export): peer revenue consensus, peer LTM EPS, the Street-high STRL EPS ($28.09, the bull case) and revenue; '
                  '(4) the five-peer mean leans on FIX (28.9x 2027E P/E and 20.6x EV/EBITDA on the Bloomberg screen vs. 17.8-22.9x and 10.5-14.6x for the other four): '
                  'C21 shows the target on the peer median. (5) The target is P/E-led on a 12-month roll (team call); the DCF does not support it on its own. '
                  '(6) No consensus in the valuation (team call 10/12/26): the target and the comps rows in the field run on our estimates (Comps rows 60-62). '
                  'Revenue sits above guidance and BEst (2026E $4,280mm vs. the $4.00-4.15B guide and $4,105mm BEst; 2027E $5,252mm vs. $4,987mm BEst); '
                  'G&A steps to 6.0% from 2027E (comment I30) and GM rises with the E-Infra mix (stretch); net interest income is an ESTIMATE (Comps rows 68-70).')
LOG.append(('Summary', 'B4', 'VERIFY banner', 'item (3) forward EBITDA proxy', 'item (3) Bloomberg BEst 10/7/26 + what is still Yahoo', 'v7 source swap'))

# ---------------------------------------------------------------- Cover
CV['B3'].value = 'Equity valuation: trading comps (P/E, EV/EBITDA) and unlevered DCF · 10/07/2026 close (Bloomberg) · live formulas and check rows on every tab.'
setv(CV, 'C11', dt.datetime(2026, 10, 7), 'Bloomberg export date', 'Valuation Date')
setv(CV, 'C12', dt.datetime(2026, 10, 13), 'build date', 'Last Updated')
CV['C33'].value = ('Bloomberg BEst as of 10/7/26 for STRL (EPS, adjusted EBITDA, revenue, target) and the peer forward P/E and EV/EBITDA (BI Peers screen). '
                   'Yahoo 10/9/26 only where the export has nothing: peer revenue consensus, peer LTM adjusted EPS, the Street-high STRL EPS and revenue. Source pack: ' + PACK + 'SOURCES.md.')
CV['C35'].value = '10Y CMT (U.S. Treasury) at the 10/7/26 pricing date, 5.28%; Damodaran implied ERP (T12m), 10/1/2026.'
CV['C42'].value = 'Valuation date 10/7/26: the DCF counts FY26 cash not yet in the 6/30 balance sheet, discounted over the remaining stub.'
CV['C46'].value = ('v7 - 10/13/2026: Street inputs swapped to Bloomberg BEst as of 10/7/26 (price $534.13, rf 5.28%); BEst EBITDA replaces the proxy; '
                   'Scenarios tab added (slide 12). Method unchanged from v6: P/E-led 12-month target on our EPS, G&A 6.0% 2027-30E, mix-driven GM. Every change: Change Log v7 tab.')
CV['C49'].value = ('Bloomberg exports 10/7/2026 (Kenneth). 10/12/2026: Yahoo chart closes (10/7), U.S. Treasury; earlier: FRED, Damodaran, SEC EDGAR XBRL and filing exhibits. '
                   'Source tags read source · location · date.')
for col, src in (('B', 'B27'), ('C', 'C27')):
    clone(CV[f'{col}28'], CV[src])
CV['B28'].value = 'Scenarios'
CV['C28'].value = 'Bear / base / bull 12-month prices from model cells, team-assumption probabilities, expected return (slide 12); P/E target sensitivity grid (slide 11).'
CV['D28'].value = None

# ---------------------------------------------------------------- Notes (key judgments are current-state)
setv(NO, 'D7', '10/7/26 close for every price (Bloomberg, $534.13), incl. the risk-free rate (5.28%).', 'v7 pricing date', 'Pricing Date judgment')
setv(NO, 'D14', 'Bloomberg BEst adjusted EBITDA (v7): STRL 2026E $908.2mm / 2027E $1,162.2mm; peers implied from the BI Peers EV/EBITDA.', 'v7', 'Forward EBITDA judgment')
setv(NO, 'E14', 'v6 used a proxy (consensus revenue x LTM margin: STRL $830mm / $994mm). BEst is adjusted EBITDA; the DCF EBITDA is GAAP.', 'v7', 'Forward EBITDA judgment')
NO['B3'].value = NO['B3'].value + ' v7 10/13/2026: priced at the 10/7/2026 Bloomberg close; Street inputs Bloomberg BEst (Change Log v7 tab).'

# ---------------------------------------------------------------- Scenarios sheet
SC = wb.create_sheet('Scenarios', index=wb.sheetnames.index('Summary') + 1)
SC.sheet_view.showGridLines = False
for col, wdt in {'A': 2, 'B': 46, 'C': 40, 'D': 13, 'E': 13, 'F': 13, 'G': 13, 'H': 13, 'I': 13, 'J': 2, 'K': 70}.items():
    SC.column_dimensions[col].width = wdt
T_TITLE, T_SUB, T_HDR, T_SEC = SU['B2'], SU['B3'], SU['B5'], SU['B17']
T_LAB, T_IN, T_F, T_LINK, T_NOTE, T_TXT = SU['B6'], SU['D13'], SU['D19'], SU['D6'], SU['I13'], SU['C24']
FD = '\\$#,##0.00_);\\(\\$#,##0.00\\);"-"_)'
FP = '0.0%_);\\(0.0%\\);"-"_)'
FX = '0.0"x"_);\\(0.0"x"\\);"-"_)'


def put(ref, val, tmpl, fmt=None):
    SC[ref].value = val; clone(SC[ref], tmpl, fmt)


put('B2', 'Scenarios: Probability-Weighted 12-Month Return (Slide 12)', T_TITLE)
put('B3', '$ per share  |  Each scenario price comes from a named model method and cell; the probabilities are a TEAM ASSUMPTION (editable inputs, col G)', T_SUB)
for c, h in zip('BCDEFGHI', ['Scenario', 'Method (Model Cells)', 'Value Today ($)', '12-Month Roll (x)', '12-Month Price ($)',
                              'Probability (%)', 'Return vs. Current (%)', 'Weighted ($)']):
    put(f'{c}5', h, T_HDR)
put('K5', 'Notes / Source', T_HDR)
put('B6', 'Bear', T_LAB); put('C6', 'DCF, perpetuity growth (DCF D76)', T_TXT)
put('D6', '=DCF!D76', T_LINK, FD); put('E6', '=(1+$D$15)^$D$16', T_F, '0.000"x"')
put('F6', '=ROUND(D6*E6/Summary!$D$40,0)*Summary!$D$40', T_F, FD)
put('B7', 'Base', T_LAB); put('C7', 'P/E 2027E at the peer mean x our 2027E adj. EPS = the target (Summary D18)', T_TXT)
put('D7', '=Comps!H61', T_LINK, FD); put('E7', '=1+$D$15', T_F, '0.000"x"'); put('F7', '=Summary!D18', T_LINK, FD)
put('B8', 'Bull', T_LAB); put('C8', 'Street-high 2027E adj. EPS (D17) x peer-mean P/E 2027E (Comps P18)', T_TXT)
put('D8', '=D17*Comps!P18', T_F, FD); put('E8', '=1+$D$15', T_F, '0.000"x"')
put('F8', '=ROUND(D8*E8/Summary!$D$40,0)*Summary!$D$40', T_F, FD)
for r, p in ((6, 0.25), (7, 0.50), (8, 0.25)):
    put(f'G{r}', p, T_IN, FP)
    put(f'H{r}', f'=F{r}/$D$14-1', T_F, FP)
    put(f'I{r}', f'=F{r}*G{r}', T_F, FD)
    LOG.append(('Scenarios', f'G{r}', SC[f'B{r}'].value + ' probability', None, p, 'TEAM ASSUMPTION (proposed 25/50/25; not sourced)'))
put('B9', 'Probability-Weighted (Expected) 12-Month Price', T_LAB); SC['B9'].font = copy(SU['B18'].font)
put('F9', '=SUMPRODUCT(F6:F8,G6:G8)', T_F, FD); put('H9', '=F9/$D$14-1', T_F, FP)
put('B10', 'Check: Probabilities Sum to 100%', T_LAB); put('D10', '=SUM(G6:G8)-1', T_F, '0.0000')
put('B11', 'Check: Expected Price = Sum of Weighted Prices', T_LAB); put('D11', '=F9-SUM(I6:I8)', T_F, '0.0000')
put('K6', 'Bear = intrinsic value on the perpetuity method (WACC 10.8%, g 3.0%; 73% terminal). Rolled 12 months at Ke when D16 = 1, the same convention as the target; D16 = 0 uses today\'s value (row 25 shows that case). Rounded to Summary D40.', T_NOTE)
put('K7', 'Base = the 12-month target (Summary D18): our 2027E adj. EPS (Comps C61) x peer-mean P/E 2027E (Comps P18, Bloomberg BEst 10/7/26) x (1 + Ke).', T_NOTE)
put('K8', 'Bull = the Street\'s highest 2027E EPS at the same peer-mean multiple and roll. D17 is Yahoo 10/9 (n=8): the Bloomberg export has no high estimate. VERIFY: replace with the Bloomberg EEO high before the pitch.', T_NOTE)
put('K9', 'Probabilities G6:G8 are a TEAM ASSUMPTION, proposed 25 / 50 / 25 (symmetric around the base). No source; the team sets them. Never solve them backwards from a target return.', T_NOTE)
put('B13', 'Inputs', T_SEC)
for c in 'CDEFGHI':
    clone(SC[f'{c}13'], T_SEC)
put('B14', 'Current Share Price ($)', T_LAB); put('D14', "='Market Data'!C6", T_LINK, FD)
put('K14', 'Market Data C6: Bloomberg 10/7/26 close.', T_NOTE)
put('B15', 'Cost of Equity, Ke (%)', T_LAB); put('D15', '=WACC!D28', T_LINK, '0.00%')
put('K15', 'WACC D28 (CAPM; rf 5.28% at 10/7/26). The roll-forward convention of the target (Summary D18).', T_NOTE)
put('B16', 'Roll the DCF Bear Forward 12 Months (1 = Yes, 0 = Today)', T_LAB); put('D16', 1, T_IN, '0')
put('K16', 'ESTIMATE (convention): 1 puts all three prices on the same 12-month basis. 0 is the harsher bear (today\'s DCF value as a 12-month price).', T_NOTE)
LOG.append(('Scenarios', 'D16', 'bear roll-forward switch', None, 1, 'Convention (same roll as the target); 0 shown in row 25'))
put('B17', 'Street-High 2027E Adj. EPS ($)', T_LAB); put('D17', 28.09, T_IN, FD)
put('K17', 'Yahoo · earningsTrend +1y · 10/9/26: high $28.09 (8 analysts; low $22.77; mean $25.62 = BEst mean). Not in the Bloomberg export. VERIFY at the terminal (EEO).', T_NOTE)
LOG.append(('Scenarios', 'D17', 'Street-high 2027E adj. EPS', None, 28.09, 'Yahoo earningsTrend 10/9/26 (Peer Build V37 in v6); not in Bloomberg export'))
put('B18', 'Our 2027E Adj. EPS ($, Memo)', T_LAB); put('D18', '=Comps!C61', T_LINK, FD)
put('B20', 'Expected Return under Alternative Probability Sets', T_SEC)
for c in 'CDEFGHI':
    clone(SC[f'{c}20'], T_SEC)
for c, h in zip('BCDEFGH', ['Probability Set', 'Bear (%)', 'Base (%)', 'Bull (%)', 'Expected Price ($)', 'Expected Return (%)',
                             'Exp. Return, Bear at Today\'s Value (%)']):
    put(f'{c}21', h, T_HDR)
put('K21', 'Notes / Source', T_HDR)
sets = [('Proposed (team assumption, rows 6-8)', None), ('Equal weight', (0.33, 0.34, 0.33)), ('Base-heavy', (0.20, 0.60, 0.20)),
        ('Bear-heavy', (0.40, 0.45, 0.15)), ('Bull-heavy', (0.15, 0.45, 0.40)), ('No bull', (0.50, 0.50, 0.00))]
for k, (name, ps) in enumerate(sets):
    r = 22 + k
    put(f'B{r}', name, T_LAB)
    if ps is None:
        put(f'C{r}', '=G6', T_F, FP); put(f'D{r}', '=G7', T_F, FP); put(f'E{r}', '=G8', T_F, FP)
    else:
        for c, p in zip('CDE', ps):
            put(f'{c}{r}', p, T_IN, FP)
    put(f'F{r}', f'=C{r}*$F$6+D{r}*$F$7+E{r}*$F$8', T_F, FD)
    put(f'G{r}', f'=F{r}/$D$14-1', T_F, FP)
    put(f'H{r}', f'=(C{r}*ROUND($D$6/Summary!$D$40,0)*Summary!$D$40+D{r}*$F$7+E{r}*$F$8)/$D$14-1', T_F, FP)
    put(f'K{r}', 'Illustrative alternative weights for the team discussion; not a forecast.' if ps else 'Links to the inputs in G6:G8.', T_NOTE)
put('B28', 'Check: Every Probability Set Sums to 100%', T_LAB)
put('D28', '=SUMPRODUCT(ABS(C22:C27+D22:D27+E22:E27-1))', T_F, '0.0000')
put('B29', 'Bear Probability for a 0% Expected Return (Bull Held at G8)', T_LAB)
put('D29', '=((1-G8)*F7+G8*F8-D14)/(F7-F6)', T_F, FP)
put('K29', 'Solves p x Bear + (1 - p - G8) x Base + G8 x Bull = current price. Above this bear weight the probability-weighted return turns negative.', T_NOTE)

put('B31', 'P/E Target Sensitivity: Our 2027E Adj. EPS x P/E 2027E, Rolled 12 Months (Same Formula as Summary D18, $5 Rounding)', T_SEC)
for c in 'CDEFGHI':
    clone(SC[f'{c}31'], T_SEC)
put('B32', 'EPS vs. Ours (%)', T_HDR); put('C32', 'Our 2027E Adj. EPS ($)', T_HDR)
mults = [('D', '=$D$41'), ('E', '=Comps!P20'), ('F', '=Comps!P19'), ('G', '=Comps!P18'), ('H', '=Comps!P17'), ('I', '=$D$42')]
for c, f_ in mults:
    put(f'{c}32', f_, T_HDR, FX)
put('K32', 'Columns: fixed 20.0x (D41), peer 25th pct, median, mean (= the target), 75th pct (Comps P20 / P19 / P18 / P17, Bloomberg BEst 10/7/26), fixed 24.0x (D42).', T_NOTE)
for k, d in enumerate([-0.10, -0.05, 0.0, 0.05, 0.10]):
    r = 33 + k
    put(f'B{r}', d, T_IN, '+0%;-0%;0%')
    put(f'C{r}', f'=Comps!$C$61*(1+B{r})', T_F, FD)
    for c, _ in mults:
        put(f'{c}{r}', f'=ROUND($C{r}*{c}$32*(1+WACC!$D$28)/Summary!$D$40,0)*Summary!$D$40', T_F, FD)
put('K33', 'Row inputs: EPS shocks around our 2027E adj. EPS (ESTIMATE ranges for the grid, not forecasts).', T_NOTE)
for r in range(34, 38):
    put(f'K{r}', 'EPS shock input, as row 33 (ESTIMATE grid step).', T_NOTE)
put('B38', 'Check: Grid Centre (Base EPS, Peer Mean) = Summary Target', T_LAB); put('D38', '=G35-Summary!D18', T_F, '0.00')
put('B39', 'Cells at or Above the Current Price (of 30)', T_LAB); put('D39', '=COUNTIF(D33:I37,">="&D14)', T_F, '0')
put('B41', 'Fixed Low Multiple (x)', T_LAB); put('D41', 20.0, T_IN, FX)
put('K41', 'ESTIMATE: round number near STRL\'s own 2027E P/E on BEst EPS (20.85x at $534.13, Comps P23).', T_NOTE)
put('B42', 'Fixed High Multiple (x)', T_LAB); put('D42', 24.0, T_IN, FX)
put('K42', 'ESTIMATE: round number near EMCOR\'s FY1 P/E (23.8x, Bloomberg BI Peers 10/7/26).', T_NOTE)

# ---------------------------------------------------------------- Change Log v7 sheet
CL = wb.create_sheet('Change Log v7')
CL.sheet_view.showGridLines = False
for col, wdt in {'A': 2, 'B': 14, 'C': 12, 'D': 44, 'E': 34, 'F': 34, 'G': 80}.items():
    CL.column_dimensions[col].width = wdt
CL['B2'].value = 'Change Log v7 (10/13/2026): v6 to v7, Street Inputs to Bloomberg BEst as of 10/7/26'; clone(CL['B2'], T_TITLE)
CL['B3'].value = ('Every typed input that moved, with old value, new value and source. Formula and text changes listed where they change meaning. '
                  'Method unchanged (team calls 10/11-10/12/26). Source pack: ' + PACK + 'SOURCES.md.'); clone(CL['B3'], T_SUB)
for c, h in zip('BCDEFG', ['Sheet', 'Cell', 'Item', 'Old (v6)', 'New (v7)', 'Source']):
    CL[f'{c}5'].value = h; clone(CL[f'{c}5'], T_HDR)


def show(x):
    if x is None:
        return '(new)'
    if isinstance(x, dt.datetime):
        return x.strftime('%m/%d/%Y')
    if isinstance(x, float):
        return f'{x:,.6g}'
    x = str(x)
    return '[formula] ' + x[1:] if x.startswith('=') else x


for k, (s, c, item, old, new, src) in enumerate(LOG):
    r = 6 + k
    for col, val in zip('BCDEFG', [s, c, item, show(old), show(new), src]):
        CL[f'{col}{r}'].value = val
        clone(CL[f'{col}{r}'], T_NOTE if col == 'G' else T_LAB)
        CL[f'{col}{r}'].alignment = Alignment(wrap_text=(col in 'DEFG'), vertical='top')
r = 6 + len(LOG) + 1
CL[f'B{r}'].value = 'Outputs that moved (recalculated v7 vs. v6; independent recompute ties to the cent: work/strl-model/recompute_v7.out)'
clone(CL[f'B{r}'], T_SEC)
outs = [('Summary', 'D18', '12-month price target', '$635', '$645', 'Peer-mean P/E 2027E 22.11x -> 22.52x (+$12.0, all from peer closes 10/9 -> 10/7); Ke 10.81% -> 10.86% (+$0.3); our EPS $25.85 unchanged'),
        ('Summary', 'D19', 'Upside', '+23.8% vs. $513 (10/9)', '+20.8% vs. $534.13 (10/7)', 'Price and peers on one Bloomberg date'),
        ('Comps', 'P18', 'Peer-mean P/E 2027E', '22.11x (Yahoo, 10/9)', '22.52x (Bloomberg BEst, 10/7)', 'EME 21.06, FIX 28.94, IESC 22.86, MYRG 21.94, MTZ 17.81'),
        ('DCF', 'D76 / E76', 'DCF PGM / exit', '$361 / $534', '$359 / $526', 'Exit multiple 14.35x -> 14.15x (peer mean 2027E on BEst EBITDA); WACC 10.77% -> 10.82%'),
        ('Comps', 'X23 / X24', 'STRL EV/EBITDA 2027E, premium to peers', '16.9x, +17.8% (proxy EBITDA)', '15.1x, +6.5% (BEst EBITDA)', 'On the Bloomberg screen (book NCI): 13.98x vs. peer mean 14.33x'),
        ('Scenarios', 'F9 / H9', 'Probability-weighted 12-month price', '(none in v6)', '$597.50, +11.9% (25/50/25)', 'Bear $400 (DCF-PGM rolled) / base $645 / bull $700 (Street-high EPS)')]
for k, row in enumerate(outs):
    for col, val in zip('BCDEFG', row):
        c = CL[f'{col}{r + 1 + k}']; c.value = val
        clone(c, T_NOTE if col == 'G' else T_LAB)
        c.alignment = Alignment(wrap_text=(col in 'DEFG'), vertical='top')
print('log rows', len(LOG), 'last row', r + len(outs))

wb.save(DST)
print('saved', DST)
