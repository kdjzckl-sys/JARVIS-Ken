# usage: python -I prep.py <scratch> <labels_dir> <acct>
# Prints compact metadata for sheets of <acct> not yet labeled, and builds mosaics of 6 in <scratch>/mosaic/.
import sys, os, json, glob, subprocess
sys.stdout.reconfigure(encoding="utf-8")
SP, LAB, acct = sys.argv[1:4]
done = set()
for f in glob.glob(os.path.join(LAB, '*.jsonl')):
    for line in open(f, encoding='utf-8'):
        try:
            r = json.loads(line)
            if r.get('acct') == acct: done.add(str(r['id']))
        except Exception:
            pass
L = json.load(open(os.path.join(SP, 'meta', acct, '_listing.json'), encoding='utf-8', errors='replace'))
med = L['median_views_listed']
todo = []
for s in sorted(glob.glob(os.path.join(SP, 'frames', acct, '*.jpg'))):
    vid = os.path.basename(s)[:-4]
    if vid.startswith('_') or vid in done: continue
    mp = os.path.join(SP, 'meta', acct, vid + '.json')
    if not os.path.exists(mp): continue
    m = json.load(open(mp, encoding='utf-8'))
    todo.append(vid)
    v = m.get('view_count') or m.get('listing_views')
    print(f"{vid} | {m.get('upload_date')} | v={v} reach={round(v/med,2) if v and med else None} l={m.get('like_count')} c={m.get('comment_count')} sh={m.get('repost_count')} sv={m.get('save_count')} | {m.get('measured_duration')}s cuts={m.get('cuts')} shot={m.get('median_shot_s')} | {m.get('track')} / {m.get('artist')} | {(m.get('description') or m.get('title') or '')[:120]}")
print('median', med, 'todo', len(todo))
for i in range(0, len(todo), 6):
    chunk = todo[i:i + 6]
    out = os.path.join(SP, 'mosaic', f'{acct}_{i // 6}.jpg')
    subprocess.run([sys.executable, '-I', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mosaic.py'), SP, acct, out] + chunk, timeout=120)
