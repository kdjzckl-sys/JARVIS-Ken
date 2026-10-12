import sys, re, html, urllib.parse, urllib.request

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'


def ddg(q, n=8):
    url = 'https://html.duckduckgo.com/html/?q=' + urllib.parse.quote_plus(q)
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    try:
        body = urllib.request.urlopen(req, timeout=20).read().decode('utf-8', 'replace')
    except Exception as e:
        print('  ERR', e)
        return
    links = re.findall(r'<a[^>]+class="result__a"[^>]+href="([^"]+)"[^>]*>(.*?)</a>', body, re.S)
    snips = re.findall(r'class="result__snippet"[^>]*>(.*?)</a>', body, re.S)
    for i, (h, t) in enumerate(links[:n]):
        m = re.search(r'uddg=([^&]+)', h)
        u = urllib.parse.unquote(m.group(1)) if m else h
        t = html.unescape(re.sub('<[^>]+>', '', t)).strip()
        s = html.unescape(re.sub('<[^>]+>', '', snips[i])).strip() if i < len(snips) else ''
        print('  -', t[:90], '|', u)
        if s:
            print('     ', s[:240])


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    for q in sys.argv[1:]:
        print('==', q)
        ddg(q)
