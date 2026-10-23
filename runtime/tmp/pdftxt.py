import re
import sys

from pypdf import PdfReader

path = sys.argv[1]
needle = sys.argv[2] if len(sys.argv) > 2 else ""
reader = PdfReader(path)
pages = []
for n, page in enumerate(reader.pages, 1):
    pages.append((n, page.extract_text() or ""))
print("PAGES:", len(pages))
if needle:
    pat = re.compile(needle, re.I)
    for n, txt in pages:
        for m in pat.finditer(txt):
            s = max(0, m.start() - 700)
            print("=== p%d @%d ===" % (n, m.start()))
            print(re.sub(r"[ \t]+", " ", txt[s:m.end() + 1400]))
else:
    for n, txt in pages:
        print("=== page %d ===" % n)
        print(re.sub(r"[ \t]+", " ", txt))
