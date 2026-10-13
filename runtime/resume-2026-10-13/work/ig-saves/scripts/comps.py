"""Comparable public Shorts per saved-reel format, scored the startup-reels-lab way. Read-only reuse of the lab:
  - lab collect.run()'s yt-dlp call shape (same binary, same flags, 90s cap), re-pointed at our own TEMP so the lab dir is untouched
  - lab rule: ratio = views / the account's own median over its ~35 most recent listed posts; breakout >= analyze.BREAK (2.0x);
    n < analyze.MIN_N (5) is not evidence; P(direction) = analyze.boot() bootstrap.
Two steps, one yt-dlp process at a time:
  search <fmt> <query...>   -> data/comps/search_<fmt>.jsonl  (ytsearch, flat: id, channel, duration, views, title)
  channel <fmt> <name> <channel_url> <title_regex>  -> data/comps/chan_<fmt>_<name>.json (35 listed shorts, median, each
                            post flagged in-format by title regex, ratio per post)
Selection-bias guard: a channel is found by search (biased to hits), but EVERY in-format post in its 35-post listing is
scored, not only the post the search returned."""
import importlib.util, json, os, re, statistics, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.abspath(os.path.join(HERE, '..'))
ROOT = os.path.abspath(os.path.join(WORK, '..', '..', '..', '..'))
LAB = os.path.join(ROOT, 'os', 'altego', 'startup-reels-lab')
TMP = os.path.join(WORK, 'tmp')
OUT = os.path.join(WORK, 'data', 'comps')
os.makedirs(OUT, exist_ok=True)
sys.dont_write_bytecode = True


def _load(name):
    spec = importlib.util.spec_from_file_location('lab_' + name, os.path.join(LAB, name + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


collect = _load('collect')   # module-level code only defines paths/functions (makes raw/ and thumbs/ which already exist)
analyze = _load('analyze')


def run(args, t=90):
    """collect.run(), with TEMP pointed at our scratch dir instead of the lab's mei/."""
    try:
        env = dict(os.environ, TEMP=TMP, TMP=TMP)
        return subprocess.run([collect.YT, '--socket-timeout', '20'] + args, capture_output=True, text=True,
                              timeout=min(t, 90), encoding='utf-8', errors='replace', env=env).stdout
    except subprocess.TimeoutExpired:
        return ''


def search(fmt, query, n=25):
    # YouTube results page filtered to "Under 4 minutes" (sp=EgIYAQ%3D%3D) so Shorts dominate, not long-form
    from urllib.parse import quote_plus
    url = f'https://www.youtube.com/results?search_query={quote_plus(query)}&sp=EgIYAQ%3D%3D'
    lst = run(['--flat-playlist', '-I', f'1:{n}', '--print',
               '%(id)s\t%(channel)s\t%(channel_url)s\t%(duration)s\t%(view_count)s\t%(title)s', url], 90)
    path = os.path.join(OUT, f'search_{fmt}.jsonl')
    k = 0
    with open(path, 'a', encoding='utf-8') as f:
        for line in lst.splitlines():
            p = line.split('\t')
            if len(p) < 6: continue
            row = {'q': query, 'id': p[0], 'channel': p[1], 'channel_url': p[2], 'duration': p[3], 'views': p[4], 'title': p[5]}
            f.write(json.dumps(row, ensure_ascii=False) + '\n'); k += 1
            print(p[3], p[4], p[1], '|', p[5][:90])
    print('search', fmt, repr(query), k, 'rows')


def channel(fmt, name, url, rx):
    base = url if 'tiktok.com' in url else url.rstrip('/') + '/shorts'
    lst = run(['--flat-playlist', '-I', '1:35', '--print', '%(id)s\t%(view_count)s\t%(duration)s\t%(title)s', base], 180)
    rows = []
    for line in lst.splitlines():
        p = line.split('\t')
        if len(p) >= 4 and p[1].isdigit():
            rows.append({'id': p[0], 'views': int(p[1]), 'duration': p[2], 'title': p[3]})
    if not rows:
        print(name, 'NO LIST'); return
    med = statistics.median(r['views'] for r in rows)
    pat = re.compile(rx, re.I)
    for r in rows:
        r['ratio'] = round(r['views'] / med, 3) if med else None
        r['in_format'] = bool(pat.search(r['title']))
        r['url'] = f"https://www.youtube.com/shorts/{r['id']}"
    acct = {'fmt': fmt, 'account': name, 'channel_url': url, 'platform': 'youtube', 'listed_n': len(rows),
            'median_views_listed': med, 'format_regex': rx, 'collected': time.strftime('%Y-%m-%d %H:%M'),
            'metrics_source': 'yt-dlp public flat listing of /shorts, logged out', 'rows': rows}
    json.dump(acct, open(os.path.join(OUT, f'chan_{fmt}_{name}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    inf = [r for r in rows if r['in_format']]
    print(name, 'listed', len(rows), 'median', med, 'in-format', len(inf),
          'in-format median ratio', round(statistics.median([r['ratio'] for r in inf]), 2) if inf else None)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if sys.argv[1] == 'search':
        search(sys.argv[2], ' '.join(sys.argv[3:]))
    elif sys.argv[1] == 'channel':
        channel(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5])
