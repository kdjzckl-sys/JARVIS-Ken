import json, re, collections, sys
sys.path.insert(0, 'runtime/bmw-nightly')
R = 'areas/auctus/bmw/'
tonight = collections.Counter()
for r in json.load(open('runtime/bmw-nightly/re-1109/dos_counts.json')):
    tonight[r['business_name'].strip().upper()] += int(r['n'])
pools = {}
for d in ('1012', '1019', '1026', '1102'):
    p = json.load(open(R + f'_pool_{d}.json'))
    pools[d] = {c['name']: c for reg in p.values() for c in reg}
sliced = set()
for w in ('w1', 'w2'):
    for line in open(f'runtime/bmw-nightly/re-1102-{w}.txt', encoding='utf-8'):
        sliced.add(line.split(' | ')[0].strip().upper())
# corpus stems
import csv, glob
STOP = {"llc","inc","lp","l","p","corp","corporation","co","company","the","group","realty","real","estate","realtors","realtor","associates","assoc","ltd","and","of","properties","property","homes","home","agency","brokerage","brokers","ny","new","york"}
def stem(n):
    n = re.sub(r"[^a-z0-9 ]", " ", n.lower()); return " ".join(t for t in n.split() if t not in STOP)
names = set(l.strip() for l in open('runtime/bmw-nightly/corpus-names.txt', encoding='utf-8') if l.strip())
for f in glob.glob("JARVIS/wiki/raw/agents/bmw/*.csv"):
    try:
        for r in csv.DictReader(open(f, encoding="utf-8-sig", errors="ignore")):
            c = (r.get("company") or "").strip()
            if c: names.add(c)
    except Exception: pass
d = json.load(open("areas/auctus/lambo/deals.json", encoding="utf-8-sig"))
items = d if isinstance(d, list) else d.get("deals", list(d.values()))
for x in items:
    if isinstance(x, dict):
        c = (x.get("company") or x.get("name") or "").strip()
        if c: names.add(c)
cstems = {stem(n) for n in names if stem(n)}
def county(z):
    p = z[:3]
    if p in ('110','115') or p == '117' and z < '11780': return 'Nassau' if p != '117' or z < '11760' else 'Suffolk'
    if p in ('117','118','119'): return 'Suffolk'
    if p in ('105','106','107','108'): return 'Westchester'
    if p == '109': return 'Rockland/Orange'
    return None
out = []
for nm, c in pools['1102'].items():
    if nm in sliced: continue
    cty = county(c['zip'])
    if not cty: continue
    if stem(nm) in cstems: continue
    n_now = tonight.get(nm, 0)
    if not (10 <= n_now <= 45) or c['offices'] > 3 or not c['broker_of_record']: continue
    hist = {d: pools[d][nm]['n'] for d in pools if nm in pools[d]}
    base_d = min(hist); delta = n_now - hist[base_d]
    out.append(dict(name=nm, county=cty, n_now=n_now, base=f"{base_d}:{hist[base_d]}", delta=delta, city=c['city'], zip=c['zip'], addr=c['addr'], offices=c['offices'], bor=c['broker_of_record']))
out.sort(key=lambda x: (-x['delta'], -x['n_now']))
print(len(out), collections.Counter(o['county'] for o in out))
json.dump(out, open('runtime/bmw-nightly/re-1109/cands.json', 'w'), indent=0)
for o in out[:70]:
    print(f"{o['delta']:+d} {o['n_now']:>3} {o['base']:>8} | {o['name']} | {o['addr']}, {o['city']} {o['zip']} ({o['county']}) | off {o['offices']} | {', '.join(o['bor'])}")
