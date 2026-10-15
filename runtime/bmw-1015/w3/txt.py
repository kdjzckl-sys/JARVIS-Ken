"""Usage: python txt.py <file> [maxchars] [grep]
Strip HTML (or JSON-wrapped HTML) to pipe-separated text lines."""
import sys, re, json, html as H
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
p = sys.argv[1]
mx = int(sys.argv[2]) if len(sys.argv) > 2 else 8000
pat = sys.argv[3] if len(sys.argv) > 3 else None
s = open(p, encoding='utf-8', errors='replace').read()
try:
    j = json.loads(s)
    if isinstance(j, dict):
        d = j.get('data', j)
        s = d if isinstance(d, str) else json.dumps(d)
        if isinstance(d, dict):
            s = ' '.join(str(v) for v in d.values())
except Exception:
    pass
s = re.sub(r'(?is)<(script|style|noscript)[^>]*>.*?</\1>', ' ', s)
s = re.sub(r'<[^>]+>', '\n', s)
s = H.unescape(s)
lines = [l.strip() for l in s.split('\n')]
lines = [l for l in lines if l]
if pat:
    rx = re.compile(pat, re.I)
    out = []
    for i, l in enumerate(lines):
        if rx.search(l):
            out.append(' | '.join(lines[max(0, i - 2):i + 3]))
    print('\n'.join(out)[:mx])
else:
    print(' | '.join(lines)[:mx])
