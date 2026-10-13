"""Public, logged-out metadata for Instagram reels via the startup-reels-lab's own yt-dlp binary (read-only reuse).
usage: py -I igmeta.py <out.jsonl> <url> [<url> ...]
One URL at a time, 4s apart, 90s cap per call. No cookies, no login, no video download.
Appends one trimmed JSON row per URL to <out.jsonl>; skips URLs already present (idempotent)."""
import json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..', '..'))
YT = os.path.join(ROOT, 'os', 'altego', 'startup-reels-lab', 'bin', 'yt-dlp.exe')
TMP = os.path.abspath(os.path.join(HERE, '..', 'tmp'))
os.makedirs(TMP, exist_ok=True)
KEEP = ['id', 'title', 'description', 'upload_date', 'timestamp', 'duration', 'view_count', 'like_count',
        'comment_count', 'channel', 'uploader', 'uploader_id', 'width', 'height', 'webpage_url', 'thumbnail']


def meta(url):
    env = dict(os.environ, TEMP=TMP, TMP=TMP)
    try:
        out = subprocess.run([YT, '--socket-timeout', '20', '-J', '--skip-download', url], capture_output=True,
                             text=True, timeout=90, encoding='utf-8', errors='replace', env=env)
    except subprocess.TimeoutExpired:
        return {'url': url, 'error': 'timeout'}
    try:
        d = json.loads(out.stdout)
    except Exception:
        return {'url': url, 'error': (out.stderr or '').strip()[-300:]}
    row = {k: d.get(k) for k in KEEP}
    row['url'] = url
    row['collected'] = time.strftime('%Y-%m-%d %H:%M')
    row['metrics_source'] = 'yt-dlp public metadata, logged out (instagram view_count not exposed)'
    return row


def batch(urls):
    """One yt-dlp process for many URLs (-j prints one JSON per line); --sleep-requests keeps it polite."""
    env = dict(os.environ, TEMP=TMP, TMP=TMP)
    try:
        out = subprocess.run([YT, '--socket-timeout', '20', '--sleep-requests', '2', '--ignore-errors', '-j',
                              '--skip-download'] + urls, capture_output=True, text=True, timeout=600,
                             encoding='utf-8', errors='replace', env=env)
    except subprocess.TimeoutExpired as e:
        out = e
    rows = []
    for line in (out.stdout or '').splitlines():
        try:
            d = json.loads(line)
        except Exception:
            continue
        r = {k: d.get(k) for k in KEEP}
        r['url'] = d.get('original_url') or d.get('webpage_url')
        r['collected'] = time.strftime('%Y-%m-%d %H:%M')
        r['metrics_source'] = 'yt-dlp public metadata, logged out (instagram view_count not exposed)'
        rows.append(r)
    return rows


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    out = sys.argv[1]
    done = set()
    if os.path.exists(out):
        for line in open(out, encoding='utf-8'):
            if line.strip():
                done.add(json.loads(line).get('url'))
    if os.environ.get('BATCH'):
        todo = [u for u in sys.argv[2:] if u not in done]
        for r in batch(todo):
            with open(out, 'a', encoding='utf-8') as f:
                f.write(json.dumps(r, ensure_ascii=False) + '\n')
            cap = (r.get('description') or '').replace('\n', ' / ')[:160]
            print(r.get('id'), r.get('upload_date'), 'likes', r.get('like_count'), 'cmts', r.get('comment_count'), '|', cap, flush=True)
        sys.exit(0)
    for u in sys.argv[2:]:
        if u in done:
            print('skip', u); continue
        r = meta(u)
        with open(out, 'a', encoding='utf-8') as f:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
        cap = (r.get('description') or r.get('error') or '').replace('\n', ' / ')[:160]
        print(r.get('id') or u, r.get('upload_date'), 'likes', r.get('like_count'), 'cmts', r.get('comment_count'), '|', cap, flush=True)
        time.sleep(4)
