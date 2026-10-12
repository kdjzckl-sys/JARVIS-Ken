import sys, io, re, urllib.request, ssl
# usage: python _wny_1012_pdf.py URL [needle|needle2] [window]
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
req = urllib.request.Request(sys.argv[1], headers={'User-Agent': UA})
r = urllib.request.urlopen(req, timeout=60, context=ctx)
b = r.read()
print('HTTP', r.status, r.geturl(), r.headers.get('Content-Type'), len(b))
try:
    from pypdf import PdfReader
except ImportError:
    from PyPDF2 import PdfReader
rd = PdfReader(io.BytesIO(b))
print('pages', len(rd.pages))
txt = '\n'.join((p.extract_text() or '') for p in rd.pages)
needle = sys.argv[2] if len(sys.argv) > 2 else ''
win = int(sys.argv[3]) if len(sys.argv) > 3 else 300
if not needle:
    print(txt[:8000])
else:
    low = txt.lower()
    for nd in needle.split('|'):
        pos = 0
        n = 0
        while n < 8:
            i = low.find(nd.lower(), pos)
            if i < 0:
                break
            print('--- HIT', nd, '@', i)
            print(txt[max(0, i - win): i + win])
            pos = i + len(nd)
            n += 1
        if n == 0:
            print('--- NO HIT', nd)
