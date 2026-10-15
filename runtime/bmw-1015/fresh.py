"""Filter the 10-08 ADV queue down to rows not yet researched in the 10-08 or 10-09 (r1) IB/PE briefs."""
import csv, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
BMW = os.path.join(HERE, '..', '..', 'JARVIS', 'wiki', 'raw', 'agents', 'bmw')
TAB = chr(9)

txt = ''
for f in ('2026-10-08-njny-ib-pe.md', '2026-10-08-njny-ib-pe-r1.md'):
    txt += open(os.path.join(BMW, f), encoding='utf-8').read()
low = txt.lower()

dd = {}
for l in open(os.path.join(HERE, 'dd.txt'), encoding='utf-8'):
    p = l.split(' | ')
    if len(p) > 1:
        dd[p[1].strip()] = p[0].strip()

rows = list(csv.DictReader(open(os.path.join(HERE, 'queue.tsv'), encoding='utf-8'), delimiter=TAB))
SUF = {'llc', 'lp', 'inc', 'management', 'capital', 'partners', 'group', 'advisors', 'advisers', 'co',
       'the', 'corp', 'corporation', 'holdings', 'investment', 'investments', 'equity', 'ltd', 'fund',
       'gp', 'private', 'company', 'and'}
keep, prior = [], []
for r in rows:
    n = r['name']
    if dd.get(n) != 'CLEAR':
        continue
    toks = [t for t in re.findall(r"[a-z0-9']+", n.lower()) if t not in SUF and len(t) > 2]
    hit = False
    if toks:
        if ' '.join(toks[:2]) in low:
            hit = True
        elif len(toks[0]) > 4 and re.search(r'(?<![a-z])' + re.escape(toks[0]) + r'(?![a-z])', low):
            hit = True
    (prior if hit else keep).append(r)

print('prior-researched', len(prior))
print('fresh', len(keep))
with open(os.path.join(HERE, 'fresh.tsv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter=TAB)
    w.writeheader()
    w.writerows(keep)
for r in keep:
    print(' | '.join([r['name'], r['city'], r['state'], r['phone'], r['emp'], r['gross_assets'], r['crd']]))
