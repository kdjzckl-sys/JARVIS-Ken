import json, io, os, re, glob

d = json.load(io.open('areas/auctus/lambo/deals.json', encoding='utf-8-sig'))
deals = {x['id']: x for x in d['deals']}

# Build corpus as (label, text) so we can say WHERE a match came from
files = []
for p in glob.glob('JARVIS/wiki/raw/agents/dyno/*.md'):
    files.append((p, io.open(p, encoding='utf-8', errors='replace').read()))
for ch in ['cruise', 'apex', 'paddock', 'spark']:
    base = 'areas/auctus/' + ch
    if not os.path.isdir(base):
        continue
    for root, dirs, fs in os.walk(base):
        files.append((root.replace(os.sep, '/'), root.replace(os.sep, '/')))
        for f in fs:
            pth = os.path.join(root, f).replace(os.sep, '/')
            files.append((pth, f))
            if f.endswith(('.md', '.json', '.csv')):
                try:
                    files.append((pth, io.open(pth, encoding='utf-8', errors='replace').read()))
                except Exception:
                    pass
for p in ['areas/auctus/lambo/log.csv', 'areas/auctus/bmw/outbound.json']:
    files.append((p, io.open(p, encoding='utf-8', errors='replace').read()))


def norm(s):
    return re.sub(r'[^a-z0-9]+', ' ', (s or '').lower()).strip()


SUSPECT = """harrison-realty group-twenty-six-llc costanza-realtors-inc smart-realty-inc great-realty
nexthome-prime ruiz-realty-llc rem-residential lone-eagle-management all-ways-lending
compass-nj-jc-office realmart-realty-llc kislak-company newmark-nj-rutherford pierson-commercial
welco-realty-inc bussel-realty-corp nai-james-e-hanson lattimer-realty kza-realty-group-inc
chemed-health-center zona-properties defino-realtors david-realty-group aliano-real-estate""".split()

for sid in SUSPECT:
    x = deals[sid]
    t = norm(x['title'])
    email = (x.get('channels') or {}).get('email', '')
    where = []
    for label, txt in files:
        n = re.sub(r'[^a-z0-9]+', ' ', txt.lower())
        if t in n:
            where.append(label)
        elif email and email.lower() in txt.lower():
            where.append(label + ' [EMAIL]')
    where = sorted(set(where))
    print('%-26s %-34s -> %d hit(s)' % (sid, repr(x['title'])[:34], len(where)))
    for w in where[:4]:
        print('        ', w)
    print()
