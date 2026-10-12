"""NJ REC lookups for the 10-12 NJ ordinance slice. Prints only; writes nothing.

usage:
  python _nj_1012_rec.py search TOKEN [TOKEN ...]   company (CO) name search, active only
  python _nj_1012_rec.py roster REF [REF ...]       roster page: phones, broker of record, agent count
Uses the GET endpoints + pacing from _njrec_verify.py.
"""
import sys, time, random
sys.path.insert(0, 'C:/Users/lionelke/Downloads/JARVIS/areas/auctus/bmw')
import _njrec_verify as v


def main():
    mode, args = sys.argv[1], sys.argv[2:]
    s = v.mk()
    for i, a in enumerate(args):
        if i:
            time.sleep((25 if mode == 'search' else 60) + random.uniform(0, 8))
        for att in range(3):
            got = v.search(s, a) if mode == 'search' else v.roster(s, a)
            if got is not None:
                break
            print('  [blocked] %s attempt %d' % (a, att + 1), flush=True)
            time.sleep(60 + 30 * att)
            s = v.mk()
        if got is None:
            print('FAILED', a, flush=True)
            continue
        if mode == 'search':
            print('== %s: %d rows' % (a, len(got)), flush=True)
            for r in got:
                print('  ', r['ref'], '|', r['name'], '|', r['addr'], flush=True)
        else:
            g = dict(got)
            names = g.pop('agent_names', [])
            print('== ref %s:' % a, g, flush=True)
            print('   agents:', '; '.join(names[:80]), flush=True)


if __name__ == '__main__':
    main()
