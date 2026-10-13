"""Extract readable text + emails from a saved HTML page.

Usage: python -I html2txt.py FILE [KEYWORD] [NCHARS]
Prints all emails found (mailto, plain, Cloudflare-decoded), then text
around the first KEYWORD occurrence (or the first NCHARS chars of body text).
"""
import html
import re
import sys

NL = chr(10)


def cfdecode(h):
    k = int(h[:2], 16)
    return "".join(chr(int(h[i:i + 2], 16) ^ k) for i in range(2, len(h), 2))


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    path = sys.argv[1]
    kw = sys.argv[2] if len(sys.argv) > 2 else ""
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 2500
    raw = open(path, encoding="utf-8", errors="replace").read()
    emails = set(re.findall(r"mailto:([^\"'?>]+)", raw))
    emails |= set(re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.(?:com|net|org|edu|us)", raw))
    for h in re.findall(r'data-cfemail="([0-9a-fA-F]+)"', raw) + re.findall(r"email-protection#([0-9a-fA-F]+)", raw):
        emails.add(cfdecode(h) + "  [cf-decoded]")
    print("EMAILS:", sorted(e for e in emails if not e.endswith((".png", ".jpg"))))
    t = re.sub(r"<script.*?</script>|<style.*?</style>|<noscript.*?</noscript>", " ", raw, flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", NL, t)
    t = html.unescape(t)
    lines = [ln.strip() for ln in t.split(NL)]
    t = NL.join(ln for ln in lines if ln)
    if kw:
        i = t.find(kw)
        if i < 0:
            print("KEYWORD NOT FOUND")
            i = 0
        print(t[max(0, i - 150): i + n])
    else:
        print(t[:n])


if __name__ == "__main__":
    main()
