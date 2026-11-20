import re, html, sys

src, dst = sys.argv[1], sys.argv[2]
x = open(src, encoding="utf-8").read()
t = re.sub(r"<[^>]+>", " ", x)
t = html.unescape(t)
t = re.sub(r"[ " + chr(9) + r"]+", " ", t)
lines = [l.strip() for l in t.split(chr(10)) if l.strip()]
out = chr(10).join(lines)
open(dst, "w", encoding="utf-8").write(out)
print(len(out))
