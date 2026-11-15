import csv, sys, collections

NL = chr(10)
fn = sys.argv[1]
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


need = ['Main Office State', '5A', '5D(a)(3)', '5D(b)(3)', '5F(2)(c)', 'SEC Current Status',
        'Firm Type', '4A', 'Total Number of Acquired Firms', 'Primary Business Name', 'Main Office Telephone Number']
for n in need:
    print(n, n in ix)

states = ['NY', 'NJ', 'CT', 'CA', 'OR', 'WA']
bands = [(1.4e9, 2.5e9), (2.5e9, 10e9), (10e9, 29e9)]
if len(sys.argv) > 2 and sys.argv[2] == 'old':
    bands = [(1e9, 2.5e9), (2.5e9, 10e9), (10e9, 30e9)]
cnt = collections.Counter()
emp = collections.defaultdict(list)
acq = collections.Counter()
phone = collections.Counter()
status = collections.Counter()
allwm = collections.Counter()
out = []
for row in r:
    if len(row) < len(h):
        continue
    st = row[ix['Main Office State']].strip()
    status[row[ix['SEC Current Status']].strip()] += 1
    if st not in states:
        continue
    if row[ix['SEC Current Status']].strip().upper() != 'APPROVED':
        continue
    raum = num(row[ix['5F(2)(c)']])
    indiv = num(row[ix['5D(a)(3)']]) + num(row[ix['5D(b)(3)']])
    if raum <= 0:
        continue
    share = indiv / raum
    if share < 0.5:
        continue
    allwm[st] += 1
    for lo, hi in bands:
        if lo <= raum < hi:
            cnt[(st, lo)] += 1
            emp[(st, lo)].append(num(row[ix['5A']]))
            if row[ix['4A']].strip().upper() == 'Y':
                acq[(st, lo)] += 1
            if row[ix['Main Office Telephone Number']].strip():
                phone[(st, lo)] += 1
            out.append([st, lo, row[ix['Primary Business Name']], raum, num(row[ix['5A']])])

print('status', status.most_common(6))
print('all wealth-led RIAs (>=50% RAUM individual/HNW), any size:', dict(allwm))
tot = collections.Counter()
for st in states:
    line = [st]
    for lo, hi in bands:
        c = cnt[(st, lo)]
        e = sorted(emp[(st, lo)])
        med = e[len(e) // 2] if e else 0
        line.append('%g-%gB: n=%d medEmp=%g 4A=%d phone=%d' % (lo / 1e9, hi / 1e9, c, med, acq[(st, lo)], phone[(st, lo)]))
        tot[lo] += c
    print(' | '.join(line))
print('totals by band', {k / 1e9: v for k, v in tot.items()})
tri = sum(cnt[(s, lo)] for s in ['NY', 'NJ', 'CT'] for lo, _ in bands)
wc = sum(cnt[(s, lo)] for s in ['CA', 'OR', 'WA'] for lo, _ in bands)
print('TriState 1-30B:', tri, ' WestCoast 1-30B:', wc)
