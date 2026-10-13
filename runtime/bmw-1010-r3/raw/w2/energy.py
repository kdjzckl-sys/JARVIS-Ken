import json, re
P = ['C:/Users/lionelke/Downloads/JARVIS/runtime/bmw-1010/docs.json',
     'C:/Users/lionelke/Downloads/JARVIS/runtime/bmw-1010-r3/raw/w2/docs.json']
IND = {'Other Energy', 'Oil and Gas', 'Electric Utilities', 'Coal Mining', 'Commercial', 'Other Real Estate', 'Insurance', 'Other Banking and Financial Services'}
FUNDRX = re.compile(r'\b(fund|feeder|master|spv|series [a-z0-9]+ of|investors|co-invest|coinvest|opportunit|offshore|aggregator|portfolio|reit|trust|vehicle|capital partners|equity partners|credit|lending|notes|income|dst|lp|l\.p\.?|solar \d|project|properties|property|realty|apartments|owner|propco|\d{2,} )\b', re.I)
seen = set()
for p in P:
    d = json.load(open(p, encoding='utf-8'))
    for acc, r in d.items():
        if r.get('err') or r.get('state') not in ('NJ', 'NY'):
            continue
        if r.get('industry') not in IND or r.get('fundType'):
            continue
        if FUNDRX.search(r.get('name', '')):
            continue
        if r['cik'] in seen:
            continue
        seen.add(r['cik'])
        ppl = '; '.join(f"{x['n']} [{x.get('c') or ','.join(x.get('r', []))}]" for x in r.get('people', [])[:2])
        print(f"{r['name']} | {r['city']}, {r['state']} | {r['industry']} | {r.get('sold')}/{r.get('offered')} | fs {r.get('dateFirstSale')} | f {r.get('fdate')} {r.get('form')} | n{r.get('ninv')} | ph {r.get('phone')} | {acc} | {ppl}")
