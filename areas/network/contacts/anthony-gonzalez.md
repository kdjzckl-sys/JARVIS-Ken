---
name: "Anthony Gonzalez, MBA"
network: "s-and-t"
tier: "associate"
tier_basis: "Connect-queue export headline 'Associate' at JPMorgan Chase & Co., current as of the 2026-10-07 connect queue (areas/network/connect/queue.json, id li:anthony-gonzalez)."
entry: "sourced"
role: "Associate, JPMorgan Chase & Co."
firm: "JPMorgan Chase & Co."
how_met: "mutual"
how_kenneth_knows: "LinkedIn 1st-degree since 17 Feb 2026. NEVER-MESSAGED: zero threads on file."
status: "connected-never-messaged"
sourced: "2026-10-07"
first_touch: ""
planned_first_touch: 2026-10-27
last_touch: ""
next_touch: 2026-10-27
priority: "medium"
pirate_overlap: false
email: ""
email_pattern: ""
email_pattern_basis: ""
email_source: ""
email_source_date: ""
email_verified: ""
linkedin: ""
phone: ""
inbox: ""
channel: "linkedin"
channel_source: "Kenneth's own LinkedIn connect queue (areas/network/connect/queue.json, generated 2026-10-07T12:32, id li:anthony-gonzalez), ultimately sourced from Kenneth's LinkedIn data export"
channel_verified: "verified"
channel_checked: "2026-10-07"
blocked_by: ""
headline: ""
source_urls: []
crm: st
---
# Anthony Gonzalez, MBA

## Gate fields — LinkedIn-export-sourced, same handling as anthony-rizzo.md / daniel-rossi.md

| Field | Value | Source |
|---|---|---|
| Full name | Anthony Gonzalez, MBA | connect queue export |
| Current firm | JPMorgan Chase & Co. | connect queue export |
| Current seat | Associate | connect queue export |
| Why-them | 1st-degree LinkedIn connection since 17 Feb 2026, never messaged — a live, unused door into JPMorgan. | connect queue export |
| Source | `areas/network/connect/queue.json`, id `li:anthony-gonzalez`, generated 2026-10-07T12:32 | this pass |

**Seat is LinkedIn-stated only, not independently verified against a first-party JPMorgan page or
BrokerCheck — flag it, don't over-claim it in a message.** Same handling as `anthony-rizzo.md` and
`daniel-rossi.md`.

## One-door-per-house — JPMorgan check done before drafting

JPMorgan already carries multiple open doors in this CRM (`anthony-rizzo.md` next_touch 10-08,
`daniel-rossi.md` next_touch 10-15, plus several `entry: directed` cold notes through November).
The connect queue surfaced a second net-new JPM candidate the same day, **Gilbert Rodriguez**
(`li:gilbert-rodriguez`) — **not drafted this pass.** Rodriguez already has one sent message with
no reply on file (a second touch with its own cadence rules), while Gonzalez has never been
messaged at all — the cleaner first-touch candidate of the two. Opening both the same day would
also put three new JPM touches inside one week; this keeps it to one.

**Date swept against every JPM-tagged contact on disk (`grep` across `firm:` for
jpmorgan/j.p. morgan/jpmc/jpm chase) for 2026-10-07 through 2026-12-08:** 10-06 brown, 10-07 stier,
10-08 rizzo/hart/fitzgerald, 10-09 thayyar, 10-14 xu, 10-15 rossi, 10-21 collazo, 10-23 nelson,
10-29 kewlani, 11-02 doneger, 11-03 dimauro, 11-04 parker, 11-10 pani, 11-17 liu, 12-01 waldron,
12-08 olayiwola. **2026-10-13 carries zero JPM touches** and sits in the gap between the 10-09 and
10-14 cluster — the only genuinely JPM-free weekday in the near-term window. Staged there.

## Draft (retired 2026-10-15, superseded by the call-ask draft below) — LinkedIn message to an existing 1st-degree connection, 2026-10-07 (send 2026-10-13)

**Channel:** in-thread LinkedIn DM, sent by Kenneth by hand. Connect-queue `do` field caps this
move at "under 60 words, one question about their seat" — this draft: 47 words, 255 characters
(`len()`-derived from the literal string below).

```
Hi Anthony, Kenneth Lionel — sophomore at Seton Hall, Math Finance, aiming at markets. Saw you are an Associate at JPMorgan Chase after your MBA. One question: what did the MBA actually prepare you for on the desk, versus what you had to learn on the job?
```

- One question only, no résumé, no meeting ask, no mention of the mutual JPM connections
  (Rizzo/Rossi/Losavio) — the queue's own hook note says that mutual-connections signal is for
  Kenneth's own context, not material to put in the message ("a question to them, not an intro").
- Does not claim anything about his seat beyond what the export states.

## Follow-up trigger

If no reply 7 days after the actual send, one nudge in the same thread, then stop. No résumé, no
second ask.

## Touchpoints

- 2026-10-07: Entered from the 2026-10-07 connect queue (`li:anthony-gonzalez`, 1st-degree,
  never messaged). One-door-per-house checked against the whole JPM-tagged set on disk; Gilbert
  Rodriguez (same firm, same queue, same day) deliberately left undrafted. LinkedIn message
  drafted, dated 2026-10-13 after a full JPM-collision sweep. Nothing sent.
- 2026-10-15 — Call-push rewrite (OUTCRY dispatch): first touch now ends in a 10-minute call ask (Tue 11/17 or Wed 11/18). Old draft retired, not deleted. Send 10-13 -> 10-27, behind the four warm JPM threads. Gate associate: SEND. Nothing sent.

## Notes

If he replies, Gilbert Rodriguez's stalled no-reply thread becomes a natural second JPM touch in
a later pass rather than a same-week collision with this one.

## Draft - call ask, LinkedIn message, 2026-10-15 (send 2026-10-27)

**Channel:** LinkedIn DM to an existing 1st-degree connection (never messaged). Kenneth sends by hand.
**Last real exchange on file:** None. Connected 2026-02-17, never messaged in either direction.

```
Hey Anthony,

We've been connected since February and never actually talked. Your profile has you as an Associate at JPMorgan Chase after your MBA.

I'm a Seton Hall sophomore in Math Finance aiming at markets. Could I call you for 10 minutes Thu 12/3 or Tue 12/8 on what the MBA prepared you for, versus what you had to learn on the job?

Kenneth
```

*Length (len(), 2026-10-15):* 347 characters, 64 words.
*Gate, 2026-10-15 (score.py --level associate): MASS 29 / SIGNAL 84 / boilerplate 0% / SEND.*
Call days are tied to send date 2026-10-27. If it goes out later, swap in the next Tue/Wed/Thu pair at least 4 days out before sending.
**Follow-up:** If no reply 7 business days after it actually goes out, one in-thread follow-up with new information and no re-ask of the call; then stop.
Seat is LinkedIn-stated only; the draft asserts nothing beyond "Associate at JPMorgan Chase after your MBA" (export).
After sending: `py -3 bin/network/mark_sent.py anthony-gonzalez` (if the file already carries a `first_touch`, mark_sent reports SKIPPED; log the send as a touchpoint instead).

## 2026-11-04 (extro daily)
- Re-dated in place: call days were Wed 11/4 / Thu 11/5 (today and tomorrow); now Tue 11/17 or Wed 11/18. **Send Thu 11-12.** Nothing sent.

## 2026-11-18 (extro daily re-fire)
- Re-dated in place: Tue 11/17 / Wed 11/18 passed unsent; now Thu 12/3 or Tue 12/8. **Send Mon 11-30** (JPM spacing: grayson-stier 11-19/20, imane-seghrouchni 11-23). Nothing sent.
