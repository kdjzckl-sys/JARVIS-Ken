"""Aggregate a HMDA Data Browser loan-level CSV (one state, one year).

Cut used for the Bottleneck issue: first-lien, closed-end, non-reverse,
non-business, 1-4 unit site-built, applications with a final action 1-5
(excludes purchased loans 6 and preapproval-only rows 7/8).
Prints shares by action for purchase / refi (31+32) / both, the per-lender
spread for lenders with >= MINAPP applications, and incomplete-denial counts.
"""
import csv, sys, statistics, collections, json

path = sys.argv[1]
MINAPP = int(sys.argv[2]) if len(sys.argv) > 2 else 250

ACT = {"1": "originated", "2": "approved_not_accepted", "3": "denied",
       "4": "withdrawn", "5": "closed_incomplete"}
raw = collections.Counter()
cut = {"purchase": collections.Counter(), "refi": collections.Counter()}
lender = collections.defaultdict(collections.Counter)
den_incomplete = collections.Counter()
rows = 0
with open(path, newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        rows += 1
        a = r["action_taken"]
        raw[a] += 1
        if a not in ACT:
            continue
        if (r["lien_status"] != "1" or r["open-end_line_of_credit"] != "2"
                or r["reverse_mortgage"] != "2"
                or r["business_or_commercial_purpose"] != "2"
                or r["derived_dwelling_category"] != "Single Family (1-4 Units):Site-Built"):
            continue
        p = r["loan_purpose"]
        k = "purchase" if p == "1" else "refi" if p in ("31", "32") else None
        if not k:
            continue
        cut[k][a] += 1
        lender[r["lei"]][a] += 1
        if a == "3":
            reasons = {r.get(f"denial_reason-{i}", "") for i in range(1, 5)}
            den_incomplete[k + ("_incomplete" if "7" in reasons else "_other")] += 1

out = {"rows": rows, "raw_actions": dict(raw)}
both = cut["purchase"] + cut["refi"]
for name, c in (("purchase", cut["purchase"]), ("refi", cut["refi"]), ("both", both)):
    tot = sum(c.values())
    out[name] = {"apps": tot, **{ACT[a]: c[a] for a in ACT},
                 **{ACT[a] + "_pct": round(100 * c[a] / tot, 2) for a in ACT},
                 "dead_4_5": c["4"] + c["5"],
                 "dead_4_5_pct": round(100 * (c["4"] + c["5"]) / tot, 2),
                 "dead_2_4_5_pct": round(100 * (c["2"] + c["4"] + c["5"]) / tot, 2),
                 "not_closed_pct": round(100 * (tot - c["1"]) / tot, 2)}
out["denials_incomplete_reason"] = dict(den_incomplete)

shares = []
for lei, c in lender.items():
    tot = sum(c.values())
    if tot >= MINAPP:
        shares.append((100 * (c["4"] + c["5"]) / tot, tot, 100 * c["5"] / tot))
shares.sort()
if shares:
    s = [x[0] for x in shares]
    q = statistics.quantiles(s, n=4)
    q5 = statistics.quantiles(s, n=5)
    out["lenders"] = {"min_apps": MINAPP, "n": len(s),
                      "apps_covered": sum(x[1] for x in shares),
                      "p25": round(q[0], 1), "median": round(q[1], 1), "p75": round(q[2], 1),
                      "p20": round(q5[0], 1), "p80": round(q5[3], 1),
                      "min": round(s[0], 1), "max": round(s[-1], 1),
                      "incomplete_only_median": round(statistics.median(x[2] for x in shares), 1)}
print(json.dumps(out, indent=1))
