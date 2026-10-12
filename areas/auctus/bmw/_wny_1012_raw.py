import sys, re, urllib.request, ssl
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
# usage: python _wny_1012_raw.py URL REGEX [maxhits]
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
req = urllib.request.Request(sys.argv[1], headers={'User-Agent': UA})
try:
    r = urllib.request.urlopen(req, timeout=30, context=ctx)
    s = r.read().decode('utf-8', errors='replace')
    print('HTTP', r.status, r.geturl(), len(s))
except Exception as e:
    print('ERR', e)
    sys.exit(0)
mx = int(sys.argv[3]) if len(sys.argv) > 3 else 60
seen = []
for m in re.finditer(sys.argv[2], s, re.I | re.S):
    v = m.group(0)
    if v not in seen:
        seen.append(v)
    if len(seen) >= mx:
        break
for v in seen:
    print(v[:400])
