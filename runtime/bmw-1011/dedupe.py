"""Usage: python runtime/bmw-1011/dedupe.py "Company A" "Company B" ...
Rebuilds the corpus on every call: every company in every CSV under JARVIS/wiki/raw/agents/bmw/
plus every deal in areas/auctus/lambo/deals.json. Exact normalized-stem match = DUPE;
whole-word containment either way = NEAR (a human judges). Substring-only dedupe is retired."""
import csv, glob, json, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SUF = r'\b(inc|incorporated|llc|l\.l\.c|corp|corporation|co|company|ltd|limited|lp|l\.p|llp|pllc|pc|p\.c|holdings?|group|the|plc|na|usa|us)\b'


def stem(s):
    s = (s or '').lower()
    s = re.sub(r'\(.*?\)', '', s)
    s = s.replace('&', ' and ')
    s = re.sub(r'[^a-z0-9 ]', ' ', s)
    s = re.sub(SUF, ' ', s)
    return re.sub(r'\s+', ' ', s).strip()


corp = {}
for f in glob.glob(os.path.join(ROOT, 'JARVIS', 'wiki', 'raw', 'agents', 'bmw', '*.csv')):
    try:
        with open(f, encoding='utf-8-sig', errors='replace') as fh:
            for r in csv.DictReader(fh):
                n = r.get('company') or ''
                if n.strip():
                    corp.setdefault(stem(n), os.path.basename(f))
    except Exception as e:
        print('WARN', f, e, file=sys.stderr)
try:
    d = json.load(open(os.path.join(ROOT, 'areas', 'auctus', 'lambo', 'deals.json'), encoding='utf-8-sig'))
    deals = d if isinstance(d, list) else d.get('deals', list(d.values()) if isinstance(d, dict) else [])
    for x in deals:
        if isinstance(x, dict):
            n = x.get('company') or x.get('title') or x.get('name') or ''
            if n.strip():
                corp.setdefault(stem(n), 'deals.json')
except Exception as e:
    print('WARN deals.json', e, file=sys.stderr)

if len(sys.argv) == 1:
    print(f'corpus stems: {len(corp)}')
    sys.exit(0)
for name in sys.argv[1:]:
    s = stem(name)
    if s in corp:
        print(f'DUPE  | {name} | stem="{s}" | in {corp[s]}')
        continue
    pad = f' {s} '
    near = [f'{c} ({corp[c]})' for c in corp if len(c) > 3 and len(s) > 3 and (f' {c} ' in pad or pad in f' {c} ')]
    print(f'{"NEAR " if near else "CLEAR"} | {name} | stem="{s}"' + (f' | near: {near[:6]}' if near else ''))
