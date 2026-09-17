# -*- coding: utf-8 -*-
"""Assemble apply-queue.md by extracting each role file's ## Packet section VERBATIM.
Hunter run 2026-09-17. Deterministic; no model text is introduced into a packet body."""
import io, os, re, datetime

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
ROLES = os.path.join(ROOT, 'roles')
TODAY = datetime.date(2026, 9, 17)

ORDER = [
    'dorm-room-fund-investment-partner',
    'jpmorganchase-career-edyou-academy',
    'churchill-portfolio-analytics-intern-2027',
    'prudential-finance-internship-program-2027',
    'ny-fed-sophomore-career-exploration',
]

HEADLINE = {
    'dorm-room-fund-investment-partner':
        ('Dorm Room Fund — Investment Partner (NY & Midwest)',
         '2026-09-17, 11:59PM ET', '**TONIGHT — ~6 hours**', '89', '~25 min'),
    'jpmorganchase-career-edyou-academy':
        ('JPMorganChase — Career.edYOU Academy',
         '2026-09-18 *(estimated — no date exists on any first-party page)*', '**1**', '84', '~6 min'),
    'churchill-portfolio-analytics-intern-2027':
        ('Churchill Asset Management — Summer Internship: Portfolio Analytics',
         '2026-09-23 *(work to 09-22)*', '**6**', '84', '~15 min'),
    'prudential-finance-internship-program-2027':
        ('Prudential Financial — 2027 Corporate, Finance Internship Program (FIP)',
         '2026-09-25 *(work to 09-24)*', '**8**', '75', '15–25 min'),
    'ny-fed-sophomore-career-exploration':
        ('Federal Reserve Bank of New York — Sophomore Career Exploration (both desks)',
         '2026-09-28, 11:59PM EST', '**11**', '86', '~20 min, two applications'),
}


def fm(text, key):
    m = re.search(r'^' + key + r':\s*(.*)$', text, re.M)
    return m.group(1).strip().strip('"') if m else ''


def packet(text):
    """Everything from '## Packet' to the next top-level '## ' heading."""
    i = text.find('\n## Packet')
    if i < 0:
        return None
    body = text[i + 1:]
    m = re.search(r'\n## (?!Packet)', body)
    if m:
        body = body[:m.start()]
    return body.rstrip() + '\n'


header = io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '_qhead.md'),
                 encoding='utf-8').read()

parts = [header]
for n, slug in enumerate(ORDER, 1):
    t = io.open(os.path.join(ROLES, slug + '.md'), encoding='utf-8').read()
    title, closes, days, score, mins = HEADLINE[slug]
    p = packet(t)
    assert p, slug
    parts.append(
        '\n---\n\n## %d. %s\n\n'
        '**Closes %s · **%s days left** · score %s · time to submit %s**\n\n'
        '**Apply:** `%s`\n\n'
        '**Role file:** `areas/career/roles/%s.md`\n\n%s\n'
        % (n, title, closes, days, score, mins, fm(t, 'apply_url'), slug, p)
    )

parts.append(io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '_qtail.md'),
                     encoding='utf-8').read())

out = os.path.join(ROOT, 'apply-queue.md')
io.open(out, 'w', encoding='utf-8').write(''.join(parts))
print('wrote', out, len(''.join(parts)), 'chars')
