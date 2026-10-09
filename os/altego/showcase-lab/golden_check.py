# Reproduces the numbers in GOLDEN-STRATEGY.md. Class C, offline, no network.
# Run from os/altego:  python -I showcase-lab/golden_check.py
# Bootstrap: seed 7, 4000 draws, P = P(cell median log-reach > rest). "within" = geometric median of per-account
# (cell median / rest median) over accounts with posts on both sides; this is NOT analyze.py's method, so the
# within-account numbers for single cells differ from LESSONS.md. Quote LESSONS.md for the gated cells.
import json, sys, random, math, statistics as st
sys.stdout.reconfigure(encoding='utf-8')
random.seed(7)
rows = [json.loads(l) for l in open('showcase-lab/features.jsonl', encoding='utf-8')]
sp = [r for r in rows if r.get('labeled') and r.get('shows_product')]
ffw = lambda r: (r.get('first_frame_words') or 0)

def boot(a, b, B=4000):
    la = [math.log(max(x, 1e-3)) for x in a]; lb = [math.log(max(x, 1e-3)) for x in b]
    return sum(st.median(random.choices(la, k=len(la))) > st.median(random.choices(lb, k=len(lb))) for _ in range(B)) / B

def within(cell, pool, key='reach'):
    accts = {}
    for r in pool: accts.setdefault(r['account'], []).append(r)
    ratios = []
    for rs in accts.values():
        i = [r[key] for r in rs if cell(r)]; o = [r[key] for r in rs if not cell(r)]
        if i and o: ratios.append(st.median(i) / st.median(o))
    if not ratios: return None
    return round(math.exp(st.median([math.log(x) for x in ratios])), 2), len(ratios), round(sum(x > 1 for x in ratios) / len(ratios), 2)

def rep(name, cell, pool=sp, key='reach'):
    for tag, pp in [('all', pool), ('drop>100x', [r for r in pool if r[key] <= 100])]:
        a = [r[key] for r in pp if cell(r)]; b = [r[key] for r in pp if not cell(r)]
        ac = len({r['account'] for r in pp if cell(r)})
        print(f"{name:44s} {tag:10s} n={len(a)} accts={ac} med={st.median(a):.2f} rest={st.median(b):.2f} "
              f"eff={st.median(a)/st.median(b):.2f} P={boot(a, b):.3f} within={within(cell, pp, key)}")

RECIPE = lambda r: ffw(r) >= 7 and r['text_style'] == 'tiktok_native' and r['grade'] != 'dark' and r['format'] != 'lifestyle_broll'
print('== showcase-lab, product-showcase posts (n=%d)' % len(sp))
rep('GOLDEN recipe (native 7+ words, lit, not broll)', RECIPE)
rep('ffw>=15 (rule #1)', lambda r: ffw(r) >= 15)
rep('shot 2.0-3.5s (rule #2, runner-up)', lambda r: r.get('shot_median_s') and 2.0 <= r['shot_median_s'] < 3.5)
rep('tiktok_native (rule #6)', lambda r: r['text_style'] == 'tiktok_native')

print('== recipe members')
from collections import Counter
R = sorted([r for r in sp if RECIPE(r)], key=lambda r: -r['reach'])
for r in R:
    print(round(r['reach'], 2), r['account'], r['id'], 'dur', r['duration_s'], 'shot', r['shot_median_s'], 'ffw', ffw(r),
          r['hook'], r['format'], r['framing'], r['grade'], 'Y', round(r['yavg']), r['human'], 'prod', r['product_first_s'], r['transition'], r['audio_mode'], r['cta'])
for k in ['duration_s', 'shot_median_s', 'cuts_per_10s', 'yavg']:
    print(k, 'median', round(st.median([r[k] for r in R if r.get(k) is not None]), 2))
for k in ['human', 'transition', 'audio_mode', 'cta', 'text_place']:
    print(k, dict(Counter(str(r[k]) for r in R)))
print('product_first', dict(Counter('0s' if r['product_first_s'] == 0 else '0.5-2' if r['product_first_s'] < 2 else '2-5' if r['product_first_s'] < 5 else '>5' for r in R)))

print('== startup-reels-lab identity hook (H01)')
cr = [json.loads(l) for l in open('startup-reels-lab/corpus.jsonl', encoding='utf-8')]
cr = [r for r in cr if r.get('views') and r.get('account_median_views_listed')]
for r in cr: r['ratio'] = r['views'] / r['account_median_views_listed']
rep('hook_type = identity', lambda r: r.get('hook_type') == 'identity', pool=cr, key='ratio')
