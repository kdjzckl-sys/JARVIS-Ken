import html
import re
import sys

path = sys.argv[1]
needle = sys.argv[2] if len(sys.argv) > 2 else ""
raw = open(path, encoding="utf-8", errors="replace").read()
raw = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", raw)
txt = re.sub(r"(?s)<[^>]+>", " ", raw)
txt = html.unescape(txt)
txt = re.sub(r"[ \t]+", " ", txt)
txt = re.sub(r"\n\s*\n+", "\n", txt)
if needle:
    i = txt.find(needle)
    if i < 0:
        print("NEEDLE NOT FOUND; first 3000 chars:")
        print(txt[:3000])
    else:
        print(txt[max(0, i - 300):i + 5000])
else:
    print(txt[:6000])
