import re, html, sys

path = sys.argv[1]
start = sys.argv[2] if len(sys.argv) > 2 else None
span = int(sys.argv[3]) if len(sys.argv) > 3 else 3000

t = open(path, encoding="utf-8").read()
t = re.sub(r"<[^>]+>", "", t)
t = html.unescape(t)
t = re.sub(r"[ " + chr(9) + "]+", " ", t)
lines = [l.strip() for l in t.split("\n") if l.strip()]
out = "\n".join(lines)
if start:
    i = out.find(start)
    print(out[i:i + span] if i >= 0 else "NOT FOUND: " + start)
else:
    print(out[:span])
