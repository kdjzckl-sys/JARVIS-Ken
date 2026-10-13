import json, sys
d = json.load(open('C:/Users/lionelke/Downloads/JARVIS/runtime/bmw-1010/docs.json', encoding='utf-8'))
want = sys.argv[1] if len(sys.argv) > 1 else 'Venture Capital Fund'
rows = []
for acc, r in d.items():
    if r.get('fundType') != want:
        continue
    if r.get('state') not in ('NY', 'NJ'):
        continue
    ppl = '; '.join(f"{p.get('n')} [{p.get('c') or ','.join(p.get('r') or [])}]" for p in (r.get('people') or [])[:5])
    rows.append((r.get('fdate'), r.get('form'), r.get('name'), r.get('city'), r.get('state'), r.get('phone'), r.get('sold'), r.get('offered'), r.get('dateFirstSale'), r.get('yoi'), acc, r.get('cik'), ppl))
rows.sort(key=lambda x: (x[2] or ''))
for x in rows:
    print(' | '.join(str(v) for v in x))
print(len(rows))
