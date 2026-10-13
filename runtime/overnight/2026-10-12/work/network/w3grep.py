"""Print text lines matching a regex with neighbours. Usage: python -I w3grep.py FILE REGEX [before] [after]"""
import html
import re
import sys

NL = chr(10)
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
raw = open(sys.argv[1], encoding="utf-8", errors="replace").read()
pat = sys.argv[2]
b = int(sys.argv[3]) if len(sys.argv) > 3 else 2
a = int(sys.argv[4]) if len(sys.argv) > 4 else 2
t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S | re.I)
t = html.unescape(re.sub(r"<[^>]+>", NL, t))
lines = [ln.strip() for ln in t.split(NL) if ln.strip()]
for i, ln in enumerate(lines):
    if re.search(pat, ln, re.I):
        print(i, "|", " / ".join(lines[max(0, i - b): i + a + 1])[:400])
