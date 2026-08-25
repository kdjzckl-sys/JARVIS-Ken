import sys, re, zlib

def get_objects(data):
    objs = {}
    for m in re.finditer(rb'(\d+)\s+(\d+)\s+obj(.*?)endobj', data, re.S):
        objs[int(m.group(1))] = m.group(3)
    return objs

def stream_of(body):
    m = re.search(rb'stream\r?\n(.*?)\r?\nendstream', body, re.S)
    if not m:
        m = re.search(rb'stream\r?\n(.*)endstream', body, re.S)
    if not m:
        return None
    raw = m.group(1)
    if b'FlateDecode' in body:
        try:
            return zlib.decompress(raw)
        except Exception:
            try:
                return zlib.decompressobj().decompress(raw)
            except Exception:
                return None
    return raw

def parse_cmap(txt):
    cmap = {}
    for blk in re.findall(rb'beginbfchar(.*?)endbfchar', txt, re.S):
        for a, b in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', blk):
            src = int(a, 16)
            try:
                dst = bytes.fromhex(b.decode()).decode('utf-16-be', 'ignore')
            except Exception:
                dst = ''
            cmap[src] = dst
    for blk in re.findall(rb'beginbfrange(.*?)endbfrange', txt, re.S):
        for m in re.finditer(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', blk):
            lo = int(m.group(1), 16); hi = int(m.group(2), 16); st = int(m.group(3), 16)
            for i in range(min(hi - lo + 1, 65535)):
                try:
                    cmap[lo + i] = chr(st + i)
                except Exception:
                    pass
    return cmap

def decode_hexstr(s, cmap):
    out = []
    for i in range(0, len(s) - 1, 2):
        c = int(s[i:i + 2], 16)
        out.append(cmap.get(c, chr(c) if 32 <= c < 127 else ''))
    return ''.join(out)

ESC = {b'n': b'\n', b'r': b'\r', b't': b'\t', b'b': b'\b', b'f': b'\f'}

def unescape(b):
    out = bytearray()
    i = 0
    while i < len(b):
        ch = b[i:i + 1]
        if ch == b'\\' and i + 1 < len(b):
            nxt = b[i + 1:i + 2]
            if nxt in ESC:
                out += ESC[nxt]; i += 2; continue
            if nxt.isdigit():
                m = re.match(rb'[0-7]{1,3}', b[i + 1:i + 4])
                if m:
                    out.append(int(m.group(0), 8) & 0xff)
                    i += 1 + len(m.group(0)); continue
            out += nxt; i += 2; continue
        out += ch
        i += 1
    return out.decode('latin-1')

def extract(path):
    data = open(path, 'rb').read()
    objs = get_objects(data)
    merged = {}
    for n, body in objs.items():
        s = stream_of(body)
        if s and (b'beginbfchar' in s or b'beginbfrange' in s):
            merged.update(parse_cmap(s))
    out = []
    for n, body in objs.items():
        s = stream_of(body)
        if not s:
            continue
        if b'Tj' not in s and b'TJ' not in s:
            continue
        pat = rb'\((?:[^()\\]|\\.)*\)|<[0-9A-Fa-f\s]+>|TD|Td|T\*|ET'
        for m in re.finditer(pat, s):
            tok = m.group(0)
            if tok.startswith(b'('):
                out.append(unescape(tok[1:-1]))
            elif tok.startswith(b'<'):
                h = re.sub(rb'\s', b'', tok[1:-1]).decode()
                if len(h) % 2:
                    h += '0'
                if merged:
                    out.append(decode_hexstr(h, merged))
                else:
                    try:
                        out.append(bytes.fromhex(h).decode('latin-1'))
                    except Exception:
                        pass
            else:
                out.append('\n')
    txt = ''.join(out)
    txt = re.sub(r'\n{3,}', '\n\n', txt)
    return txt

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    print(extract(sys.argv[1]))
