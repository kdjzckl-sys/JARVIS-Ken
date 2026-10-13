import json, sys
p = sys.argv[1] if len(sys.argv) > 1 else 'C:/Users/lionelke/Downloads/JARVIS/runtime/bmw-1010/keep.json'
d = json.load(open(p, encoding='utf-8'))
print(len(d))
rows = []
for acc, r in d.items():
    ppl = '; '.join(f"{x['n']} [{x.get('c') or ','.join(x.get('r', []))}]" for x in r.get('people', [])[:2])
    rows.append((r.get('industry', ''), f"{r['name']} | {r['city']}, {r['state']} | {r.get('industry','')} | {r.get('sold')}/{r.get('offered')} | fs {r.get('dateFirstSale')} | f {r.get('fdate')} {r.get('form')} | n{r.get('ninv')} | ph {r.get('phone')} | {acc} cik{r['cik']} | {ppl}"))
rows.sort()
for _, s in rows:
    print(s)
