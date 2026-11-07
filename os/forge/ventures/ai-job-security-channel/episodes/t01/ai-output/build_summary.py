import csv, sys, os
from decimal import Decimal
from datetime import date
from openpyxl import Workbook
from openpyxl.styles import Font

d = sys.argv[1]
rows = list(csv.DictReader(open(os.path.join(d, 'sales_q1.csv'), newline='', encoding='utf-8-sig')))
months = ['2026-01', '2026-02', '2026-03']
mname = {'2026-01': 'Jan 2026', '2026-02': 'Feb 2026', '2026-03': 'Mar 2026'}
regions = sorted({r['Region'] for r in rows})
for r in rows:
    r['Month'] = r['Date'][:7]
assert all(r['Month'] in months for r in rows)

tab = {(g, m): sum((Decimal(r['Revenue']) for r in rows if r['Region'] == g and r['Month'] == m), Decimal(0))
       for g in regions for m in months}
control = sum((Decimal(r['Revenue']) for r in rows), Decimal(0))
grand = sum(tab.values(), Decimal(0))
assert grand == control

wb = Workbook()
ws = wb.active
ws.title = 'Data'
ws.append(['Date', 'Region', 'Product', 'Units', 'Revenue', 'Month'])
for r in rows:
    dt = date.fromisoformat(r['Date'])
    ws.append([dt, r['Region'], r['Product'], int(r['Units']), float(r['Revenue']), date(dt.year, dt.month, 1)])
n = len(rows) + 1
for c in ws[1]:
    c.font = Font(bold=True)
for i in range(2, n + 1):
    ws.cell(i, 1).number_format = 'yyyy-mm-dd'
    ws.cell(i, 5).number_format = '#,##0.00'
    ws.cell(i, 6).number_format = 'yyyy-mm'
ws.column_dimensions['A'].width = 12
ws.column_dimensions['C'].width = 12

s = wb.create_sheet('Summary')
# Month headers are real dates (1st of month); SUMIFS matches them against Data!F
s.append(['Region'] + [date(int(m[:4]), int(m[5:]), 1) for m in months] + ['Total'])
for j in range(len(months)):
    s.cell(1, 2 + j).number_format = 'mmm yyyy'
for i, g in enumerate(regions):
    rr = i + 2
    s.cell(rr, 1, g)
    for j in range(len(months)):
        col = chr(66 + j)
        s.cell(rr, 2 + j, f"=SUMIFS(Data!$E$2:$E${n},Data!$B$2:$B${n},$A{rr},Data!$F$2:$F${n},{col}$1)")
    s.cell(rr, 5, f"=SUM(B{rr}:D{rr})")
tr = len(regions) + 2
s.cell(tr, 1, 'Total')
for j in range(4):
    col = chr(66 + j)
    s.cell(tr, 2 + j, f"=SUM({col}2:{col}{tr - 1})")
for c in list(s[1]) + list(s[tr]):
    c.font = Font(bold=True)
for row in s.iter_rows(min_row=2, min_col=2, max_col=5):
    for c in row:
        c.number_format = '#,##0.00'
s.column_dimensions['A'].width = 12

k = wb.create_sheet('Check')
k.append(['Item', 'Value'])
k.append(['Grand total (Summary)', f"=Summary!E{tr}"])
k.append(['Sum of Data Revenue column', f"=SUM(Data!E2:E{n})"])
k.append(['Difference', "=ROUND(B2-B3,2)"])
k.append(['Status', '=IF(B4=0,"OK","MISMATCH")'])
for c in k[1]:
    c.font = Font(bold=True)
k.column_dimensions['A'].width = 30
wb.save(os.path.join(d, 'summary.xlsx'))

with open(os.path.join(d, 'summary.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['Region'] + [mname[m] for m in months] + ['Total'])
    for g in regions:
        w.writerow([g] + [f"{tab[g, m]:.2f}" for m in months] + [f"{sum(tab[g, m] for m in months):.2f}"])
    w.writerow(['Total'] + [f"{sum(tab[g, m] for g in regions):.2f}" for m in months] + [f"{grand:.2f}"])

neg = [r for r in rows if Decimal(r['Revenue']) < 0]
print(len(rows), regions, 'control', control, 'neg', len(neg), sum(Decimal(r['Revenue']) for r in neg))
print('gross', sum(Decimal(r['Revenue']) for r in rows if Decimal(r['Revenue']) > 0))
