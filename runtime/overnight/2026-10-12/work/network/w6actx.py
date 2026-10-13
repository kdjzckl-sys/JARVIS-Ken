"""Usage: python -I w6actx.py FILE PATTERN [BEFORE] [AFTER] [MAXHITS]
Strips scripts/styles/tags (keeps mailto targets and data-email values inline), prints text context around regex PATTERN."""
import html
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
f, pat = sys.argv[1], sys.argv[2]
b = int(sys.argv[3]) if len(sys.argv) > 3 else 600
a = int(sys.argv[4]) if len(sys.argv) > 4 else 900
mx = int(sys.argv[5]) if len(sys.argv) > 5 else 3
s = open(f, encoding="utf-8", errors="replace").read()
s = re.sub(r"(?is)<(script|style)[^>]*>.*?</(script|style)>", " ", s)
s = re.sub(r'(?i)href="mailto:([^"?]+)[^"]*"', lambda m: '> [MAIL:' + m.group(1) + '] <x', s)
s = re.sub(r'(?i)data-(cf)?email="([^"]+)"', lambda m: '> [DATA-EMAIL:' + m.group(2) + '] <x', s)
t = re.sub(r"<[^>]+>", " ", s)
t = re.sub(r"\s+", " ", html.unescape(t))
n = 0
last = -10**9
for m in re.finditer(pat, t, flags=re.I):
    if m.start() - last < a:
        continue
    last = m.start()
    print(">>", t[max(0, m.start() - b):m.start() + a])
    print("----")
    n += 1
    if n >= mx:
        break
print("hits:", len(re.findall(pat, t, flags=re.I)))
