"""Usage: python runtime/bmw-1010/dedupe_check.py "Company A" "Company B" ...
Exact-name + normalized-stem dedupe against every BMW CSV + deals.json (corpus_stems.json).
Also prints NEAR hits where one stem's whole-word token run contains the other (for a human to judge)."""
import json, os, re, sys
OUT = os.path.dirname(os.path.abspath(__file__))
corp = json.load(open(os.path.join(OUT, 'corpus_stems.json')))
cs = set(corp)
SUF = r'\b(inc|incorporated|llc|l\.l\.c|corp|corporation|co|company|ltd|limited|lp|l\.p|llp|pllc|pc|p\.c|holdings?|group|the|plc|na|usa|us)\b'
def stem(s):
    s = s.lower(); s = re.sub(r'\(.*?\)', '', s); s = s.replace('&', ' and ')
    s = re.sub(r'[^a-z0-9 ]', ' ', s); s = re.sub(SUF, ' ', s); s = re.sub(r'\s+', ' ', s).strip()
    return s
for name in sys.argv[1:]:
    s = stem(name)
    if s in cs:
        print(f'DUPE  | {name} | stem="{s}"'); continue
    pad = f' {s} '
    near = [c for c in corp if len(c) > 3 and len(s) > 3 and (f' {c} ' in pad or pad in f' {c} ')]
    print(f'{"NEAR " if near else "CLEAR"} | {name} | stem="{s}"' + (f' | near: {near[:6]}' if near else ''))
