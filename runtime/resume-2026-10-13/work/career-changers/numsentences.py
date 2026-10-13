"""Print sentences containing numbers + keywords from a saved HTML page. usage: python -I numsentences.py file.html kw1|kw2"""
import re, html, sys
sys.stdout.reconfigure(encoding="utf-8")
t = open(sys.argv[1], encoding="utf-8", errors="replace").read()
kw = sys.argv[2] if len(sys.argv) > 2 else "."
m = re.search(r'datePublished"\s*:\s*"([^"]+)', t)
print("datePublished", m.group(1) if m else None)
body = re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S)
txt = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", body)))
for s in re.split(r"(?<=[.!?])\s+", txt):
    if re.search(kw, s, re.I) and re.search(r"\d", s) and len(s) < 450:
        print("-", s.strip())
