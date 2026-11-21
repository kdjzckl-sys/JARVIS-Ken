import json, os
OUT = os.path.dirname(os.path.abspath(__file__))
k = json.load(open(os.path.join(OUT, 'keep.json')))
SKIPTECH = set(['Other Technology', 'Biotechnology', 'Computers', 'Telecommunications'])
rows = sorted(k.items(), key=lambda x: x[1].get('industry', ''))
n = 0
for a, v in rows:
    if v.get('industry') in SKIPTECH:
        continue
    n += 1
    ppl = '; '.join(p['n'] + '(' + '/'.join(p['r']) + ')' for p in v.get('people', [])[:3])
    print(f"{a} | {v['name'][:45]} | {v['city']},{v['state']} | {v['industry'][:24]} | rev {v['rev'][:20]} | sold {v['sold']} of {v['offered']} | 1st {v['dateFirstSale']} | f {v['fdate']} {v['form']} | yoi {v.get('yoi')} | ph {v['phone']} | {ppl[:100]}")
print('NONTECH', n, 'TECH', len(rows) - n)
