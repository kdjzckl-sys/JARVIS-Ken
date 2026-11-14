---
name: Gregg Novek
network: s-and-t
tier: analyst
tier_basis: "Export title 'Credit Product Specialist' maps to no rung on the sell-side ladder. Derived DOWNWARD per the standing rule (contacts/README.md); his seniority is visibly higher (MBA, says he mentors young people). Gap recorded, nothing inferred upward."
entry: warm
role: Credit Product Specialist, S&P Global Market Intelligence (export title)
firm: S&P Global Market Intelligence
how_met: cold-converted
how_kenneth_knows: "LinkedIn 1st-degree. Gregg opened the thread himself 2026-02-09 ('How can I help you?'), offered a phone call within minutes, and said he mentors young people. Kenneth deferred twice; Gregg's last message (2026-03-01): 'Next week is good! Whatever works.' Kenneth never set the time."
status: warm-dormant
sourced: 2026-10-02
first_touch: 2026-02-09
planned_first_touch: ""
last_touch: 2026-03-01
next_touch: 2026-11-18
priority: high
pirate_overlap: false
email: ""
linkedin: ""
phone: ""
channel: linkedin
channel_verified: verified
channel_source: "Kenneth's own LinkedIn data export (Complete_LinkedInDataExport_09-06-2026), messages.csv, read 2026-10-02 via bin/network/linkedin_graph.py thread 'Gregg Novek' (9 messages)"
email_source: ""
email_verified: ""
email_pattern: ""
email_pattern_basis: ""
inbox: ""
channel_checked: 2026-10-02
source: kenneth
source_urls: []
queued_at: "2026-10-02"
crm: st
---

# Gregg Novek

## Why this person matters
A self-described mentor who answered Kenneth in four minutes, volunteered his number, and said yes three times (02-09, 02-13, 03-01). The thread did not die on his side. A credit-data seat at S&P Global is not a desk, but it sits next to every credit desk, and he has already shown he spends time on students. Kenneth's 02-09 opener claimed a Seton Hall path for him. **That is Kenneth's claim, not verified**, and it is not used.

## Touchpoints
- 2026-02-09 — Gregg opened ("How can I help you?"); Kenneth sent his formal opener; Gregg offered a phone call that week and said he mentors young people. Kenneth proposed Tue/Thu 3-5pm.
- 2026-02-13 — Kenneth: "Got caught up with things", asked about next week. Gregg: "All good. Next week fine!"
- 2026-02-28 — Kenneth's templated availability note.
- 2026-03-01 — **Gregg: "Next week is good! Whatever works."** Last message in the thread. **Kenneth owes the time: 215 days.**
- 2026-10-02 — Entered by extro from the gone-quiet ledger (warm thread that was outside the CRM). Re-open drafted below for 2026-10-26. Nothing sent.
- 2026-10-15 — Call-push check (OUTCRY dispatch): the 10-04 draft already asks for a call (Thu 10/29 at 4); text unchanged. Send 10-26 -> 10-19. Nothing sent.
- 2026-10-15 — Pulled forward from 2026-10-19 into SEND TODAY (`os/career/calls/2026-10-15-call-push.md`); the call days in the 2026-10-15 draft still sit 4+ days out. Nothing sent.
- 2026-11-14 — follow-up drafted 2026-11-14, NOT sent. Text: `outbox/2026-11-14-li-followups/FOLLOWUPS.md`, send Wed 2026-11-18.

## Draft - re-open (LinkedIn, existing thread, send 2026-10-26)

> Hey Gregg,
>
> In March you said next week was good, whatever worked, and I never picked a time.
>
> Since then I was elected co-VP of Seton Hall's student-managed fund.
>
> You mentioned you mentor students, so I'm taking you up on it: how does credit product work at S&P Global connect to the people who trade the bonds? Does a 10-minute call fit next Tuesday, Wednesday or Thursday? No worries if a short reply is easier.
>
> Best regards,
> Kenneth Lionel

- 73 words in the body (79 with greeting and sign-off; trimmed 2026-10-03 so the whole message clears the kenneth-t1 80-word cap on either reading). In-thread message, no 300-character limit.
- Gate: `py -3 os/career/outreach/cli.py score --stdin --level analyst` -> **MASS 30 / SIGNAL 64, SEND** (re-run 2026-10-03 on the trimmed text).
- Kenneth facts cited: Seton Hall (`memory/user_education_recruiting_facts.md`); co-VP elected 2026-09-01 (`os/career/connect/profile.json` kenneth_facts.hsf_covp). "Mentor" is Gregg's own word (02-09 message).
- **Follow-up trigger:** if no reply 5 business days after the send, one followup-t1; then the t2 release 10 business days later; then stop.

## Notes
- He volunteered a phone number in-thread. It stays in the export; it is not a channel and is not copied here.
- He lives outside the NY area per his own 02-09 message, so the ask is a call, never coffee.

## 2026-10-04 — VOICE REWRITE. THIS IS THE LIVE SEND. Supersedes every earlier draft in this file and in connect/drafts/2026-10-01.md / 2026-10-02.md.

Why rewritten: the 10-02 send sheet scored 17/20 and lost on voice: every message ended on a soft escape hatch plus "Best regards, Kenneth Lionel", and "10 minutes by phone, Tuesday through Thursday" repeated across the batch. This version drops the escape hatch, signs by channel (chat-register "Kenneth" or nothing in threads Kenneth has already had; no sign-off on connection notes; "Best regards, Kenneth Lionel" only on cold first-touch email), and asks for one specific thing.

In-thread LinkedIn. **Send Mon 2026-10-26.** Ask: Thu 10-29 at 4 (he lives in Chapel Hill: phone only, never coffee). Follow-up: 5 business days, t1; t2 ten business days later; stop.

> Hey Gregg,
>
> In February I told you to expect my call, and you said whatever works. I never picked up the phone. That one's mine to fix.
>
> Since then I built a public model of 36 years of Fed rate decisions, and Seton Hall's student fund elected me co-VP. You offered to mentor, so: where does credit data work at S&P Global meet the people trading the bonds?
>
> Does Thursday the 29th at 4 work for a call?
>
> Kenneth

- Gate `--level analyst`: MASS 6.7 / SIGNAL 68.8, SEND (2026-10-04). 79 words, 412 characters.

- 2026-10-04 — Voice rewrite written (extro). Nothing sent. After sending: `py -3 bin/network/mark_sent.py gregg-novek`.

## 2026-10-30 - report-back re-date. LIVE. Supersedes the 2026-10-04 voice rewrite (its call day has passed).

In-thread LinkedIn. **Send Tue 2026-11-03.** Ask: Thu 11/5 at 4 (phone only, he is in Chapel Hill). Follow-up: followup-t1 at +5 business days (11-10), followup-t2 ten business days later, then stop.

> Hey Gregg, back in March you said whatever worked for you, and I never set the time. That's on me. Since then Seton Hall's student fund elected me co-VP, and I built a public model that forecasts the Fed's next rate decision. You offered to mentor students, so I'm asking: where does credit data at S&P Global meet the people trading the bonds? Does Thursday 11/5 at 4 work for a call?
>
> Kenneth

- 72 words, 394 characters. Gate `--level analyst`: MASS 7 / SIGNAL 69, SEND.
- 2026-10-30 - Rewritten by extro (connect queue `report_back`). Nothing sent. After sending: `py -3 bin/network/mark_sent.py gregg-novek`.
- 2026-11-14 (extro-daily) - FOLLOWUPS.md section 12 is the ONE live text (send Wed 11-18); FOMC-model report-back line added there. The 2026-10-30 section above is SUPERSEDED. Nothing sent.
