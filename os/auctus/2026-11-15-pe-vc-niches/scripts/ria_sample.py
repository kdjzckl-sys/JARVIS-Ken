import csv, sys, random

NL = chr(10)
fn = sys.argv[1]
region = sys.argv[2]  # TRI or WC
n = int(sys.argv[3])
states = {'TRI': ['NY', 'NJ', 'CT'], 'WC': ['CA', 'OR', 'WA']}[region]
f = open(fn, encoding='latin-1', newline='')
r = csv.reader(f)
h = [c.replace(NL, ' ').strip() for c in next(r)]
ix = {c: i for i, c in enumerate(h)}


def num(s):
    s = (s or '').replace(',', '').strip()
    try:
        return float(s)
    except Exception:
        return 0.0


pool = []
for row in r:
    if len(row) < len(h):
        continue
    st = row[ix['Main Office State']].strip()
    if st not in states or row[ix['SEC Current Status']].strip().upper() != 'APPROVED':
        continue
    raum = num(row[ix['5F(2)(c)']])
    indiv = num(row[ix['5D(a)(3)']]) + num(row[ix['5D(b)(3)']])
    if raum <= 0 or indiv / raum < 0.5:
        continue
    if 1.4e9 <= raum < 29e9:
        pool.append((row[ix['Organization CRD#']].strip(), st, row[ix['Primary Business Name']].strip(), int(raum / 1e6)))
random.seed(20261115)
for p in random.sample(pool, n):
    print('|'.join(str(x) for x in p))
