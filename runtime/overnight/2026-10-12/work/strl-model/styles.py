import sys, openpyxl
p = sys.argv[1]
wb = openpyxl.load_workbook(p)
for ref in sys.argv[2:]:
    s, c = ref.split('!')
    cell = wb[s][c]
    f = cell.font; fl = cell.fill
    print(ref, '| font', f.name, f.sz, 'b' if f.b else '', 'i' if f.i else '', f.color.rgb if f.color else None,
          '| fill', fl.fill_type, fl.fgColor.rgb if fl.fgColor else None, '| fmt', cell.number_format,
          '| align', cell.alignment.horizontal, cell.alignment.wrap_text, '| border-b', cell.border.bottom.style)
ws = wb[sys.argv[2].split('!')[0]]
print('col widths', {k: round(v.width, 1) for k, v in list(ws.column_dimensions.items())[:25]})
print('sheets', wb.sheetnames, 'defined names', list(wb.defined_names.keys())[:10])
