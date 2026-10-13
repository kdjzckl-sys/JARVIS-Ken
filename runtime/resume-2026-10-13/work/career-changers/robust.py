"""Robustness checks on niche_results.json using the lab's own evaluate(). Read-only; prints only."""
import json, os, sys, importlib.util, statistics as st
sys.stdout.reconfigure(encoding="utf-8")
W = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.abspath(os.path.join(W, "..", "..", "..", "..", "os", "altego", "startup-reels-lab", "analyze.py"))
spec = importlib.util.spec_from_file_location("lab_analyze", LAB); A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
R = json.load(open(os.path.join(W, "niche_results.json"), encoding="utf-8"))["rows"]
accts = sorted({r["account"] for r in R})

def ev(rows, f, v, sign, metric="ratio"):
    e = A.evaluate(rows, f, v, sign, metric); eff = e.get("effect") or {}
    return e["n"], e["n_accounts"], eff, e.get("P"), e["status"]

def show(label, rows, f, v, sign, metric="ratio"):
    n, na, eff, P, s = ev(rows, f, v, sign, metric)
    if metric == "ratio":
        print(f"  {label:34} n={n:3} ({na}) {eff.get('cell_median_ratio')}x vs {eff.get('rest_median_ratio')}x brk {eff.get('cell_breakout')} vs {eff.get('rest_breakout')} P={P} {s}")
    else:
        print(f"  {label:34} n={n:3} ({na}) {eff} P={P} {s}")

for name, f, v, sign, metric in [("H01 identity", "hook_type", "identity", +1, "ratio"), ("H19 secret", "hook_type", "secret", +1, "ratio"),
                                 ("H18 contrarian", "hook_type", "contrarian", -1, "ratio"), ("H02 pov", "hook_type", "pov", +1, "ratio"),
                                 ("H12 on camera", "founder_on_camera", True, -1, "ratio"), ("N01 money", "angle", "money", +1, "ratio"),
                                 ("S02 on-cam share", "founder_on_camera", True, -1, "share_rate"), ("S03 secret share", "hook_type", "secret", +1, "share_rate"),
                                 ("S04 contrarian share", "hook_type", "contrarian", +1, "share_rate")]:
    print(f"\n== {name}: leave one account out")
    show("ALL", R, f, v, sign, metric)
    for a in accts:
        show(f"minus {a}", [r for r in R if r["account"] != a], f, v, sign, metric)

# identity sensitivity: fold voice-of-viewer quotes into identity
R2 = [dict(r, hook_type=("identity" if "voice=1" in (r.get("notes") or "") else r["hook_type"])) for r in R]
print("\n== H01 sensitivity: identity + voice-of-viewer quotes")
show("identity+voice", R2, "hook_type", "identity", +1)
R3 = [dict(r, hook_type=("identity" if "voice=1" in (r.get("notes") or "") else r["hook_type"])) for r in R if "voice=1" in (r.get("notes") or "")]
print("  voice-only rows:", len(R3), "median", A.med([r["ratio"] for r in R3]))

# right tail: share of each hook type at >=10x own median, and the top 12 posts overall
print("\n== right tail (>=10x own median)")
by = {}
for r in R: by.setdefault(r["hook_type"], []).append(r)
for k, rs in sorted(by.items(), key=lambda kv: -len(kv[1])):
    print(f"  {k:14} n={len(rs):3} >=10x: {sum(x['ratio'] >= 10 for x in rs):2}  max={max(x['ratio'] for x in rs):.1f}x")
print("\n== top 15 posts by ratio")
for r in sorted(R, key=lambda r: -r["ratio"])[:15]:
    sr = r.get("share_rate"); lr = r.get("like_rate")
    print(f"  {r['ratio']:7.1f}x {r['account']:22} {r['hook_type']:10} {r.get('angle') or '-':8} {r['format']:16} v={r['views']} lr={lr if lr is None else round(lr*100,1)}% sr={sr if sr is None else round(sr*100,2)}% | {r['hook_text'][:70]}")
# series / group tags
print("\n== tags")
for tag in ("series=1", "group=1", "insider=1", "voice=1", "stage=1"):
    t = [r for r in R if tag in (r.get("notes") or "")]
    if t:
        same = [r for r in R if r["account"] in {x["account"] for x in t} and tag not in (r.get("notes") or "")]
        print(f"  {tag:10} n={len(t):3} median={A.med([r['ratio'] for r in t]):.2f}x brk={A.sh(t):.0%} | same accounts without tag n={len(same)} median={A.med([r['ratio'] for r in same]):.2f}x brk={A.sh(same):.0%}")
