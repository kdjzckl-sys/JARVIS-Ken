"""Dedupe check against the whole BMW corpus + deals.json. Usage: python dd.py "Firm A" "Firm B" ...
Prints DUP (exact or normalized-stem match) or CLEAR per name. Also flags near-matches sharing the first stem token."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(HERE, 'corpus.json')))
EXACT, STEMS = set(C['exact']), set(C['stems'])
SUF = {'llc', 'lp', 'inc', 'management', 'capital', 'partners', 'group', 'advisors', 'advisers', 'co', 'the', 'corp',
       'corporation', 'holdings', 'investment', 'investments', 'equity', 'ltd', 'fund', 'gp', 'private', 'company',
       'and', 'of', 'lllp', 'llp', 'pllc', 'pc', 'securities', 'associates', 'ventures', 'growth', 'mgmt'}


def stem(n):
    return ' '.join(x for x in re.findall(r"[a-z0-9]+", n.lower().replace('&', ' and ')) if x not in SUF)


for n in sys.argv[1:]:
    s = stem(n)
    if n.lower().strip() in EXACT or (s and s in STEMS):
        print('DUP   |', n, '| stem:', s)
        continue
    first = s.split()[0] if s else ''
    near = [x for x in STEMS if first and len(first) > 3 and x.split() and x.split()[0] == first]
    print(('NEAR  |' if near else 'CLEAR |'), n, ('| near: ' + '; '.join(near[:5])) if near else '')
