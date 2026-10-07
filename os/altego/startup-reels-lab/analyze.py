"""Startup-reels learning layer: what predicts outsized reach. Class C, deterministic, no model.

Run: python os/altego/startup-reels-lab/analyze.py      Out: stdout + FINDINGS.md (overwritten)

Metric = OUTLIER RATIO: a video's views / the median views of ITS OWN account in the corpus.
That removes follower count and account age from the comparison (a 2x on a 3k account and a
2x on a 300k account mean the same thing: the format beat that account's normal).
Baseline: account_median_views_listed (last ~35 posts) when present, else the in-corpus median.
Resonance: likes/views is reported next to reach, so the lab doesn't learn reach-without-stopping.
A row counts only if views is non-null and its account has >=3 rows with views.
For each feature value: n, median ratio, share of rows that are breakouts (ratio >= 2),
and lift = breakout share / overall breakout share. Cells with n < 5 are printed but flagged.
Small corpus = directional only. Nothing here is causal.
"""
import json, os, sys, statistics as st
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
rows = [json.loads(l) for l in open(os.path.join(HERE, "corpus.jsonl"), encoding="utf8") if l.strip()]
by_acct = defaultdict(list)
for r in rows:
    if isinstance(r.get("views"), (int, float)) and r["views"] > 0:
        by_acct[r["account"]].append(r)
scored = []
for acct, rs in by_acct.items():
    if len(rs) < 3:
        continue
    # True baseline = median of the account's last ~35 posts (account_median_views_listed); the corpus rows
    # are a stratified top/median/bottom sample, so their own median inflates the denominator.
    med = rs[0].get("account_median_views_listed") or st.median(r["views"] for r in rs)
    for r in rs:
        r["ratio"] = r["views"] / med if med else None
        if r["ratio"] is not None:
            scored.append(r)

BREAK = 2.0
base = sum(r["ratio"] >= BREAK for r in scored) / len(scored) if scored else 0
FEATURES = ["account_type", "founder_on_camera", "face_in_first_second", "hook_type", "format",
            "on_screen_text", "shows_product_ui", "cta", "trend_audio"]

def dur_bucket(d):
    if not isinstance(d, (int, float)): return None
    return "<=15s" if d <= 15 else "16-30s" if d <= 30 else "31-60s" if d <= 60 else ">60s"

out = [f"# Startup reels: what beats an account's own median\n",
       f"Rows {len(rows)} · with views {sum(len(v) for v in by_acct.values())} · scored (account has >=3 viewed rows) {len(scored)} "
       f"across {len({r['account'] for r in scored})} accounts · breakout = >= {BREAK}x own median · base breakout rate {base:.0%}\n",
       "Cells with n<5 are marked `*` and are not evidence.\n"]
def lr(rs):
    v = [x["likes"] / x["views"] for x in rs if isinstance(x.get("likes"), (int, float)) and x["views"]]
    return f"{st.median(v):.1%}" if v else "-"
def table(name, keyf):
    groups = defaultdict(list)
    for r in scored:
        k = keyf(r)
        if k is not None:
            groups[str(k)].append(r)
    if not groups: return
    out.append(f"\n## {name}\n\n| value | n | median ratio | breakout share | lift | median like rate |\n|---|---|---|---|---|---|")
    for k, rs in sorted(groups.items(), key=lambda kv: -st.median(x["ratio"] for x in kv[1])):
        share = sum(x["ratio"] >= BREAK for x in rs) / len(rs)
        lift = share / base if base else 0
        out.append(f"| {k}{'*' if len(rs) < 5 else ''} | {len(rs)} | {st.median(x['ratio'] for x in rs):.2f}x | {share:.0%} | {lift:.2f} | {lr(rs)} |")
for f in FEATURES:
    table(f, lambda r, f=f: r.get(f))
table("duration", lambda r: dur_bucket(r.get("duration_s")))
top = sorted(scored, key=lambda r: -r["ratio"])[:10]
out.append("\n## Top 10 breakouts\n\n| ratio | account | format | hook_type | hook |\n|---|---|---|---|---|")
for r in top:
    hook = (r.get("hook_text") or "").replace("|", "/")[:90]
    out.append(f"| {r['ratio']:.1f}x | {r['account']} | {r.get('format')} | {r.get('hook_type')} | {hook} |")
txt = "\n".join(out) + "\n"
open(os.path.join(HERE, "FINDINGS.md"), "w", encoding="utf8").write(txt)
print(txt)
