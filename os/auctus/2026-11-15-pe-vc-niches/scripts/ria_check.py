import csv, sys, collections

NL = chr(10)
fn = sys.argv[1]
names = [n.upper() for n in sys.argv[2:]]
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


states = ['NY', 'NJ', 'CT', 'CA', 'OR', 'WA']
tot = collections.Counter()
big = collections.Counter()
blank5d = collections.Counter()
for row in r:
    if len(row) < len(h):
        continue
    st = row[ix['Main Office State']].strip()
    nm = row[ix['Primary Business Name']].upper()
    raum = num(row[ix['5F(2)(c)']])
    indiv = num(row[ix['5D(a)(3)']]) + num(row[ix['5D(b)(3)']])
    old = num(row[ix['5D(2)(a)']]) + num(row[ix['5D(2)(b)']]) if '5D(2)(a)' in ix else 0
    if st in states and row[ix['SEC Current Status']].strip().upper() == 'APPROVED':
        tot[st] += 1
        if raum >= 1e9:
            big[st] += 1
            if indiv == 0:
                blank5d[st] += 1
    for n in names:
        if n in nm:
            print(st, '|', row[ix['Primary Business Name']], '| RAUM', raum, '| indiv', indiv, '| old5D2', old,
                  '| emp', row[ix['5A']], '| ver', row[ix['Form Version']], '| ph', row[ix['Main Office Telephone Number']])
print('approved by state', dict(tot))
print('RAUM>=1B by state', dict(big))
print('RAUM>=1B with zero indiv RAUM', dict(blank5d))
