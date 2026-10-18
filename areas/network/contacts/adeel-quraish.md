---
name: Adeel Quraish
network: s-and-t
tier: ""                          # UNVERIFIED: seniority not on file. Fill from the call.
entry: known
role: QIS (Exotic Derivatives) Trader @ Morgan Stanley
firm: Morgan Stanley
how_met: cold
how_kenneth_knows: "LinkedIn DM thread; Adeel messaged Kenneth 2026-10-06 and a networking call was booked for 2026-10-07, then MOVED to Fri 2026-10-09 15:30 ET (Kenneth, 2026-10-07)."
status: active
sourced: 2026-10-07
first_touch: 2026-10-06
planned_first_touch: ""
last_touch: 2026-10-06
next_touch: 2026-10-15
priority: high
pirate_overlap: false
source: kenneth
email: ""
email_pattern: ""
email_pattern_basis: ""
linkedin: "https://www.linkedin.com/in/adeel-quraish-26b18581"
phone: ""
inbox: ""
channel: linkedin
channel_source: "LinkedIn system email 'Adeel just messaged you', 2026-10-06 05:29 UTC, to kenneth.lionel@student.shu.edu (profile URL embedded by LinkedIn)"
source_urls: []
crm: st
first_touch_mailbox: gmail
---

# Adeel Quraish

## Why this person matters

A trader on Morgan Stanley's QIS / exotic derivatives desk, which is the most quantitative trading
seat on the floor and the closest fit on any desk for a Math Finance major. Morgan Stanley is a live
Summer 2028 S&T target alongside JPM. He reached out (or replied) on LinkedIn and gave Kenneth a call,
which puts him ahead of almost every cold `s-and-t` file in this CRM. The trade: Kenneth offers a
student who does the work (the FOMC reaction-function engine, HSF co-VP) and reports back on advice.
Adeel offers a read on how MS hires, what the desk actually does, and, if the relationship holds through
early 2027, a voice inside the firm when the SA application lands.

## Verified facts (what's on file, and where it came from)

| Fact | Source |
|---|---|
| Name renders "Adeel Quraish" (not Quraishi / Qureshi) | LinkedIn digest emails, 2026-10-01 and 2026-10-06 |
| Headline "QIS (Exotic Derivatives) Trader at Morgan Stanley" (self-stated) | Same |
| Profile slug `adeel-quraish-26b18581` | LinkedIn 2026-10-06 email |
| Messaged Kenneth on LinkedIn 2026-10-06 | Same |
| Call booked 2026-10-07 | Kenneth (via coordinator). **Time not found** in Google Calendar, Gmail or SHU Outlook. |

**UNVERIFIED / unknown:** seniority, school, prior firms, years at MS, whether QIS sits under
equities or fixed income at MS, any Seton Hall tie. **Public web footprint: none found.** Profile
was not readable this pass: LinkedIn returns 999 to fetches, claude-in-chrome was disconnected, and
the browser-use harness crashed on launch twice.

**Do not confuse with:** Dr. Muhammad Adil Quraish (PPP fraud plea, 2025, unrelated), Adeel Ahmad
(MS MD, different surname), Adeel Khan (Barclays Global Head of Markets).

## Touchpoints

- 2026-10-06 - **First touch SENT** by Kenneth (email). Logged via `bin/network/mark_sent.py`.
- 2026-10-01 — Surfaced in a LinkedIn "people you may know"-style digest to Kenneth's SHU inbox.
- 2026-10-06 — Adeel messaged Kenneth on LinkedIn (digest email; message body not on file).
- 2026-10-07 — Networking call (booked). Prep: `os/career/calls/2026-10-07-adeel-quraish.md`. Entered into CRM by extro. Nothing sent.
- 2026-10-07 — Call did NOT happen; moved to Fri 2026-10-09 15:30 ET (Kenneth). Same prep doc.
- 2026-10-15 — Post-call follow-up drafted (OUTCRY dispatch): thanks him for the call last week and asks who to talk to next (QIS/structuring or MS Early Insights). The call (moved to Fri 10-09 15:30) is UNCONFIRMED on file. The dispatch overrides the note above that held any intro ask to a separate message 2-3 days later: the thank-you is already 5 days late, so the next-person ask rides in it. One slot only Kenneth can fill. NOT SENDABLE until filled. Gate unknown-tier: SEND. Nothing sent.

## Notes

- **The thank-you is due by 2026-10-10** (24h after the moved 10-09 call), LinkedIn, same thread. Draft with one slot only Kenneth can
  fill (the specific thing Adeel said) is in the call doc §6. Do not send it with the slot empty.
- After the call, record: school, seniority, the one piece of advice, any name he offered. Those land
  here with `source: kenneth` and the UNVERIFIED list above shrinks.
- Next real touch after the thank-you: no earlier than **2026-11-04**, and only with something to
  report (e.g. the Oct 28 FOMC call scored against Kenneth's model, an Early Insights result).
- Any intro he offers gets asked for in a separate message 2 to 3 days after the thank-you, never
  inside it.

- 2026-10-12: Gone-quiet ledger. No record anywhere (contact file, call doc, daily notes 10-09 to 10-12) that the 10-09 call happened, and the section 6 thank-you in the call doc still has its slot unfilled. It was due 10-10. If the call happened, fill the slot and send today: this is the Youngberg failure (call held, after-message never sent) caught on day 2. Nothing sent.

## Draft - post-call follow-up with next-person ask, 2026-10-15 (send once the slot is filled)

**Channel:** LinkedIn, the thread he opened 2026-10-06. Kenneth sends by hand.
**Last real exchange on file:** 2026-10-06, Adeel messaged Kenneth on LinkedIn (body not on file); call booked 10-07, moved to Fri 2026-10-09 15:30 ET. Whether it happened, and what he said, is NOT on file.

```
Hey Adeel,

Thanks again for the call last week. [ONE specific thing you said that I'm acting on, in one sentence.]

Who should I talk to next? Someone else on QIS or structuring, or whoever runs Morgan Stanley's Early Insights, whichever you think is more useful. If an intro is easy, I'll keep the note short and mention you.

I'll keep you posted on how the year goes.

Kenneth
```

*Length (len(), 2026-10-15):* 380 characters, 69 words.
*Gate, 2026-10-15 (score.py --level unknown): MASS 7 / SIGNAL 74 / boilerplate 0% / SEND, slot unfilled.*

**Follow-up:** Next touch only with something real to report (the Oct 28 FOMC call scored against the model, an Early Insights result), no earlier than 2026-11-04. If he names someone, do not message them until he confirms the intro.
PRE-SEND: (1) confirm the 10-09 call happened; (2) fill the bracket with one specific thing he said, or cut it. Supersedes the call doc's section 6 draft (which had no next-person ask). After the call is confirmed, record seniority, school and the advice here with source: kenneth.
After sending: `py -3 bin/network/mark_sent.py adeel-quraish` (if the file already carries a `first_touch`, mark_sent reports SKIPPED; log the send as a touchpoint instead).
