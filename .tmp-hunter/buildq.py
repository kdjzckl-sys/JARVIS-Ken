# -*- coding: utf-8 -*-
import os, re
os.chdir(r'C:\Users\lionelke\Downloads\JARVIS')
R = 'areas/career/roles/'

ITEMS = [
    ('dorm-room-fund-investment-partner', 1, 'Dorm Room Fund — Investment Partner (NY & Midwest)',
     '2026-09-17, 11:59PM ET', '3 DAYS', 89, '~25 min'),
    ('jpmorganchase-career-edyou-academy', 2, 'JPMorganChase — Career.edYOU Academy',
     '2026-09-18 (ESTIMATED — see the note in the role file)', '4 DAYS', 84, '~6 min'),
    ('churchill-portfolio-analytics-intern-2027', 3, 'Churchill Asset Management — Churchill Summer Internship: Portfolio Analytics',
     '2026-09-23 (Workday endDate; its own widget says 8 days left — plan for 09-22)', '9 DAYS', 84, '~15 min'),
    ('ny-fed-sophomore-career-exploration', 4, 'Federal Reserve Bank of New York — 2027 Summer Intern, Sophomore (both desks)',
     '2026-09-28, 11:59PM EST', '14 DAYS', 86, '~20 min for both'),
    ('prudential-finance-internship-program-2027', 5, 'Prudential Financial — Prudential: 2027 Corporate, Finance Internship Program (FIP)',
     '2026-09-28, midnight ET — ROLLING REVIEW', '14 DAYS', 75, '15–25 min'),
]

def section(text, name):
    """Return the body of '## <name>' up to the next top-level '## '."""
    m = re.search(r'^## ' + re.escape(name) + r'\s*$', text, flags=re.M)
    if not m:
        return None
    start = m.end()
    nxt = re.search(r'^## ', text[start:], flags=re.M)
    end = start + nxt.start() if nxt else len(text)
    return text[start:end].strip('\n')

out = [open('.tmp-hunter/qhead.md', encoding='utf-8').read().rstrip('\n')]

for slug, n, title, closes, days, score, tts in ITEMS:
    t = open(R + slug + '.md', encoding='utf-8').read()
    pkt = section(t, 'Packet')
    ref = section(t, 'Referral path')
    apply_url = re.search(r'^apply_url: (.+)$', t, flags=re.M).group(1).strip()
    cv = re.search(r'^cv_variant: (.+)$', t, flags=re.M).group(1).strip().strip('"')
    out.append('\n\n---\n')
    out.append('# %d. %s — **%s**\n' % (n, title, days))
    out.append('**Closes:** %s · **Score:** %d · **Time to submit:** %s · **Resume:** `%s`' % (closes, score, tts, cv))
    out.append('**Apply:** %s' % apply_url)
    out.append('**Role file:** `areas/career/roles/%s.md`\n' % slug)
    if ref and slug != 'prudential-finance-internship-program-2027':
        out.append('## Referral path\n\n' + ref + '\n')
    if pkt:
        out.append(pkt if pkt.lstrip().startswith('#') else pkt)
    else:
        out.append('**NO PACKET IN THE ROLE FILE — this is a defect, not a design.**')

out.append('''

---

# Hard rules, restated because this is the file he acts from

- **Hunter never submits.** No auto-apply, no form-filling into a live portal, no account creation,
  no headless browser against any careers site, no Easy Apply. **The submit click is Kenneth's,
  always.** An application is an outward-facing claim under his name.
- **Never automate LinkedIn** (`CLAUDE.md` §6).
- **Nothing here is a fabricated deadline, eligibility rule, or salary.** Every date in this file was
  retrieved first-party on 2026-09-14 and is quoted in the role file it came from. Where a date is
  inferred it is labelled `estimated` and the inference is stated.
- **Outreach is extro's, not hunter's.** Referral asks named in these packets are handed over, never
  drafted here.
- **Interview prep is `belfort`'s.** When something converts, hand it off.
''')

open('areas/career/apply-queue.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n')
print('queue written:', sum(1 for _ in open('areas/career/apply-queue.md', encoding='utf-8')), 'lines')
