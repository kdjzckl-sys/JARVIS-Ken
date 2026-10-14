# Compares a Google Sheet exported as CSV (Drive connector download, saved JSON) with the local CSV, row by row.
# Usage: python verify_sheet.py <download.json> <local.csv>
import json, csv, io, sys, base64
raw = json.load(open(sys.argv[1], encoding='utf-8'))['content']
try:
    txt = base64.b64decode(raw).decode('utf-8')
except Exception:
    txt = raw
sheet = list(csv.reader(io.StringIO(txt)))
local = list(csv.reader(open(sys.argv[2], encoding='utf-8')))
sheet = [r for r in sheet if any(c.strip() for c in r)]
print('sheet rows', len(sheet), 'local rows', len(local))
diffs = 0
# Sheets turns true/false into TRUE/FALSE booleans; the importer lowercases enums, so treat them as equal.
norm = lambda r: [c.strip().lower() if c.strip().lower() in ('true', 'false') else c.strip() for c in r]
for i, (a, b) in enumerate(zip(sheet, local)):
    if norm(a) != norm(b):
        diffs += 1
        if diffs <= 10: print('row', i + 1, '\n  sheet', a, '\n  local', b)
print('differing rows', diffs + abs(len(sheet) - len(local)))
