# Stricter dedupe than corpus.py: exact stem OR token-subset (>=2 tokens) OR same leading distinctive token.
import csv, json, glob, re, sys
STOP = {"llc","inc","lp","l","p","pc","pa","cpa","cpas","corp","corporation","co","company","the","group","llp","ltd","and","of",
        "accounting","accountants","advisory","advisors","services","associates","partners","certified","public","tax","consulting","firm","financial"}
def toks(n): return [t for t in re.sub(r"[^a-z0-9 ]"," ",n.lower()).split() if t not in STOP]
names=set()
for f in glob.glob("JARVIS/wiki/raw/agents/bmw/*.csv"):
    try:
        for r in csv.DictReader(open(f,encoding="utf-8-sig",errors="ignore")):
            c=(r.get("company") or "").strip()
            if c: names.add(c)
    except Exception: pass
d=json.load(open("areas/auctus/lambo/deals.json",encoding="utf-8-sig"))
items=d if isinstance(d,list) else d.get("deals",list(d.values()))
for x in items:
    if isinstance(x,dict):
        c=(x.get("company") or x.get("name") or "").strip()
        if c: names.add(c)
idx=[(n,toks(n)) for n in names]
for q in sys.argv[1:]:
    qt=toks(q); hits=[]
    for n,t in idx:
        if not t or not qt: continue
        if t==qt or (len(qt)>=2 and set(qt)<=set(t)) or (len(t)>=2 and set(t)<=set(qt)) or (qt[0]==t[0] and len(qt[0])>=5):
            hits.append(n)
    print(f"{q!r} -> " + ("DUP?: "+"; ".join(sorted(hits)[:6]) if hits else "net-new"))
