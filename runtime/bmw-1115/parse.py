import json, re, csv, os

# roster lookup (city etc.)
f = open('ia/IA_SEC_-_FIRM_ROSTER_FOIA_DOWNLOAD_-_34688412.CSV', encoding='latin-1')
r = csv.reader(f)
h = next(r)
ix = {x: i for i, x in enumerate(h)}
city = {}
for row in r:
    city[row[ix['Organization CRD#']].strip()] = row[ix['Main Office City']].strip() if 'Main Office City' in ix else ''

ro = {x['crd']: x for x in json.load(open('roster.json'))}
crds = [l.strip() for l in open('crds.txt') if l.strip()]

DATE = re.compile(r'\b(0[1-9]|1[0-2])/(19|20)\d\d\b')
OPS = re.compile(r'CHIEF OPERAT|COO\b|OPERATIONS|PRESIDENT|CHIEF EXECUTIVE|CEO\b|MANAGING|PRINCIPAL|CHIEF COMPLIANCE|CCO\b', re.I)

res = []
for c in crds:
    p = 'adv/%s.txt' % c
    if not os.path.exists(p):
        continue
    t = open(p, encoding='utf-8', errors='ignore').read()
    a = t.find('Schedule A')
    # take the LAST 'Schedule A' header block occurrence that is followed by 'FULL LEGAL NAME'
    starts = [m.start() for m in re.finditer(r'Schedule A', t)]
    blockA = ''
    for s in starts:
        seg = t[s:s + 20000]
        if 'FULL LEGAL NAME' in seg[:4000].upper() or 'Full Legal Name' in seg[:4000]:
            e = seg.find('Schedule B')
            blockA = seg[:e if e > 0 else len(seg)]
            break
    bs = [m.start() for m in re.finditer(r'Schedule B', t)]
    blockB = ''
    for s in bs:
        seg = t[s:s + 20000]
        if 'FULL LEGAL NAME' in seg[:4000].upper():
            e = seg.find('Schedule D')
            blockB = seg[:e if e > 0 else len(seg)]
            break
    lines = blockA.splitlines()
    people = []
    for i, ln in enumerate(lines):
        m = DATE.search(ln)
        if not m:
            continue
        nxt = lines[i + 1].strip() if i + 1 < len(lines) else ''
        cols = re.split(r'\s{2,}', ln.strip())
        people.append({'raw': re.sub(r'\s+', ' ', ln.strip())[:140], 'next': re.sub(r'\s+', ' ', nxt)[:60], 'date': m.group(0)})
    ents = []
    for ln in (blockA + blockB).splitlines():
        if re.search(r'\s(DE|FE)\s', ln):
            ents.append(re.split(r'\s{2,}', ln.strip())[0][:50])
    recent = [x for x in people if x['date'][-4:] in ('2025', '2026') and OPS.search(x['raw'] + ' ' + x['next'])]
    o = ro[c]
    res.append({'crd': c, 'name': o['name'], 'st': o['st'], 'city': city.get(c, ''), 'phone': o['phone'], 'emp': o['emp'],
                'aum': o['aum'], 'web': o['web'], 'ents': sorted(set(ents)), 'recent': recent, 'n_people': len(people)})

json.dump(res, open('parsed.json', 'w'), indent=1)
hits = [x for x in res if x['recent']]
print('parsed', len(res), 'with 2025-26 ops/exec appointments', len(hits))
for x in sorted(hits, key=lambda z: (z['st'], -z['emp'])):
    print('---', x['crd'], x['name'], '|', x['city'], x['st'], '| emp', x['emp'], '| aum $%dM' % (x['aum'] // 1000000), '|', x['phone'])
    print('    ENTS:', '; '.join(x['ents'])[:300])
    for p in x['recent']:
        print('    *', p['raw'], '//', p['next'])
