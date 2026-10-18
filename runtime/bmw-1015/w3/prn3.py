"""Usage: python prn3.py "<keyword>" <pages>  -> PR Newswire keyword search, NY/NJ datelines only, 2026-07..10."""
import sys, re, urllib.request, urllib.parse, html as H
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126 Safari/537.36'}
kw, pages = sys.argv[1], int(sys.argv[2])
NYNJ = re.compile(r'NEW YORK|N\.Y\.|NEW JERSEY|N\.J\.|PRINCETON|MORRISTOWN|PARSIPPANY|HOBOKEN|JERSEY CITY|NEWARK|WHITE PLAINS|ROCHESTER|BUFFALO|ALBANY|SYRACUSE|MELVILLE', re.I)


def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read().decode('utf-8', 'replace')


seen = set()
for p in range(1, pages + 1):
    u = 'https://www.prnewswire.com/search/news/?keyword=' + urllib.parse.quote(kw) + f'&page={p}&pagesize=100'
    try:
        s = get(u)
    except Exception as e:
        print('ERR', p, e); continue
    items = re.findall(r'<a class="news-release" href="(/news-releases/[^"]+-(\d{9})\.html)"[^>]*>(.*?)</a>', s, re.S)
    for href, rid, body in items:
        if href in seen or int(rid) < 302800000:
            continue
        seen.add(href)
        t = re.sub(r'\s+', ' ', H.unescape(re.sub('<[^>]+>', ' ', body))).strip()
        url = 'https://www.prnewswire.com' + href
        try:
            r = get(url)
            txt = re.sub(r'\s+', ' ', H.unescape(re.sub('<[^>]+>', ' ', re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', r))))
            dm = re.search(r'([A-Z][A-Za-z .,\'-]{2,60}?), ([A-Z][a-z]{2,4}\.? \d{1,2}, 20\d\d) /PRNewswire/', txt)
            dl = (dm.group(1)[-40:] + ' | ' + dm.group(2)) if dm else '??'
        except Exception:
            dl = 'ERR'
        if NYNJ.search(dl):
            print('NYNJ |', dl, '|', t[:170], '|', url)
    print('-- page', p, len(items))
