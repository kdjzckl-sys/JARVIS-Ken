import json, io, os, re, glob

d = json.load(io.open('areas/auctus/lambo/deals.json', encoding='utf-8-sig'))
deals = d['deals']

# ---- Surface A: channel-agent output (a draft actually exists) + lambo log (worked)
chan_txt = []
for ch in ['cruise', 'apex', 'paddock', 'spark']:
    base = 'areas/auctus/' + ch
    if not os.path.isdir(base):
        continue
    for root, dirs, fs in os.walk(base):
        chan_txt.append(root.replace(os.sep, '/'))
        for f in fs:
            chan_txt.append(f)
            if f.endswith(('.md', '.json', '.csv')):
                try:
                    chan_txt.append(io.open(os.path.join(root, f), encoding='utf-8', errors='replace').read())
                except Exception:
                    pass
chan_txt.append(io.open('areas/auctus/lambo/log.csv', encoding='utf-8', errors='replace').read())
chan_txt.append(io.open('areas/auctus/bmw/outbound.json', encoding='utf-8', errors='replace').read())
ROUTED = ('\n'.join(chan_txt)).lower()
ROUTED_N = re.sub(r'[^a-z0-9]+', ' ', ROUTED)

# ---- Surface B: every dyno routing record (mentioned at all, routed or held)
rec_txt = []
for p in glob.glob('JARVIS/wiki/raw/agents/dyno/*.md'):
    rec_txt.append(io.open(p, encoding='utf-8', errors='replace').read())
RECS = ('\n'.join(rec_txt)).lower()
RECS_N = re.sub(r'[^a-z0-9]+', ' ', RECS)


def norm(s):
    return re.sub(r'[^a-z0-9]+', ' ', (s or '').lower()).strip()


def real_email(e):
    e = (e or '').strip()
    if '@' not in e:
        return None
    if re.match(r'^(firstname|lastname|firstinitial|first\.last|first_last|fname|first\+|firstinitial\+)', e, re.I):
        return None
    return e


def li(x):
    m = re.findall(r'linkedin\.com/in/[a-z0-9\-_%]+', json.dumps(x).lower())
    return m[0] if m else None


stage01 = [x for x in deals if x.get('stage') in ('sourced', 'contacted')]

never_drafted = []
for x in stage01:
    i = x['id'].lower()
    t = norm(x['title'])
    drafted = (i in ROUTED) or (t and t in ROUTED_N)
    if drafted:
        continue
    e = real_email((x.get('channels') or {}).get('email'))
    l = li(x)
    if not (e or l):
        continue
    seen = (i in RECS) or (t and t in RECS_N)
    never_drafted.append((x, e, l, seen))

print('stage-0/1:', len(stage01))
print('NO channel draft + NO log row, but HAS a reachable channel:', len(never_drafted))
print()
hdr = '%-46s %-4s %-30s %-34s %s'
print(hdr % ('id', 'sc', 'source', 'email', 'prior-dyno-mention?'))
print('-' * 130)
for x, e, l, seen in sorted(never_drafted, key=lambda r: -((r[0].get('qual') or {}).get('score') or 0)):
    q = x.get('qual') or {}
    print(hdr % (x['id'][:46], q.get('score'), (x.get('source') or '')[:30],
                 (e or ('LI:' + (l or '')))[:34], 'HELD-before' if seen else 'NEVER-SEEN'))
