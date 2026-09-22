"""Dyno cadence pass: derive the un-actioned straggler queue from deals.json.

Deterministic. No model, no network. Class C.
"""
import json, re, os, glob, collections, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load():
    p = os.path.join(ROOT, 'areas/auctus/lambo/deals.json')
    return json.load(open(p, encoding='utf-8-sig'))


def norm(s):
    return re.sub(r'[^a-z0-9]+', ' ', (s or '').lower()).strip()


STOP = {'llc', 'inc', 'group', 'the', 'of', 'and', 'company', 'co', 'corp',
        'llp', 'ltd', 'realty', 'real', 'estate', 'associates', 'partners',
        'pc', 'pa', 'lp', 'services', 'management', 'properties', 'advisors',
        'capital'}


def tokens(title):
    return [w for w in norm(title).split() if w not in STOP and len(w) > 2]


def li_slug(url):
    m = re.search(r'linkedin\.com/in/([a-z0-9\-]+)', (url or '').lower())
    return m.group(1) if m else ''


def main():
    D = load()
    deals = D['deals']
    stage01 = [x for x in deals if x.get('stage') in ('sourced', 'contacted')]
    base = [x for x in stage01 if not (x.get('qual') or {}).get('disqualified')]

    # prior dyno routing records
    rr = sorted(glob.glob(os.path.join(ROOT, 'JARVIS/wiki/raw/agents/dyno/routing-*.md')))
    rrtext = ''
    for f in rr:
        rrtext += open(f, encoding='utf-8', errors='replace').read().lower()

    # downstream drafter artifacts: full path + body
    paths, bodies = [], []
    for c in ('cruise', 'apex', 'paddock', 'spark'):
        for root, dirs, files in os.walk(os.path.join(ROOT, 'areas/auctus', c)):
            for fn in files:
                p = os.path.join(root, fn)
                paths.append(p.replace(os.sep, '/').lower())
                try:
                    bodies.append(open(p, encoding='utf-8', errors='replace').read().lower())
                except Exception:
                    pass
    pathblob = ' '.join(paths)
    bodyblob = ' '.join(bodies)
    logcsv = open(os.path.join(ROOT, 'areas/auctus/lambo/log.csv'),
                  encoding='utf-8', errors='replace').read().lower()

    routed, actioned = set(), set()
    for x in base:
        slug = x['id'].lower()
        tk = tokens(x.get('title', ''))
        key = ' '.join(tk)
        ch = x.get('channels') or {}
        em = (ch.get('email') or '').lower()
        ls = li_slug(ch.get('linkedin'))
        if (slug in rrtext
                or (len(tk) >= 2 and key in rrtext)
                or (len(em) > 6 and em in rrtext)
                or (ls and ls in rrtext)):
            routed.add(x['id'])
        if (slug in pathblob or slug in bodyblob or slug in logcsv
                or (len(em) > 6 and (em in bodyblob or em in logcsv))
                or (len(tk) >= 2 and key in bodyblob)):
            actioned.add(x['id'])

    rem = [x for x in base if x['id'] not in routed and x['id'] not in actioned]

    print('stage 0-1 (sourced+contacted): %d' % len(stage01))
    print('  minus disqualified          : %d' % len(base))
    print('  minus prior dyno routed     : %d  (%d excluded)' % (len(base) - len(routed), len(routed)))
    print('  minus actioned downstream   : %d' % len(rem))

    cc = collections.Counter()
    for x in rem:
        ch = x.get('channels') or {}
        for k in ('email', 'linkedin', 'instagram', 'twitter', 'referral', 'phone'):
            if ch.get(k):
                cc[k] += 1
        if not any(ch.get(k) for k in ('email', 'linkedin', 'instagram', 'twitter', 'referral')):
            cc['NO_COLD_CHANNEL'] += 1
    print('\nchannel slots among the %d remaining:' % len(rem))
    for k, v in cc.most_common():
        print('  %-18s %d' % (k, v))

    out = os.path.join(ROOT, 'runtime/dyno-cadence-queue.json')
    json.dump(rem, open(out, 'w', encoding='utf-8'), indent=1)
    print('\nwrote %s' % out)


if __name__ == '__main__':
    main()
