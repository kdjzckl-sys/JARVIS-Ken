import json, subprocess, sys, os, re, time, statistics, urllib.request
S = os.path.dirname(os.path.abspath(__file__))
YT = os.path.join(S, 'bin', 'yt-dlp.exe')
OUT = os.path.join(S, 'raw'); os.makedirs(OUT, exist_ok=True)
TH = os.path.join(S, 'thumbs'); os.makedirs(TH, exist_ok=True)
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

def run(args, t=90):
    try:
        env = dict(os.environ, TEMP=os.path.join(S,'mei'), TMP=os.path.join(S,'mei'))
        return subprocess.run([YT, '--socket-timeout', '20'] + args, capture_output=True, text=True, timeout=min(t,90), encoding='utf-8', errors='replace', env=env).stdout
    except subprocess.TimeoutExpired:
        return ''

def followers(platform, handle):
    if platform == 'tiktok':
        req = urllib.request.Request(f"https://www.tiktok.com/@{handle}", headers={'User-Agent': UA})
        try:
            html = urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'replace')
            m = re.search(r'"followerCount":(\d+)', html)
            return int(m.group(1)) if m else None
        except Exception:
            return None
    return None

def collect(platform, handle, n_list=35, pick=8):
    base = f"https://www.tiktok.com/@{handle}" if platform == 'tiktok' else f"https://www.youtube.com/@{handle}/shorts"
    if '=' in handle:
        handle, base = handle.split('=', 1)
    lst = run(['--flat-playlist', '-I', f'1:{n_list}', '--print', '%(id)s\t%(view_count)s', base], 180)
    rows = []
    for line in lst.splitlines():
        p = line.split('\t')
        if len(p) == 2 and p[1].isdigit():
            rows.append((p[0], int(p[1])))
    if not rows:
        print(handle, 'NO LIST'); return False
    s = sorted(rows, key=lambda r: -r[1])
    chosen = []
    for r in s[:3] + s[-2:] + [s[len(s) // 2]]:
        if r not in chosen: chosen.append(r)
    for r in s:
        if len(chosen) >= min(pick, len(s)): break
        if r not in chosen: chosen.append(r)
    med = statistics.median([r[1] for r in rows])
    fol = followers(platform, handle)
    acct = {'handle': handle, 'platform': platform, 'listed_n': len(rows), 'median_views_listed': med, 'followers': fol, 'videos': []}
    for vid, _ in chosen:
        url = f"https://www.tiktok.com/@{handle}/video/{vid}" if platform == 'tiktok' else f"https://www.youtube.com/shorts/{vid}"
        js = run(['-J', '--skip-download', url], 90)
        try:
            d = json.loads(js)
            if not isinstance(d, dict): raise ValueError
        except Exception:
            print(handle, vid, 'META FAIL'); continue
        keep = {k: d.get(k) for k in ['id', 'title', 'description', 'upload_date', 'duration', 'view_count', 'like_count', 'comment_count', 'repost_count', 'channel_follower_count', 'uploader', 'track', 'artist', 'thumbnail', 'webpage_url', 'language']}
        keep['url'] = url
        acct['videos'].append(keep)
        th = None if os.environ.get("NODISK") else d.get("thumbnail")
        if th:
            try:
                req = urllib.request.Request(th, headers={'User-Agent': UA})
                data = urllib.request.urlopen(req, timeout=30).read()
                with open(os.path.join(TH, f"{handle}_{vid}.img"), 'wb') as f: f.write(data)
            except Exception as e:
                print('thumb fail', vid, e)
        time.sleep(1.5)
    if os.environ.get("NODISK"):
        sys.stdout.reconfigure(encoding="utf-8"); print("JSONACCT", json.dumps(acct, ensure_ascii=False)); return
    with open(os.path.join(OUT, f"{platform}_{handle}.json"), "w", encoding="utf-8") as f:
        acct["collected"] = time.strftime("%Y-%m-%d"); json.dump(acct, f, ensure_ascii=False, indent=1)
    print(handle, 'ok', len(acct['videos']), 'listed', len(rows), 'fol', fol)
    return True

LOG = os.path.join(S, 'collect_log.jsonl')
def log(**k):
    k['t'] = time.strftime('%Y-%m-%d %H:%M')
    open(LOG, 'a', encoding='utf-8').write(json.dumps(k) + chr(10))

if __name__ == '__main__':
    # usage: collect.py tiktok a b c   |  collect.py youtube Handle ...
    # One account at a time, 20s between accounts, one retry after a 60s cooldown, then log + move on.
    # Accounts that already have raw/<platform>_<handle>.json are skipped (idempotent).
    plat = sys.argv[1]
    for h in sys.argv[2:]:
        if os.path.exists(os.path.join(OUT, f"{plat}_{h.split('=')[0]}.json")):
            print(h, 'already collected'); continue
        ok = False
        for attempt in (1, 2):
            try:
                ok = collect(plat, h)
            except Exception as e:
                print(h, 'ACCOUNT FAIL', repr(e)[:150], flush=True)
            if ok: break
            if attempt == 1: time.sleep(60)
        log(platform=plat, handle=h, status='ok' if ok else 'blocked_twice')
        time.sleep(20)
