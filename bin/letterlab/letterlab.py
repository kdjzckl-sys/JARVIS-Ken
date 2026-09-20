#!/usr/bin/env python3
"""letterlab - the evidence + trajectory layer under a single high-stakes letter.

Class C. Deterministic. No model, no keys, no network.

Two subcommands:
  ledger      what each claim in the letter rests on, and what the gate says
  trajectory  how the prose moved across every version in the folder

WHAT THIS IS NOT: a predictor. There are zero outcomes in this lane - the letter
has never been sent and no reply has ever been received. Nothing here learns what
works on a museum. It measures what is SUPPORTED and what MOVED. Anything more
would be a number with nothing underneath it.
"""
import json, os, re, sys, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
FOLDER = os.path.join(ROOT, 'areas', 'network', 'letters', '2026-09-18-berger-walton')

BAR = '-' * 70

def load():
    with open(os.path.join(HERE, 'evidence.json'), encoding='utf-8') as f:
        return json.load(f)

def ledger(argv):
    d = load(); tiers = d['tiers']
    claims = sorted(d['claims'], key=lambda c: (tiers[c['tier']]['rank'], c['id']))
    gates = {'block': [], 'warn': [], 'pass': []}
    for c in claims:
        gates[tiers[c['tier']]['gate']].append(c)

    print(BAR); print('LETTERLAB  ledger    berger -> walton'); print(BAR)
    print('%d claims | %d block | %d warn | %d pass'
          % (len(claims), len(gates['block']), len(gates['warn']), len(gates['pass'])))
    print(BAR)
    for g, label in (('block','BLOCK  -- the letter cannot be mailed carrying this'),
                     ('warn','WARN   -- sendable, but it is the claimant vouching for himself'),
                     ('pass','PASS   -- the recipient can verify this without asking')):
        if not gates[g]: continue
        print('\n%s' % label)
        for c in gates[g]:
            art = c.get('artifact') or 'nothing'
            print('  [%-12s] %s' % (c['tier'], c['text'][:64]))
            print('  %14s evidence: %s' % ('', art))
            if c.get('note') and (g != 'pass' or '-v' in argv):
                for line in wrap(c['note'], 62):
                    print('  %14s %s' % ('', line))
    print('\n' + BAR)
    n = len(gates['block'])
    print('VERDICT: %s' % ('NOT SENDABLE - %d blocking claim%s' % (n, '' if n == 1 else 's')
                           if n else 'no blocking claims'))
    print(BAR)
    return 1 if gates['block'] else 0

def wrap(t, w):
    out, line = [], ''
    for word in t.split():
        if len(line) + len(word) + 1 > w:
            out.append(line); line = word
        else:
            line = (line + ' ' + word).strip()
    if line: out.append(line)
    return out

VERSIONS = [
    ('00-original.md',  'Berger, as received'),
    ('01-draft-v1.md',  'first pass'),
    ('02-letter.md',    'v2'),
    ('03-letter-v3.md', 'v3'),
    ('04-letter-final.md', 'v4'),
    ('06-letter-v5.md', 'v5'),
    ('07-letter-v6.md', 'v6  + October hook'),
    ('11-letter-v7.md', 'v7  + the spine'),
]

def body(path):
    """The letter only - between the salutation and the signature."""
    with open(path, encoding='utf-8') as f:
        t = f.read()
    m = re.search(r'^(Dear .*?)(?=^Warmly,|^Sincerely,|^With .*regard)', t, re.S | re.M)
    return (m.group(1) if m else t).strip()

def slop(text):
    p = os.path.join(ROOT, 'bin', 'slop', 'score.py')
    try:
        r = subprocess.run([sys.executable, p, '--stdin'], input=text,
                           capture_output=True, text=True, timeout=120)
        out = r.stdout
        s = re.search(r'SLOP\s+([\d.]+)', out)
        pc = re.search(r'p(\d+) vs fleet', out)
        d2 = re.search(r'distinct-2 ([\d.]+)', out)
        av = re.search(r'avg sentence ([\d.]+)', out)
        return (float(s.group(1)) if s else None, pc.group(1) if pc else '?',
                float(d2.group(1)) if d2 else None, float(av.group(1)) if av else None)
    except Exception:
        return (None, '?', None, None)

# the two moves the folder was rebuilt around
ASK_SEATTLE = re.compile(r'come to Seattle|visit (?:us|me) in Seattle|spending a day with us', re.I)
PRICE       = re.compile(r'\$\s?150,000|approximately \$', re.I)
HOLY_GRAIL  = re.compile(r'Holy Grail', re.I)
DISCLOSURE  = re.compile(r'looking for a permanent home|seeking a buyer', re.I)

def trajectory(argv):
    print(BAR); print('LETTERLAB  trajectory    berger -> walton'); print(BAR)
    print('%-22s %6s %5s %7s %6s  %s' % ('version','slop','pct','dist-2','sent','strategy'))
    print(BAR)
    rows = []
    for fn, label in VERSIONS:
        p = os.path.join(FOLDER, fn)
        if not os.path.exists(p): continue
        t = body(p)
        sc, pc, d2, av = slop(t)
        flags = ''.join([
            'S' if ASK_SEATTLE.search(t) else '.',
            'P' if PRICE.search(t) else '.',
            'H' if HOLY_GRAIL.search(t) else '.',
            'D' if DISCLOSURE.search(t) else '.',
        ])
        rows.append((label, sc, pc, d2, av, flags, len(t.split())))
        print('%-22s %6s %5s %7s %6s  %s' % (
            label, ('%.1f' % sc) if sc is not None else '  ?',
            'p' + pc, ('%.3f' % d2) if d2 else '   ?',
            ('%.1f' % av) if av else '  ?', flags))
    print(BAR)
    print('strategy flags   S = asks her to fly to Seattle   P = names a price')
    print('                 H = concedes the Holy Grail      D = discloses the sale')
    print(BAR)
    if rows:
        first, last = rows[0], rows[-1]
        print('slop   %.1f -> %.1f    words %d -> %d' % (first[1] or 0, last[1] or 0, first[6], last[6]))
        # derive, never assert: where each flag actually turns over
        names = {0: ('S', 'the Seattle ask', 'off'), 1: ('P', 'the price', 'off'),
                 2: ('H', 'the Holy Grail concession', 'on'), 3: ('D', 'the disclosure', 'on')}
        for i, (ch, what, direction) in names.items():
            want = (direction == 'on')
            turn = None
            for label, sc, pc, d2, av, flags, w in rows:
                if (flags[i] != '.') == want:
                    turn = label; break
            print('  %s  %-26s went %-3s at  %s' % (ch, what, direction, turn or 'never'))
        worst = max((r for r in rows if r[1] is not None), key=lambda r: r[1])
        if worst[0] != rows[0][0] and worst[1] > (rows[0][1] or 0):
            print('  !  the first rewrite scored %.1f, ABOVE the %.1f it started from.'
                  % (worst[1], rows[0][1] or 0))
            print('     Prose got sloppier before it got clean. Strategy was fixed first.')
    print(BAR)
    print('NO OUTCOME DATA. 0 sent, 0 replies. This ranks nothing by what works.')
    print(BAR)
    return 0

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'ledger'
    sys.exit({'ledger': ledger, 'trajectory': trajectory}.get(cmd, ledger)(sys.argv))
