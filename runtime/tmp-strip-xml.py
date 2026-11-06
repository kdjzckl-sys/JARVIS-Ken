import re, html, sys

src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
t = re.sub(r"<[^>]+>", " ", s)
t = html.unescape(t)
t = re.sub(r"[ \t]+", " ", t)
nl = chr(10)
t = re.sub(nl + r"{3,}", nl + nl, t)
open(dst, "w", encoding="utf-8").write(t)
print("chars:", len(t))
