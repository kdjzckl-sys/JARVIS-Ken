import sys, openpyxl
p = sys.argv[1]; sheets = sys.argv[2:]
wbf = openpyxl.load_workbook(p, data_only=False); wbv = openpyxl.load_workbook(p, data_only=True)
if not sheets:
    for ws in wbf.worksheets: print(ws.title, ws.dimensions)
    sys.exit()
T = chr(9)
for s in sheets:
    ws = wbf[s]; wv = wbv[s]
    print('=====', s, ws.dimensions)
    for row in ws.iter_rows():
        for c in row:
            if c.value is None: continue
            v = wv[c.coordinate].value
            if isinstance(c.value, str) and c.value.startswith('='):
                print(c.coordinate + T + c.value + T + '=> ' + repr(v))
            else:
                print(c.coordinate + T + repr(c.value))
