---
name: John Novak
network: s-and-t
tier: analyst
tier_basis: "Export title 'Sales Specialist' maps to no rung. Derived DOWNWARD per contacts/README.md; his seniority is probably higher. Gap recorded, nothing inferred upward."
entry: sourced
role: Sales Specialist, Matrix Executions
firm: Matrix Executions
how_met: cold-converted
how_kenneth_knows: "LinkedIn 1st-degree since 2026-03-11. He replied within 20 minutes, asked Kenneth to call him after the close, and they spoke that evening (Kenneth: 'great talking to you'). He sent his email 03-12. Nothing since: Kenneth owes the move."
status: warm-dormant
sourced: 2026-10-02
first_touch: 2026-03-11
planned_first_touch: ""
last_touch: 2026-03-12
next_touch: 2026-11-19
priority: high
pirate_overlap: false
email: ""
linkedin: "https://www.linkedin.com/in/john-novak-510906307"
channel: linkedin
channel_verified: verified
channel_source: "Kenneth's own LinkedIn data export, Connections.csv (Complete_LinkedInDataExport_09-06-2026); seat as of 2026-09-06; thread read 2026-10-02 via bin/network/linkedin_graph.py thread 'John Novak' (5 messages)"
source_urls:
  - https://www.linkedin.com/in/john-novak-510906307
crm: st
---

# John Novak

## Gate fields

| Field | Value | Source |
|---|---|---|
| Full name | John Novak | LinkedIn export, Connections.csv |
| Current firm | Matrix Executions | same, as of 2026-09-06 |
| Current seat | Sales Specialist | same. Self-reported |
| Why-them | One of the 15 market professionals who said yes to Kenneth (gone-quiet ledger, this morning's extro brief): a phone call held 2026-03-11, his email sent 03-12, then 204 days of silence from Kenneth's side. The warmest dormant thread still outside the CRM. | thread, 5 messages |
| Source URL | https://www.linkedin.com/in/john-novak-510906307 | Connections.csv URL column |

## Why this person matters
He already gave Kenneth time once, the same day Kenneth asked. An execution-sales seat sits on the equities trading side Kenneth is recruiting into. The re-open closes a loop Kenneth left open. Nothing from the March call is on file, so the message doesn't pretend to report on advice.

## Touchpoints
- 2026-03-11 — Kenneth's formal opener. John replied within 20 minutes with a number to call after the close. Kenneth afterwards: "great talking to you". Call held.
- 2026-03-12 — John sent his email address. No reply from Kenneth.
- 2026-10-02 — Entered by extro (part B) from the gone-quiet ledger. Re-open drafted below. Nothing sent.
- 2026-10-15 — Call-push check (OUTCRY dispatch): the 10-04 draft already asked for a call, but on a dead date (Tue 10-13). Re-issued with two days (Thu 10/22 or Tue 10/27, after the close) and "at Matrix Executions" added, because the gate scored the old text ANCHOR hard-fail in file mode. Old draft retired, not deleted. Send 10-06 -> 10-19. Gate analyst: SEND. Nothing sent.
- 2026-10-15 — Pulled forward from 2026-10-19 into SEND TODAY (`os/career/calls/2026-10-15-call-push.md`); the call days in the 2026-10-15 draft still sit 4+ days out. Nothing sent.
- 2026-11-14 — follow-up drafted 2026-11-14, NOT sent. Text: `outbox/2026-11-14-li-followups/FOLLOWUPS.md`, send Thu 2026-11-19.

## Draft (retired 2026-11-01, superseded by connect/drafts/2026-11-01.md) — re-open (LinkedIn, existing thread, send 2026-10-19)

> Hey John,
>
> You took my call after the close in March and emailed me the next day, and I never followed up. That's on me. Since March, the Hall Street Fund at Seton Hall elected me co-VP.
>
> How does the sales seat at Matrix Executions run day to day? I'd value 10 minutes by phone after the close, Tuesday through Thursday. If that's not easy, a line here is plenty.
>
> Best regards,
> Kenneth Lionel

- 74 words incl. greeting and sign-off. Gate analyst: MASS 34 / SIGNAL 64, SEND.
- Kenneth fact: co-VP elected 2026-09-01 (`profile.json` kenneth_facts). "Since March" is accurate because the election came after the call.
- Follow-up trigger: if no reply 10 business days after the send, one followup-t1; then stop.

- 2026-11-01 — Connect queue served `report_back`. Thread re-read via `linkedin_graph.py thread 'John Novak'`: still 5 messages, nothing after 03-12 (the export ends 09-06, so later messages wouldn't show). The 10-15 re-open was never sent. What was said on the March call isn't on file anywhere, so the new draft reports what Kenneth did since and doesn't claim to have acted on advice. Live text: `connect/drafts/2026-11-01.md`. Send Tue 11-03. Nothing sent (extro-daily).

## Notes
- He shared a personal email address in the thread. It stays in the export, isn't copied here, and isn't the channel.
- Kenneth's 03-11 opener described John's background (a previous employer and a school). That is Kenneth's claim, unverified here, and is not used.
- The name is close to `gregg-novek.md` (S&P Global). Different people and firms. The two re-opens are a week apart (10-19, 10-26) and share no sentence.

## (retired 2026-10-15, superseded by the call-ask draft below) 2026-10-04 — VOICE REWRITE. THIS IS THE LIVE SEND. Supersedes every earlier draft in this file and in connect/drafts/2026-10-01.md / 2026-10-02.md.

Why rewritten: the 10-02 send sheet scored 17/20 and lost on voice: every message ended on a soft escape hatch plus "Best regards, Kenneth Lionel", and "10 minutes by phone, Tuesday through Thursday" repeated across the batch. This version drops the escape hatch, signs by channel (chat-register "Kenneth" or nothing in threads Kenneth has already had; no sign-off on connection notes; "Best regards, Kenneth Lionel" only on cold first-touch email), and asks for one specific thing.

In-thread LinkedIn. **Send Tue 2026-10-06** (moved up from 10-19: a 208-day debt to someone who took the call the same day). Ask: a call after the close Tue 10-13. Follow-up: if no reply 10 business days after send, one t1, then stop.

> Hey John,
>
> You took my call after the close in March and sent your email the next day, and then I went quiet for seven months. That's on me.
>
> Since then Seton Hall's Hall Street Fund made me co-VP, and I wrote the thesis behind our 200-share Merck position.
>
> Execution sales is the seat I understand least. Can I call you after the close on Tuesday the 13th?
>
> Kenneth

- Gate `--level analyst`: MASS 6.7 / SIGNAL 68.8, SEND (2026-10-04). 69 words, 367 characters.

- 2026-10-04 — Voice rewrite written (extro). Nothing sent. After sending: `py -3 bin/network/mark_sent.py john-novak`.

## Draft - call ask, LinkedIn message, 2026-10-15 (send 2026-10-19)

**Channel:** LinkedIn, existing thread. Kenneth sends by hand.
**Last real exchange on file:** 2026-03-11 call held after the close (Kenneth: "great talking to you"); 2026-03-12 John sent his email address. No reply from Kenneth since.

```
Hey John,

You took my call after the close in March and sent your email the next day, and then I went quiet for seven months. That's on me.

Since then Seton Hall's Hall Street Fund made me co-VP, and I wrote the thesis behind our 200-share Merck position.

Execution sales at Matrix Executions is the seat I understand least. Can I call you after the close Thursday the 22nd or Tuesday the 27th?

Kenneth
```

*Length (len(), 2026-10-15):* 406 characters, 75 words.
*Gate, 2026-10-15 (score.py --level analyst): MASS 7 / SIGNAL 94 / boilerplate 0% / SEND.*
Call days are tied to send date 2026-10-19. If it goes out later, swap in the next Tue/Wed/Thu pair at least 4 days out before sending.
**Follow-up:** If no reply 10 business days after it actually goes out, one followup-t1; then stop.
After sending: `py -3 bin/network/mark_sent.py john-novak` (if the file already carries a `first_touch`, mark_sent reports SKIPPED; log the send as a touchpoint instead).
