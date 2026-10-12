import re, sys, io, html, time
import requests
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"}
s = requests.Session(); s.headers.update(UA)
# args: CODE "LL label substring"
code, label = sys.argv[1], sys.argv[2]
r = s.get("https://ecode360.com/%s/laws" % code, timeout=40)
links = re.findall(r'href="([^"]+\.pdf)"[^>]*>(.*?)</a>', r.text, re.S)
found = None
for href, txt in links:
    t = html.unescape(re.sub('<[^>]+>', ' ', txt)).strip()
    if label.lower() in (t + ' ' + href).lower():
        found = href; break
if not found:
    # fallback: print candidate rows
    for href, txt in links[:40]:
        print('LINK', href, '|', re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', txt)))[:80])
    sys.exit(0)
url = found if found.startswith('http') else 'https://ecode360.com' + found
print('PDF', url)
p = s.get(url, timeout=60)
try:
    from pypdf import PdfReader
except ImportError:
    from PyPDF2 import PdfReader
rd = PdfReader(io.BytesIO(p.content))
txt = '\n'.join((pg.extract_text() or '') for pg in rd.pages[:6])
print(re.sub(r'[ \t]+', ' ', txt)[:2500])
