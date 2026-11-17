import sys, re, urllib.request, urllib.parse, html
# Fetch raw page(s), print windows around a keyword in the raw (JSON included). Also list same-site links matching a filter.
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
kw = sys.argv[1]
lf = sys.argv[2]
for u in sys.argv[3:]:
    try:
        raw = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA}), timeout=30).read().decode('utf-8', 'ignore')
    except Exception as e:
        print('##', u, 'ERR', str(e)[:80])
        continue
    t = html.unescape(urllib.parse.unquote(raw))
    print('##', u, len(raw))
    for m in list(re.finditer(kw, t))[:5]:
        s = re.sub(r'<[^>]+>', ' ', t[max(0, m.start() - 500):m.end() + 300])
        print('  ..', re.sub(r'\s+', ' ', s))
    if lf != '-':
        ls = sorted(set(re.findall(r'href="([^"]*' + lf + r'[^"]*)"', raw)))
        print('  LINKS', len(ls), ls[:60])
