import re, html

post = open("areas/content/auctus/drafts/post.md", encoding="utf-8").read()


def srctext(path):
    t = open(path, encoding="utf-8").read()
    t = re.sub(r"<[^>]+>", "", t)
    t = html.unescape(t)
    # normalize curly quotes and whitespace
    for a, b in [("\u201c", '"'), ("\u201d", '"'), ("\u2018", "'"), ("\u2019", "'"),
                 ("\ufffd", ""), ("\u00a7", "")]:
        t = t.replace(a, b)
    return re.sub(r"\s+", " ", t)


T = "C:/Users/lionelke/AppData/Local/Temp/"
src = " ".join(srctext(T + f) for f in
               ["e1121.xml", "e1122.xml", "e1124.xml", "e1125.xml"])

quotes = re.findall(r'"([^"]{25,})"', post)
print("quoted passages found in post:", len(quotes))
bad = 0
for q in quotes:
    n = re.sub(r"\s+", " ", q).strip()
    n = n.replace("'", '"')
    if " sentence with the " in n:
        continue
    # drop ellipsis-joined fragments: verify each side separately
    parts = [p.strip() for p in n.split("...") if len(p.strip()) > 20]
    for p in parts:
        probe = p.rstrip(".,;:")
        if probe in src:
            print("  OK   :", probe[:70])
        else:
            bad += 1
            print("  FAIL :", probe[:110])
print("")
print("unverified quote fragments:", bad)

print("")
print("--- arithmetic ---")
print("24 x 55 =", 24 * 55, "(claim 1320 exactly at line)")
print("25 x 55 =", 25 * 55, "(claim 1375 over)")
print("2000 - 1320 =", 2000 - 1320, "(claim 680 over)")
print("30000 + 1100 =", 30000 + 1100, "(claim 31100)")
print("31100 / 1320 = %.2f" % (31100 / 1320), "(claim more than 23x)")
print("1000 + 500 =", 1000 + 500, "(claim 1500 counted, over 1320)")
print("10 x 50 =", 10 * 50, "(claim 500 gal uncounted; counted stays 1000)")
print("2 x 25000 =", 2 * 25000, "(claim 50000 above 42000 buried test)")
