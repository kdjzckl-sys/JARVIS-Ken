# Score every watched reel against its own account's median (startup-reels-lab method) and test mechanic cells.
# usage: python -I analyze.py            -> writes cells.json and prints a table
# reach = views / median views of the account's last ~35 listed posts. Cells with n<5 are "not evidence".
# P(better) = bootstrap probability that the cell's median log-reach beats the rest's. Gate (same as startup-reels-lab):
# holding = n>=5, >=3 accounts, P>=0.90 (or <=0.10 for a laggard). Otherwise open. Nothing here is causal.
import sys, os, json, math, random, statistics
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
rows = [json.loads(l) for l in open(os.path.join(HERE, 'corpus.jsonl'), encoding='utf-8') if l.strip()]
# an account baseline needs >= 9 listed posts (archetype_yt has 2: its "median" is 5 views, so it is excluded)
scored = [r for r in rows if r.get('reach') is not None and r.get('labeled') and r.get('lab_confidence') != 'low'
          and (r.get('acct_n_listed') or 0) >= 9]
NO_OUT = '--no-outliers' in sys.argv   # robustness: drop posts above 20x (likely boosted or once-off)
if NO_OUT:
    scored = [r for r in scored if r['reach'] <= 20]
random.seed(20261028)


def dur_bucket(d):
    if d is None: return None
    return '<=15s' if d <= 15 else '15-30s' if d <= 30 else '30-60s' if d <= 60 else '>60s'


def shot_bucket(s):
    if s is None: return None
    return '<1s' if s < 1 else '1-2s' if s < 2 else '2-3.5s' if s < 3.5 else '3.5-8s' if s < 8 else 'one_take(>=8s)'


def prod_bucket(p):
    if p in (None, '', 'null'): return 'never'
    try: p = float(p)
    except Exception: return None
    return '0-0.5s' if p <= 0.5 else '0.5-3s' if p <= 3 else '3-6s' if p <= 6 else '>6s'


FEATURES = {
    'hook_type': lambda r: r.get('lab_hook_type'),
    'format': lambda r: r.get('lab_format'),
    'first_frame': lambda r: r.get('lab_first_frame'),
    'person': lambda r: r.get('lab_person'),
    'speaks_to_camera': lambda r: r.get('lab_speaks_to_camera'),
    'text_style': lambda r: r.get('lab_text_style'),
    'text_amount': lambda r: r.get('lab_text_amount'),
    'grade': lambda r: r.get('lab_grade'),
    'share_mechanic': lambda r: r.get('lab_share_mechanic'),
    'in_series': lambda r: 'yes' if (r.get('lab_series_marker') or '').strip() else 'no',
    'has_cta': lambda r: 'yes' if (r.get('lab_cta') or '').strip() else 'no',
    'audio': lambda r: r.get('audio') if r.get('audio') != 'UNMEASURED' else None,
    'duration': lambda r: dur_bucket(r.get('duration_s')),
    'median_shot': lambda r: shot_bucket(r.get('median_shot_s')),
    'product_first': lambda r: prod_bucket(r.get('lab_product_first_s')),
    'hook_text_at_0s': lambda r: 'yes' if (r.get('lab_hook_text_0s') or '') not in ('', 'UNREADABLE') else 'no',
    'hook_words_0s': lambda r: words_bucket(r.get('lab_hook_text_0s')),
    'face_plus_line': lambda r: 'yes' if (r.get('lab_first_frame') == 'face' and words_bucket(r.get('lab_hook_text_0s')) in ('8-14', '15+')) else 'no',
}


def words_bucket(t):
    if t in (None, 'UNREADABLE'): return None
    n = len([w for w in str(t).split() if w.strip()])
    return '0' if n == 0 else '1-7' if n <= 7 else '8-14' if n <= 14 else '15+'


def lg(x): return math.log(max(x, 1e-4))


def boot_p(a, b, it=2000):
    if not a or not b: return None
    wins = 0
    for _ in range(it):
        sa = [random.choice(a) for _ in a]; sb = [random.choice(b) for _ in b]
        if statistics.median(sa) > statistics.median(sb): wins += 1
    return round(wins / it, 3)


cells = []
for fname, fn in FEATURES.items():
    vals = {}
    for r in scored:
        v = fn(r)
        if v in (None, ''): continue
        vals.setdefault(v, []).append(r)
    for v, rs in vals.items():
        rest = [r for r in scored if fn(r) not in (None, '', v)]
        if not rest: continue
        a = [lg(r['reach']) for r in rs]; b = [lg(r['reach']) for r in rest]
        accts = sorted(set(r['acct'] for r in rs))
        med_c = statistics.median(r['reach'] for r in rs); med_r = statistics.median(r['reach'] for r in rest)
        # within-account: accounts with posts on both sides
        agree = 0; k = 0
        for ac in set(r['acct'] for r in scored):
            ins = [r['reach'] for r in rs if r['acct'] == ac]
            outs = [r['reach'] for r in rest if r['acct'] == ac]
            if ins and outs:
                k += 1
                if (statistics.median(ins) > statistics.median(outs)) == (med_c > med_r): agree += 1
        lr = [r['like_rate'] for r in rs if r.get('like_rate') is not None]
        sr = [r['share_rate'] for r in rs if r.get('share_rate') is not None]
        sv = [r['save_rate'] for r in rs if r.get('save_rate') is not None]
        p = boot_p(a, b)
        n = len(rs)
        status = 'not evidence (n<5)' if n < 5 else (
            'holding' if (len(accts) >= 3 and p is not None and (p >= 0.90 or p <= 0.10)) else 'open')
        cells.append({'feature': fname, 'value': v, 'n': n, 'accounts': len(accts), 'acct_list': accts,
                      'median_reach': round(med_c, 2), 'median_reach_rest': round(med_r, 2),
                      'effect': round(med_c / med_r, 2) if med_r else None, 'p_better': p,
                      'within_k': k, 'within_agree': agree,
                      'breakout_rate': round(sum(1 for r in rs if r['reach'] >= 2) / n, 2),
                      'median_like_rate': round(statistics.median(lr), 4) if lr else None,
                      'median_share_rate': round(statistics.median(sr), 4) if sr else None,
                      'median_save_rate': round(statistics.median(sv), 4) if sv else None,
                      'status': status})
json.dump({'n_scored': len(scored), 'n_rows': len(rows),
           'accounts': sorted(set(r['acct'] for r in scored)), 'cells': cells},
          open(os.path.join(HERE, 'cells_no_outliers.json' if NO_OUT else 'cells.json'), 'w', encoding='utf-8'),
          indent=1, ensure_ascii=False)
print('scored', len(scored), 'of', len(rows), 'base breakout', round(sum(1 for r in scored if r['reach'] >= 2) / max(len(scored), 1), 2))
for c in sorted(cells, key=lambda c: (c['feature'], -c['n'])):
    print(f"{c['feature']:16} {str(c['value'])[:24]:24} n={c['n']:3} ac={c['accounts']} reach={c['median_reach']:6} rest={c['median_reach_rest']:6} eff={c['effect']} P={c['p_better']} wk={c['within_agree']}/{c['within_k']} bo={c['breakout_rate']} lr={c['median_like_rate']} sr={c['median_share_rate']} sv={c['median_save_rate']} {c['status']}")
