import csv, sys, collections, importlib.util
spec = importlib.util.spec_from_file_location('phones', 'C:/Users/lionelke/Downloads/JARVIS/bin/enrich/phones.py')
ph = importlib.util.module_from_spec(spec); spec.loader.exec_module(ph)
paths = ['C:/Users/lionelke/Downloads/JARVIS/JARVIS/wiki/raw/agents/bmw/2026-11-15-pe-vc-niches.csv',
         'C:/Users/lionelke/Downloads/JARVIS/os/auctus/2026-11-15-pe-vc-niches/2026-11-15-pe-vc-niches.csv']
for p in paths:
    rows = list(csv.DictReader(open(p, encoding='utf-8-sig')))
    cols = list(rows[0].keys())
    for r in rows:
        old = r['market_tier']
        new = ph.market_tier(r['hq_state'])
        if old != new and old not in ('Tri-State', 'primary', 'secondary', 'unknown'):
            r['notes'] = (r['notes'] + ' | region label: ' + old).strip(' |')
        r['market_tier'] = new
    with open(p, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, cols); w.writeheader(); w.writerows(rows)
    print(p.split('/')[-4:], len(rows), dict(collections.Counter(r['market_tier'] for r in rows)))
