# Reply kit: turn a reply into a booked call the same hour

**Built:** 2026-10-22 by OUTCRY. A reply that waits a day loses the call (2 of 3 replies so far became calls, and both were answered fast).
**Source of the windows:** `areas/school/state.md` (Fall 2026 schedule) plus SHU Outlook calendar (read 10-22). Times are ET. Re-check the calendar before offering a slot.

## Open Mon/Wed/Fri windows (classes: MATH MWF 11:00-12:15, PHYS MW 2:00-3:15)

| Day | Windows | Notes |
|---|---|---|
| Mon | 9:00-10:30 · 12:30-1:45 · 3:30-6:00 | |
| Wed | 9:00-10:30 · 12:30-1:45 · 3:30-6:00 | |
| Fri | 9:00-10:30 · 12:30-6:00 | Fri 10-23 4:00-5:00 is blocked (One-Button Studio, Walsh 154D) |

Next six call days: **Mon 10-26 · Wed 10-28 · Fri 10-30 · Mon 11-2 · Wed 11-4 · Fri 11-6.**
Offer exactly two slots on two different days, the earliest first. Always add: "or any other time that's easier for you."

## Replies (copy, fill the brackets, send from the same thread)

**They say yes / "happy to chat"**
> Thank you, [Name], I appreciate it. Would [Mon 10-26 at 12:30] or [Wed 10-28 at 3:30] ET work? I'm glad to move to any other time that's easier for you. I'll call whatever number you prefer, or send a Teams/Zoom link.

**They say "email me your questions"**
> Thank you, [Name]. The one I'd value most: [the question from the first note, in one line]. And if a short call is ever easier, I'm free [Fri 10-30 after 12:30] and can work around you.

**They point you to someone else**
> Thank you, [Name], that's really helpful. May I mention you when I reach out to [Referral]? If you're comfortable making a short intro, that would mean a lot, but I'm glad to write on my own too.

**They say "not now / busy season"**
> Completely understand, thank you for replying. Would it be all right if I followed up in [December / after year-end]?
(Log the date in their file's `next_touch:`. No nudge before then.)

## The minute a call is booked

1. `py -3 bin/network/mark_reply.py <id> --booked --date <YYYY-MM-DD>` (logs the reply and the booked call to the north star)
2. Ask OUTCRY for the one-page call card (6-8 questions, the 20-second story, end early). Kenneth's rule from 10-07: short, high quality.
3. Put it in the calendar with their name, firm and the call card link.

## After the call (same day)
- A two-line thank-you email that names one specific thing they said.
- Ask OUTCRY to log it: outcome, any referral, and the `next_touch` date (4-8 weeks).
