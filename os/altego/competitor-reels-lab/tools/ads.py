# usage: python -I ads.py <scratch> <acct_key> <src_json>
# Downloads Meta Ad Library creative mp4s (public CDN) and builds the same contact sheets as collect.py.
import sys, os, json, subprocess, statistics, re, shutil, urllib.request
sys.stdout.reconfigure(encoding="utf-8")
SP, key, srcj = sys.argv[1:4]
FF = shutil.which('ffmpeg'); FP = shutil.which('ffprobe')
media = os.path.join(SP, 'media', key); frames = os.path.join(SP, 'frames', key); meta = os.path.join(SP, 'meta', key)
for d in (media, frames, meta):
    os.makedirs(d, exist_ok=True)
raw = json.load(open(srcj, encoding='utf-8'))
if isinstance(raw, str):
    raw = json.loads(raw)


def run(args, t=120):
    try:
        return subprocess.run(args, capture_output=True, text=True, timeout=t, encoding='utf-8', errors='replace')
    except subprocess.TimeoutExpired:
        return None


for item in raw:
    vid = f"ad{item['i']:02d}"
    if os.path.exists(os.path.join(meta, vid + '.json')):
        continue
    f = os.path.join(media, vid + '.mp4')
    try:
        with urllib.request.urlopen(item['src'], timeout=60) as r, open(f, 'wb') as o:
            o.write(r.read(40_000_000))
    except Exception as e:
        print(vid, 'FAIL', str(e)[:80]); continue
    try:
        dur = float(run([FP, '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], 30).stdout.strip())
    except Exception:
        dur = 15.0
    sc = run([FF, '-hide_banner', '-i', f, '-vf', "select='gt(scene,0.30)',showinfo", '-an', '-f', 'null', '-'], 120)
    cuts = [float(m) for m in re.findall(r'pts_time:([0-9.]+)', sc.stderr if sc else '')]
    ts = [0.05, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0]
    for t in (4.5, 6, 8, 10.5, 13.5, 17, 21, 26, 32, 40, 50):
        if t < dur - 0.3:
            ts.append(t)
    ts = ts[:15]
    tiles = []
    for i, t in enumerate(ts):
        o = os.path.join(frames, f'_{vid}_{i:02d}.jpg')
        run([FF, '-hide_banner', '-loglevel', 'error', '-ss', str(min(t, max(dur - 0.1, 0))), '-i', f, '-frames:v', '1',
             '-vf', 'scale=216:384:force_original_aspect_ratio=decrease,pad=216:384:(ow-iw)/2:(oh-ih)/2', '-y', o], 30)
        if os.path.exists(o):
            tiles.append(o)
    if tiles:
        cols = 5; n = len(tiles); inputs = []
        for p in tiles:
            inputs += ['-i', p]
        lay = '|'.join(f'{(i % cols) * 218}_{(i // cols) * 386}' for i in range(n))
        fc = ''.join(f'[{i}:v]' for i in range(n)) + (f'xstack=inputs={n}:layout={lay}:fill=gray' if n > 1 else 'null')
        run([FF, '-hide_banner', '-loglevel', 'error'] + inputs + ['-filter_complex', fc, '-frames:v', '1', '-q:v', '4', '-y',
            os.path.join(frames, vid + '.jpg')], 60)
        for p in tiles:
            os.remove(p)
    shots = [b - a for a, b in zip([0] + cuts, cuts + [dur])]
    info = {'id': vid, 'acct': key, 'platform': 'meta_ads', 'ad_rank_by_impressions': item['i'], 'measured_duration': round(dur, 2),
            'cuts': len(cuts), 'median_shot_s': round(statistics.median(shots), 2) if shots else None,
            'first_cut_s': round(cuts[0], 2) if cuts else None, 'sheet_times': ts}
    json.dump(info, open(os.path.join(meta, vid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    os.remove(f)
    print(vid, 'ok', round(dur, 1), 'cuts', len(cuts), flush=True)
print(key, 'DONE')
