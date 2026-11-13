"""Second pass of the ANVIL call-hours brief: the 7 apex drafts whose swap note used a variant wording."""
import re
from pathlib import Path

D = Path(__file__).resolve().parents[3] / 'areas/auctus/apex/drafts'
NEW = 'swap the dates for the next slots inside the Calendly window (Mon-Fri 12-5pm, Sat 3-5pm ET, at least 12h out).'
pat = re.compile(r'swap the dates( in the DM)? for the next Fri/Sat\.')
n = 0
for p in sorted(D.glob('*.md')):
    s = p.read_text(encoding='utf-8')
    t = pat.sub(NEW, s)
    if p.name == 'mayer-rispler-co-pc.md' and 'Superseded 2026-11-13' not in t:
        t = t.replace('- **Call day is Friday morning only,',
                      '- **Superseded 2026-11-13:** Friday mornings are no longer bookable (Calendly is Mon-Fri 12-5pm, Sat 3-5pm ET). Offer Mon-Thu afternoons; skip Saturday (likely Shabbat) and late Friday. The note below is the earlier reasoning.\n- **Call day is Friday morning only,', 1)
    if t != s:
        p.write_text(t, encoding='utf-8')
        n += 1
print('fixed', n, '| still Fri/Sat:', [p.name for p in D.glob('*.md') if pat.search(p.read_text(encoding='utf-8'))])
