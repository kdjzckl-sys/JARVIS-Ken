"""Merge BLS 2025-35 projections + BLS AI exposure category, Anthropic observed exposure
(labor_market_impacts/job_exposure.csv, Mar 2026) and Microsoft AI applicability score
(working-with-ai/ai_applicability_scores.csv). Class C, no model calls."""
import sys, csv
sys.stdout.reconfigure(encoding="utf-8")
import openpyxl

xlsx, aei_csv, ms_csv, out_csv = sys.argv[1:5]
wb = openpyxl.load_workbook(xlsx, read_only=True, data_only=True)
rows = list(wb["AI Exposure Categories"].iter_rows(values_only=True))
bls = {}
for r in rows[2:]:
    if r[0] and r[12] in ("Very high", "High", "Moderate", "Low"):
        bls[r[1]] = dict(title=r[0], emp25=r[2], chg_pct=r[5], openings=r[7], wage=r[8],
                         edu=r[9], cat=r[12])

aei = {}
with open(aei_csv, encoding="utf-8") as f:
    for r in csv.DictReader(f):
        aei.setdefault(r["occ_code"], float(r["observed_exposure"]))
ms = {}
with open(ms_csv, encoding="utf-8") as f:
    for r in csv.DictReader(f):
        ms.setdefault(r["SOC Code"], float(r["ai_applicability_score"]))

joined = []
for code, b in bls.items():
    joined.append(dict(code=code, **b, aei=aei.get(code), ms=ms.get(code)))

print("BLS occs:", len(bls), "with AEI:", sum(1 for j in joined if j["aei"] is not None),
      "with MS:", sum(1 for j in joined if j["ms"] is not None))

# employment-weighted mean AEI observed exposure across matched occupations
m = [j for j in joined if j["aei"] is not None]
tot = sum(j["emp25"] for j in m)
print(f"emp-weighted mean AEI observed exposure (matched, {tot:.0f}k workers): "
      f"{sum(j['emp25']*j['aei'] for j in m)/tot:.3f}")
zero = sum(j["emp25"] for j in m if j["aei"] == 0)
print(f"share of matched employment with AEI exposure == 0: {100*zero/tot:.1f}%")

# "exposure-weighted headcount" = employment x observed exposure; a rough proxy for
# how many worker-equivalents of task coverage sit in each occupation.
for j in joined:
    j["exp_heads"] = (j["emp25"] * j["aei"]) if j["aei"] is not None else None

print()
print("=== Top 40 occupations by employment x AEI observed exposure (k worker-equivalents)")
for j in sorted([j for j in joined if j["exp_heads"]], key=lambda j: -j["exp_heads"])[:40]:
    ms_s = f"{j['ms']:.3f}" if j["ms"] is not None else "  n/a"
    print(f"{j['title'][:58]:58s} {j['code']} emp={j['emp25']:7.1f}k aei={j['aei']:.3f} "
          f"ms={ms_s} bls={j['cat']:9s} chg={j['chg_pct']:6.1f}% x={j['exp_heads']:6.1f}k "
          f"wage={j['wage']} edu={j['edu']}")

print()
print("=== Top 25 occupations by AEI observed exposure (emp >= 50k)")
for j in sorted([j for j in joined if j["aei"] is not None and j["emp25"] >= 50],
                key=lambda j: -j["aei"])[:25]:
    print(f"{j['title'][:58]:58s} emp={j['emp25']:7.1f}k aei={j['aei']:.3f} bls={j['cat']} chg={j['chg_pct']:.1f}%")

with open(out_csv, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["soc", "title", "emp2025_k", "chg_2025_35_pct", "openings_k", "median_wage",
                "entry_education", "bls_ai_exposure", "anthropic_observed_exposure",
                "msft_ai_applicability", "emp_x_aei_k"])
    for j in sorted(joined, key=lambda j: -(j["exp_heads"] or 0)):
        w.writerow([j["code"], j["title"], j["emp25"], j["chg_pct"], j["openings"], j["wage"],
                    j["edu"], j["cat"], j["aei"], j["ms"], j["exp_heads"]])
print("wrote", out_csv)
