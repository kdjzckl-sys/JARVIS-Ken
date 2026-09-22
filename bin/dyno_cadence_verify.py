"""Dyno cadence pass: re-verify each channel slot on the straggler queue.

Nothing is trusted for being populated. Deterministic, Class C.
"""
import json, re, os, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Q = json.load(open(os.path.join(ROOT, 'runtime/dyno-cadence-queue.json'), encoding='utf-8'))

# ---- status words an enrichment VERDICT leaves where a value belongs
STATUS_WORDS = {'not-found', 'notfound', 'none-found', 'nonefound', 'guessed',
                'pattern-matched', 'patternmatched', 'unknown', 'n/a', 'na',
                'none', 'tbd', 'pending', 'unverified', 'verified', 'missing',
                'no', 'null', ''}

# ---- placeholder local-parts, incl. concatenated forms (09-17 fix, kept)
PLACEHOLDER_RE = re.compile(
    r'^(first|last|f|l)?(initial|name)?(first|last|name|initial)*$|'
    r'^(firstname|lastname|firstinitial|lastinitial|firstinitiallast|'
    r'flast|fllast|firstlast|firstl|first_initial|first\.last|first-last|'
    r'yourname|name|email|contact|info_at)$')


def clean(v):
    return (v or '').strip()


def verify_email(v, row):
    v = clean(v)
    if not v:
        return 'absent', None
    lv = v.lower()
    if lv in STATUS_WORDS:
        return 'status-string', None
    if not re.match(r'^[^@\s]+@[^@\s]+\.[a-z]{2,}$', lv):
        return 'malformed', None
    local, domain = lv.split('@', 1)
    if PLACEHOLDER_RE.match(local.replace('.', '').replace('-', '').replace('_', '')):
        return 'unsubstituted-template', None
    if PLACEHOLDER_RE.match(local):
        return 'unsubstituted-template', None
    # concatenated placeholder detection: local made only of name-part words
    stripped = re.sub(r'(first|last|initial|name)', '', local)
    if stripped == '' or (len(stripped) <= 1 and len(local) > 6):
        return 'unsubstituted-template', None
    return 'OK', v


def dm_name(row):
    """Decision maker named in subtitle, e.g. 'Jane Doe - Owner'."""
    sub = row.get('subtitle') or ''
    sub = sub.replace('Â·', '|').replace('·', '|')
    head = re.split(r'[|\-—,]', sub)[0].strip()
    parts = [re.sub(r'[^A-Za-z]', '', p) for p in head.split()]
    parts = [p for p in parts if len(p) > 1]
    if len(parts) < 2:
        return None
    return parts[0].lower(), parts[-1].lower()


def verify_linkedin(v, row):
    v = clean(v)
    if not v:
        return 'absent', None
    lv = v.lower()
    if lv in STATUS_WORDS:
        return 'status-string', None
    m = re.search(r'linkedin\.com/in/([a-z0-9\-%]+)', lv)
    if not m:
        if 'linkedin.com/company' in lv or 'linkedin.com/school' in lv:
            return 'company-page-not-person', None
        return 'not-a-person-url', None
    slug = m.group(1)
    nm = dm_name(row)
    if not nm:
        return 'no-named-dm', None
    first, last = nm
    hasf, hasl = first in slug, last in slug
    if hasf and hasl:
        return 'OK', v
    if hasl:
        return 'partial-lastname-only', None
    if hasf:
        return 'partial-firstname-only', None
    return 'name-mismatch', None


def verify_social(v, row, kind):
    v = clean(v)
    if not v:
        return 'absent', None
    lv = v.lower()
    if lv in STATUS_WORDS:
        return 'status-string', None
    handle = re.sub(r'^.*?(instagram|twitter|x)\.com/', '', lv).strip('/@')
    handle = handle.split('?')[0]
    if not handle:
        return 'malformed', None
    nm = dm_name(row)
    if not nm:
        return 'brand-handle-no-named-dm', None
    first, last = nm
    if first in handle.replace('_', '').replace('.', '') and last in handle.replace('_', '').replace('.', ''):
        return 'OK', v
    return 'brand-handle-not-person', None


COLD_PREFIX = ('cold-', 'cold_')


def verify_referral(v, row):
    v = clean(v)
    if not v:
        return 'absent', None
    lv = v.lower()
    if lv in STATUS_WORDS:
        return 'status-string', None
    if lv.startswith(COLD_PREFIX):
        return 'cold-research-annotation', None
    # a real referral must name a HUMAN mutual, not a population
    if re.search(r'\bnetwork\b|\balumni\b|\bassociation\b|\bcommunity\b|\bgroup of\b', lv) \
            and not re.search(r'\b[A-Z][a-z]+ [A-Z][a-z]+\b', v):
        return 'population-not-a-named-mutual', None
    if re.search(r'\b[A-Z][a-z]+ [A-Z][a-z]+\b', v):
        return 'OK', v
    return 'no-named-mutual', None


def verify_phone(v, row):
    v = clean(v)
    if not v:
        return 'absent', None
    digits = re.sub(r'\D', '', v)
    if len(digits) not in (10, 11):
        return 'malformed', None
    return 'OK', v


def main():
    res = collections.defaultdict(collections.Counter)
    cleared = collections.defaultdict(list)
    detail = []
    for row in Q:
        ch = row.get('channels') or {}
        r = {}
        for name, fn, arg in (('email', verify_email, None),
                              ('linkedin', verify_linkedin, None),
                              ('instagram', verify_social, 'instagram'),
                              ('twitter', verify_social, 'twitter'),
                              ('referral', verify_referral, None),
                              ('phone', verify_phone, None)):
            v = ch.get(name)
            if arg:
                verdict, val = fn(v, row, arg)
            else:
                verdict, val = fn(v, row)
            res[name][verdict] += 1
            r[name] = (verdict, val)
        # channel routing
        chans = []
        if r['email'][0] == 'OK':
            chans.append('cruise')
        if r['linkedin'][0] == 'OK' or r['instagram'][0] == 'OK' or r['twitter'][0] == 'OK':
            chans.append('apex')
        if r['referral'][0] == 'OK':
            chans.append('paddock')
        # spark: follow-up only, requires valid phone AND logged prior SMS consent
        consent = bool(ch.get('sms_consent') or ch.get('consent'))
        if r['phone'][0] == 'OK' and consent and row.get('stage') == 'contacted':
            chans.append('spark')
        if chans:
            for c in chans:
                cleared[c].append(row['id'])
            detail.append((row, r, chans))

    for name in ('email', 'linkedin', 'instagram', 'twitter', 'referral', 'phone'):
        print('--- %s ---' % name)
        for k, v in res[name].most_common():
            print('   %-28s %d' % (k, v))
    print()
    for c in ('cruise', 'apex', 'paddock', 'spark'):
        print('%-8s cleared: %d' % (c, len(cleared[c])))
    json.dump([{'id': d[0]['id'], 'title': d[0]['title'],
                'subtitle': d[0].get('subtitle'), 'stage': d[0]['stage'],
                'source': d[0].get('source'), 'qual': d[0].get('qual'),
                'notes': d[0].get('notes'), 'channels': d[0].get('channels'),
                'verdicts': {k: v[0] for k, v in d[1].items()},
                'routed_to': d[2]} for d in detail],
              open(os.path.join(ROOT, 'runtime/dyno-cadence-cleared.json'), 'w',
                   encoding='utf-8'), indent=1)
    print('\ncleared rows: %d -> runtime/dyno-cadence-cleared.json' % len(detail))


if __name__ == '__main__':
    main()
