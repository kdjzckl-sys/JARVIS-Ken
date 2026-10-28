# usage: python -I collect.py <scratch> <acct_key> <platform> <url> [pick=18] [nlist=35]
# Downloads are untrusted media: only ffmpeg/ffprobe read them; nothing from them is executed.
import sys, os, json, subprocess, statistics, glob, re, shutil
sys.stdout.reconfigure(encoding="utf-8")
SP, key, plat, url = sys.argv[1:5]
pick = int(sys.argv[5]) if len(sys.argv) > 5 else 18
nlist = int(sys.argv[6]) if len(sys.argv) > 6 else 35
YT = "C:/Users/lionelke/Downloads/JARVIS/os/altego/startup-reels-lab/bin/yt-dlp.exe"
FF = shutil.which('ffmpeg'); FP = shutil.which('ffprobe')
env = dict(os.environ, TEMP=os.path.join(SP, 'mei'), TMP=os.path.join(SP, 'mei'))
media = os.path.join(SP, 'media', key); frames = os.path.join(SP, 'frames', key); meta = os.path.join(SP, 'meta', key)
for d in (media, frames, meta):
    os.makedirs(d, exist_ok=True)


def run(args, t=120):
    try:
        return subprocess.run(args, capture_output=True, text=True, timeout=t, encoding='utf-8', errors='replace', env=env)
    except subprocess.TimeoutExpired:
        return None


lp = os.path.join(meta, '_listing.json')
if os.path.exists(lp):
    L = json.load(open(lp)); rows = L['listed']; med = L['median_views_listed']
else:
    r = run([YT, '--socket-timeout', '20', '--flat-playlist', '-I', f'1:{nlist}', '--print',
             '%(id)s\t%(view_count)s\t%(timestamp)s\t%(duration)s', url], 240)
    rows = []
    for line in (r.stdout if r else '').splitlines():
        p = line.split('\t')
        if len(p) == 4:
            rows.append({'id': p[0], 'views': int(p[1]) if p[1].isdigit() else None,
                         'ts': int(p[2]) if p[2].isdigit() else None, 'dur': p[3]})
    vals = [x['views'] for x in rows if x['views'] is not None]
    med = statistics.median(vals) if vals else None
    json.dump({'acct': key, 'platform': plat, 'url': url, 'listed': rows, 'median_views_listed': med,
               'n_listed': len(rows)}, open(lp, 'w'))
print(key, 'listed', len(rows), 'median', med, flush=True)

cand = [x for x in rows if x['views'] is not None]
if cand and all(x['ts'] for x in cand):
    cand.sort(key=lambda x: -x['ts'])
recent = cand[:pick]
# stratify: also take the 4 highest-view posts in the listed window, so a declining account still shows what won
top = sorted([x for x in cand if x not in recent], key=lambda x: -(x['views'] or 0))[:4]
cand = recent + top
handle = re.search(r'@([^/?]+)', url).group(1) if '@' in url else ''
for x in cand:
    vid = x['id']
    if os.path.exists(os.path.join(meta, vid + '.json')):
        continue
    vurl = f"https://www.tiktok.com/@{handle}/video/{vid}" if plat == 'tiktok' else f"https://www.youtube.com/shorts/{vid}"
    out = os.path.join(media, vid + '.%(ext)s')
    run([YT, '--socket-timeout', '20', '--no-playlist', '-f', 'b[height<=720]/bv*[height<=720]+ba/w', '-S', 'res:540',
         '--write-info-json', '-o', out, vurl], 150)
    fs = [f for f in glob.glob(os.path.join(media, vid + '.*')) if not f.endswith('.json') and not f.endswith('.part')]
    ij = os.path.join(media, vid + '.info.json')
    info = {}
    if os.path.exists(ij):
        try:
            j = json.load(open(ij, encoding='utf-8'))
            info = {k: j.get(k) for k in ('id', 'title', 'description', 'duration', 'view_count', 'like_count',
                                          'comment_count', 'repost_count', 'save_count', 'timestamp', 'upload_date',
                                          'track', 'artist', 'album', 'uploader', 'channel', 'channel_follower_count',
                                          'tags', 'width', 'height')}
        except Exception as e:
            info = {'err': str(e)}
        os.remove(ij)
    info.update({'id': vid, 'acct': key, 'platform': plat, 'listing_views': x['views'], 'listing_ts': x['ts']})
    if not fs:
        info['download'] = 'FAILED'
        json.dump(info, open(os.path.join(meta, vid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
        print(vid, 'FAIL', flush=True)
        continue
    f = fs[0]
    if f.lower().endswith(('.m4a', '.mp3', '.aac', '.opus')):
        info['download'] = 'PHOTO_CAROUSEL'   # TikTok photo-mode post: audio track only, no video to watch
        json.dump(info, open(os.path.join(meta, vid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
        os.remove(f)
        print(vid, 'CAROUSEL', flush=True)
        continue
    try:
        dur = float(run([FP, '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], 30).stdout.strip())
    except Exception:
        dur = float(info.get('duration') or 15)
    ts = [0.05, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0]
    for t in (4.5, 6, 8, 10.5, 13.5, 17, 21, 26, 32, 40, 50):
        if t < dur - 0.3:
            ts.append(t)
    ts = ts[:15]
    nrows = (len(ts) + 4) // 5
    sel = '+'.join(f'gte(t,{t})*lt(prev_t,{t})' for t in ts)
    fc = ("[0:v]split=2[a][b];[a]select='gt(scene,0.30)',showinfo[s];"
          f"[b]select='{sel}',scale=216:384:force_original_aspect_ratio=decrease,pad=216:384:(ow-iw)/2:(oh-ih)/2,"
          f"tile=5x{nrows}:padding=2:color=gray[t]")
    sc = run([FF, '-hide_banner', '-i', f, '-filter_complex', fc, '-map', '[s]', '-f', 'null', '-',
              '-map', '[t]', '-frames:v', '1', '-q:v', '4', '-y', os.path.join(frames, vid + '.jpg')], 180)
    cuts = [float(m) for m in re.findall(r'pts_time:([0-9.]+)', sc.stderr if sc else '')]
    mv = None
    shots = [b - a for a, b in zip([0] + cuts, cuts + [dur])]
    info.update({'measured_duration': round(dur, 2), 'cuts': len(cuts), 'cut_times': [round(c, 2) for c in cuts[:60]],
                 'median_shot_s': round(statistics.median(shots), 2) if shots else None,
                 'first_cut_s': round(cuts[0], 2) if cuts else None,
                 'mean_volume_db': float(mv.group(1)) if mv else None, 'sheet_times': ts})
    json.dump(info, open(os.path.join(meta, vid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    os.remove(f)
    print(vid, 'ok', round(dur, 1), 'cuts', len(cuts), flush=True)
print(key, 'DONE', flush=True)
