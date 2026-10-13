"""Decode Cloudflare data-cfemail values. Usage: python -I cfdecode3.py --file page.html | HEX..."""
import re
import sys


def decode(h):
    k = int(h[:2], 16)
    return "".join(chr(int(h[i:i + 2], 16) ^ k) for i in range(2, len(h), 2))


def main(argv):
    if argv and argv[0] == "--file":
        raw = open(argv[1], encoding="utf-8", errors="replace").read()
        hs = re.findall(r'data-cfemail="([0-9a-fA-F]+)"', raw) + re.findall(r"email-protection#([0-9a-fA-F]+)", raw)
        seen = set()
        for h in hs:
            if h not in seen:
                seen.add(h)
                print(h, decode(h))
    else:
        for h in argv:
            print(h, decode(h))


if __name__ == "__main__":
    main(sys.argv[1:])
