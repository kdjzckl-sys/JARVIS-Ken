"""html -> text. usage: py -3 -I h2t.py <file> [grep-regex] [context-chars]"""
import html
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
BS = chr(92)
NL = chr(10)

path = sys.argv[1]
pat = sys.argv[2] if len(sys.argv) > 2 else None
ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 300

t = open(path, encoding="utf-8", errors="ignore").read()
t = re.sub(r"<script.*?</script>|<style.*?</style>|<noscript.*?</noscript>", " ", t, flags=re.S | re.I)
t = re.sub(r"<[^>]+>", NL, t)
t = html.unescape(t)
lines = [ln.strip() for ln in t.split(NL)]
s = NL.join(ln for ln in lines if ln)

if not pat:
    print(s[:6000])
else:
    for m in re.finditer(pat, s, flags=re.I):
        a = max(0, m.start() - ctx)
        print("..." + s[a:m.end() + ctx].replace(NL, " | ") + "...")
        print("-----")
