"""Dedupe corpus for the 2026-10-29 IB/PE nightly: every bmw CSV company + every deals.json title/company.

Usage (run from the JARVIS root):
  python runtime/bmw-1029/corpus.py                 -> prints counts, writes corpus-names.txt
  python runtime/bmw-1029/corpus.py "Firm A" "Firm B" -> DUP / net-new per name (exact + normalized stem)
"""
import csv, json, glob, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
STOP = {"llc", "inc", "lp", "l", "p", "corp", "corporation", "co", "company", "the", "group",
        "securities", "capital", "partners", "financial", "services", "management", "advisors",
        "advisers", "advisor", "adviser", "llp", "ltd", "and", "of", "investments", "investment",
        "markets", "holdings", "equity", "private", "fund", "gp", "manager", "pe"}


def stem(n):
    n = re.sub(r"[^a-z0-9 ]", " ", n.lower().replace("&", " and "))
    return " ".join(t for t in n.split() if t not in STOP)


names = set()
for f in glob.glob(os.path.join(ROOT, "JARVIS/wiki/raw/agents/bmw/*.csv")):
    try:
        for r in csv.DictReader(open(f, encoding="utf-8-sig", errors="ignore")):
            c = (r.get("company") or "").strip()
            if c:
                names.add(c)
    except Exception:
        pass
d = json.load(open(os.path.join(ROOT, "areas/auctus/lambo/deals.json"), encoding="utf-8-sig"))
items = d if isinstance(d, list) else d.get("deals", list(d.values()))
for x in items:
    if isinstance(x, dict):
        for k in ("title", "company", "name"):
            c = (x.get(k) or "").strip() if isinstance(x.get(k), str) else ""
            if c:
                names.add(c)

stems = {}
for n in names:
    s = stem(n)
    if s:
        stems.setdefault(s, []).append(n)


def check(q):
    s = stem(q)
    hits = [n for n in names if n.lower() == q.lower()] + stems.get(s, [])
    return sorted(set(hits))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        for q in sys.argv[1:]:
            h = check(q)
            print(f"{q!r} stem={stem(q)!r} -> " + ("DUP: " + "; ".join(h) if h else "net-new"))
    else:
        print(len(names), "names")
        with open(os.path.join(HERE, "corpus-names.txt"), "w", encoding="utf-8") as fh:
            for n in sorted(names):
                fh.write(n + "\n")
