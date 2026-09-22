"""Dyno cadence pass: the gates a shape-check cannot see.

1. EMAIL PROVENANCE. A structurally valid address is not a verified one. BMW
   labels its own findings in the notes ("EMAIL IS PATTERN-MATCHED NOT
   VERIFIED"). Only `verified` routes -- same rule bosch's sidecar carries.
2. NJ/NY FOOTPRINT. Blank fails, it does not pass.
3. COMPETITOR. A firm that already SELLS AI implementation is not a prospect
   (the Wiss & Company finding, bmw/state.md 2026-09-16).
Deterministic, Class C.
"""
import json, re, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(os.path.join(ROOT, 'runtime/dyno-cadence-cleared.json'), encoding='utf-8'))

NEG_PROV = [
    r'email is pattern-?matched not verified',
    r'pattern-?matched,? not verified',
    r'email.{0,40}\bguessed\b',
    r'\bemail\b.{0,30}\binferred\b',
    r'pattern never substituted',
]
POS_PROV = [
    r'email is verified not patterned',
    r'email verified',
    r'\bemail\b.{0,60}\bpublished\b',
    r'address is verified',
    r'email both (?:caught|printed|on)\b',
    r'(?:direct dial and email|phone and email|mobile.{0,20}and email) both',
    r'\bemail\b.{0,60}\bon (?:his|her|their) own bio page',
    r'verified on (?:his|her|their) own bio page',
]

NJNY = [
    r'\bNJ\b', r'\bNY\b', r'New Jersey', r'New York',
]
OUT_OF_FOOTPRINT_HINT = [r'\bFL\b', r'\bTX\b', r'\bCA\b', r'Tampa', r'Houston', r'Miami',
                         r'San Antonio', r'Boca Raton', r'San Francisco', r'Jacksonville']

COMPETITOR = [
    r'AI innovation arm', r'sells? AI implementation', r'AI readiness assessment',
    r'\bAI (?:practice|arm|lab)\b', r'in-house AI (?:product|arm)',
]

IN_HOUSE_ENG = [r'in-house eng(?:ineering)? team\b(?!\s*(?:found|:?\s*none))']


def has(pats, text, flags=re.I):
    for p in pats:
        m = re.search(p, text, flags)
        if m:
            return m.group(0)
    return None


def footprint(notes, row):
    """NJ/NY footprint, verified from the row's own evidence. Blank FAILS."""
    txt = notes + ' ' + (row.get('title') or '') + ' ' + (row.get('subtitle') or '')
    # trailing location is the BMW convention: "... · New York, NY"
    tail = re.findall(r'([A-Z][A-Za-z\.\- ]+),\s*(NJ|NY)\b', notes)
    if tail:
        return 'OK', '%s, %s' % tail[-1]
    if has(NJNY, txt):
        return 'weak', has(NJNY, txt)
    return 'FAIL-blank', None


rows = []
for r in C:
    notes = r.get('notes') or ''
    out = {'id': r['id'], 'title': r['title'], 'subtitle': r.get('subtitle'),
           'stage': r['stage'], 'source': r.get('source'),
           'fit': (r.get('qual') or {}).get('fit'),
           'band': (r.get('qual') or {}).get('band'),
           'channels': r['channels'], 'routed_to': list(r['routed_to']),
           'drops': []}

    # --- gate 1: email provenance
    if 'cruise' in out['routed_to']:
        neg = has(NEG_PROV, notes)
        pos = has(POS_PROV, notes)
        if neg:
            out['routed_to'].remove('cruise')
            out['drops'].append(('cruise', 'email-pattern-matched-not-verified: "%s"' % neg))
        elif pos:
            out['email_provenance'] = pos
        else:
            out['routed_to'].remove('cruise')
            out['drops'].append(('cruise', 'email-provenance-unstated (no first-party observation claimed)'))

    # --- gate 2: footprint
    fv, floc = footprint(notes, r)
    out['footprint'] = fv
    out['loc'] = floc
    if fv.startswith('FAIL'):
        for c in list(out['routed_to']):
            out['routed_to'].remove(c)
            out['drops'].append((c, 'footprint-unverifiable (NJ/NY gate: blank fails)'))

    # --- gate 3: competitor
    comp = has(COMPETITOR, notes)
    if comp:
        for c in list(out['routed_to']):
            out['routed_to'].remove(c)
            out['drops'].append((c, 'competitor-sells-AI-implementation: "%s"' % comp))

    rows.append(out)

json.dump(rows, open(os.path.join(ROOT, 'runtime/dyno-cadence-final.json'), 'w',
                     encoding='utf-8'), indent=1)

routed = [r for r in rows if r['routed_to']]
print('after gates: %d leads routed' % len(routed))
for ch in ('cruise', 'apex', 'paddock', 'spark'):
    n = [r for r in routed if ch in r['routed_to']]
    print('  %-8s %d' % (ch, len(n)))
print('\n--- DROPS ---')
for r in rows:
    for c, why in r['drops']:
        print('  %-45s %-8s %s' % (r['id'], c, why))
print('\n--- footprint verdicts ---')
import collections
print(collections.Counter(r['footprint'] for r in rows))
