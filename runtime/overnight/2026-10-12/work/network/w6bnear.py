"""Print text + decoded emails near a name in a saved page.
Usage: python -I w6bnear.py FILE NAME [CHARS]
"""
import html
import re
import sys


def cfdecode(h):
    k = int(h[:2], 16)
    return "".join(chr(int(h[i:i + 2], 16) ^ k) for i in range(2, len(h), 2))


raw = open(sys.argv[1], encoding="utf-8", errors="replace").read()
name = sys.argv[2]
n = int(sys.argv[3]) if len(sys.argv) > 3 else 4000
for m in list(re.finditer(re.escape(name), raw))[:3]:
    seg = raw[m.start():m.start() + n]
    seg = re.sub(r'data-cfemail="([0-9a-fA-F]+)"', lambda x: " CF:" + cfdecode(x.group(1)) + " ", seg)
    seg = re.sub(r'email-protection#([0-9a-fA-F]+)', lambda x: " CF:" + cfdecode(x.group(1)) + " ", seg)
    seg = re.sub(r"<[^>]+>", " ", seg)
    seg = re.sub(r"\s+", " ", html.unescape(seg))
    print("----", seg[:1500])
