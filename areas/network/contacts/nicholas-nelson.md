---
name: Nicholas Nelson
network: s-and-t
tier: associate
tier_basis: "LinkedIn Connections.csv position 'Senior Associate' (Kenneth's export). Seat is non-desk by his own description ('financial tech, more support style role'); recorded as associate from the title, nothing higher inferred."
entry: warm
role: Senior Associate, JPMorgan Chase & Co. (export title; in his own words a "financial tech, more support style role")
firm: JPMorgan Chase & Co.
how_met: cold-converted
how_kenneth_knows: "LinkedIn 1st-degree. Kenneth cold-opened 2026-03-05; Nicholas replied 2026-03-26, agreed a call for Tuesday 2026-03-31 after 7pm, switched to phone at Kenneth's request, CALLED KENNETH at 23:01 that night and asked him to call back. No callback on record."
status: warm-dormant
sourced: 2026-10-02
first_touch: 2026-03-05
planned_first_touch: ""
last_touch: 2026-03-31
next_touch: 2026-11-18
priority: high
pirate_overlap: false
email: ""
linkedin: ""
phone: ""
channel: linkedin
channel_verified: verified
channel_source: "Kenneth's own LinkedIn data export (Complete_LinkedInDataExport_09-06-2026), messages.csv, read 2026-10-02 via bin/network/linkedin_graph.py thread 'Nicholas Nelson' (11 messages)"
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

# Nicholas Nelson

## Why this person matters
He is the only person in Kenneth's export who actually **dialed Kenneth's phone** and got no callback. Every other lapsed thread in the lane went quiet; this one carries a concrete debt on Kenneth's side, which also makes it the easiest re-open in the network, because the honest first line writes itself. He described his seat as "financial tech, more support style" at JPMorgan, so the trade is a specific question about how tech supports a floor, not a desk pitch. Kenneth's 03-05 opener claimed a Seton Hall path for him. **That is Kenneth's claim, not verified**, and it is not used.

## Touchpoints
- 2026-03-05 — Kenneth's cold opener (old formal template).
- 2026-03-26 — Nicholas replied, apologised for the delay, offered Zoom, said he works until ~6:30.
- 2026-03-27 — Agreed: Tuesday after 7.
- 2026-03-31 19:57 — Kenneth asked to switch to phone; Nicholas agreed; Kenneth sent his number.
- 2026-03-31 23:01 — **Nicholas: "Hey just gave you a call. Feel free to call back once your available."** Last message in the thread. **Kenneth owes the callback: 185 days.**
- 2026-10-02 — Entered by extro from the gone-quiet ledger (warm thread that was outside the CRM). Re-open drafted below for 2026-10-23. Nothing sent.
- 2026-10-15 — Call-push check (OUTCRY dispatch): the 10-04 draft already asks for a call (Tue 10/27 at 7:30, his own after-7 window); text unchanged. Send 10-23 -> 10-20. Nothing sent.
- 2026-11-02 — Queue re-served `report_back`. The 10-04 live send (send 10-23, call Tue 10/27) was never sent and its days had passed. Superseded by the text in `connect/drafts/2026-11-02.md`: send Wed 11-04, call Tue 11/10 at 7:30 (his own after-7 window). Report-back content = what Kenneth did since (co-VP, FOMC model); no advice claimed. next_touch 10-20 -> 11-04. Nothing sent.
- 2026-11-14 — follow-up drafted 2026-11-14, NOT sent. Text: `outbox/2026-11-14-li-followups/FOLLOWUPS.md`, send Wed 2026-11-18.

## Draft - re-open (LinkedIn, existing thread, send 2026-10-23)

> Hey Nicholas,
>
> In March you called me at 7 as planned, and I never called back. That's on me.
>
> I'm a sophomore at Seton Hall and co-VP of the Hall Street Fund. Since spring I built a live FOMC model, which got me curious about the tech behind a trading floor.
>
> You called your seat the support side of financial tech at JPMorgan. Could we retry that call, 10 minutes, any Tuesday, Wednesday or Thursday after 7?
>
> Best regards,
> Kenneth Lionel

- 75 words in the body (81 with greeting and sign-off). In-thread message, so the 300-character limit does not apply.
- Gate: `py -3 os/career/outreach/cli.py score --stdin --level associate` -> **MASS 34 / SIGNAL 61, SEND** (2026-10-02). It trips the "10 min" CLICHE note, which is Kenneth's ratified phone ask (kenneth-t1).
- Kenneth facts cited: sophomore, Seton Hall (`memory/user_education_recruiting_facts.md`); co-VP Hall Street Fund (`os/career/connect/profile.json` kenneth_facts.hsf_covp); FOMC model live (`memory/project_fomc_engine_deploy_and_blocks.md`). "After 7" is his own stated window (03-26 and 03-27 messages).
- **Date:** 2026-10-23 (Fri). JPMorgan is the most crowded house in the October sheet. This goes after Rizzo (10-08) and Rossi (10-15), the two older warm JPM threads.
- **Follow-up trigger:** if no reply 5 business days after the send, one followup-t1 carrying something new; if still silent 10 business days after that, the followup-t2 release, then stop.

## Notes
- He gave a phone number in-thread. It stays in the export; it is not a channel and is not copied here.
- Kenneth addressed him as "Nelson" in March (his surname). The draft uses his first name.

## 2026-10-04 — VOICE REWRITE. THIS IS THE LIVE SEND. Supersedes every earlier draft in this file and in connect/drafts/2026-10-01.md / 2026-10-02.md.

Why rewritten: the 10-02 send sheet scored 17/20 and lost on voice: every message ended on a soft escape hatch plus "Best regards, Kenneth Lionel", and "10 minutes by phone, Tuesday through Thursday" repeated across the batch. This version drops the escape hatch, signs by channel (chat-register "Kenneth" or nothing in threads Kenneth has already had; no sign-off on connection notes; "Best regards, Kenneth Lionel" only on cold first-touch email), and asks for one specific thing.

In-thread LinkedIn. **Send Fri 2026-10-23.** Ask: Tue 10-27 at 7:30 (his own "after 7" window). **Timestamp correction:** the export is in UTC. His 23:01 call message is 7:01 PM Eastern, so "you called right at 7, as planned" is accurate; "11 at night" would be wrong. Follow-up: 5 business days, one t1; then t2 release 10 business days later; stop.

> Hey Nicholas,
>
> On March 31 you called right at 7, exactly as we'd planned, and I never called back. No excuse.
>
> Since then I built a public model of the Fed's reaction function, 36 years of FOMC meetings, refreshed every weekday. It made me curious how much of a JPMorgan floor runs on the tech side you described.
>
> You said evenings after 7 work best. Can I call you Tuesday the 27th at 7:30?

- Gate `--level associate`: MASS 6.7 / SIGNAL 68.8, SEND (2026-10-04). 74 words, 393 characters.

- 2026-10-04 — Voice rewrite written (extro). Nothing sent. After sending: `py -3 bin/network/mark_sent.py nicholas-nelson`.
