# Per-account summary from corpus.jsonl: one line per reel sorted by reach, plus account totals.
# usage: python -I acct_summary.py [acct ...]
import sys, os, json, statistics
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
rows = [json.loads(l) for l in open(os.path.join(HERE, 'corpus.jsonl'), encoding='utf-8') if l.strip()]
want = set(sys.argv[1:])
by = {}
for r in rows:
    if want and r['acct'] not in want: continue
    by.setdefault(r['acct'], []).append(r)
for a, rs in by.items():
    sc = [r for r in rs if r.get('reach') is not None and r.get('labeled')]
    med = rs[0].get('acct_median_views_listed')
    print(f"== {a}: rows={len(rs)} labeled+scored={len(sc)} acct_median_views={med} n_listed={rs[0].get('acct_n_listed')}")
    if sc:
        print(f"   reach median {statistics.median(r['reach'] for r in sc):.2f}  breakout(>=2x) {sum(r['reach']>=2 for r in sc)}/{len(sc)}")
    for r in sorted(sc, key=lambda r: -r['reach']):
        print(f"   {r['reach']:6.2f}x v={r['views']} lr={r.get('like_rate')} sr={r.get('share_rate')} sv={r.get('save_rate')} cr={r.get('comment_rate')} {r.get('duration_s')}s {r.get('audio')} | {r.get('lab_format')} | {r.get('lab_hook_type')} | {(r.get('lab_hook_text_0s') or '')[:70]}")
