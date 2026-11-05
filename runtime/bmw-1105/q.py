import csv, json, glob, re, os
ROOT = "C:/Users/lionelke/Downloads/JARVIS"
STOP = {"llc", "inc", "lp", "l", "p", "corp", "corporation", "co", "company", "the", "group", "securities",
        "capital", "partners", "financial", "services", "management", "advisors", "advisers", "llp", "ltd",
        "and", "of", "investments", "investment", "markets", "pe"}


def stem(n):
    n = re.sub(r"[^a-z0-9 ]", " ", n.lower())
    return " ".join(t for t in n.split() if t not in STOP)


names = set()
for f in glob.glob(ROOT + "/JARVIS/wiki/raw/agents/bmw/*.csv"):
    try:
        for r in csv.DictReader(open(f, encoding="utf-8-sig", errors="ignore")):
            c = (r.get("company") or "").strip()
            if c:
                names.add(c)
    except Exception:
        pass
d = json.load(open(ROOT + "/areas/auctus/lambo/deals.json", encoding="utf-8-sig"))
items = d if isinstance(d, list) else d.get("deals", list(d.values()))
for x in items:
    if isinstance(x, dict):
        for k in ("company", "title", "name"):
            c = (x.get(k) or "").strip() if isinstance(x.get(k), str) else ""
            if c:
                names.add(c)
stems = {stem(n) for n in names if stem(n)}
low = {n.lower() for n in names}
prior = ""
for f in glob.glob(ROOT + "/JARVIS/wiki/raw/agents/bmw/*ib-pe*"):
    prior += open(f, encoding="utf-8", errors="ignore").read().lower()


def dup(n):
    s = stem(n)
    return n.lower() in low or (s and s in stems) or (s and len(s) > 3 and s in prior)


pe = list(csv.DictReader(open(ROOT + "/runtime/bmw-1029/pe-queue.tsv", encoding="utf-8-sig"), delimiter="\t"))
BAD = re.compile(r"credit|secondar|real estate|realty|opportunit|lending|debt|mezz|royalt|infrastructure|venture", re.I)
keep = [r for r in pe if not dup(r["name"]) and not dup(r["legal"]) and not BAD.search(r["name"])]
bd = [l.rstrip("\n").split("\t") for l in open(ROOT + "/runtime/bmw-1029/bd-queue.tsv", encoding="utf-8") if l.strip()]
bdk = [p for p in bd if not any(dup(x) for x in p[1:4] if len(x) > 4)]
print("corpus names", len(names), "| PE in", len(pe), "kept", len(keep), "| BD in", len(bd), "kept", len(bdk))
h = (len(keep) + 1) // 2
for i, sl in enumerate([keep[:h], keep[h:]], 1):
    with open(ROOT + "/runtime/bmw-1105/w%d-pe.tsv" % i, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(pe[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(sl)
with open(ROOT + "/runtime/bmw-1105/w2-bd.tsv", "w", encoding="utf-8") as fh:
    for p in bdk:
        fh.write("\t".join(p) + "\n")
for i, r in enumerate(keep):
    print(" PE", "w1" if i < h else "w2", r["state"], r["emp"], r["name"], "|", r["phone"], "| crd", r["crd"])
for p in bdk:
    print(" BD", " | ".join(p[:7]))
