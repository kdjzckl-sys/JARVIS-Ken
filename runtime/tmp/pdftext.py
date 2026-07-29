import re, sys, zlib

data = open(sys.argv[1], 'rb').read()
out = []
for m in re.finditer(rb'stream\r?\n', data):
    start = m.end()
    end = data.find(b'endstream', start)
    if end == -1:
        continue
    raw = data[start:end]
    try:
        dec = zlib.decompress(raw)
    except Exception:
        try:
            dec = zlib.decompressobj().decompress(raw)
        except Exception:
            continue
    if b'BT' not in dec and b'Tj' not in dec and b'TJ' not in dec:
        continue
    txt = []
    # pull literal strings from Tj / TJ arrays
    for t in re.finditer(rb'\((?:\\.|[^\\()])*\)|\bTJ\b|\bTj\b|\bTd\b|\bTD\b|\bT\*\b|\bTm\b', dec):
        s = t.group(0)
        if s in (b'Td', b'TD', b'T*', b'Tm'):
            txt.append(b'\n')
        elif s in (b'Tj', b'TJ'):
            continue
        else:
            body = s[1:-1]
            body = body.replace(b'\\(', b'(').replace(b'\\)', b')').replace(b'\\\\', b'\\')
            body = re.sub(rb'\\[0-7]{1,3}', b'', body)
            txt.append(body)
    joined = b''.join(txt)
    out.append(joined.decode('latin-1', 'replace'))

text = '\n'.join(out)
text = re.sub(r'\n{3,}', '\n\n', text)
text = re.sub(r'[ \t]{2,}', ' ', text)
open(sys.argv[2], 'w', encoding='utf-8', errors='replace').write(text)
print('wrote', sys.argv[2], len(text))
