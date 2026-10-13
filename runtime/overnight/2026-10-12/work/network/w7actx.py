"""Print text around trader words with emails inline. Usage: python -I w7actx.py FILE [WIDTH]"""
import html, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
def cf(h):
    k = int(h[:2], 16); return "".join(chr(int(h[i:i+2], 16) ^ k) for i in range(2, len(h), 2))
r = open(sys.argv[1], encoding="utf-8", errors="replace").read()
w = int(sys.argv[2]) if len(sys.argv) > 2 else 300
r = re.sub(r'data-cfemail="([0-9a-fA-F]+)"', lambda m: ' CF:' + cf(m.group(1)) + ' ', r)
r = re.sub(r'email-protection#([0-9a-fA-F]+)', lambda m: ' CF:' + cf(m.group(1)) + ' ', r)
r = re.sub(r'href="mailto:([^"]+)"', lambda m: ' MAILTO:' + m.group(1) + ' ', r)
r = re.sub(r'data-email="([^"]+)"', lambda m: ' DATAEMAIL:' + m.group(1) + ' ', r)
r = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', r, flags=re.S)
t = re.sub(r'<[^>]+>', ' ', r); t = re.sub(r'\s+', ' ', html.unescape(t))
last = -10**9
for m in re.finditer(r'[Tt]rader|[Tt]rading', t):
    if m.start() - last < w: continue
    last = m.start(); print('..', t[max(0, m.start()-w):m.start()+w]); print()
