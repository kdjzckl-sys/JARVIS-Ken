---
name: Taig Singh
network: s-and-t
tier: analyst
tier_basis: "Export title 'Quantitative Trading Intern' -> analyst (an intern sits at or below the analyst rung; nothing inferred upward)."
entry: sourced
role: Quantitative Trading Intern, Jane Street
firm: Jane Street
how_met: cold
how_kenneth_knows: "LinkedIn 1st-degree since 2026-04-07 (Kenneth's own export). Kenneth sent one long formal note that day; no reply."
status: cold
sourced: 2026-10-02
first_touch: 2026-04-07
planned_first_touch: ""
last_touch: 2026-04-07
next_touch: 2026-11-20
priority: medium
pirate_overlap: false
email: ""
linkedin: "https://www.linkedin.com/in/taig-singh"
channel: linkedin
channel_verified: verified
channel_source: "Kenneth's own LinkedIn data export, Connections.csv (Complete_LinkedInDataExport_09-06-2026); seat as of 2026-09-06"
source_urls:
  - https://www.linkedin.com/in/taig-singh
queued_at: "2026-10-02"
---

# Taig Singh

## Gate fields

| Field | Value | Source |
|---|---|---|
| Full name | Taig Singh | LinkedIn export, Connections.csv |
| Current firm | Jane Street | same, as of 2026-09-06 |
| Current seat | Quantitative Trading Intern | same. Self-reported on LinkedIn; an intern title can lapse at term end |
| Why-them | The only Jane Street quant-trading seat in Kenneth's 1st-degree network, and the CRM's first Jane Street door. An intern is the closest read on what that process and seat test. | export row |
| Source URL | https://www.linkedin.com/in/taig-singh | Connections.csv URL column |

## Why this person matters
Jane Street is the reference point for quant-trading recruiting. A current or just-finished intern can say what the seat actually tests, which no MD can. The trade is small and fair: one specific question he can answer in a line.

## Touchpoints
- 2026-04-07 — Kenneth sent a long formal first note ("I hope this message finds you well... brief call"). No reply (`linkedin_graph.py thread "Taig Singh"`, 1 message).
- 2026-10-02 — Entered from the connect queue (`li:taig-singh`, linkedin_note). In-thread note drafted in `areas/network/connect/drafts/2026-10-02.md`, send 2026-10-16. Nothing sent.
- 2026-11-14 — follow-up drafted 2026-11-14, NOT sent. Text: `outbox/2026-11-14-li-followups/FOLLOWUPS.md`, send Fri 2026-11-20.

## Draft — in-thread LinkedIn note (send 2026-10-16)

> Hey Taig,
>
> I wrote you in April with a long note and no real question. What has the Jane Street quant trading internship tested you on most, the math, the speed or the judgment?
>
> I'm a sophomore at Seton Hall studying Mathematical Finance. A 10-minute call Tuesday to Thursday would be great. If a one-line answer is easier, that works too.
>
> Best regards,
> Kenneth Lionel

- 65 words incl. greeting and sign-off. Gate analyst: MASS 30 / SIGNAL 74, SEND.
- Follow-up: none. This is the second unanswered note in the thread; if read and silent 14 days after the send, stop.

## Notes
- The intern title is as of 2026-09-06. If his profile shows a new seat on send day, ask about that seat instead of sending a stale title.
- Same-house check: no other Jane Street contact in the CRM.

## 2026-10-04 — VOICE REWRITE. THIS IS THE LIVE SEND. Supersedes every earlier draft in this file and in connect/drafts/2026-10-01.md / 2026-10-02.md.

Why rewritten: the 10-02 send sheet scored 17/20 and lost on voice: every message ended on a soft escape hatch plus "Best regards, Kenneth Lionel", and "10 minutes by phone, Tuesday through Thursday" repeated across the batch. This version drops the escape hatch, signs by channel (chat-register "Kenneth" or nothing in threads Kenneth has already had; no sign-off on connection notes; "Best regards, Kenneth Lionel" only on cold first-touch email), and asks for one specific thing.

In-thread LinkedIn. **Send Fri 2026-10-16.** One question, answerable in a line. Check: if his profile shows a new seat, ask about that seat. No follow-up.

> Hey Taig,
>
> My April note to you ran long and never asked anything. Here's the actual question: what has the Jane Street quant trading internship tested hardest, the math, the speed, or the judgment?
>
> I built an ordered-logit model of 36 years of Fed decisions, so I know where my math stands. Speed and judgment I can't test alone.
>
> Kenneth

- Gate `--level analyst`: MASS 6.7 / SIGNAL 68.8, SEND (2026-10-04). 60 words, 340 characters.

- 2026-10-04 — Voice rewrite written (extro). Nothing sent. After sending: `py -3 bin/network/mark_sent.py taig-singh`.
