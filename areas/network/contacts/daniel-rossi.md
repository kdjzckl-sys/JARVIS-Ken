---
name: Daniel Rossi
network: s-and-t
tier: analyst
entry: warm
role: Global Finance & Business Management Analyst, JPMorganChase
firm: JPMorganChase
how_met: cold-converted
how_kenneth_knows: "LinkedIn 1st-degree since 2025-10-01. Kenneth opened on the Hall Street Fund tie; Daniel replied 2025-11-10, offered a call and gave a phone number 2025-11-11."
status: warm-dormant
sourced: 2026-10-01
first_touch: 2025-10-01
planned_first_touch: ""
last_touch: 2026-02-28
next_touch: 2026-11-17
priority: high
pirate_overlap: true
email: ""
linkedin: ""
channel: linkedin
channel_verified: verified
channel_source: "Kenneth's own LinkedIn data export (Complete_LinkedInDataExport_09-06-2026), messages.csv via bin/network/linkedin_graph.py thread"
source_urls: []
queued_at: "2026-10-01"
crm: st
---

# Daniel Rossi

## Why this person matters
He is a former Hall Street Fund president (per Kenneth's own 2025-10-01 opener, undisputed by Daniel; **not independently verified**), now in Global Finance & Business Management at JPMorganChase. He walked the exact path from the fund into a bank seat, and he has already replied once and offered a call.

## Touchpoints
- 2025-10-01 — Kenneth's opener (HSF tie, asked about his JPM path).
- 2025-11-10 → 11-11 — Daniel replied, offered a call "next Wednesday", and gave a phone number. **No record the call happened.**
- 2026-02-28 — Kenneth's check-in. **Unanswered.**
- 2026-10-01 — Entered from the connect queue (report_back). Draft in kenneth-t1 format staged for 2026-10-02 in `areas/network/connect/drafts/2026-10-01.md`. Nothing sent.
- 2026-10-02 — Gone-quiet ledger: Kenneth owes the move. On 2025-11-11 he wrote "I'll send my personal zoom link early in the day next Wednesday" and Daniel answered with a phone number. Nothing after that until a templated 02-28 check-in. Send date **10-02 -> 10-15** (collision with Savastano). Draft text unchanged. Nothing sent.
- 2026-10-15 — Call-push check (OUTCRY dispatch): the 10-04 draft already asks for a call (Wed 10/21 after 2, the day he picked last November); text unchanged. Send 10-15 -> 10-16 (JPM stagger: Rizzo 10-15 first). Nothing sent.
- 2026-11-14 — follow-up drafted 2026-11-14, NOT sent. Text: `outbox/2026-11-14-li-followups/FOLLOWUPS.md`, send Tue 2026-11-17.

## Notes
- The HSF-president tie may be used as shared ground in a message to Daniel himself. Do not cite it to `pirate` or anyone else as a verified alumnus until the fund's roster confirms it.
- The next send is Kenneth's third in a row. If silent by 2026-11-06, park until 2027-01.
- He volunteered a phone number in the thread. It stays in the export, is not a channel, and is not copied here.

## 2026-10-04 — VOICE REWRITE. THIS IS THE LIVE SEND. Supersedes every earlier draft in this file and in connect/drafts/2026-10-01.md / 2026-10-02.md.

Why rewritten: the 10-02 send sheet scored 17/20 and lost on voice: every message ended on a soft escape hatch plus "Best regards, Kenneth Lionel", and "10 minutes by phone, Tuesday through Thursday" repeated across the batch. This version drops the escape hatch, signs by channel (chat-register "Kenneth" or nothing in threads Kenneth has already had; no sign-off on connection notes; "Best regards, Kenneth Lionel" only on cold first-touch email), and asks for one specific thing.

In-thread LinkedIn. **Send Thu 2026-10-15.** Ask: Wed 10-21 after 2 (the day he picked last November). Third Kenneth message in a row in this thread: if silent by 11-13, park until January 2027.

> Hey Daniel,
>
> Last November you offered a Wednesday call and gave me your number, and I never made the call. Fair to say I owe you one.
>
> A year on from my first note, I'm co-VP of the Hall Street Fund you used to run, and the fund's 200-share Merck position came out of a thesis I wrote.
>
> How did running HSF translate once you got to JPMorgan? Does Wednesday the 21st after 2 work for a call?

- Gate `--level analyst`: MASS 6.2 / SIGNAL 68.8, SEND (2026-10-04). 78 words, 392 characters.

- 2026-10-04 — Voice rewrite written (extro). Nothing sent. After sending: `py -3 bin/network/mark_sent.py daniel-rossi`.

## 2026-10-30 - report-back re-date. LIVE. Supersedes the 2026-10-04 voice rewrite (its call day has passed).

In-thread LinkedIn. **Send Mon 2026-11-02.** Ask: Wed 11/4 after 2. Follow-up: None: this is Kenneth's third message in a row in this thread. Silent by 2026-11-13 means park until January 2027.

> Hey Daniel, I still owe you the Wednesday call you offered last November. Since then I became co-VP of the Hall Street Fund, and our Merck position came out of a thesis I wrote. I'd like to hear how running HSF carried over once you got to JPMorgan. Would Wednesday 11/4 after 2 work for 10 minutes by phone?
>
> Kenneth

- 59 words, 317 characters. Gate `--level analyst`: MASS 31 / SIGNAL 69, SEND.
- 2026-10-30 - Rewritten by extro (connect queue `report_back`). Nothing sent. After sending: `py -3 bin/network/mark_sent.py daniel-rossi`.
- 2026-11-14 (extro-daily) - FOLLOWUPS.md section 6 is the ONE live text (send Tue 11-17); report-back line restored there. The 2026-10-30 section above is SUPERSEDED, do not send it. Nothing sent.
