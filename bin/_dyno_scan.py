import json, io, os, re, glob

d = json.load(io.open('areas/auctus/lambo/deals.json', encoding='utf-8-sig'))
deals = d['deals']

corpus = []
for p in glob.glob('JARVIS/wiki/raw/agents/dyno/*.md'):
    corpus.append(io.open(p, encoding='utf-8', errors='replace').read())
for ch in ['cruise', 'apex', 'paddock', 'spark']:
    base = 'areas/auctus/' + ch
    if not os.path.isdir(base):
        continue
    for root, dirs, files in os.walk(base):
        corpus.append(root.replace(os.sep, '/'))
        for f in files:
            corpus.append(f)
            if f.endswith(('.md', '.json', '.csv')):
                try:
                    corpus.append(io.open(os.path.join(root, f), encoding='utf-8', errors='replace').read())
                except Exception:
                    pass
corpus.append(io.open('areas/auctus/lambo/log.csv', encoding='utf-8', errors='replace').read())
corpus.append(io.open('areas/auctus/bmw/outbound.json', encoding='utf-8', errors='replace').read())
BLOB = ('\n'.join(corpus)).lower()
BLOB_N = re.sub(r'[^a-z0-9]+', ' ', BLOB)
print('corpus chars:', len(BLOB))


def norm(s):
    return re.sub(r'[^a-z0-9]+', ' ', (s or '').lower()).strip()


stage01 = [x for x in deals if x.get('stage') in ('sourced', 'contacted')]
print('stage-0/1:', len(stage01))

unactioned = []
for x in stage01:
    i = x['id'].lower()
    t = norm(x['title'])
    hit = (i in BLOB) or (t and t in BLOB_N)
    if not hit:
        unactioned.append(x)
print('NOT found in any actioned surface:', len(unactioned))


def emailish(e):
    e = (e or '').strip()
    if '@' not in e:
        return None
    if re.match(r'^(firstname|lastname|firstinitial|first\.last|first_last|fname|first\+|firstinitial\+)', e, re.I):
        return None
    return e


def li(x):
    s = json.dumps(x).lower()
    m = re.findall(r'linkedin\.com/in/[a-z0-9\-_%]+', s)
    return m[0] if m else None


reach = []
for x in unactioned:
    c = x.get('channels') or {}
    e = emailish(c.get('email'))
    l = li(x)
    if e or l:
        reach.append((x, e, l))
print('un-actioned WITH a reachable channel:', len(reach))
print()
for x, e, l in sorted(reach, key=lambda r: -((r[0].get('qual') or {}).get('score') or 0)):
    q = x.get('qual') or {}
    print('%-56s | %-4s | %-40s | %-38s | %s' % (
        x['id'][:56], q.get('score'), (x.get('source') or '')[:40], (e or '-')[:38], l or '-'))

print()
print('--- un-actioned with NO reachable channel (phone-only / nothing):', len(unactioned) - len(reach))
from collections import Counter
noreach = [x for x in unactioned if (x, None, None) or True]
ids_reach = set(x['id'] for x, e, l in reach)
nr = [x for x in unactioned if x['id'] not in ids_reach]
print(Counter((x.get('source') or 'none')[:44] for x in nr).most_common(12))
