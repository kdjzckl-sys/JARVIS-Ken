# Follow-up 1 of 2: the four 10-22 SHU sends (built 2026-10-29, OUTCRY)

> **OWNER: SHU Outlook Drafts, saved as IN-THREAD replies** on each 10-22 Sent Items original, so the recipient sees
> the first note quoted underneath. Send them from Drafts. If send_day later shows cards for these ids, don't use them,
> because a card opens a new thread (each card's verdict says so). **Nothing sends.**
> After sending: `py -3 bin/network/mark_sent.py <ids> --mailbox outlook --reengage && py -3 os/career/outreach/followups.py --sent <ids>`

No replies from any of the four in SHU through 10-29 16:00 ET (sender + text search). All were due today (+5 business days).

| Person | Firm / seat | Level | Address | Note |
|---|---|---|---|---|
| Michael Gormally | PGIM, U.S. High Yield PM and trader | vp | pattern, accepted 10-22 | Send with the PGIM credit batch |
| Matthew Raskin | Deutsche Bank, U.S. Head of Rates Research | md | pattern, accepted | **APPROVED by Kenneth 10-30.** Email answer first, call second |
| Michael Perilli | MacKay Shields, muni PM and trader | md | pattern, accepted | **APPROVED by Kenneth 10-30.** Same shape |
| Laurie McMullen | C.L. King, VP fixed income S&T | vp | verified | The original asked for Tue/Wed; this one moves to M/W/F |

| Check | Result |
|---|---|
| `send_day` lint + claim detector | clean x4 (Gormally's "last Thursday" tripped the non-M/W/F lint and became "the 22nd") |
| `/slop` | 0.0 x4 |
| Length | 58-81 words |
| Server copy (M365 read) | recipients right, reply above the quote, same conversationId as the original |

This is follow-up 1 of 2. followups.py schedules t2 (a no-ask release) at +10 business days, and then the thread stops.
