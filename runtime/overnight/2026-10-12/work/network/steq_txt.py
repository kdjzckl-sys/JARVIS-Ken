import re, sys, html
# usage: steq_txt.py FILE [needle] [chars]
t = open(sys.argv[1], encoding="utf-8", errors="replace").read()
t = re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S)
t = re.sub(r'href="mailto:([^"]+)"', r">MAILTO:\1<", t)
t = re.sub(r'data-cfemail="([0-9a-fA-F]+)"', r">CFEMAIL:\1<", t)
t = html.unescape(re.sub(r"<[^>]+>", "|", t))
t = re.sub(r"\s*\|[\s|]*", "|", t)
needle = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] else None
n = int(sys.argv[3]) if len(sys.argv) > 3 else 7000
start = 0
if needle:
    i = t.find(needle)
    start = max(0, i - 300) if i >= 0 else 0
print(t[start:start + n].encode("ascii", "replace").decode())
