import sys, re, html, urllib.request, ssl
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
# usage: python _wny_1012_fetch.py URL [needle] [window] [maxchars]
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
url = sys.argv[1]
needle = sys.argv[2] if len(sys.argv) > 2 else ''
win = int(sys.argv[3]) if len(sys.argv) > 3 else 1500
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 6000
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'text/html,application/xhtml+xml,*/*', 'Accept-Language': 'en-US,en;q=0.9'})
try:
    r = urllib.request.urlopen(req, timeout=30, context=ctx)
    raw = r.read()
    print('HTTP', r.status, r.geturl())
except Exception as e:
    print('ERR', e)
    sys.exit(0)
s = raw.decode('utf-8', errors='replace')
m = re.search('<title>(.*?)</title>', s, re.S | re.I)
print('TITLE:', html.unescape(m.group(1)).strip() if m else '')
# keep hrefs for tel/mailto/linkedin
links = set(re.findall('(?:href=["\'])((?:tel:|mailto:)[^"\']+|https?://[^"\']*linkedin\\.com/in/[^"\']+)', s, re.I))
if links:
    print('LINKS:', sorted(links)[:40])
t = re.sub('<script.*?</script>|<style.*?</style>|<noscript.*?</noscript>', ' ', s, flags=re.S | re.I)
t = re.sub('<[^>]+>', ' ', t)
t = html.unescape(t)
t = re.sub('[ \t\r\f\v]+', ' ', t)
t = re.sub('\n\\s*\n+', '\n', t)
if needle:
    low = t.lower()
    pos = 0
    hits = 0
    for nd in needle.split('|'):
        pos = 0
        while hits < 6:
            i = low.find(nd.lower(), pos)
            if i < 0:
                break
            print('--- HIT', nd, '@', i)
            print(t[max(0, i - win // 3): i + win])
            pos = i + win
            hits += 1
    if hits == 0:
        print('NO HIT; head:')
        print(t[:mx])
else:
    print(t[:mx])
