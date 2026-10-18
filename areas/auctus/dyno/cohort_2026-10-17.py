"""Next-week cohort cut (Mon 10-19 to Thu 10-22) from the 2026-10-17 dyno pass.

Reads areas/auctus/dyno/2026-10-17-cohort.json (route_2026-10-17.py output).
Tri-State (NJ/NY/CT) only, verified only, ordered non-RE first then bmw score.
HOLD: hedge-fund / S&T broker-dealer segment (OUTCRY collision: those desks are
Kenneth's S&T recruiting targets; an Auctus cold pitch to them needs OUTCRY's
clearance first). Deterministic, Class C. Writes the cohort file; sends nothing.
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
D = json.load((HERE / "2026-10-17-cohort.json").open(encoding="utf-8"))
rows = D["rows"]
HOLD = {"hedge-fund"}

win = rows
icp = [r for r in win if r["checks"]["icp"] == "pass"]
tri = [r for r in icp if r["tier"] == "primary"]


def touched(r, ch):
    return bool(r["prior"].get(ch)) or (ch == "cruise" and r["prior"]["drafted_log"] > 0 and r["stage"] == "contacted")


def rate(n, d):
    return f"{n}/{d} ({100 * n / d:.1f}%)" if d else f"{n}/0"


stats = {
    "window": len(win),
    "icp_pass": rate(len(icp), len(win)),
    "tristate_icp_pass": len(tri),
    "email_pass_of_tristate_icp": rate(sum(r["checks"]["email"] == "pass" for r in tri), len(tri)),
    "email_pass_of_those_with_any_email": rate(sum(r["checks"]["email"] == "pass" for r in tri),
                                                sum(r["email"]["verdict"] != "absent" for r in tri)),
    "email_verdicts_tristate": dict(Counter(r["email"]["verdict"] for r in tri)),
    "social_pass_of_tristate_icp": rate(sum(r["checks"]["social"] == "pass" for r in tri), len(tri)),
    "social_pass_of_those_with_linkedin": rate(sum(r["social"]["linkedin"].startswith("OK") for r in tri),
                                                sum(r["social"]["linkedin"] != "absent" for r in tri)),
    "referral_pass_of_tristate_icp": rate(sum(r["referral"].startswith("OK") for r in tri), len(tri)),
    "phone_local_of_tristate_icp": rate(sum(r["phone"] == "local-ok" for r in tri), len(tri)),
    "consent_on_file": sum(1 for r in win if r["consent"]),
    "compliance_fail_window": sum(1 for r in win if r["checks"]["compliance"] == "fail"),
    "tristate_verified": sum(r["verified"] for r in tri),
}

cohort = {c: {"fresh": [], "touched": []} for c in ("cruise", "apex", "paddock")}
held = []
seg_table = Counter()
for r in sorted(tri, key=lambda r: (r["segment"] == "real-estate", -(r["score"] or 0))):
    if not r["verified"]:
        continue
    if r["segment"] in HOLD:
        held.append(r["id"])
        continue
    for c in r["channels"]:
        bucket = "touched" if touched(r, c) else "fresh"
        cohort[c][bucket].append({"id": r["id"], "title": r["title"], "dm": r["dm"], "segment": r["segment"],
                                  "state": r["state"], "stage": r["stage"], "score": r["score"],
                                  "email": r["email"]["addr"] if c == "cruise" else None,
                                  "email_prov": r["email"]["prov"] if c == "cruise" else None})
        seg_table[(r["segment"], c, bucket)] += 1

unique_fresh = {x["id"] for c in cohort for x in cohort[c]["fresh"]}
unique_any = {x["id"] for c in cohort for b in ("fresh", "touched") for x in cohort[c][b]}
nonre_fresh = {x["id"] for c in cohort for x in cohort[c]["fresh"] if x["segment"] != "real-estate"}

out = {"generated_from": "areas/auctus/dyno/2026-10-17-cohort.json", "stats": stats,
       "held_outcry_collision": held,
       "counts": {c: {b: len(cohort[c][b]) for b in cohort[c]} for c in cohort},
       "unique_leads_fresh": len(unique_fresh), "unique_leads_any": len(unique_any),
       "unique_nonre_fresh": len(nonre_fresh),
       "segment_channel": {f"{s}|{c}|{b}": n for (s, c, b), n in sorted(seg_table.items())},
       "cohort": cohort}
(HERE / "2026-10-17-cohort-next-week.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
print(json.dumps({k: out[k] for k in ("stats", "counts", "unique_leads_fresh", "unique_leads_any",
                                      "unique_nonre_fresh")}, indent=1))
print("held", len(held))
for k, v in sorted(seg_table.items()):
    print(" ", k, v)
print("--- top fresh non-RE cruise")
for x in [x for x in cohort["cruise"]["fresh"] if x["segment"] != "real-estate"][:12]:
    print("  ", x["id"], x["segment"], x["state"], x["email"], "|", (x["email_prov"] or "")[:60])
print("--- top fresh non-RE apex")
for x in [x for x in cohort["apex"]["fresh"] if x["segment"] != "real-estate"][:15]:
    print("  ", x["id"], x["segment"], x["state"], x["stage"], x["score"])
