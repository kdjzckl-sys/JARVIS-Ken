import re, html, sys

path = sys.argv[1]
start = int(sys.argv[2]) if len(sys.argv) > 2 else 0
end = int(sys.argv[3]) if len(sys.argv) > 3 else 8000
raw = open(path, encoding="utf-8", errors="replace").read()
txt = re.sub(r"<[^>]+>", " ", raw)
txt = html.unescape(txt)
txt = re.sub(r"[^\S\n]+", " ", txt)
txt = re.sub(r"\n[ ]*\n+", "\n", txt)
print(txt.strip()[start:end])
