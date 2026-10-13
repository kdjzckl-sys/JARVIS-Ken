"""Deterministic format labels + lab-style scoring on the saved creators' public IG grids.
Score = like_count / the account's own median likes over the grid we could list (<=12, logged out).
This is a PROXY: the startup-reels lab scores views, which Instagram does not expose logged out.
Lab rules reused read-only from analyze.py: BREAK (2.0x), MIN_N (5), boot() for P(direction).
Labels come from caption text only (the video was not reachable this run). Writes data/formats.json + prints tables."""
import importlib.util, json, os, re, statistics as st, sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'data')
LAB = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..', '..', 'os', 'altego', 'startup-reels-lab'))
spec = importlib.util.spec_from_file_location('lab_an', os.path.join(LAB, 'analyze.py'))
an = importlib.util.module_from_spec(spec); spec.loader.exec_module(an)
sys.stdout.reconfigure(encoding='utf-8')

FAMILY = {'buildingwithandy': 'F1_which_one', 'aidendjohnston': 'F2_day_n', 'davidbuildss': 'F2_day_n',
          'try.except10': 'F2_day_n', 'udittrathod': 'F3_founder_cinematic', 'disciplixen': 'F4_scene_lesson',
          'themoviecanvas': 'F4_scene_lesson', 'tamaraamos2': 'F4_scene_lesson', 'noiseless_life': 'F4_scene_lesson',
          'tksworldhq': 'brand_meme'}
DAY = re.compile(r'\bday\s*\d+', re.I)
QUIZ = re.compile(r'archetype|quiz|what type of', re.I)
# pinned = posts shown ahead of date order on the logged-out grid (creator-selected, usually their hits). Excluded from baselines.
PINNED = {'Ddas5F2umjj', 'DdBk0IXPqFT', 'DciArDfxcZd', 'DcUqeuyTDPv', 'DZcSZfLTVHA', 'DYtr53Dxkzj', 'DYgvlQOTBSy', 'DduUcb5NBoM'}
FICTIONAL = {'DeUFg8ANF2s', 'DeMXH_MpFuZ', 'DePgVgeN3_k'}   # disciplixen: Ben (Barnyard), Meet the Robinsons, Frank Underwood


def label(acct, r):
    cap = r.get('description') or ''
    lines = [l.strip() for l in cap.splitlines() if l.strip() and l.strip() not in {'.', '•'}]
    first = lines[0] if lines else ''
    lab = {'family': FAMILY[acct], 'caption_line1': first[:140]}
    if lab['family'] == 'F2_day_n':
        lab['in_series'] = bool(DAY.search(cap))
        lab['counter_position'] = 'line1' if DAY.search(first) else ('later' if DAY.search(cap) else 'none')
    if acct == 'buildingwithandy':
        lab['in_format'] = bool(QUIZ.search(cap))
        lab['cta_comment_keyword'] = bool(re.search(r'comment (the word )?["“]?\w+', cap, re.I))
    if acct == 'disciplixen':
        lab['subject'] = 'fictional_character' if r['id'] in FICTIONAL else 'real_person'
    lab['like_eq_3'] = r.get('like_count') == 3
    return lab


rows = []
for acct in FAMILY:
    p = os.path.join(D, f'ig_{acct}.jsonl')
    if not os.path.exists(p): continue
    rs = [json.loads(l) for l in open(p, encoding='utf-8') if l.strip()]
    rs = [r for r in rs if r.get('id') and isinstance(r.get('like_count'), int)]
    med = st.median(r['like_count'] for r in rs if r['id'] not in PINNED)   # baseline excludes pinned posts
    for r in rs:
        x = {'account': acct, 'id': r['id'], 'url': f"https://www.instagram.com/reel/{r['id']}/", 'date': r.get('upload_date'),
             'likes': r['like_count'], 'comments': r.get('comment_count'), 'acct_median_likes': med, 'acct_n': len(rs),
             'ratio': r['like_count'] / med if med else None, 'pinned': r['id'] in PINNED, 'size': f"{r.get('width')}x{r.get('height')}"}
        x.update(label(acct, r))
        rows.append(x)
json.dump(rows, open(os.path.join(D, 'formats.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def cell(name, rs):
    if not rs: print(f'| {name} | 0 | 0 | - | - |'); return
    n, a = len(rs), len({r['account'] for r in rs})
    flag = '*' if n < an.MIN_N else ''
    print(f"| {name}{flag} | {n} | {a} | {an.med([r['ratio'] for r in rs]):.2f}x | {an.sh(rs):.0%} |")


print('| cell | n | accts | median like-ratio | breakout share (>=2.0x) |\n|---|---|---|---|---|')
for fam in ['F1_which_one', 'F2_day_n', 'F3_founder_cinematic', 'F4_scene_lesson', 'brand_meme']:
    cell(fam + ' (all grid posts)', [r for r in rows if r['family'] == fam])
f1 = [r for r in rows if r['account'] == 'buildingwithandy']
cell('F1 archetype/quiz posts', [r for r in f1 if r['in_format']]); cell('F1 rest of @buildingwithandy', [r for r in f1 if not r['in_format']])
f2 = [r for r in rows if r['family'] == 'F2_day_n' and r['in_series']]
cell('F2 counter in caption line 1', [r for r in f2 if r['counter_position'] == 'line1'])
cell('F2 counter later (a joke/claim line first)', [r for r in f2 if r['counter_position'] == 'later'])
dv = [r for r in rows if r['account'] == 'davidbuildss']
cell('F2 @davidbuildss in-series', [r for r in dv if r['in_series']]); cell('F2 @davidbuildss off-series', [r for r in dv if not r['in_series']])
ds = [r for r in rows if r['account'] == 'disciplixen']
cell('F4 @disciplixen fictional character', [r for r in ds if r['subject'] == 'fictional_character'])
cell('F4 @disciplixen real person', [r for r in ds if r['subject'] == 'real_person'])
np_ = [r for r in f2 if not r['pinned']]
cell('F2 counter line1, pinned excluded', [r for r in np_ if r['counter_position'] == 'line1'])
cell('F2 counter later, pinned excluded', [r for r in np_ if r['counter_position'] == 'later'])
print('P(direction) pinned excluded:', an.boot([r for r in np_ if r['counter_position'] == 'later'],
                                               [r for r in np_ if r['counter_position'] == 'line1'], +1))
# contrasts with the lab bootstrap
a_ = [r for r in f2 if r['counter_position'] == 'later']; b_ = [r for r in f2 if r['counter_position'] == 'line1']
print('\nP(direction) counter-later beats counter-line1:', an.boot(a_, b_, +1), f'(n {len(a_)} vs {len(b_)})')
print('P(direction) F1 quiz beats rest:', an.boot([r for r in f1 if r['in_format']], [r for r in f1 if not r['in_format']], +1))
# sensitivity: drop rows whose like_count == 3 (possible hidden-count artifact)
print('\nrows with likes == 3:', {a: sum(1 for r in rows if r['account'] == a and r['like_eq_3']) for a in FAMILY})
for a in FAMILY:
    rs = [r for r in rows if r['account'] == a]
    if not rs: continue
    print(f"{a}: n={len(rs)} median_likes={rs[0]['acct_median_likes']} breakouts={sum(r['ratio'] >= an.BREAK for r in rs)} "
          f"max={max(r['ratio'] for r in rs):.1f}x comments_median={st.median(r['comments'] or 0 for r in rs)}")
