import sys, re

path = sys.argv[1]
pat = sys.argv[2]
width = int(sys.argv[3]) if len(sys.argv) > 3 else 1500
maxhits = int(sys.argv[4]) if len(sys.argv) > 4 else 6

t = open(path, encoding="utf-8", errors="ignore").read()
t = re.sub(r"[ \t]+", " ", t)
n = 0
last = -10**9
for m in re.finditer(pat, t, flags=re.I):
    if m.start() - last < width:
        continue
    last = m.start()
    s = max(0, m.start() - width // 3)
    print("=== hit at", m.start())
    print(t[s:m.start() + width])
    n += 1
    if n >= maxhits:
        break
print("TOTAL hits:", len(re.findall(pat, t, flags=re.I)))
