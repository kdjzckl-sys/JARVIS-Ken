"""Look up occupations in occupation-merge.csv and IWAs in Microsoft iwa_metrics.csv. Class C."""
import sys, csv, re
sys.stdout.reconfigure(encoding="utf-8")
merge_csv, iwa_csv, occ_keys, iwa_keys = sys.argv[1:5]
occ = list(csv.DictReader(open(merge_csv, encoding="utf-8")))
print("=== occupations")
for k in occ_keys.split(";"):
    for r in occ:
        if re.search(k, r["title"], re.I):
            print(f"{r['title'][:60]:60s} {r['soc']} emp={float(r['emp2025_k']):7.1f}k chg={r['chg_2025_35_pct']:>5}% "
                  f"bls={r['bls_ai_exposure']:9s} aei={r['anthropic_observed_exposure'][:5]:5s} ms={r['msft_ai_applicability'][:5]:5s} "
                  f"wage={r['median_wage']} edu={r['entry_education']}")
iwa = list(csv.DictReader(open(iwa_csv, encoding="utf-8")))
tot_u = sum(float(r["share_user"]) for r in iwa)
print()
print(f"=== IWAs (share sums: user={tot_u:.3f})")
ranked = sorted(iwa, key=lambda r: -float(r["share_user"]))
rank = {r["IWA"]: i + 1 for i, r in enumerate(ranked)}
for k in iwa_keys.split(";"):
    for r in iwa:
        if re.search(k, r["title"], re.I):
            print(f"rank={rank[r['IWA']]:3d} {r['title'][:70]:70s} share_user={100*float(r['share_user']):5.2f}% "
                  f"share_ai={100*float(r['share_ai']):5.2f}% compl_user={float(r['completion_user']):.2f} "
                  f"scope_user={float(r['impact_scope_user']):.2f} thumbs_up_user={float(r['feedback_positive_fraction_user']):.2f}")
print()
print("=== top 20 IWAs by user share")
for r in ranked[:20]:
    print(f"{100*float(r['share_user']):5.2f}%  ai={100*float(r['share_ai']):5.2f}%  compl={float(r['completion_user']):.2f}  {r['title']}")
