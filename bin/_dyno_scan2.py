import json, io, os, re, glob
from collections import Counter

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


def norm(s):
    return re.sub(r'[^a-z0-9]+', ' ', (s or '').lower()).strip()


stage01 = [x for x in deals if x.get('stage') in ('sourced', 'contacted')]

unactioned, actioned_by = [], Counter()
for x in stage01:
    i = x['id'].lower()
    t = norm(x['title'])
    if i in BLOB:
        actioned_by['id'] += 1
        continue
    if t and t in BLOB_N:
        actioned_by['title'] += 1
        continue
    unactioned.append(x)
print('actioned matched by:', dict(actioned_by), '| unactioned:', len(unactioned))

# What do the un-actioned actually carry in channels.email?
buckets = Counter()
samples = {}
for x in unactioned:
    e = ((x.get('channels') or {}).get('email') or '').strip()
    if not e:
        b = 'EMPTY'
    elif '@' not in e:
        b = 'STATUS-STRING: ' + e[:24]
    elif re.match(r'^(firstname|lastname|firstinitial|first\.last|first_last|fname|first\+|firstinitial\+)', e, re.I):
        b = 'PLACEHOLDER-PATTERN'
    else:
        b = 'REAL-MAILBOX'
    buckets[b] += 1
    samples.setdefault(b, []).append((x['id'], e))
for b, n in buckets.most_common():
    print('%5d  %s   e.g. %s' % (n, b, samples[b][:2]))

print()
print('=== REAL-MAILBOX un-actioned (full list) ===')
for i, e in samples.get('REAL-MAILBOX', []):
    print('  ', i, '|', e)

# Also: title-matched ones are the false-positive risk. Show short titles that matched.
print()
print('=== de-dupe false-positive risk: title-only matches with SHORT titles ===')
n = 0
for x in stage01:
    i = x['id'].lower()
    t = norm(x['title'])
    if i in BLOB:
        continue
    if t and t in BLOB_N and len(t) < 22:
        c = (x.get('channels') or {})
        e = (c.get('email') or '')
        if '@' in e and not re.match(r'^(firstname|lastname|firstinitial|first\.last)', e, re.I):
            print('  ', x['id'], '| title=', repr(x['title']), '| email=', e)
            n += 1
print('  count:', n)
