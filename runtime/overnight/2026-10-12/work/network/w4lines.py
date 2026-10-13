"""Print text lines of an HTML file with mailto and cf-decoded emails inlined.

Usage: python -I w4lines.py FILE KEYWORD [BEFORE] [AFTER] [NTH]
KEYWORD '-' = start of body.
"""
import html
import re
import sys


def cfdecode(h):
    k = int(h[:2], 16)
    return "".join(chr(int(h[i:i + 2], 16) ^ k) for i in range(2, len(h), 2))


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    path, kw = sys.argv[1], sys.argv[2]
    before = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    after = int(sys.argv[4]) if len(sys.argv) > 4 else 60
    nth = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    raw = open(path, encoding="utf-8", errors="replace").read()
    raw = re.sub(r"<svg.*?</svg>|<script.*?</script>|<style.*?</style>|<noscript.*?</noscript>", " ", raw, flags=re.S | re.I)
    raw = re.sub(r'data-cfemail="([0-9a-fA-F]+)"', lambda m: '>CFEMAIL[' + cfdecode(m.group(1)) + ']<x ', raw)
    raw = re.sub(r'email-protection#([0-9a-fA-F]+)"', lambda m: '">CFEMAIL[' + cfdecode(m.group(1)) + ']<x ', raw)
    raw = re.sub(r'href="mailto:([^"]+)"', lambda m: '>MAILTO[' + m.group(1) + ']<x ', raw, flags=re.I)
    raw = re.sub(r'href="(https?://[^"]+)"', lambda m: '>LINK[' + m.group(1) + ']<x ', raw) if '--links' in sys.argv else raw
    s = re.sub(r"<[^>]+>", "\n", raw)
    s = html.unescape(s)
    lines = [l.strip() for l in s.split("\n") if l.strip()]
    if kw == "-":
        idx = [0]
    else:
        idx = [k for k, l in enumerate(lines) if kw.lower() in l.lower()]
    if not idx:
        print("KEYWORD NOT FOUND")
        return
    i = idx[min(nth, len(idx) - 1)]
    print("\n".join(lines[max(0, i - before): i + after]))


if __name__ == "__main__":
    main()
