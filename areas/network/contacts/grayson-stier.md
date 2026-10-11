---
name: Grayson Stier
network: s-and-t
tier: analyst
tier_basis: "Export title 'Emerging Talent Intern' at JPMorganChase (Connections.csv, 2026-09-06). An intern seat; `analyst` is the closest enumerated tier and is what the connect queue derived. Not a desk seat as far as anything on file says."
entry: warm
role: Emerging Talent Intern, JPMorganChase
firm: JPMorganChase
how_met: mutual
how_kenneth_knows: "LinkedIn 1st-degree since 2026-06-17. Kenneth opened a casual thread 2026-08-09 ('How's the summer going my guy?'); Grayson replied 08-10; Kenneth's next message was the Primerica training ask, which went unanswered. In the Primerica August cohort, dropped 2026-09-12."
status: connected-no-reply
sourced: 2026-10-05
first_touch: 2026-08-09
planned_first_touch: ""
last_touch: 2026-08-10
next_touch: 2026-10-12
priority: medium
pirate_overlap: false
email: ""
linkedin: "https://www.linkedin.com/in/grayson-stier-110925338"
channel: linkedin
channel_verified: verified
channel_source: "Kenneth's own LinkedIn data export, Connections.csv + messages.csv (Complete_LinkedInDataExport_09-06-2026)"
source_urls:
  - https://www.linkedin.com/in/grayson-stier-110925338
queued_at: "2026-10-05"
---

# Grayson Stier

## Gate fields

| Field | Value | Source |
|---|---|---|
| Full name | Grayson Stier | Connections.csv |
| Current firm | JPMorganChase | Connections.csv, as of 2026-09-06 |
| Current seat | "Emerging Talent Intern" | Connections.csv |
| Why-them | A peer Kenneth already talks to casually who sits inside JPMorgan's early-talent pipeline, which is the funnel Kenneth's Summer 2028 application goes into. The closest view of that funnel in the CRM. | thread + Connections.csv |
| Source URL | https://www.linkedin.com/in/grayson-stier-110925338 | Connections.csv |

## Why this person matters
A peer at JPM's intern level answers questions a desk analyst can't: how the program recruited him, what it screens for, and what the interns actually do. The relationship is casual ("my guy") but carries one debt. Kenneth's last message pitched Primerica training and got no reply, so the next message has to drop that pitch in its first line.

## The thread (read 2026-10-05, `linkedin_graph.py thread "Grayson Stier"`, 3 messages)
- 2026-08-09, Kenneth: "Hey Grayson, How's the summer going my guy?"
- 2026-08-10, Grayson: "Hey Kenneth, It's been pretty good how about you?"
- 2026-08-10, Kenneth: asked for 40 minutes Thursday/Friday 2-3:30 to help "with my training". This was the Primerica August cohort (`areas/primerica/cohort-august.csv`). No reply.

The queue issued him as `report_back`, but he gave no advice, so there's nothing to report back on. The draft is an honest reset plus one question about his seat.

## Touchpoints
- 2026-06-17: Connected on LinkedIn.
- 2026-08-09/10: Casual exchange, then the Primerica ask, which went unanswered.
- 2026-09-12: Dropped with the Primerica August cohort (no phone handoff, no agreed time).
- 2026-10-05: Entered from the connect queue (`li:grayson-stier`, move report_back, re-cut as a reset). Draft in `connect/drafts/2026-10-05.md`, send Wed 2026-10-07. Nothing sent.

## Notes
- His school isn't on file. Don't assert one.
- JPMorgan is the most crowded house on the Oct-Nov sheet. 10-07 sits just ahead of the 10-08 to 11-17 block, and a peer-level intern is not a desk contact, so there's no campaign-signature risk with the analysts.

## 2026-10-06: queue re-issued as `linkedin_note` (under 60 words). THIS IS THE LIVE SEND. Supersedes the 79-word 10-05 text. Send Wed 2026-10-07.

> Hey Grayson,
>
> My August ask about training was the wrong one, and I've dropped that project.
>
> Real question: how did you land JPMorganChase's Emerging Talent internship, and what does the work look like? I'm aiming at a markets seat and I built a 36-year FOMC model getting there.
>
> Kenneth

- Gate `--level analyst`: MASS 7 / SIGNAL 69, SEND (2026-10-06). 49 words, 283 characters.
- 2026-10-06: Cut to 49 words for the linkedin_note move (extro). Nothing sent.

## 2026-10-10: LIVE SEND (extro-daily 10-06 retry). Supersedes the 10-06 text. Send Mon 2026-10-12.

**Channel:** LinkedIn, the August thread. The FOMC line is gone. The give is now the Acquisition Network screening work (profile fact `acqnet`, stated in past tense).

> Hey Grayson,
>
> My August training ask was the wrong one, and I've dropped that project.
>
> How did you land JPMorganChase's Emerging Talent internship, and what's a normal week like? I ran 300-plus company screens at Acquisition Network and want markets next.
>
> Kenneth

- Gate `--level analyst`, file mode against this contact's anchors: MASS 7 / SIGNAL 94, SEND (2026-10-10). 39 words, 265 characters.
- No reply by 2026-10-26 means the thread is closed.
- After sending: `py -3 bin/network/mark_sent.py grayson-stier`.
