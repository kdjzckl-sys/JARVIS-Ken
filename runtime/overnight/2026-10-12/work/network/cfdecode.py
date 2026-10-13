"""Decode Cloudflare email-protection hex strings.

Usage:
  python -I cfdecode.py HEX [HEX ...]
  python -I cfdecode.py --file page.html   (finds all data-cfemail / email-protection# values)
"""
import re
import sys


def decode(hexstr):
    key = int(hexstr[:2], 16)
    return "".join(chr(int(hexstr[i:i + 2], 16) ^ key) for i in range(2, len(hexstr), 2))


def main(argv):
    if len(argv) >= 2 and argv[0] == "--file":
        with open(argv[1], encoding="utf-8", errors="replace") as fh:
            html = fh.read()
        found = re.findall(r'data-cfemail="([0-9a-fA-F]+)"', html)
        found += re.findall(r'email-protection#([0-9a-fA-F]+)', html)
        seen = set()
        for h in found:
            if h in seen:
                continue
            seen.add(h)
            print(h, decode(h))
        return
    for h in argv:
        print(h, decode(h))


if __name__ == "__main__":
    main(sys.argv[1:])
