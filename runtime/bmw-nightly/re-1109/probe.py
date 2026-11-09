import sys, re, html, urllib.request
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
BS = chr(92)


def cf(h):
    k = int(h[:2], 16)
    return ''.join(chr(int(h[i:i + 2], 16) ^ k) for i in range(2, len(h), 2))


def text_of(body):
    body = re.sub('(?is)<(script|style|noscript)[^>]*>.*?</' + BS + '1>', ' ', body)
    body = re.sub('(?i)<br' + BS + 's*/?>|</(p|div|li|h[1-6]|tr|section|span|a)>', chr(10), body)
    t = html.unescape(re.sub('<[^>]+>', ' ', body))
    out = []
    for l in t.split(chr(10)):
        l = re.sub('[ ' + BS + 't' + chr(160) + ']+', ' ', l).strip()
        if l and (not out or out[-1] != l):
            out.append(l)
    return out


grep = sys.argv[1]
for url in sys.argv[2:]:
    print('#####', url)
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=20)
        body = r.read().decode('utf-8', 'replace')
        print('FINAL', r.geturl(), len(body))
    except Exception as e:
        print('ERR', e)
        continue
    tels = sorted(set(re.findall('href="tel:([^"]+)"', body, re.I)))
    mails = sorted(set(m.lower() for m in re.findall('mailto:([^"?]+)', body, re.I)))
    cfs = sorted(set(cf(h) for h in re.findall('data-cfemail="([0-9a-f]+)"', body)))
    cfs += sorted(set(cf(h) for h in re.findall('/cdn-cgi/l/email-protection#([0-9a-f]+)', body)))
    print('TEL', tels[:8])
    print('MAIL', (mails + cfs)[:10])
    nav = sorted(set(re.findall('href="([^"#]*(?:about|team|staff|agents?/|contact|career|join|news|press|award)[^"]*)"', body, re.I)))
    print('NAV', nav[:15])
    rx = re.compile(grep, re.I)
    seen = 0
    for l in text_of(body):
        if rx.search(l) and seen < 12:
            print('>>', l[:260])
            seen += 1
