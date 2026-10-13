"""IG proxy score: like_count / the account's own median likes over the posts we could list (logged-out grid, <=12).
NOT the lab metric (views are not exposed logged out). Printed per account with n."""
import json, glob, os, statistics, sys
sys.stdout.reconfigure(encoding='utf-8')
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
out = []
for p in sorted(glob.glob(os.path.join(D, 'ig_*.jsonl'))):
    rows = [json.loads(l) for l in open(p, encoding='utf-8') if l.strip()]
    rows = [r for r in rows if r.get('id') and isinstance(r.get('like_count'), int)]
    if not rows: continue
    med = statistics.median(r['like_count'] for r in rows)
    h = os.path.basename(p)[3:-6]
    print(f'== {h}  n={len(rows)}  median_likes={med}')
    for r in sorted(rows, key=lambda r: -r['like_count']):
        r['like_ratio'] = round(r['like_count'] / med, 2) if med else None
        print(f"  {r['like_ratio']:>7}x  {r['like_count']:>7} likes  {r['comment_count']:>4} c  {r['upload_date']}  {r['id']}  | {(r.get('description') or '').splitlines()[0][:80] if r.get('description') else ''}")
        out.append(dict(account=h, n=len(rows), median_likes=med, **{k: r.get(k) for k in ['id','url','upload_date','like_count','comment_count','like_ratio','description','width','height']}))
json.dump(out, open(os.path.join(D, 'ig_like_ratios.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
