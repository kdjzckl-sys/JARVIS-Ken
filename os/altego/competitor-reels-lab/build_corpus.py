# Build corpus.jsonl from the scratch meta (per-reel public metadata + measured cuts) and labels/*.jsonl (watched labels).
# usage: python -I build_corpus.py <scratch_dir>
# Media is never read here; only the JSON written by the collector and the labelers.
import sys, os, json, glob
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SP = sys.argv[1]
labels = {}
for f in glob.glob(os.path.join(HERE, 'labels', '*.jsonl')):
    with open(f, encoding='utf-8') as h:
        for line in h:
            line = line.strip()
            if not line:
                continue
            try:
                r = json.loads(line)
            except Exception:
                continue
            labels[(r.get('acct'), str(r.get('id')))] = r
rows = []
for acct_dir in sorted(glob.glob(os.path.join(SP, 'meta', '*'))):
    acct = os.path.basename(acct_dir)
    lp = os.path.join(acct_dir, '_listing.json')
    med = None; n_listed = None; url = None
    if os.path.exists(lp):
        with open(lp, encoding='utf-8', errors='replace') as h:
            L = json.load(h)
        med = L.get('median_views_listed'); n_listed = L.get('n_listed'); url = L.get('url')
    for f in sorted(glob.glob(os.path.join(acct_dir, '*.json'))):
        if os.path.basename(f).startswith('_'):
            continue
        with open(f, encoding='utf-8', errors='replace') as h:
            try:
                m = json.load(h)
            except Exception:
                continue
        if m.get('download') == 'FAILED':
            continue
        vid = str(m.get('id'))
        views = m.get('view_count') if m.get('view_count') is not None else m.get('listing_views')
        track = (m.get('track') or '')
        artist = (m.get('artist') or '')
        uploader = (m.get('channel') or m.get('uploader') or '')
        if m.get('platform') == 'meta_ads':
            audio = 'UNMEASURED'
        elif not track:
            audio = 'UNMEASURED'
        elif artist and uploader and artist.strip().lower() == uploader.strip().lower():
            audio = 'original'          # the account's own sound (voice, VO or its own upload)
        elif track.lower().startswith(('original sound', 'son original', 'som original', 'sonido original')):
            audio = 'reused_sound'      # someone else's "original sound": a meme/trend sound
        else:
            audio = 'named_track'       # licensed or named song
        row = {
            'acct': acct, 'id': vid, 'platform': m.get('platform'), 'source_url': url,
            'upload_date': m.get('upload_date'), 'duration_s': m.get('measured_duration') or m.get('duration'),
            'views': views, 'likes': m.get('like_count'), 'comments': m.get('comment_count'),
            'shares': m.get('repost_count'), 'saves': m.get('save_count'),
            'acct_median_views_listed': med, 'acct_n_listed': n_listed,
            'reach': round(views / med, 3) if (views is not None and med) else None,
            'like_rate': round(m['like_count'] / views, 4) if (m.get('like_count') is not None and views) else None,
            'share_rate': round(m['repost_count'] / views, 4) if (m.get('repost_count') is not None and views) else None,
            'save_rate': round(m['save_count'] / views, 4) if (m.get('save_count') is not None and views) else None,
            'comment_rate': round(m['comment_count'] / views, 4) if (m.get('comment_count') is not None and views) else None,
            'audio': audio, 'audio_track': track, 'caption': (m.get('description') or m.get('title') or '')[:400],
            'cuts': m.get('cuts'), 'median_shot_s': m.get('median_shot_s'), 'first_cut_s': m.get('first_cut_s'),
            'ad_rank_by_impressions': m.get('ad_rank_by_impressions'),
            'lineage': 'meta_ad_library+contact_sheet' if m.get('platform') == 'meta_ads' else 'ytdlp_listing+ytdlp_info+contact_sheet',
        }
        lab = labels.get((acct, vid))
        if lab:
            for k, v in lab.items():
                if k not in ('id', 'acct'):
                    row['lab_' + k] = v
            row['labeled'] = True
        else:
            row['labeled'] = False
        rows.append(row)
with open(os.path.join(HERE, 'corpus.jsonl'), 'w', encoding='utf-8') as o:
    for r in rows:
        o.write(json.dumps(r, ensure_ascii=False) + '\n')
by = {}
for r in rows:
    by.setdefault(r['acct'], [0, 0]); by[r['acct']][0] += 1; by[r['acct']][1] += r['labeled']
print('rows', len(rows), {k: f'{v[1]}/{v[0]} labeled' for k, v in by.items()})
