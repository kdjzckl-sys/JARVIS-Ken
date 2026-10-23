import csv, json, glob, re, sys

STOP = {"llc", "inc", "lp", "l", "p", "corp", "corporation", "co", "company", "the", "group",
        "securities", "capital", "partners", "financial", "services", "management", "advisors",
        "llp", "ltd", "and", "of", "investments", "investment", "markets"}


def stem(n):
    n = re.sub(r"[^a-z0-9 ]", " ", n.lower())
    return " ".join(t for t in n.split() if t not in STOP)


names = set()
for f in glob.glob("JARVIS/wiki/raw/agents/bmw/*.csv"):
    try:
        for r in csv.DictReader(open(f, encoding="utf-8-sig", errors="ignore")):
            c = (r.get("company") or "").strip()
            if c:
                names.add(c)
    except Exception:
        pass
try:
    d = json.load(open("areas/auctus/lambo/deals.json", encoding="utf-8-sig"))
    items = d if isinstance(d, list) else d.get("deals", list(d.values()))
    for x in items:
        if isinstance(x, dict):
            c = (x.get("company") or x.get("name") or "").strip()
            if c:
                names.add(c)
except Exception as e:
    print("deals err", e, file=sys.stderr)

stems = {}
for n in names:
    stems.setdefault(stem(n), []).append(n)

if len(sys.argv) > 1:
    for q in sys.argv[1:]:
        s = stem(q)
        hits = [n for n in names if n.lower() == q.lower()] + stems.get(s, [])
        print(f"{q!r} stem={s!r} -> " + ("DUP: " + "; ".join(sorted(set(hits))) if hits else "net-new"))
else:
    print(len(names), "names")
    with open("runtime/bmw-nightly/corpus-names.txt", "w", encoding="utf-8") as fh:
        for n in sorted(names):
            fh.write(n + chr(10))
