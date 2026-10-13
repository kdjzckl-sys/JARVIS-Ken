"""Merge accepted targets (st-*.json) with drafts.json -> st-final.json, ordered by priority
(high first, then tier junior-first), lowest-priority last. Targets without a draft are listed and skipped."""
import json, glob, os
W = "C:/Users/lionelke/Downloads/JARVIS/runtime/overnight/2026-10-12/work/network"
drafts = json.load(open(W + "/drafts.json", encoding="utf-8"))
dl = {k.lower(): v for k, v in drafts.items()}
acc = []
for fn in ["st-fi.json", "st-eq.json", "st-w3.json", "st-w4.json", "st-w5a.json", "st-w5b.json", "st-w6a.json", "st-w6b.json", "st-w7a.json", "st-w7b.json"]:
    p = W + "/" + fn
    if os.path.exists(p):
        for x in json.load(open(p, encoding="utf-8")):
            x["_src"] = fn
            acc.append(x)
seen, out, missing = set(), [], []
for x in acc:
    e = x["email"].lower()
    if e in seen:
        continue
    seen.add(e)
    d = dl.get(e)
    if not d:
        missing.append(x["name"] + " <" + x["email"] + "> " + x["_src"])
        continue
    y = dict(x)
    y.update(d)
    out.append(y)
PR = {"high": 0, "medium": 1, "low": 2}
TR = {"analyst": 0, "associate": 1, "vp": 2, "director": 3, "md": 4}
out.sort(key=lambda y: (PR.get(y.get("priority", "medium"), 1), TR.get(y["tier"], 5)))
json.dump(out, open(W + "/st-final.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("accepted", len(acc), "with drafts", len(out))
for m in missing:
    print("NO DRAFT:", m)
for y in out:
    print(" ", y["priority"], y["tier"], y["name"], "|", y["firm"][:40], "|", len(y["body"].split()), "words")
