import sys, re, html
# usage: steq_ctx.py FILE NEEDLE BEFORE AFTER  -> raw context around needle, unescaped
t = open(sys.argv[1], encoding="utf-8", errors="replace").read()
t = t.replace('\\"', '"').replace("\\u003c", "<").replace("\\u003e", ">").replace("\\u0026", "&")
i = t.find(sys.argv[2])
b, a = int(sys.argv[3]), int(sys.argv[4])
s = t[max(0, i - b): i + a] if i >= 0 else "NOT FOUND"
s = html.unescape(re.sub(r"<[^>]+>", " ", s))
print(s.encode("ascii", "replace").decode())
