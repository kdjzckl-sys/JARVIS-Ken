import re, sys

BS = chr(92)
post = open(
    "C:/Users/lionelke/Downloads/JARVIS/areas/content/auctus/drafts/post.md", encoding="utf-8"
).read()
cfr = open("C:/Users/lionelke/Downloads/JARVIS/runtime/w20.txt", encoding="utf-8").read()
usc = open("C:/Users/lionelke/Downloads/JARVIS/runtime/usc2104.txt", encoding="utf-8").read()


def norm(s):
    for a, b in [
        (chr(8220), '"'),
        (chr(8221), '"'),
        (chr(8216), "'"),
        (chr(8217), "'"),
        (chr(8212), "--"),
        (chr(8211), "-"),
        (chr(160), " "),
    ]:
        s = s.replace(a, b)
    return re.sub(r"[ " + chr(9) + chr(10) + chr(13) + "]+", " ", s).strip()


npost, ncfr, nusc = norm(post), norm(cfr), norm(usc)

quotes = re.findall(r'"([^"]{25,})"', npost)
print("quoted spans found:", len(quotes))
ok = True
for q in quotes:
    where = []
    if q in ncfr:
        where.append("20CFR639")
    if q in nusc:
        where.append("29USC2104")
    status = "OK " + "+".join(where) if where else "*** NOT FOUND ***"
    if not where:
        ok = False
    print(f"[{status}] {q[:95]}")

# dash scan
for cp, name in [(8212, "em dash U+2014"), (8211, "en dash U+2013")]:
    n = post.count(chr(cp))
    print(f"{name}: {n}")
    if n:
        ok = False

body = post.split("---", 2)[-1]
print("body words:", len(body.split()))
print("RESULT:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
