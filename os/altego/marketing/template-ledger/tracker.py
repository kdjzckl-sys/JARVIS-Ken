"""Per-template reel ledger for decisions/2026-10-26-reels-autopost-after-proven-template.md.

Class C: no model, no network. Reads:
  templates.json   via tag -> template (set BEFORE a post goes up)
  insights.jsonl   one row per Insights read, typed by hand from Instagram Insights
                   (the IG connector has no token):
                   {"via":"altdotego-ep1","posted":"YYYY-MM-DD","read_at":"YYYY-MM-DD",
                    "reach":0,"plays":0,"saves":0,"shares":0,"likes":0,"comments":0,
                    "source":"ig-insights"}
  areas/content/altego/performance.jsonl   only to flag posts registered there but missing a read

Rules, as written in the decision:
  1. >= 3 posts on the template, on that account
  2. each beat the account's median reach over its last 10 posts (all posts if < 10)
     -> measured as of this read; a post must be strictly above the median
  3. the template has the highest (saves+shares) per 1,000 reached of any template tried there
  4. Kenneth names it (never computed here: ELIGIBLE is the most this prints)
Only reads at >= 7 days old count (younger = IMMATURE, shown but not counted).
The latest mature read per post wins. The 'kenneth' account is tracked but out of the
decision's scope: it can never be ELIGIBLE.

Usage: py os/altego/marketing/template-ledger/tracker.py [--json]
"""
import json
import statistics
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
MATURE_DAYS = 7
IN_SCOPE = {"altdotego"}


def load_jsonl(p):
    rows = []
    if not p.exists():
        return rows
    for i, line in enumerate(p.read_text(encoding="utf-8-sig").splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError as e:
            sys.exit(f"{p.name} line {i}: bad JSON ({e})")
    return rows


def days(a, b):
    return (date.fromisoformat(b) - date.fromisoformat(a)).days


def main():
    cfg = json.loads((HERE / "templates.json").read_text(encoding="utf-8"))
    tmap = cfg["posts"]
    reads = load_jsonl(HERE / "insights.jsonl")
    registered = load_jsonl(ROOT / "areas/content/altego/performance.jsonl")

    best = {}  # via -> latest mature read
    immature = {}
    for r in reads:
        v = r.get("via")
        if v not in tmap:
            sys.exit(f"insights.jsonl: via '{v}' has no template in templates.json; add it first")
        age = days(r["posted"], r["read_at"])
        bucket = best if age >= MATURE_DAYS else immature
        if v not in bucket or r["read_at"] > bucket[v]["read_at"]:
            bucket[v] = {**r, "age": age}
    for v in best:
        immature.pop(v, None)

    out = {"accounts": {}, "missing_reads": [], "immature": sorted(immature)}
    reg_vias = {r.get("via") for r in registered if r.get("via")}
    out["missing_reads"] = sorted(v for v in reg_vias if v not in best and v not in immature)

    accounts = sorted({t.split(":")[0] for t in tmap.values()})
    for acct in accounts:
        posts = sorted((r for v, r in best.items() if tmap[v].startswith(acct + ":")),
                       key=lambda r: r["posted"])
        if not posts:
            out["accounts"][acct] = {"posts": 0, "median_reach": None, "templates": {}}
            continue
        last10 = [p["reach"] for p in posts[-10:]]
        med = statistics.median(last10)
        tpl = {}
        for p in posts:
            t = tmap[p["via"]]
            d = tpl.setdefault(t, {"n": 0, "beat": 0, "reach": 0, "ss": 0, "vias": []})
            d["n"] += 1
            d["beat"] += 1 if p["reach"] > med else 0
            d["reach"] += p["reach"]
            d["ss"] += p.get("saves", 0) + p.get("shares", 0)
            d["vias"].append(p["via"])
        for d in tpl.values():
            d["ss_per_1k"] = round(1000 * d["ss"] / d["reach"], 2) if d["reach"] else 0.0
        top = max(tpl, key=lambda t: tpl[t]["ss_per_1k"])
        for t, d in tpl.items():
            checks = [d["n"] >= 3, d["beat"] == d["n"], t == top]
            if acct not in IN_SCOPE:
                d["status"] = "OUT OF SCOPE (Kenneth's own account)"
            elif all(checks):
                d["status"] = "ELIGIBLE (needs Kenneth to name it)"
            else:
                why = []
                if not checks[0]:
                    why.append(f"{d['n']}/3 posts")
                if not checks[1]:
                    why.append(f"{d['beat']}/{d['n']} beat median")
                if not checks[2]:
                    why.append(f"not top ss/1k ({top} leads)")
                d["status"] = "not yet: " + ", ".join(why)
        out["accounts"][acct] = {"posts": len(posts), "median_reach": med, "templates": tpl}

    if "--json" in sys.argv:
        print(json.dumps(out, indent=2))
        return
    print(f"template ledger  (mature = read >= {MATURE_DAYS}d after posting)")
    for acct, a in out["accounts"].items():
        print(f"\n@{acct}: {a['posts']} mature posts, median reach (last 10) = {a['median_reach']}")
        for t, d in sorted(a["templates"].items()):
            print(f"  {t:<22} n={d['n']}  beat={d['beat']}  saves+shares/1k={d['ss_per_1k']:<6}  {d['status']}")
    if out["immature"]:
        print("\nimmature (under 7d, not counted):", ", ".join(out["immature"]))
    if out["missing_reads"]:
        print("registered in performance.jsonl but no Insights read yet:", ", ".join(out["missing_reads"]))


if __name__ == "__main__":
    main()
