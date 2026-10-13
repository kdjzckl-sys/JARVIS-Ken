"""Usage: python -I fetch.py <url> <outname> [maxchars]
Fetches url with a browser UA, saves raw HTML to raw/w2/<outname>.html, prints visible text, links, tel:, mailto:, linkedin."""
import sys, re, os, urllib.request, ssl
OUT = 'C:/Users/lionelke/Downloads/JARVIS/runtime/bmw-1010-r3/raw/w2'
url, name = sys.argv[1], sys.argv[2]
mx = int(sys.argv[3]) if len(sys.argv) > 3 else 6000
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
ctx = ssl.create_default_context()
try:
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'text/html,application/xhtml+xml', 'Accept-Language': 'en-US,en;q=0.9'})
    b = urllib.request.urlopen(req, timeout=40, context=ctx).read()
except Exception as e:
    print('ERR', repr(e)[:300]); sys.exit(1)
open(os.path.join(OUT, name + '.html'), 'wb').write(b)
h = b.decode('utf-8', errors='ignore')
t = re.sub(r'(?is)<(script|style|noscript)[^>]*>.*?</\1>', ' ', h)
t = re.sub(r'<[^>]+>', ' ', t)
t = re.sub(r'&nbsp;|&#160;', ' ', t)
t = re.sub(r'\s+', ' ', t)
print('BYTES', len(b))
print(t[:mx])
links = sorted(set(re.findall(r'href=["\']([^"\']+)["\']', h)))
print('--- tel/mailto/linkedin ---')
for l in links:
    if l.startswith(('tel:', 'mailto:')) or 'linkedin.com' in l or 'instagram.com' in l:
        print(l)
print('--- phones in text ---')
print(sorted(set(re.findall(r'\(?\b\d{3}\)?[-. ]\d{3}[-. ]\d{4}\b', t))))
print('--- internal links ---')
print([l for l in links if not l.startswith(('tel:', 'mailto:', '#')) and 'linkedin' not in l][:80])
