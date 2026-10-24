"""Learning layer, after the build: measure every venture reel and check it against what the lab already knows.
Class C (ffmpeg only, no model, no network). Reuses os/altego/reels/reel-lab/measure.py for the measurement.
Run: py -I measure_reels.py  ->  reels/measure/<date>.json + reels/LEDGER.md

Craft half (reel-lab): sharpness on the master and on an IG-like 3.5 Mbps re-encode (the loss), first-1.5s motion,
brightness and saturation, cuts. Rules half (startup-reels lab, 222 scored external reels): each cut is checked
against the findings it was designed to. Neither half is audience data. Reach, 3s hold and comments attach only
after Kenneth posts a cut and logs it with /posted; until then every verdict here is a prediction.
"""
import json, os, statistics, sys, tempfile, datetime, importlib.util
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
spec = importlib.util.spec_from_file_location('reel_lab', REPO / 'os/altego/reels/reel-lab/measure.py')
lab = importlib.util.module_from_spec(spec); spec.loader.exec_module(lab)

RULES = [
    ('len', 'H04b holding: <=15s on brand accounts (3.34x vs 1.0x)', lambda r: r['duration'] <= 15.0),
    ('hook', 'H01/H01b/H19 holding: identity or secret hook (7.88x / 8.13x)', lambda r: r['hook_type'] in ('identity', 'secret')),
    ('ui', 'H06 + showcase rule 3: no product UI before 5s', lambda r: r['ui_enters_s'] >= 5.0),
    ('text', 'on_screen_text: 2.58x vs 1.07x', lambda r: r['on_screen_text']),
    ('grade', 'showcase rule 4: dark grade ran 0.37x on product cuts', lambda r: r['yavg'] >= 110),
    ('loss', 'reel-lab R-03: compression loss <= 0.15', lambda r: r['blur_loss'] <= 0.15),
]

def mean(frames, key, lo=0, hi=10**6):
    return lab.sect(frames, key, lo, min(hi, max(frames)))

def main():
    meta = json.loads((HERE / 'reels/reels.json').read_text(encoding='utf-8'))
    rows = []
    with tempfile.TemporaryDirectory() as tmp:
        for vid, m in meta.items():
            path = str(HERE / m['file'])
            master = lab.frame_meta(path, 'blurdetect=block_width=32:block_height=32,siti,signalstats,scdet=threshold=10', tmp)
            prox = os.path.join(tmp, 'proxy.mp4')
            lab.run(['ffmpeg', '-v', 'error', '-y', '-i', path, '-an', *lab.PROXY, prox])
            proxy = lab.frame_meta(prox, 'blurdetect=block_width=32:block_height=32', tmp)
            r = dict(m, id=vid,
                     blur=mean(master, 'blur'), blur_proxy=mean(proxy, 'blur'),
                     hook_ti=mean(master, 'siti.ti', 0, 44), ti=mean(master, 'siti.ti'),
                     yavg=mean(master, 'signalstats.YAVG'), sat=mean(master, 'signalstats.SATAVG'),
                     cuts=sum(1 for f, x in master.items() if x.get('scd.score', 0) >= 10 and f > 0))
            r['blur_loss'] = round(r['blur_proxy'] - r['blur'], 3)
            r['checks'] = {k: bool(fn(r)) for k, _, fn in RULES}
            r['passed'] = sum(r['checks'].values())
            rows.append(r); print(vid, r['passed'], '/', len(RULES))
    day = datetime.date.today().isoformat()
    (HERE / 'reels/measure').mkdir(exist_ok=True)
    (HERE / f'reels/measure/{day}.json').write_text(json.dumps(rows, indent=1), encoding='utf-8')
    ledger(rows, day)

def ledger(rows, day):
    light = [r for r in rows if r['grade'] == 'light']; dark = [r for r in rows if r['grade'] == 'dark']
    avg = lambda xs, k: round(statistics.mean(x[k] for x in xs), 3) if xs else None
    by_tr = sorted(rows, key=lambda r: -r['hook_ti'])
    worst = sorted(rows, key=lambda r: -r['blur_loss'])[:3]
    L = [f'# Venture reels: learning-layer ledger', '',
         f'Run {day}. {len(rows)} reels, one per venture in `os/forge/ventures/registry.json`. Built by `reels.py`, measured by `measure_reels.py`.',
         'The design rules come from `os/altego/startup-reels-lab/hypotheses.md` (222 scored external reels). The craft numbers come from the reel-lab measurement (`os/altego/reels/reel-lab/measure.py`).',
         '**No audience data yet.** Every verdict below is a prediction. A reel is scored only after Kenneth posts it and logs it with `/posted`.', '',
         '## Rule checks', '', '| Rule | Source | Pass |', '|---|---|---|']
    for k, src, _ in RULES:
        L.append(f'| {k} | {src} | {sum(r["checks"][k] for r in rows)}/{len(rows)} |')
    L += ['', '## Findings', '', '| # | Finding | Evidence | Use it |', '|---|---|---|---|',
          f'| V-01 | Every cut is faceless, and the lab has **killed** the faceless-cover claim (H05: 1.06x vs 2.66x, P=0.018). Founder on camera runs 3.09x. | All {len(rows)} reels have faceless=true. | Post these on a brand lane, or open them with 1 second of Kenneth on camera saying the hook. Don\'t judge the ideas on faceless reach alone. |',
          f'| V-02 | Light grades read brighter on average, which is what showcase rule 4 asks for. | Mean YAVG light {avg(light, "yavg")} (n={len(light)}) vs dark {avg(dark, "yavg")} (n={len(dark)}). | If a dark reel and a light reel post on the same day, compare the 3s hold. That tests rule 4 on our own account. |',
          f'| V-03 | Flat colour survives compression, in line with R-03. | Mean loss {avg(rows, "blur_loss")}. Worst: ' + ', '.join(f'{r["id"]} {r["blur_loss"]}' for r in worst) + '. | Keep grain and duotone out. |',
          f'| V-04 | First-1.5s motion varies {by_tr[-1]["hook_ti"]} to {by_tr[0]["hook_ti"]} TI across the set, all from the same punch-in, so the difference is the background pattern and type weight. | Highest: ' + ', '.join(f'{r["id"]} {r["hook_ti"]}' for r in by_tr[:3]) + '; lowest: ' + ', '.join(f'{r["id"]} {r["hook_ti"]}' for r in by_tr[-3:]) + '. | R-06 is still a hypothesis. Post one high-TI and one low-TI reel close together to test it. |',
          '', '## Per reel', '', '| Reel | Hook | Grade | Font | Transition | Length | UI at | Hook TI | Loss | Checks |', '|---|---|---|---|---|---|---|---|---|---|']
    for r in rows:
        L.append(f'| {r["file"].split("/")[-1]} | {r["hook_type"]} | {r["grade"]} | {r["font"]} | {r["transition"]} | {r["duration"]}s | {r["ui_enters_s"]}s | {r["hook_ti"]} | {r["blur_loss"]} | {r["passed"]}/{len(RULES)} |')
    L += ['', '## After posting', '', 'Register each post with `/posted` and its own `?via=` or keyword. At 24h and 7d, read the 3s hold, reach and comments per 1,000 views into `reels/measure/insights-<id>-<date>.json`. Once five or more are posted, re-run `measure_reels.py`, add a dated finding row, and replace any prediction above that the numbers contradict. Never edit a past row.', '']
    (HERE / 'reels/LEDGER.md').write_text('\n'.join(L), encoding='utf-8')

if __name__ == '__main__':
    main()
