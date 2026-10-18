"""Usage: python prn.py <pages> -> PR Newswire M&A list titles that look like advisor announcements."""
import sys, re, urllib.request, html as H
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126 Safari/537.36'}
pages = int(sys.argv[1]) if len(sys.argv) > 1 else 5
pat = re.compile(r'advis|served as|fairness|investment bank|ESOP', re.I)
seen = set()
for p in range(1, pages + 1):
    u = f'https://www.prnewswire.com/news-releases/financial-services-latest-news/acquisitions-mergers-and-takeovers-list/?page={p}&pagesize=100'
    try:
        s = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read().decode('utf-8', 'replace')
    except Exception as e:
        print('ERR', p, e); continue
    for m in re.finditer(r'<a class="newsreleaseconsolidatelink[^"]*"[^>]*href="([^"]+)"[^>]*>(.*?)</a>', s, re.S):
        href, body = m.group(1), m.group(2)
        t = re.sub(r'\s+', ' ', H.unescape(re.sub('<[^>]+>', ' ', body))).strip()
        if href in seen:
            continue
        seen.add(href)
        if pat.search(t):
            print(t[:230], '| https://www.prnewswire.com' + href)
    print('-- page', p, 'done', len(seen))
