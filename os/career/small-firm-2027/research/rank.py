# Deterministic ranker for os/career/small-firm-2027/firms.md.
# score = R (Summer-2027 reachability for a sophomore) x D (desk fit, Kenneth's order) x P (NY/NJ proximity) x 100
import json, sys
sys.stdout.reconfigure(encoding="utf-8")

R = {  # reachability, by status class
    "live_yes": 1.00,        # live posting he is eligible for as written
    "prog_yes": 0.85,        # live sophomore pipeline/insight program, eligible (a week, not a summer seat)
    "live_unclear": 0.80,    # live, posting silent on class year
    "none_program": 0.55,    # no formal program: decision-maker door, nothing excludes a sophomore
    "expected_open": 0.50,   # program expected, prior cycle had no class gate / sophomore track
    "unknown": 0.40,         # unknown or unreachable
    "live_no": 0.30,         # live but class-of-2028 window (apply-anyway lane)
    "expected_2028": 0.25,   # program expected, prior cycle was class-of-2028 only
    "out": 0.0,
}
D = {"cash_eq": 1.00, "eq_deriv": 0.95, "delta_one": 0.90, "rates": 0.85, "commod": 0.80,
     "credit": 0.75, "fx": 0.75, "macro": 0.85, "systematic": 0.70, "crypto": 0.60, "pred": 0.60, "other": 0.50,
     "unknown": 0.50}  # added 2026-10-09: desks not itemized scores at the floor, never above a known desk
P = {"nyc": 1.00, "nj": 1.00, "ct": 0.90, "ny_office": 0.85, "chicago": 0.50, "us_other": 0.40, "non_us": 0.20}

def score(f):
    r = R[f["r"]]
    d = max(D[x] for x in f["d"])
    p = P[f["p"]]
    return round(r * d * p * 100)

if __name__ == "__main__":
    firms = json.load(open(sys.argv[1], encoding="utf-8"))
    for f in firms:
        f["score"] = score(f)
    firms.sort(key=lambda f: (-f["score"], f["firm"]))
    json.dump(firms, open(sys.argv[2], "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    for i, f in enumerate(firms, 1):
        print("%2d %3d  %-34s %s %s %s" % (i, f["score"], f["firm"], f["r"], "/".join(f["d"]), f["p"]))
