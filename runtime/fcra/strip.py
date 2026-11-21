import re, html, sys, os

BS = chr(92)

def strip(path):
    t = open(path, encoding="utf-8", errors="replace").read()
    t = re.sub(r"(?s)<script.*?</script>", " ", t)
    t = re.sub(r"(?s)<style.*?</style>", " ", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = html.unescape(t)
    for a, b in [("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"'),
                 ("—", " - "), ("–", "-"), ("§", "sec."), (" ", " ")]:
        t = t.replace(a, b)
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n[ ]*\n+", "\n", t)
    out = path[:-4] + ".txt"
    open(out, "w", encoding="utf-8").write(t)
    print(out, len(t))

for p in sys.argv[1:]:
    strip(p)
