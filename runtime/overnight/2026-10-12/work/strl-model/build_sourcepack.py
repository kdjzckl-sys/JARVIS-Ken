"""Build the Bloomberg 10/7/26 source pack CSVs for STRL v7.
Values transcribed from Kenneth's Bloomberg exports (Downloads/, pulled 10/7/26).
Screenshot values typed by hand from the PNGs; sheet values read by openpyxl; PDF values from pdf2md text.
"""
import csv, os, openpyxl

OUT = 'C:/Users/lionelke/Downloads/JARVIS/os/career/strl-valuation/bloomberg-2026-10-07'
os.makedirs(OUT, exist_ok=True)
XL = 'C:/Users/lionelke/Downloads/STRL Bloomberg Data.xlsx'


def w(name, header, rows):
    with open(os.path.join(OUT, name), 'w', newline='', encoding='utf-8') as f:
        cw = csv.writer(f)
        cw.writerow(header)
        cw.writerows(rows)
    print('wrote', name, len(rows), 'rows')


# 1. BI Peers screen (STRL Bloomberg Data.xlsx, sheet Comps, embedded screenshots image12 + image13)
H = ['name', 'ticker', 'mkt_cap_usd_bn', 'ev_usd_bn', 'ev_ebitda_ltm', 'ev_ebitda_fy1', 'ev_ebitda_fy2',
     'pe_ltm', 'pe_fy1', 'pe_fy2', 'p_fcf', 'div_yield_pct', 'source']
S12 = 'Bloomberg BI Peers screen, 10/7/26 (xlsx sheet Comps, screenshot image12)'
S13 = 'Bloomberg BI Peers screen, 10/7/26 (xlsx sheet Comps, screenshot image13)'
bi = [
    ['Median (BI peer set)', '', 7.49, 9.55, 11.48, 11.84, 10.36, 25.01, 21.21, 17.12, 25.14, 0.83, S12],
    ['Sterling Infrastructure', 'STRL', 16.34, 16.24, 22.34, 17.89, 13.98, 37.80, 26.67, 20.85, 33.97, '', S12],
    ['Fluor', 'FLR', 6.84, 4.97, 18.67, 9.57, 8.07, '', 18.30, 15.23, '', '', S12],
    ['Primoris Services', 'PRIM', 4.42, 5.48, 11.13, 19.51, 10.29, 35.59, 40.45, 15.96, 50.30, 0.39, S12],
    ['Centuri Holdings', 'CTRI', 2.10, 2.99, 11.52, 10.37, 9.02, 42.87, 30.76, 20.80, '', '', S12],
    ['Quanta Services', 'PWR', 105.40, 111.60, 35.13, 27.09, 23.20, 74.91, 41.95, 35.54, 45.86, 0.06, S12],
    ['Badger Infrastructure', 'BDGI', 2.20, 2.52, 15.84, 10.50, 9.16, 59.42, 28.29, 23.06, '', 0.83, S12],
    ['Dycom Industries', 'DY', 8.52, 11.23, 11.43, 10.34, 9.02, 24.89, 16.55, 13.72, 17.57, '', S12],
    ['Granite Construction', 'GVA', 5.02, 5.85, 10.34, 8.77, 7.85, 22.35, 16.13, 14.24, 10.63, 0.45, S12],
    ['MasTec', 'MTZ', 17.94, 20.98, 7.76, 13.18, 10.48, 34.39, 24.02, 17.81, 71.02, '', S12],
    ['MYR Group', 'MYRG', 4.87, 4.80, 15.48, 14.05, 11.87, 30.34, 25.99, 21.94, 25.14, '', S12],
    ['Stantec', 'STN', 7.49, 9.15, 10.70, 10.15, 9.59, 19.51, 15.57, 13.83, 16.29, 1.01, S12],
    ['EMCOR Group', 'EME', 34.61, 34.24, 17.22, 15.63, 13.99, 26.54, 23.80, 21.06, 29.92, 0.18, S12],
    ['IES Holdings', 'IESC', 12.44, 12.13, 25.35, 20.32, 14.64, 36.96, 26.69, 22.86, 53.80, '', S12],
    ['Jacobs Solutions', 'J', 15.96, 18.82, 13.27, 13.42, 12.18, 22.05, 18.83, 16.54, 25.29, 1.03, S12],
    ['AtkinsRealis', 'ATRL', 9.52, 9.93, 12.77, 12.02, 10.42, 25.01, 21.68, 17.69, 27.24, 0.09, S12],
    ['Tetra Tech', 'TTEK', 8.38, 9.17, 11.05, 14.00, 13.35, 20.35, 20.74, 19.07, 15.50, 0.84, S12],
    ['AECOM', 'ACM', 7.50, 10.03, 9.05, 9.64, 7.31, 17.16, 13.82, 9.38, 37.65, 2.04, S12],
    ['Frontdoor', 'FTDR', 5.36, 5.91, 10.14, 10.00, 9.52, 19.90, 16.92, 15.27, 14.29, '', S12],
    ['Installed Building Products', 'IBP', 4.90, 5.70, 10.68, 11.66, 10.86, 19.77, 17.73, 16.16, 16.99, 1.81, S12],
    ['KBR', 'KBR', 4.27, 6.76, 7.00, 6.75, 6.72, 9.09, 8.52, 8.34, 12.16, 1.95, S12],
    ['Exponent', 'EXPO', 3.28, 3.29, 21.86, 19.95, 18.22, 30.92, 29.85, 25.35, 31.78, 1.78, S12],
    ['Comfort Systems USA', 'FIX', 61.29, 59.80, 25.64, 25.16, 20.65, 42.00, 35.79, 28.94, 28.42, 0.17, S13],
    ['WSP Global', 'WSP', 15.36, 21.10, 8.61, 9.55, 8.68, 17.57, 14.31, 12.41, 12.38, 0.92, S13],
    ['Limbach Holdings', 'LMB', 0.60782, 0.65474, 10.07, 8.18, 6.73, 19.65, 13.75, 11.51, 11.79, '', S13],
    ['Builders FirstSource', 'BLDR', 5.76, 10.93, 9.05, 10.09, 9.05, 21.15, 17.09, 12.33, 9.24, '', S13],
    ['GE Vernova', 'GEV', 265.56, 257.26, 78.37, 40.62, 27.16, 45.74, 42.31, 40.66, 21.56, 0.18, S13],
]
w('peer_multiples_bi_peers.csv', H, bi)

# 2. EQRV table (sheet Comps, cells B51:J92) -- read directly
wb = openpyxl.load_workbook(XL, data_only=True)
ws = wb['Comps']
rows = []
for r in range(64, 93):
    name = ws.cell(r, 2).value
    if not name or str(name).startswith('Current Premium'):
        continue
    rows.append([name, ws.cell(r, 3).value, ws.cell(r, 4).value, ws.cell(r, 5).value, ws.cell(r, 6).value,
                 ws.cell(r, 7).value, ws.cell(r, 8).value, ws.cell(r, 9).value, ws.cell(r, 10).value,
                 f'Bloomberg EQRV, 10/7/26 (xlsx sheet Comps, row {r})'])
w('peer_eqrv_blended_forward.csv',
  ['name', 'ticker', 'corr_2y', 'mkt_cap_usd', 'bf_pe', 'bf_ev_ebitda', 'bf_ev_ebit', 'bf_ev_rev', 'lf_p_bv', 'source'], rows)

# 3. STRL BEst consensus by year (sheets Adjusted EPS, EBITDA, Gross Margin %, Adjusted Net Income + FS Annual PDF)
rows = []
for sheet, metric, scale in [('Adjusted EPS', 'adj_eps_usd', 1), ('EBITDA', 'adj_ebitda_usd_mm', 1e-6),
                             ('Gross Margin %', 'gross_margin_pct', 1), ('Adjusted Net Income', 'adj_net_income_usd_mm', 1e-6)]:
    s = wb[sheet]
    for col, yr in zip('BCDEFG', [2023, 2024, 2025, 2026, 2027, 2028]):
        for rr, per in [(8, 'Q1'), (9, 'Q2'), (10, 'Q3'), (11, 'Q4'), (13, 'FY')]:
            v = s[f'{col}{rr}'].value
            kind = 'actual' if (yr < 2026 or (yr == 2026 and per in ('Q1', 'Q2'))) else 'BEst mean'
            rows.append([metric, yr, per, round(v * scale, 6) if v is not None else '', kind,
                         f'STRL Bloomberg Data.xlsx, sheet {sheet}, cell {col}{rr} (BST consensus, 10/7/26)'])
PDFA = 'STRL Bloomberg Financial Statements Annuals.PDF p.1-3 (Est Source: Consensus, printed 10/07/2026 16:07)'
extra = [
    ('revenue_usd_mm', 2026, 'FY', 4104.67), ('revenue_usd_mm', 2027, 'FY', 4987.22),
    ('einfra_revenue_usd_mm', 2026, 'FY', 3143.26), ('einfra_revenue_usd_mm', 2027, 'FY', 4014.40),
    ('transportation_revenue_usd_mm', 2026, 'FY', 588.34), ('transportation_revenue_usd_mm', 2027, 'FY', 590.04),
    ('building_revenue_usd_mm', 2026, 'FY', 377.63), ('building_revenue_usd_mm', 2027, 'FY', 389.73),
    ('gross_profit_usd_mm', 2026, 'FY', 1029.67), ('gross_profit_usd_mm', 2027, 'FY', 1290.94),
    ('ga_usd_mm', 2026, 'FY', 216.80), ('ga_usd_mm', 2027, 'FY', 261.39),
    ('operating_income_usd_mm', 2026, 'FY', 774.88), ('operating_income_usd_mm', 2027, 'FY', 1020.63),
    ('da_usd_mm', 2026, 'FY', 109.89), ('da_usd_mm', 2027, 'FY', 124.34),
    ('nci_usd_mm', 2026, 'FY', 40.01), ('nci_usd_mm', 2027, 'FY', 32.63),
    ('net_income_gaap_usd_mm', 2026, 'FY', 555.11), ('net_income_gaap_usd_mm', 2027, 'FY', 745.78),
    ('diluted_eps_gaap_usd', 2026, 'FY', 17.78), ('diluted_eps_gaap_usd', 2027, 'FY', 23.81),
    ('diluted_shares_mm', 2026, 'FY', 31.12), ('diluted_shares_mm', 2027, 'FY', 31.18),
    ('capex_usd_mm', 2026, 'FY', -135.75), ('capex_usd_mm', 2027, 'FY', -145.50),
    ('tax_rate_pct', 2026, 'FY', 24.40), ('tax_rate_pct', 2027, 'FY', 24.52),
    ('sbc_usd_mm', 2026, 'FY', 37.84), ('sbc_usd_mm', 2027, 'FY', 39.59),
    ('einfra_op_income_usd_mm', 2026, 'FY', 736.01), ('einfra_op_income_usd_mm', 2027, 'FY', 945.63),
    ('revenue_usd_mm', 2026, 'Q3', 1176.00), ('revenue_usd_mm', 2026, 'Q4', 934.78),
]
for m, y, p, v in extra:
    rows.append([m, y, p, v, 'BEst mean', PDFA if p == 'FY' else
                 'STRL Bloomberg Financial Statements Quarters.PDF p.1 (Consensus, 10/07/2026 16:08); also xlsx ERN Revenue F5:F6'])
w('strl_consensus_best.csv', ['metric', 'year', 'period', 'value', 'type', 'source'], rows)

# 4. STRL annual financials (actuals) from the FS Annual + Segments Annual PDFs
yrs = [2021, 2022, 2023, 2024, 2025]
SA = 'STRL Bloomberg Segments Annual.PDF p.1-2 (10/07/2026 17:34)'
fa = {
    'revenue_as_first_reported': ([1581.77, 1769.44, 1972.23, 2115.76, 2490.05], PDFA + ' Total Revenue'),
    'einfra_revenue': ([468.78, 905.28, 937.41, 923.73, 1466.78], PDFA + ' Segment Revenue'),
    'transportation_revenue': ([628.19, 542.55, 630.91, 783.66, 640.67], PDFA + ' Segment Revenue'),
    'building_revenue': ([317.40, 321.61, 403.91, 408.37, 382.60], PDFA + ' Segment Revenue'),
    'gross_profit_as_first_reported': ([214.76, 274.57, 337.64, 426.12, 572.31], PDFA + ' Gross Profit'),
    'ga_as_first_reported': ([78.51, 86.48, 98.70, 118.42, 154.81], PDFA + ' G&A'),
    'intangible_amortization': ([11.46, 14.10, 15.23, 17.04, 22.19], PDFA + ' Intangible Asset Amortization'),
    'acquisition_costs': ([3.88, 0.83, 0.87, 0.42, 8.33], PDFA + ' Acquisition Related Costs (aligned to Segments Annual p.1 Acquisition Cost row)'),
    'other_operating_income_expense_net': ([-13.62, -13.29, -17.04, -25.62, 18.93], PDFA + ' Other Operating Income (expense), Net'),
    'operating_income_bbg_headline': ([111.16, 159.87, 205.80, 264.62, 467.37], PDFA + ' Operating Income (2025 = adjusted headline; line items sum to 405.91)'),
    'operating_income_gaap_segments_page': ([107.29, 159.87, 205.80, 264.62, 405.92], SA + ' Operating Income or Losses'),
    'da': ([34.20, 52.07, 57.40, 68.41, 77.11], PDFA + ' Depreciation & Amortization (as first reported)'),
    'adjusted_ebitda': ([142.89, 209.53, 259.88, 320.00, 503.82], PDFA + ' Adjusted EBITDA'),
    'net_income_attrib': ([62.65, 106.46, 138.66, 257.46, 290.15], PDFA + ' p.2 Net Income'),
    'nci_earnings': ([2.48, 1.74, 4.19, 13.46, 19.57], PDFA + ' Non-Controlling Interest'),
    'diluted_eps_gaap': ([2.15, 3.16, 4.44, 8.27, 9.38], PDFA + ' p.2 Diluted EPS'),
    'diluted_eps_adjusted': ([2.25, 3.16, 4.47, 6.10, 10.88], PDFA + ' p.2 Adjusted Diluted EPS'),
    'tax_rate_pct': ([27.66, 29.76, 25.06, 24.38, 24.18], PDFA + ' Tax Rate'),
    'capex': ([-46.65, -60.91, -64.38, -80.95, -77.31], PDFA + ' p.3 Capital Expenditures'),
    'sbc': ([11.77, 12.73, 14.62, 19.00, 24.18], PDFA + ' p.3 Stock Based Compensation'),
    'contract_liabilities': ([127.93, 239.30, 444.16, 508.85, 652.36], PDFA + ' p.2 Contract Liabilities (8 values 2020-2027E)'),
    'cash': ([81.84, 181.54, 471.56, 664.20, 390.72], PDFA + ' p.2 Cash & Cash Equivalents'),
    'total_debt': ([462.20, 434.56, 344.28, 317.74, 292.88], PDFA + ' p.2 Total Debt'),
}
rows = []
for k, (vals, src) in fa.items():
    for y, v in zip(yrs, vals):
        rows.append([k, y, v, src])
w('strl_financials_annual.csv', ['line_usd_mm', 'year', 'value', 'source'], rows)

# 5. STRL quarterly (FS Quarters PDF p.1)
QF = 'STRL Bloomberg Financial Statements Quarters.PDF p.1 (10/07/2026 16:08)'
qs = ['Q3-24', 'Q4-24', 'Q1-25', 'Q2-25', 'Q3-25', 'Q4-25', 'Q1-26', 'Q2-26', 'Q3-26E', 'Q4-26E']
qd = {
    'revenue': [593.74, 498.83, 430.95, 614.47, 689.02, 755.61, 825.68, 1168.18, 1176.00, 934.78],
    'einfra_revenue': [263.90, 234.04, 218.26, 310.41, 417.11, 521.00, 597.73, 905.00, 924.03, 716.50],
    'transportation_revenue': [227.25, 174.66, 120.66, 196.80, 170.49, 152.73, 132.86, 156.69, 156.85, 141.94],
    'building_revenue': [102.59, 90.13, 92.03, 107.27, 101.42, 81.89, 95.08, 106.49, 95.87, 80.18],
    'gross_profit': [129.80, 106.68, 94.84, 143.14, 170.22, 164.12, 194.30, 289.96, 311.74, 233.68],
    'gross_margin_pct': [21.90, 21.39, 22.00, 23.29, 24.70, 21.72, 23.53, 24.82, 26.51, 24.99],
    'ga': [30.67, 32.60, 34.63, 33.99, 37.59, 48.61, 47.85, 53.13, 60.88, 54.90],
    'operating_income_fs_page': [87.49, 62.27, 56.08, 104.56, 125.31, 130.44, 137.81, 219.26, 245.75, 172.13],
    'da': [17.36, 17.86, 16.99, 17.62, 19.91, 22.59, 23.03, 24.98, 30.26, 29.75],
    'adjusted_ebitda': [100.86, 76.37, 80.30, 125.65, 155.78, 142.09, 166.59, 256.72, 279.44, 206.00],
    'adjusted_eps': [1.98, 1.46, 1.28, 2.69, 3.48, 3.08, 3.59, 5.80, 6.15, 4.39],
    'nci_earnings': [4.07, 3.98, 3.11, 8.12, 4.24, 4.10, 7.80, 12.82, 10.03, 9.37],
    'einfra_op_margin_pct': [25.80, 24.10, 21.40, 27.00, 25.60, 20.90, 22.40, 23.30, 24.83, 23.08],
    'transportation_op_margin_pct': [8.20, 5.00, 9.30, 13.20, 14.30, 10.60, 11.10, 18.00, 14.58, 12.01],
    'building_op_margin_pct': [11.00, 10.30, 13.40, 9.20, 10.60, 7.50, 6.50, 8.00, 8.64, 7.38],
    'order_backlog': [2060.00, 1690.00, 2130.00, 2010.00, 2580.00, 3010.00, 5150.00, 4233.62, '', ''],
    'new_awards': [319.60, 137.90, 103.20, 237.30, 335.30, 300.70, 1360.00, 1280.00, '', ''],
}
rows = []
for k, vals in qd.items():
    for q, v in zip(qs, vals):
        rows.append([k, q, v, QF if 'op_margin' not in k else QF + ' (Business Breakdown); also Segments Quarterly p.1'])
rows.append(['operating_income_gaap_segments_page', 'Q4-25', 119.97, 'STRL Bloomberg Segments Quarterly.PDF p.1 Operating Income or Losses'])
w('strl_financials_quarterly.csv', ['line_usd_mm', 'quarter', 'value', 'source'], rows)

# 6. Segments (Segments Annual PDF): segment GP FY24-25 and segment OI 2021-27E
rows = []
seg = {
    ('E-Infrastructure', 'revenue'): [468.78, 905.28, 937.41, 923.73, 1466.78, 3143.26, 4014.40],
    ('Transportation', 'revenue'): [628.19, 542.55, 630.91, 783.66, 640.67, 588.34, 590.04],
    ('Building', 'revenue'): [317.40, 321.61, 403.91, 408.37, 382.60, 377.63, 389.73],
    ('E-Infrastructure', 'operating_income'): [80.48, 121.45, 141.00, 203.36, 346.04, 736.01, 945.63],
    ('Transportation', 'operating_income'): [19.89, 26.62, 41.91, 50.87, 77.81, 82.16, 85.12],
    ('Building', 'operating_income'): [32.56, 36.69, 46.19, 49.08, 39.07, 28.99, 31.29],
    ('Corporate', 'operating_income'): [-22.04, -24.07, -22.43, -38.27, -49.41, -54.19, -59.40],
    ('E-Infrastructure', 'op_margin_pct'): [17.20, 13.40, 15.00, 22.00, 23.60, 23.52, 24.24],
    ('Transportation', 'op_margin_pct'): [3.20, 4.90, 6.60, 6.50, 12.10, 14.11, 14.48],
    ('Building', 'op_margin_pct'): [10.30, 11.40, 11.40, 12.00, 10.20, 7.66, 7.98],
}
for (s_, m), vals in seg.items():
    for y, v in zip([2021, 2022, 2023, 2024, 2025, '2026E', '2027E'], vals):
        rows.append([s_, m, y, v, SA + ' p.1 (2026E-27E = BEst mean)'])
for s_, gp24, gp25, cr24, cr25 in [('Transportation', 100.95, 90.30, 682.71, 550.37),
                                   ('E-Infrastructure', 254.77, 424.55, 668.96, 1042.23),
                                   ('Building', 70.40, 57.46, 337.97, 325.13)]:
    rows.append([s_, 'gross_profit', 2024, gp24, SA + ' p.2 Gross Profit - Company Basis'])
    rows.append([s_, 'gross_profit', 2025, gp25, SA + ' p.2 Gross Profit - Company Basis'])
    rows.append([s_, 'cost_of_revenue', 2024, cr24, SA + ' p.1 Cost of Revenue'])
    rows.append([s_, 'cost_of_revenue', 2025, cr25, SA + ' p.1 Cost of Revenue'])
w('strl_segments.csv', ['segment', 'metric', 'year', 'value', 'source'], rows)

# 7. STRL market data + analyst targets (screenshots image2, image3, image4)
S3 = 'Bloomberg ANR, as of 10/07/26 (xlsx sheet Random Stats, screenshot image3)'
rows = [
    ['last_price_usd', 534.13, 'Bloomberg ANR / EEO, 10/7/26 (screenshots image2, image3, image4)'],
    ['consensus_12m_target_usd', 822.00, S3 + '; = mean of the 9 broker targets below excl. Zacks and Baptista (greyed)'],
    ['buy_hold_sell', '9/0/0', S3],
    ['consensus_rating', 5.00, S3],
    ['return_potential_pct', 53.9, S3],
    ['ytd_high_close_usd_0604', 993.74, 'Bloomberg GP chart YTD 12/31/25-10/7/26 (screenshot image4)'],
    ['ytd_low_close_usd_0108', 297.62, 'Bloomberg GP chart YTD (screenshot image4)'],
    ['trailing_12m_pe', 37.80, 'Bloomberg EEO (screenshot image2), GAAP-reported trailing EPS basis'],
    ['forward_12m_pe', 23.69, 'Bloomberg EEO (screenshot image2)'],
    ['next_announcement', '11/03/26 (E)', 'Bloomberg EEO (screenshot image2)'],
    ['pe_fy26_multiples_screen', 26.46, 'Bloomberg multiples screen (screenshot image1): differs from BI Peers 26.67x'],
    ['pe_fy27_multiples_screen', 20.69, 'Bloomberg multiples screen (screenshot image1): differs from BI Peers 20.85x'],
    ['ev_ebitda_fy26_multiples_screen', 17.69, 'screenshot image1'],
    ['ev_ebitda_fy27_multiples_screen', 13.82, 'screenshot image1'],
    ['bf_pe_strl_vs_comps_avg', '22.0x vs 19.6x', 'Bloomberg EQRV chart (screenshot image10)'],
    ['bf_ev_ebitda_strl_vs_comps_avg', '14.7x vs 12.2x', 'Bloomberg EQRV chart (screenshot image11)'],
    ['shares_out_mm', 30.6, 'Bloomberg ownership screen (screenshot image5)'],
    ['short_interest_pct_out', 3.93, 'screenshot image5'],
]
w('strl_market.csv', ['field', 'value', 'source'], rows)
tg = [['Zacks', 'Team Coverage', 'neutral', 592.00, '10/07/26', 'greyed: not in consensus'],
      ['Texas Capital', 'Alex Rygiel', 'buy', 780.00, '10/07/26', ''],
      ['Cantor Fitzgerald', 'Manish A Somaiya', 'overweight', 742.00, '09/30/26', ''],
      ['William Blair', 'Louie DiPalma', 'outperform', '', '09/16/26', 'no target'],
      ['D.A. Davidson', 'Kurt Yinger', 'buy', 700.00, '08/20/26', ''],
      ['Baptista Research', 'Ishan Majumdar', 'buy', 811.80, '08/19/26', 'greyed: not in consensus'],
      ['Argus Research', 'John M Eade', 'buy', 700.00, '08/10/26', ''],
      ['Stifel', 'Brian Brophy', 'buy', 804.00, '08/07/26', ''],
      ['Sidoti & Company', 'Julio Romero', 'not rated', 968.00, '08/05/26', ''],
      ['KeyBanc', 'Sangita Jain', 'overweight', 754.00, '08/04/26', ''],
      ['Oppenheimer', 'Brent Thielman', 'outperform', 950.00, '08/04/26', ''],
      ['Thompson Davis', 'Adam Robert Thalhimer', 'buy', 1000.00, '08/04/26', ''],
      ['ISS-EVA', 'Team Coverage', 'overweight', '', '09/13/24', 'greyed']]
w('strl_analyst_targets.csv', ['firm', 'analyst', 'recommendation', 'target_usd', 'date', 'note'],
  [r + [S3] for r in tg])

# 8. Non-Bloomberg market inputs pulled this run (same 10/7/26 close)
rows = [
    ['STRL', 'close_10_07_26', 534.13, 'Yahoo chart API, pulled 10/12/26; ties to Bloomberg 534.13'],
    ['EME', 'close_10_07_26', 784.66, 'Yahoo chart API, pulled 10/12/26 (no peer price in the Bloomberg export)'],
    ['FIX', 'close_10_07_26', 1741.36, 'Yahoo chart API, pulled 10/12/26'],
    ['IESC', 'close_10_07_26', 308.83, 'Yahoo chart API, pulled 10/12/26'],
    ['MYRG', 'close_10_07_26', 313.08, 'Yahoo chart API, pulled 10/12/26'],
    ['MTZ', 'close_10_07_26', 223.37, 'Yahoo chart API, pulled 10/12/26'],
    ['PWR', 'close_10_07_26', 701.07, 'Yahoo chart API, pulled 10/12/26 (excluded peer, memo)'],
    ['DY', 'close_10_07_26', 282.46, 'Yahoo chart API, pulled 10/12/26 (excluded peer, memo)'],
    ['GVA', 'close_10_07_26', 114.67, 'Yahoo chart API, pulled 10/12/26 (excluded peer, memo)'],
    ['STRL', '52w_high_intraday_0604_26', 1005.68, 'Yahoo chart API daily highs 10/6/25-10/8/26; unchanged on a 10/7 window'],
    ['STRL', '52w_low_intraday_1217_25', 281.58, 'Yahoo chart API daily lows; unchanged on a 10/7 window'],
    ['UST10Y', 'cmt_10_07_26_pct', 5.28, 'U.S. Treasury daily par yield curve CSV, 10/7/26 (10/9: 5.24, 10/8: 5.22)'],
]
w('market_inputs_non_bloomberg.csv', ['ticker', 'field', 'value', 'source'], rows)
