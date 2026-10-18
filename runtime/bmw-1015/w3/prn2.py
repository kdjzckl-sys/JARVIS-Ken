"""Usage: python prn2.py <start_page> <end_page>
Scan PR Newswire M&A + financial-services lists; for advisor-style titles, fetch release and print dateline.
Keeps NY / NJ datelines (and prints others compactly)."""
import sys, re, urllib.request, html as H
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126 Safari/537.36'}
a, b = int(sys.argv[1]), int(sys.argv[2])
tpat = re.compile(r'\badvis(es|ed|or)\b|serves? as|served as|fairness opinion|\bESOP\b|exclusive', re.I)
skip = re.compile(r'Greenberg Traurig|Performance Brokerage|Cerity|CAPTRUST|Merit Financial|wealth|Kirkland|law firm|Newmark|Petrus', re.I)
NYNJ = re.compile(r'NEW YORK|N\.Y\.|\bNY\b|NEW JERSEY|N\.J\.|\bNJ\b|BROOKLYN|LONG ISLAND|WHITE PLAINS|ROCHESTER|BUFFALO|ALBANY|PRINCETON|MORRISTOWN|PARSIPPANY|HOBOKEN|JERSEY CITY|NEWARK|SHORT HILLS|SUMMIT|RED BANK|FLORHAM|PARAMUS|HACKENSACK|PURCHASE|RYE|GREAT NECK|MELVILLE|GARDEN CITY|SYRACUSE', re.I)
seen = set()


def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read().decode('utf-8', 'replace')


for p in range(a, b + 1):
    u = f'https://www.prnewswire.com/news-releases/financial-services-latest-news/acquisitions-mergers-and-takeovers-list/?page={p}&pagesize=100'
    try:
        s = get(u)
    except Exception as e:
        print('ERR', p, e); continue
    n = 0
    for m in re.finditer(r'<a class="newsreleaseconsolidatelink[^"]*"[^>]*href="([^"]+)"[^>]*>(.*?)</a>', s, re.S):
        href, body = m.group(1), m.group(2)
        t = re.sub(r'\s+', ' ', H.unescape(re.sub('<[^>]+>', ' ', body))).strip()
        if href in seen:
            continue
        seen.add(href); n += 1
        title = t[:200]
        if not tpat.search(title) or skip.search(title):
            continue
        url = 'https://www.prnewswire.com' + href
        try:
            r = get(url)
            txt = re.sub(r'\s+', ' ', H.unescape(re.sub('<[^>]+>', ' ', re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', r))))
            dm = re.search(r'([A-Z][A-Za-z .,\'-]{2,60}?), ([A-Z][a-z]{2,4}\.? \d{1,2}, 20\d\d) /PRNewswire/', txt)
            dl = (dm.group(1)[-45:] + ' | ' + dm.group(2)) if dm else '??'
        except Exception as e:
            dl = 'ERR ' + str(e)[:40]
        flag = 'NYNJ' if NYNJ.search(dl) else '    '
        print(flag, '|', dl, '|', title[:150], '|', url)
    print('-- page', p, n)
