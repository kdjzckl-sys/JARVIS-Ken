"""ANVIL routed brief os/forge/routed/2026-11-13-auctus-call-hours-stale.md: Calendly is Mon-Fri 12-5pm + Sat 3-5pm
ET since Kenneth's 2026-11-12 change. This fixes TORQUE's living docs that agents read when they offer a slot.
Dated records are annotated, never rewritten. Exact-string replacements only; prints what changed. Class C.
"""
from pathlib import Path

R = Path(__file__).resolve().parents[3]
EDITS = [
    ('os/auctus/inbound/market/free-call-script.md',
     "**Slots are Friday or Saturday only** (Mon–Thu is marketing time, Kenneth 2026-10-07). Default pair: this coming Friday and Saturday; if the call itself is on a Saturday, offer next Friday and Saturday.",
     "**Slots must sit inside the Calendly window: Mon–Fri 12–5pm or Sat 3–5pm ET, at least 12 hours out** (Kenneth 2026-11-12; the 10-07 Fri/Sat-only rule is superseded). Default pair: the next two weekday afternoons at least 12 hours out, for example tomorrow at 1pm or the day after at 3pm."),
    ('os/auctus/gtm/vsl-tour-script.md',
     "**Live.** Fri/Sat.",
     "**Live.** Mon–Fri 12–5pm, Sat 3–5pm ET (since 2026-11-12)."),
    ('os/auctus/inbound/market/2026-10-07-free-call-rollout.md',
     "Set it on this event's own schedule, not your account default, so other meetings aren't affected.",
     "Set it on this event's own schedule, not your account default, so other meetings aren't affected.\n- **Superseded 2026-11-12:** Kenneth moved availability to Mon–Fri 12–5pm + Sat 3–5pm ET for both event types; ANVIL set it in Calendly and confirmed after a reload. The line above is the 10-07 record."),
    ('os/auctus/gtm/gtm-30d.md',
     "Calls run Fri/Sat only.",
     "Calls can be booked Mon–Fri 12–5pm and Sat 3–5pm ET (Calendly, since 2026-11-12). Whether the Mon–Thu marketing block moves is still Kenneth's call."),
    ('os/auctus/gtm/gtm-30d.md',
     "| Fri/Sat | **Calls.**",
     "| Booked slots (Mon–Fri 12–5, Sat 3–5 ET) | **Calls.**"),
    ('os/auctus/MEMORY.md',
     "- 2026-11-12: Calendly's free-20-minute-call event shows open Mon-Wed slots and Thanksgiving 11-26 (public API, 11-12). That conflicts with the Fri/Sat-only call rule. Kenneth's to fix.",
     "- 2026-11-12 (updated 11-13): FIXED by Kenneth on 11-12. Calendly is now Mon-Fri 12-5pm + Sat 3-5pm ET for both event types (ANVIL set it and confirmed), superseding the 10-07 Fri/Sat-only rule; the Mon-Wed slots are now correct. Thanksgiving Thu 11-26 sits inside the window and is still bookable; block it if he's off. TORQUE's script, GTM docs and apex notes were updated 11-13 (os/auctus/routed-in/2026-11-13-call-hours-fix.py)."),
]
APEX_OLD = "If the accept lands after Fri 10-23, swap the dates in the DM for the next Fri/Sat."
APEX_NEW = "If the accept lands later, swap the dates in the DM for the next slots inside the Calendly window (Mon-Fri 12-5pm, Sat 3-5pm ET, at least 12h out)."

for rel, old, new in EDITS:
    p = R / rel
    s = p.read_text(encoding='utf-8')
    if old not in s:
        print('NOT FOUND (left alone):', rel, '|', old[:60])
        continue
    p.write_text(s.replace(old, new, 1), encoding='utf-8')
    print('fixed:', rel)
n = 0
for p in sorted((R / 'areas/auctus/apex/drafts').glob('*.md')):
    s = p.read_text(encoding='utf-8')
    if APEX_OLD in s:
        p.write_text(s.replace(APEX_OLD, APEX_NEW), encoding='utf-8')
        n += 1
print('apex drafts fixed:', n)
left = [p.name for p in (R / 'areas/auctus/apex/drafts').glob('*.md') if 'Fri/Sat' in p.read_text(encoding='utf-8')]
print('apex drafts still saying Fri/Sat:', len(left), left[:6])
