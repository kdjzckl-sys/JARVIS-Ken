# The Auctus outreach system

Built by TORQUE 2026-11-20 on Kenneth's "create a system of outreach for Auctus". One list a day, one cadence for every lead, one line to log a touch, one number at the end of the week.

**Why it looks like this.** The pipeline was never short of drafts. On 2026-11-20 `log.csv` held 1,065 `drafted` rows against 18 `email-sent`, 24 LinkedIn invites and 7 logged calls. There were also 61 signal-backed emails written on 11-12 sitting unsent in SHU Drafts (folders "Auctus send 1-4"). So this system adds no drafting machinery. It decides who gets which touch today, from what actually happened, and keeps it to about three hours. Doctrine lives in `docs/outreach-sop.md`; this is the daily operating layer on top of it.

## The day

| When | What | Command / place |
|---|---|---|
| Morning, 10 min | Refresh the Outlook index, build the desk, read section 1 | `powershell -NoProfile -File os\auctus\outreach\shu_drafts_index.ps1` then `py -3 -I os/auctus/outreach/desk.py` -> `desk/<date>.md` |
| First | **Replies.** Anything that came back goes to lambo before you dial | `/front-door` |
| Call block (inside their hours; the desk shows each lead's window in ET) | Callbacks, then sequence calls, then 10 new leads | `/dial` or the desk table; log every call |
| Email batch, ~20 min | Send what's written (Drafts > Auctus send N, touch-2 replies); the desk marks anything that still needs writing | SHU Outlook, by hand |
| LinkedIn, ~15 min | Connection requests (no pitch), DMs only to people who accepted | By hand. Never automated. |
| End of day, 1 min | The week so far against 15 qualified calls | `py -3 -I os/auctus/outreach/desk.py score` |

Log a touch the desk can't see on its own (calls outside /dial, LinkedIn, replies, bookings):

```
py -3 -I os/auctus/outreach/desk.py log <lead-id> call --outcome voicemail|gatekeeper|spoke|callback|not-interested|bad-number --note "asked for Tom, in Tue"
py -3 -I os/auctus/outreach/desk.py log <lead-id> li-invite      # li-dm, email, reply, booked, note
```

Emails sent from SHU Outlook are picked up from Sent Items by the index, so they don't need logging. `--outcome not-interested` moves the lead to lost. `booked` moves it to meeting. Both hand it to lambo.

## The cadence (`cadence.json`)

| Business day | Call | Email | LinkedIn |
|---|---|---|---|
| 0 | call 1: ask for the decision-maker by name | email 1: signal-first, subject of 7 words or fewer | connection request, no pitch |
| 2 | call 2: a different time of day | | |
| 3 | | email 2: reply in the same thread, two or three lines | |
| 5 | | | DM if they accepted |
| 6 | call 3: one 20-second voicemail naming the signal | | |
| 8 | | email 3: close-out in the thread | |
| 10 | call 4: last | | |

Then the lead rests 40 business days, and comes back only with a new dated signal.

**Stop at once on:**
- Any reply, callback request or booking: lambo owns the lead and every channel goes quiet.
- Not interested, remove me, do not call: the lead goes to lost for good.
- A bounce or opt-out: email is off for good.
- A bad number: phone is off.

**Gatekeepers.** Never leave your number with one. Ask when the decision-maker is in and call back then. On the tape, 17 of 29 gatekeeper calls ended with Kenneth's number left behind, and none got through.

## Who gets worked

- **Already in a sequence.** The desk works out each lead's day from what really happened: /dial rows, your dated call notes in deals.json ("11/16: left voicemail"), SHU Sent Items, LinkedIn logs and the follow-up board. Nothing has to be "enrolled" by hand.
- **New leads (15 a day).** A new lead needs a STRONG dated signal (Kenneth 2026-11-12) and one usable channel. There are three ways to count as strong:
  1. The 11-12 SIGNAL CHECK said STRONG.
  2. It came from a signal-first wave.
  3. Its BMW signal is dated, rated 4 or higher, under 18 months old, and names one of your categories: M&A, a new office, a leadership change, an ops hire or a new practice. The desk prints the category, e.g. `[m&a]`, so the call opens on the event.
- **People you've actually talked to** are worked regardless. A conversation beats any web signal. A dial, a voicemail or a gatekeeper doesn't count as a conversation.
- **Email goes out only to a verified address** (the bosch sidecar) or to a thread you've already sent. 115 leads have a draft to an unverified address; those wait for the mailbox verifier (`os/auctus/routed/2026-11-20-ultron-verifier-chatwoot.md`). Drafts in "Auctus hold - no signal" are in the retired "Quick call about X" shape, so the desk marks them REWRITE.
- **Supply.** The desk shows how many days of strong-signal leads are left. Under 10 days, it tells you to run the signal check on the next dated leads (the queue is in `desk/<date>.json`).

## The scoreboard

`desk.py score` reports the week: touches by channel, what each call note says (voicemail, gatekeeper, callback, conversation), replies, booked, held, and qualified calls against 15. Held and qualified come from `os/auctus/inbound/inbound.py log ... --held yes --qualified yes`, logged after every call. Report held, never booked (SOP section 8).

**Kill rule.** A channel with 100+ touches in 4 weeks and 0 conversations drops to follow-up only. Time moves to whichever channel produced the most held calls per hour.

## What's automated and what isn't

| Automated (Class C, no model, no send) | Kenneth's verb |
|---|---|
| Building the desk, the cadence math, the caps, the stop rules, the supply alarm, the score | Every call, every email send, every LinkedIn request and DM |
| Reading Outlook Drafts and Sent Items (read-only COM) | Deciding a lead is lost or booked (one `log` line) |
| Touch-2 reply drafts (`followups/touch2_drafts.ps1 -Create`, saved to Drafts, never sent) | |

Nothing here sends, posts or connects. LinkedIn is never scripted.

## Files

`desk.py` (engine, `test_desk.py` = 35 checks) · `cadence.json` (every number) · `shu_drafts_index.ps1` (read-only Outlook index -> `shu-drafts.json`) · `desk/<date>.md|json` (the day's list).

## Open setup (Kenneth's)

1. **Daily task, optional.** A 07:00 ET run of the index plus the desk would have the list waiting each morning. It needs ANVIL to install it, on your go. Until then the morning step is the two commands above.
2. **`/outreach`** (`.claude/commands/outreach.md`) still describes the old Gmail batch and the send gate, which has been killed since the 10-27 bounces. Repointing it at this desk is a `.claude` edit, so it's JARVIS's or yours to make.
