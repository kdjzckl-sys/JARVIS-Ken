import sys, re, json, urllib.request, urllib.parse, concurrent.futures as cf
# Merrill advisor crawl, depth-limited, /sites/<st>/ only (robots allows /sites/). Follows href AND JSON "slug" member links.
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
B = 'https://advisor.ml.com'
st = sys.argv[1]
seeds = [s for s in sys.argv[2].split(',') if s]
OUT = sys.argv[3]
CAP = int(sys.argv[4])
SKIP = set(json.load(open(sys.argv[5], encoding='utf-8'))) if len(sys.argv) > 5 else set()


def get(u):
    try:
        return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA}), timeout=30).read().decode('utf-8', 'ignore')
    except Exception as e:
        return 'ERR ' + str(e)[:80]


def links(raw):
    t = urllib.parse.unquote(raw)
    out = set()
    for x in re.findall(r'"slug":"(sites/' + st + r'/[^"#?]+)"', t):
        out.add(B + '/' + x.rstrip('/'))
    for m in re.finditer(r'href="(?:https://advisor[.]ml[.]com)?(/sites/' + st + r'/[^"#?]+)"', raw):
        out.add(B + m.group(1).replace('&amp;', '&').rstrip('/'))
    return out


def parse(u, raw):
    t = urllib.parse.unquote(raw)
    if 'Seton Hall' not in t and 'Stillman' not in t:
        return None
    m = re.search(r'"mainEntity":\{"@type":"Person","name":"([^"]+)"', t)
    rec = {'url': u, 'name': m.group(1) if m else None}
    em = re.search(r'"c_education":\[(.*?)\]', t)
    rec['edu'] = [dict(re.findall(r'"(\w+)":"([^"]*)"', e)) for e in re.findall(r'\{([^{}]*)\}', em.group(1))] if em else []
    jt = re.search(r'"c_jobTitle":"([^"]+)"', t)
    rec['job'] = jt.group(1) if jt else None
    rec['titles'] = sorted(set(v for k, v in re.findall(r'"(c_\w*[Tt]itle\w*)":"([^"]{2,90})"', t)))[:6]
    ad = re.search(r'"address":\{"city":"([^"]+)"[^}]*?"line1":"([^"]+)"', t)
    rec['addr'] = ad.groups() if ad else None
    rec['snips'] = [re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t[max(0, h.start() - 220):h.end() + 160])) for h in re.finditer(r'Seton Hall|Stillman', t)][:3]
    return rec


seen = set(SKIP)
level = [B + '/sites/' + st + '/' + s for s in seeds]
hits, n, err = [], 0, 0
for depth in range(3):
    level = [u for u in level if u not in seen][:max(0, CAP - n)]
    if not level:
        break
    seen.update(level)
    nxt = set()
    with cf.ThreadPoolExecutor(8) as ex:
        for u, raw in zip(level, ex.map(get, level)):
            n += 1
            if raw.startswith('ERR'):
                err += 1
                continue
            r = parse(u, raw)
            if r:
                hits.append(r)
            nxt |= {l for l in links(raw) if l.count('/') >= 5}
    print(st, 'depth', depth, 'fetched', n, 'err', err, 'hits', len(hits), 'next', len(nxt - seen), flush=True)
    level = sorted(nxt - seen)
json.dump({'fetched': n, 'errors': err, 'hits': hits}, open(OUT, 'w', encoding='utf-8'), indent=1)
