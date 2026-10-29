"""Tonight's candidate queues.

A) PE / sponsor queue: the 2026-09-01 ADV-roster queue left over from 10-15 (bmw-1015/fresh.tsv),
   minus anything now in the corpus, minus anything named in the 10-08 / 10-08-r1 / 10-15 outputs.
B) Boutique IB queue: SEC active broker-dealer roster 2026-10-01 (bd100126.txt, UTF-16, tab, no header),
   NJ/NY rows whose name reads like M&A advisory, minus corpus.
"""
import csv, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from corpus import check, stem, ROOT, HERE

BMW = os.path.join(ROOT, 'JARVIS', 'wiki', 'raw', 'agents', 'bmw')
prior = ''
for f in os.listdir(BMW):
    if 'ib-pe' in f and (f.endswith('.md') or f.endswith('.csv') or f.endswith('.bak')):
        prior += open(os.path.join(BMW, f), encoding='utf-8', errors='ignore').read().lower()

rows = list(csv.DictReader(open(os.path.join(ROOT, 'runtime', 'bmw-1015', 'fresh.tsv'), encoding='utf-8'), delimiter='\t'))
keep, cut = [], []
for r in rows:
    n = r['name']
    if check(n) or check(r['legal']):
        cut.append((n, 'corpus'))
        continue
    s = stem(n)
    if s and len(s) > 3 and s in prior:
        cut.append((n, 'named-in-prior-ib-pe-brief'))
        continue
    keep.append(r)
with open(os.path.join(HERE, 'pe-queue.tsv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), delimiter='\t')
    w.writeheader()
    w.writerows(keep)
print('PE queue: %d rows in, %d cut, %d kept' % (len(rows), len(cut), len(keep)))
for n, why in cut:
    print('  cut', why, '|', n)

# B) broker-dealer roster
raw = open(os.path.join(HERE, 'bd100126.txt'), 'rb').read()
txt = raw.decode('utf-16') if raw[:2] in (b'\xff\xfe', b'\xfe\xff') else raw.decode('utf-8', 'ignore')
lines = [l.split('\t') for l in txt.splitlines() if l.strip()]
print('BD rows', len(lines), 'sample', lines[0][:12])
ADV = re.compile(r'\b(advis\w*|m ?& ?a|merger\w*|acquisition\w*|corporate finance|investment bank\w*|transaction\w*|capital markets|partners)\b', re.I)
NOT = re.compile(r'\b(wealth|insurance|annuit\w*|life|retire\w*|financial planning|municipal|muni|clearing|trading|brokerage|planners?|capital markets)\b', re.I)
bq = []
for p in lines:
    joined = '\t'.join(p)
    st = [x.strip() for x in p]
    state = next((x for x in st if x in ('NY', 'NJ')), '')
    if not state:
        continue
    name = st[1] if len(st) > 1 else st[0]
    if not ADV.search(name) or NOT.search(name):
        continue
    if check(name):
        continue
    s = stem(name)
    if s and len(s) > 3 and s in prior:
        continue
    bq.append([state] + st)
with open(os.path.join(HERE, 'bd-queue.tsv'), 'w', encoding='utf-8') as fh:
    for p in bq:
        fh.write('\t'.join(p) + '\n')
print('BD queue (NJ/NY advisory-named, net-new):', len(bq), ' NJ', sum(1 for p in bq if p[0] == 'NJ'))

