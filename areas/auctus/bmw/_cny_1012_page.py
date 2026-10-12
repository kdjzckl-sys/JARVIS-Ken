import sys, re, html, urllib.request

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    r = urllib.request.urlopen(req, timeout=25)
    return r.geturl(), r.read().decode('utf-8', 'replace')


def text_of(body):
    body = re.sub(r'(?is)<(script|style|noscript)[^>]*>.*?</\1>', ' ', body)
    body = re.sub(r'(?i)<br\s*/?>|</(p|div|li|h[1-6]|tr|section|span|a)>', '\n', body)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', body))
    lines = [re.sub(r'[ \t\xa0]+', ' ', l).strip() for l in t.split('\n')]
    out = []
    for l in lines:
        if l and (not out or out[-1] != l):
            out.append(l)
    return out


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    url = sys.argv[1]
    grep = sys.argv[2] if len(sys.argv) > 2 else ''
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 120
    try:
        final, body = get(url)
    except Exception as e:
        print('ERR', e)
        sys.exit(0)
    print('FINAL', final, 'len', len(body))
    tels = sorted(set(re.findall(r'href="(tel:[^"]+|mailto:[^"]+)"', body, re.I)))
    print('LINKS', tels[:20])
    links = sorted(set(re.findall(r'href="([^"]*(?:about|team|staff|agent|contact|career|join|management|rental|news|blog)[^"]*)"', body, re.I)))
    print('NAV', links[:40])
    lines = text_of(body)
    if grep:
        rx = re.compile(grep, re.I)
        for i, l in enumerate(lines):
            if rx.search(l):
                print('>>', ' | '.join(lines[max(0, i - 1):i + 2])[:400])
    else:
        for l in lines[:limit]:
            print(l[:300])
