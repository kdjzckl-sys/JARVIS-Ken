# DO NOT SEND — held by TORQUE 2026-10-26

This batch (19 drafts, built 10-25 by a weekend dyno→cruise chain) must not be run through `auctus_autosend.py`.

Why, measured 2026-10-26 by `scratchpad/check1025.py` against `bin/outbound/audit.jsonl`, every other cruise outbox and the live Calendly free-call slots:

1. **19 of 19 leads are already staged in another queue.** 15 sit in `2026-10-20-w43-followup` or `2026-10-18-priority-verified-11`, and the rest are in the `os/auctus/sprints/2026-10-19` outboxes or the 09-28 / 10-15 batches. Sending this batch means a second, differently worded email to the same person inside a week.
2. **Mid-Realty was already emailed on 10-20** (audit SENT, jarlynnhyde@midrealty.com).
3. **Stone-Goff, CSG, Clarion and Blue Wolf got hand-sent LinkedIn invites on 10-20.** Clarion, Blue Wolf and VSS were moved to the back of the follow-up queue on purpose because of that overlap. This batch puts them up front again.
4. **15 of 19 ask for a time that can't be booked.** The bodies offer "Friday at 11 / 1 / 2" and "Saturday at 10", but the free-call event only opens Fri 8–10, 12, 12:30, 5:30–6:30 and Sat 10:30–4:30.

The live send queues for this week are `2026-10-20-w43-followup` (61 unsent, 68/68 human_voice) and `2026-10-20-w43-fresh` (43 unsent, 43/43 human_voice, slot asks fixed 10-26; backup `outbox.pre-slotfix.json`).

If a draft here is better than the queued one for the same lead, swap the body into the w43 queue by hand. Don't send both.
