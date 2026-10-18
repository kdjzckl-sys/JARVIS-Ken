"""Corpus dedupe check: exact-name + normalized-stem. Usage: python dedupe.py "Firm A" "Firm B" ..."""
import csv, json, pathlib, re, sys
REPO = pathlib.Path(r"C:/Users/lionelke/Downloads/JARVIS")
BMW = REPO / "JARVIS/wiki/raw/agents/bmw"
STOP = {"llp","llc","pc","p","c","cpa","cpas","pllc","inc","co","company","and","the","group","associates","assoc","partners","accountants","accounting","advisors","advisory","consultants","certified","public","services","firm","ltd","ny","nj","of","tax","pa"}


def stem(n):
    t = re.sub(r"[^a-z0-9 ]", " ", n.lower().replace("&", " "))
    return " ".join(w for w in t.split() if w not in STOP)


names = {}
for f in BMW.glob("*.csv"):
    try:
        with open(f, encoding="utf-8-sig", errors="replace") as h:
            for r in csv.DictReader(h):
                c = (r.get("company") or "").strip()
                if c:
                    names.setdefault(c, f.name)
    except Exception:
        pass
try:
    d = json.load(open(REPO / "areas/auctus/lambo/deals.json", encoding="utf-8-sig"))
    items = d if isinstance(d, list) else (d.get("deals") or list(d.values()))
    for x in items:
        if isinstance(x, dict):
            c = (x.get("company") or x.get("name") or "").strip()
            if c:
                names.setdefault(c, "deals.json")
except Exception as e:
    print("deals.json read error", e)

# Settled cuts are named in prior accounting briefs, not in CSVs.
briefs = " ".join(p.read_text(encoding="utf-8", errors="replace").lower() for p in BMW.glob("*accounting*.md*"))
idx = {}
for c, src in names.items():
    idx.setdefault(stem(c), []).append((c, src))

print(f"corpus: {len(names)} company names")
for q in sys.argv[1:]:
    s = stem(q)
    hits = [("EXACT", c, src) for c, src in names.items() if c.lower() == q.lower()]
    if s and s in idx:
        hits += [("STEM", c, src) for c, src in idx[s]]
    first = s.split()[0] if s else ""
    if first and len(first) > 3:
        for k, v in idx.items():
            if k.split()[:1] == [first] and k != s:
                hits += [("FIRST-TOKEN, check by eye", c, src) for c, src in v]
    inbrief = bool(first and len(first) > 3 and (" " + first + " ") in (" " + re.sub(r"[^a-z0-9]", " ", briefs) + " "))
    tag = "DUPLICATE" if any(h[0] in ("EXACT", "STEM") for h in hits) else ("CHECK" if hits or inbrief else "CLEAR")
    note = "  (stem named in a prior accounting brief: likely a settled cut, read that brief)" if inbrief else ""
    print(f"{tag}: {q}  [stem='{s}']{note}")
    for h in hits[:6]:
        print("    ", h)
