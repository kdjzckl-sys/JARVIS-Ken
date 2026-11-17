import sys, re, json, html, urllib.request, concurrent.futures as cf
# Janney advisor-site crawl: sitemap -> team/bio pages -> Seton Hall / Stillman mentions with context.
# Public pages listed in the site's own sitemap.xml; declared browser UA; read-only; no login.
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
OUT = sys.argv[1]


def get(u):
    try:
        return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA}), timeout=30).read().decode('utf-8', 'ignore')
    except Exception as e:
        return 'ERR ' + str(e)[:80]


sm = get('https://advisor.janney.com/sitemap.xml')
locs = re.findall(r'<loc>([^<]+)</loc>', sm)
pages = [p for p in re.findall(r'<loc>([^<]+sitemap[^<]*\.xml[^<]*)</loc>', sm)]
for p in pages:
    locs += re.findall(r'<loc>([^<]+)</loc>', get(p))
locs = sorted(set(l for l in locs if not l.endswith('.xml')))
keep = [l for l in locs if re.search(r"/(our-team|who-we-are)(/[^/]+)?$", l) and "about-janney" not in l and "awards" not in l and "community" not in l or l.count("/") == 3]
print('sitemap urls', len(locs), 'kept', len(keep), flush=True)
hits, err = [], 0
with cf.ThreadPoolExecutor(16) as ex:
    for u, raw in zip(keep, ex.map(get, keep)):
        if raw.startswith('ERR'):
            err += 1
            continue
        if 'Seton Hall' not in raw and 'Stillman' not in raw:
            continue
        t = re.sub(r'<script[^>]*>.*?</script>', ' ', raw, flags=re.S)
        t = re.sub(r'<style[^>]*>.*?</style>', ' ', t, flags=re.S)
        t = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t)))
        ti = re.search(r'<title>(.*?)</title>', raw)
        sn = [t[max(0, m.start() - 700):m.end() + 300] for m in re.finditer(r'Seton Hall|Stillman', t)][:4]
        hits.append({'url': u, 'title': ti.group(1) if ti else None, 'snips': sn})
print('fetched', len(keep), 'err', err, 'hits', len(hits), flush=True)
json.dump({'sitemap': len(locs), 'fetched': len(keep), 'errors': err, 'hits': hits}, open(OUT, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
