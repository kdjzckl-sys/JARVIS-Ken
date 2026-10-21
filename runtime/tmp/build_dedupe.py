import csv, json, glob, re, os

STOP = r'\b(llc|llp|lp|inc|pc|pa|cpa|cpas|co|company|corp|corporation|group|the|and|associates|advisors|partners|firm|pllc)\b'

def norm(name):
    s = name.lower().strip()
    s = re.sub(r'[^a-z0-9 ]', ' ', s)
    s = re.sub(STOP, '', s)
    return re.sub(r'\s+', ' ', s).strip()

names = set()
norms = set()
for f in glob.glob('JARVIS/wiki/raw/agents/bmw/*.csv'):
    if f.endswith('.bak'):
        continue
    try:
        with open(f, encoding='utf-8-sig', errors='replace') as fh:
            r = csv.DictReader(fh)
            for row in r:
                c = (row.get('company') or '').strip()
                if c:
                    names.add(c)
                    norms.add(norm(c))
    except Exception as e:
        print('ERR', f, e)

try:
    deals = json.load(open('areas/auctus/lambo/deals.json', encoding='utf-8-sig'))
    if isinstance(deals, dict):
        deals = deals.get('deals', deals.get('items', []))
    for d in deals:
        c = (d.get('company') or d.get('name') or '').strip()
        if c:
            names.add(c)
            norms.add(norm(c))
except Exception as e:
    print('deals ERR', e)

os.makedirs('runtime/tmp', exist_ok=True)
with open('runtime/tmp/bmw-dedupe-corpus.txt', 'w', encoding='utf-8') as out:
    for n in sorted(names):
        out.write(n + '\n')
with open('runtime/tmp/bmw-dedupe-norms.txt', 'w', encoding='utf-8') as out:
    for n in sorted(norms):
        out.write(n + '\n')
print('exact:', len(names), 'norm:', len(norms))

acc = set()
for f in glob.glob('JARVIS/wiki/raw/agents/bmw/*accounting*.csv'):
    if f.endswith('.bak'):
        continue
    with open(f, encoding='utf-8-sig', errors='replace') as fh:
        for row in csv.DictReader(fh):
            c = (row.get('company') or '').strip()
            if c:
                acc.add(c)
print('--- prior accounting (%d) ---' % len(acc))
for c in sorted(acc):
    print(c)
