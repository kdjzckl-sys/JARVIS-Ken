"""Tonight's IB/PE queue: 10-15 fresh.tsv minus the whole BMW corpus + deals.json (exact + normalized stem)."""
import csv, glob, json, os, re
ROOT = 'C:/Users/lionelke/Downloads/JARVIS'
BMW = os.path.join(ROOT, 'JARVIS', 'wiki', 'raw', 'agents', 'bmw')
TAB = chr(9)
SUF = {'llc', 'lp', 'inc', 'management', 'capital', 'partners', 'group', 'advisors', 'advisers', 'co', 'the', 'corp',
       'corporation', 'holdings', 'investment', 'investments', 'equity', 'ltd', 'fund', 'gp', 'private', 'company',
       'and', 'of', 'lllp', 'llp', 'pllc', 'pc', 'securities', 'associates', 'ventures', 'growth', 'mgmt'}


def stem(n):
    t = [x for x in re.findall(r"[a-z0-9]+", n.lower().replace('&', ' and ')) if x not in SUF]
    return ' '.join(t)


names = set()
for f in glob.glob(os.path.join(BMW, '*.csv')):
    try:
        for r in csv.DictReader(open(f, encoding='utf-8-sig', errors='replace')):
            c = (r.get('company') or '').strip()
            if c:
                names.add(c)
    except Exception as e:
        print('skip', f, e)
d = json.load(open(os.path.join(ROOT, 'areas', 'auctus', 'lambo', 'deals.json'), encoding='utf-8-sig'))
deals = d if isinstance(d, list) else d.get('deals', [])
for x in deals:
    c = (x.get('company') or x.get('name') or '').strip()
    if c:
        names.add(c)
exact = {n.lower() for n in names}
stems = {stem(n) for n in names if stem(n)}
txt = ''
for f in glob.glob(os.path.join(BMW, '*ib-pe*.md')):
    txt += open(f, encoding='utf-8', errors='replace').read().lower()
rows = list(csv.DictReader(open(os.path.join(ROOT, 'runtime', 'bmw-1015', 'fresh.tsv'), encoding='utf-8'), delimiter=TAB))
out = []
for r in rows:
    n = r['name']
    s = stem(n)
    if n.lower() in exact or (s and s in stems):
        continue
    toks = s.split()
    if toks and len(toks[0]) > 4 and re.search(r'(?<![a-z])' + re.escape(toks[0]) + r'(?![a-z])', txt):
        continue  # mentioned in a prior IB/PE brief (worked or cut)
    out.append(r)
print('corpus names', len(names), 'queue in', len(rows), 'queue out', len(out))
with open(os.path.join(ROOT, 'runtime', 'bmw-1022', 'queue.tsv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter=TAB)
    w.writeheader()
    w.writerows(out)
json.dump({'exact': sorted(exact), 'stems': sorted(stems)}, open(os.path.join(ROOT, 'runtime', 'bmw-1022', 'corpus.json'), 'w'))
for r in out:
    print(' | '.join([r['name'].strip(), r['city'], r['state'], r['phone'], r['emp'], r['gross_assets'], r['crd'].strip()]))
