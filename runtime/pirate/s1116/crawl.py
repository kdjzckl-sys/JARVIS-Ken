import sys, re, json, urllib.request, urllib.parse, concurrent.futures as cf

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
BASE = 'https://advisor.ml.com'
OFFICES = sys.argv[1].split(',')
OUT = sys.argv[2]
CAP = int(sys.argv[3]) if len(sys.argv) > 3 else 2500


def get(u):
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA}), timeout=30)
        return r.read().decode('utf-8', 'ignore')
    except Exception as e:
        return 'ERR ' + str(e)[:80]


def links(raw, st):
    out = set()
    for m in re.finditer(r'href="(https://advisor\.ml\.com)?(/sites/' + st + r'/[^"#?]+)"', raw):
        out.add(BASE + m.group(2).replace('&amp;', '&').rstrip('/'))
    return out


def parse(u, raw):
    t = urllib.parse.unquote(raw)
    if 'Seton Hall' not in t and 'Stillman' not in t:
        return None
    rec = {'url': u}
    m = re.search(r'"mainEntity":\{"@type":"Person","name":"([^"]+)"', t)
    rec['name'] = m.group(1) if m else None
    rec['edu'] = []
    for em in re.finditer(r'"c_education":\[(.*?)\]', t):
        for e in re.finditer(r'\{([^{}]*)\}', em.group(1)):
            d = dict(re.findall(r'"(\w+)":"([^"]*)"', e.group(1)))
            if d and d not in rec['edu']:
                rec['edu'].append(d)
        break
    rec['titles'] = sorted(set(re.findall(r'"(c_\w*[Tt]itle\w*)":"([^"]{2,120})"', t)))[:6]
    snips = []
    for h in re.finditer(r'Seton Hall|Stillman', t):
        s = re.sub(r'<[^>]+>', ' ', t[max(0, h.start() - 220):h.end() + 160])
        s = re.sub(r'\s+', ' ', s)
        if not any(s[:60] in x for x in snips):
            snips.append(s)
    rec['snips'] = snips[:3]
    return rec


def main():
    seen, profiles, office_pages = set(), set(), []
    for off in OFFICES:
        st, slug = off.split('/')
        u = BASE + '/sites/' + st + '/' + slug
        office_pages.append((st, u))
    with cf.ThreadPoolExecutor(6) as ex:
        raws = list(ex.map(lambda x: (x[0], x[1], get(x[1])), office_pages))
    hits = []
    for st, u, raw in raws:
        if raw.startswith('ERR'):
            print('OFFICE ERR', u, raw[:60])
            continue
        r = parse(u, raw)
        if r:
            r['from_office_page'] = True
            hits.append(r)
        for l in links(raw, st):
            if l.count('/') >= 6 and l not in seen:
                seen.add(l)
                profiles.add(l)
        print('office', u, 'links so far', len(profiles))
    plist = sorted(profiles)[:CAP]
    print('fetching', len(plist), 'profiles')
    n_err = 0
    with cf.ThreadPoolExecutor(8) as ex:
        for u, raw in zip(plist, ex.map(get, plist)):
            if raw.startswith('ERR'):
                n_err += 1
                continue
            r = parse(u, raw)
            if r:
                hits.append(r)
    print('errors', n_err, 'hits', len(hits))
    with open(OUT, 'w', encoding='utf-8') as f:
        json.dump({'profiles': len(plist), 'errors': n_err, 'hits': hits}, f, indent=1)


main()
