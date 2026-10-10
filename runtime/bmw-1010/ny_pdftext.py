"""Crude pure-python PDF text dump (no pypdf on box). Usage: python ny_pdftext.py <pdf_path_or_url> <out.txt> [grep_regex]
Inflates FlateDecode streams and pulls literal strings from Tj/TJ operators."""
import re, sys, zlib, urllib.request
UA = {'User-Agent': 'Auctus Systems Research kenneth.lionel73@gmail.com'}
src, out = sys.argv[1], sys.argv[2]
pat = sys.argv[3] if len(sys.argv) > 3 else None
if src.startswith('http'):
    data = urllib.request.urlopen(urllib.request.Request(src, headers=UA), timeout=60).read()
else:
    data = open(src, 'rb').read()
lines = []
for m in re.finditer(rb'stream\r?\n', data):
    s = m.end()
    e = data.find(b'endstream', s)
    if e < 0:
        continue
    raw = data[s:e]
    try:
        dec = zlib.decompress(raw)
    except Exception:
        try:
            dec = zlib.decompressobj().decompress(raw)
        except Exception:
            continue
    if b'Tj' not in dec and b'TJ' not in dec:
        continue
    buf = []
    for tm in re.finditer(rb'\((?:\\.|[^\\)])*\)\s*Tj|\[(?:[^\]]*)\]\s*TJ|T\*|ET', dec):
        tok = tm.group(0)
        if tok in (b'T*', b'ET'):
            if buf:
                lines.append(''.join(buf)); buf = []
            continue
        for sm in re.finditer(rb'\(((?:\\.|[^\\)])*)\)', tok):
            t = sm.group(1)
            t = re.sub(rb'\\([nrtbf()\\])', lambda x: {b'n': b' ', b'r': b' ', b't': b' ', b'b': b'', b'f': b''}.get(x.group(1), x.group(1)), t)
            buf.append(t.decode('latin-1'))
    if buf:
        lines.append(''.join(buf))
txt = '\n'.join(lines)
open(out, 'w', encoding='utf-8').write(txt)
print('chars', len(txt))
if pat:
    for i, l in enumerate(lines):
        if re.search(pat, l, re.I):
            print(i, '|', ' || '.join(lines[i:i + 4])[:400])
