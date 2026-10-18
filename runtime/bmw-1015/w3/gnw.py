"""Usage: python gnw.py "<keyword>" <pages>  -> GlobeNewswire keyword search; fetch each hit's dateline."""
import sys, re, urllib.request, urllib.parse, html as H
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126 Safari/537.36'}
kw, pages = sys.argv[1], int(sys.argv[2])


def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read().decode('utf-8', 'replace')


seen = set()
for p in range(1, pages + 1):
    u = 'https://www.globenewswire.com/search/keyword/' + urllib.parse.quote(kw) + f'/load/more?page={p}&pageSize=50'
    try:
        s = get(u)
    except Exception as e:
        try:
            s = get('https://www.globenewswire.com/search/keyword/' + urllib.parse.quote(kw) + f'?page={p}&pageSize=50')
        except Exception as e2:
            print('ERR', p, e2); continue
    links = re.findall(r'href="(/news-release/20\d\d/\d\d/\d\d/[^"]+)"', s)
    for l in links:
        if l in seen:
            continue
        seen.add(l)
        url = 'https://www.globenewswire.com' + l
        try:
            r = get(url)
            txt = re.sub(r'\s+', ' ', H.unescape(re.sub('<[^>]+>', ' ', re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', r))))
            dm = re.search(r'([A-Z][A-Za-z .,\'-]{2,50}?), ([A-Z][a-z]{2,4}\.? \d{1,2}, 20\d\d) \(GLOBE NEWSWIRE\)', txt)
            dl = (dm.group(1)[-40:] + ' | ' + dm.group(2)) if dm else '??'
            tm = re.search(r'<title>(.*?)</title>', r, re.S)
            t = H.unescape(tm.group(1)).strip()[:140] if tm else l
        except Exception as e:
            dl, t = 'ERR', l
        print(dl, '|', t, '|', url)
    print('-- page', p, len(links))
