"""Usage: python -I runtime/bmw-1010-r3/dedupe.py "Company A" "Company B" ...
Exact normalized-stem match against every BMW CSV + deals.json -> DUPE (with source file).
NEAR = whole-word containment either way; a human judges NEAR hits.
First run (or --rebuild) builds corpus.json from the live corpus."""
import json, os, re, sys, glob, csv
OUT = os.path.dirname(os.path.abspath(__file__))
R = 'C:/Users/lionelke/Downloads/JARVIS'
SUF = r'\b(inc|incorporated|llc|l\.l\.c|corp|corporation|co|company|ltd|limited|lp|l\.p|llp|pllc|pc|p\.c|holdings?|group|the|plc|na|usa|us)\b'


def stem(s):
    s = s.lower(); s = re.sub(r'\(.*?\)', '', s); s = s.replace('&', ' and ')
    s = re.sub(r'[^a-z0-9 ]', ' ', s); s = re.sub(SUF, ' ', s); s = re.sub(r'\s+', ' ', s).strip()
    return s


def build():
    corp = {}
    for f in glob.glob(os.path.join(R, 'JARVIS', 'wiki', 'raw', 'agents', 'bmw', '*.csv')):
        src = os.path.basename(f)
        for row in csv.DictReader(open(f, encoding='utf-8', errors='ignore')):
            c = (row.get('company') or '').strip()
            if c:
                corp.setdefault(stem(c), src)
                for m in re.findall(r'\(([^)]*)\)', c):
                    corp.setdefault(stem(m.replace('legal entity:', '').replace('dba', '')), src)
    dj = json.load(open(os.path.join(R, 'areas', 'auctus', 'lambo', 'deals.json'), encoding='utf-8'))
    deals = dj if isinstance(dj, list) else dj.get('deals', dj)
    if isinstance(deals, dict):
        deals = list(deals.values())
    for d in deals:
        c = (d.get('company') or d.get('name') or '') if isinstance(d, dict) else ''
        if c:
            corp.setdefault(stem(c), 'deals.json')
    corp.pop('', None)
    json.dump(corp, open(os.path.join(OUT, 'corpus.json'), 'w'))
    return corp


args = sys.argv[1:]
cp = os.path.join(OUT, 'corpus.json')
if '--rebuild' in args or not os.path.exists(cp):
    corp = build(); args = [a for a in args if a != '--rebuild']
    print('corpus stems', len(corp))
else:
    corp = json.load(open(cp))
for name in args:
    s = stem(name)
    if s in corp:
        print(f'DUPE  | {name} | stem="{s}" | in {corp[s]}'); continue
    pad = f' {s} '
    near = [f'{c} ({corp[c]})' for c in corp if len(c) > 3 and len(s) > 3 and (f' {c} ' in pad or pad in f' {c} ')]
    print(f'{"NEAR " if near else "CLEAR"} | {name} | stem="{s}"' + (f' | near: {near[:5]}' if near else ''))
