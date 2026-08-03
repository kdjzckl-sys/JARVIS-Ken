#!/usr/bin/env python3
"""
Phase 0 scorer.

Reads answer_key.json + every responses/*.json a judge sent back, and reports
identification accuracy per comparison with Wilson confidence intervals,
scored against the thresholds fixed BEFORE the data existed.

  A vs B  -> is the spoken-corpus voiceprint indistinguishable from Kenneth?
  A vs C  -> same question for the written-only baseline (what competitors have)
  B - C   -> the moat. This is the number that decides whether there's a company.

Usage:  python score.py
"""
import json, math, sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).parent

# Fixed in the plan before any data was collected. Do not edit after seeing results.
PASS_MAX, KILL_MIN = 0.60, 0.75
MOAT_MIN, NOISE_MAX = 0.08, 0.05


def wilson(k, n, z=1.96):
    if n == 0:
        return 0.0, 0.0
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    m = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - m), min(1.0, c + m)


def main():
    kf = ROOT / "answer_key.json"
    if not kf.exists():
        sys.exit("answer_key.json not found — run build_survey.py first")
    key = {r["id"]: r for r in json.loads(kf.read_text(encoding="utf-8"))["key"]}

    rdir = ROOT / "responses"
    files = sorted(rdir.glob("*.json")) if rdir.is_dir() else []
    if not files:
        sys.exit(f"no responses in {rdir}/ — save each judge's paste as responses/<name>.json")

    by_cmp = defaultdict(lambda: [0, 0])       # comparison -> [correct, total]
    by_judge = defaultdict(lambda: defaultdict(lambda: [0, 0]))
    by_item = defaultdict(lambda: [0, 0])

    for f in files:
        judge = f.stem
        try:
            answers = json.loads(f.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            print(f"  !! {f.name} is not valid JSON — skipped")
            continue
        for a in answers:
            k = key.get(a.get("id"))
            if not k:
                continue
            ok = int(a.get("choice") == k["correct"])
            for acc in (by_cmp[k["comparison"]], by_judge[judge][k["comparison"]], by_item[a["id"]]):
                acc[0] += ok
                acc[1] += 1

    print(f"\n  {len(files)} judges | {sum(v[1] for v in by_cmp.values())} judgments\n")
    print("  " + "-" * 62)
    print(f"  {'comparison':<12}{'accuracy':>10}{'95% CI':>18}{'n':>7}   verdict")
    print("  " + "-" * 62)

    acc = {}
    for cmp_ in ("A_vs_B", "A_vs_C"):
        c, n = by_cmp.get(cmp_, [0, 0])
        if not n:
            continue
        p = c / n
        acc[cmp_] = p
        lo, hi = wilson(c, n)
        if cmp_ == "A_vs_B":
            v = "PASS" if p <= PASS_MAX else ("KILL" if p > KILL_MIN else "ITERATE")
        else:
            v = "(baseline)"
        print(f"  {cmp_:<12}{p*100:9.1f}%{f'[{lo*100:.0f}–{hi*100:.0f}%]':>18}{n:>7}   {v}")
    print("  " + "-" * 62)

    if len(acc) == 2:
        gap = acc["A_vs_C"] - acc["A_vs_B"]
        print(f"\n  MOAT — spoken beats written by {gap*100:+.1f} points")
        if gap >= MOAT_MIN:
            print("  >> THESIS CONFIRMED. Spoken capture is doing real work. Build Phase 1.")
        elif abs(gap) <= NOISE_MAX:
            print("  >> NO MOAT. Written samples were enough — a competitor bootstraps this")
            print("     from a Loom video in a week. Reposition or kill. Do NOT build hardware.")
        elif gap < 0:
            print("  >> INVERTED. The written baseline beat the spoken one. Something is wrong")
            print("     with the corpus or the extraction — debug before drawing any conclusion.")
        else:
            print(f"  >> INCONCLUSIVE ({gap*100:.1f}pp sits between noise and the {MOAT_MIN*100:.0f}pp bar).")
            print("     Underpowered. Add judges or items before deciding anything.")

    print("\n  per-judge accuracy (a judge near 100% has found a tell — ask them what it was)")
    for j in sorted(by_judge):
        cells = "  ".join(f"{c}:{v[0]/v[1]*100:5.1f}%" for c, v in sorted(by_judge[j].items()) if v[1])
        print(f"    {j:<18}{cells}")

    dead = [(i, v[0] / v[1]) for i, v in by_item.items() if v[1] >= 3 and v[0] / v[1] >= 0.9]
    if dead:
        print(f"\n  {len(dead)} items identified by >=90% of judges — read these first,")
        print("  they contain the tells worth fixing:")
        for i, p in sorted(dead, key=lambda x: -x[1])[:8]:
            print(f"    {p*100:5.0f}%  {i}")


if __name__ == "__main__":
    main()
