import sys, re, html, urllib.request, ssl, concurrent.futures as cf
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
# usage: python _wny_1012_probe.py url1 url2 ...  -> status, title, tel/mailto, keyword flags
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
KW = ['property management', 'rental', 'tenant', 'leasing', 'broker/owner', 'broker owner', 'owner/broker', 'principal', 'franchise', 'independently owned', 'keller', 'exp realty', 'howard hanna', 'century 21', 'coldwell', 're/max', 'berkshire']
def go(u):
    try:
        req = urllib.request.Request(u, headers={'User-Agent': UA})
        r = urllib.request.urlopen(req, timeout=20, context=ctx)
        s = r.read().decode('utf-8', errors='replace')
        m = re.search('<title>(.*?)</title>', s, re.S | re.I)
        title = html.unescape(m.group(1)).strip()[:90] if m else ''
        links = sorted(set(re.findall('(?:href=["\'])((?:tel:|mailto:)[^"\']+|https?://[^"\']*linkedin\\.com/in/[^"\']+)', s, re.I)))[:8]
        low = s.lower()
        kws = [k for k in KW if k in low]
        return '%s | %s %s | %s | %s | %s' % (u, r.status, r.geturl(), title, links, kws)
    except Exception as e:
        return '%s | ERR %s' % (u, str(e)[:80])
with cf.ThreadPoolExecutor(8) as ex:
    for line in ex.map(go, sys.argv[1:]):
        print(line)
