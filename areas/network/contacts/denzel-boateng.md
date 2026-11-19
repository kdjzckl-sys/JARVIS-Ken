---
name: "Denzel Boateng"
network: "s-and-t"
tier: "analyst"
tier_basis: "Export headline 'Global Markets Summer Analyst' at BBVA (Connections.csv, current as of 2026-09-06). Summer analyst seat; nearest enumerated tier is analyst."
entry: "sourced"
role: "Global Markets Summer Analyst, BBVA"
firm: "BBVA"
how_met: "mutual"
how_kenneth_knows: "LinkedIn 1st-degree since 2025-09-09. NEVER MESSAGED: zero threads in messages.csv."
status: "connected-never-messaged"
sourced: "2026-10-06"
first_touch: ""
planned_first_touch: 2026-10-15
last_touch: ""
next_touch: 2026-10-15
priority: "high"
pirate_overlap: false
email: ""
email_pattern: ""
email_pattern_basis: ""
email_source: ""
email_source_date: ""
email_verified: ""
linkedin: "https://www.linkedin.com/in/denzelboateng"
phone: ""
inbox: ""
channel: "linkedin"
channel_source: "Kenneth's own LinkedIn data export, Connections.csv (Complete_LinkedInDataExport_09-06-2026); messages.csv has zero threads with this person"
channel_verified: "verified"
channel_checked: "2026-10-06"
blocked_by: ""
headline: ""
source_urls:
  - https://www.linkedin.com/in/denzelboateng
crm: st
---
# Denzel Boateng

## Gate fields: all five PASS from first-party pages retrieved 2026-10-06

| Field | Value | Source |
|---|---|---|
| Full name | Denzel Boateng | Connections.csv |
| Current firm | BBVA | Connections.csv, as of 2026-09-06 |
| Current seat | "Global Markets Summer Analyst" | Connections.csv |
| Why-them | The near-peer door: he holds the exact seat Kenneth is recruiting for (BBVA Global Markets summer analyst), and he is already a 1st-degree connection. | Connections.csv |
| Source URL | https://www.linkedin.com/in/denzelboateng | Connections.csv |

**Quoted line (les-00040):** "Global Markets Summer Analyst (BBVA), Connections.csv headline as of 2026-09-06"

## Why this person matters

He is the one person in the CRM who has done the seat Kenneth wants. The trade is small and fair: a student two years behind asks how he got in. He can say what the process looked like from inside, which desk he sat on, and who on the BBVA side runs recruiting, which is the named-recruiter gap no public page fills (les-00039). Highest-value BBVA touch in this batch, and the cheapest.

## What may NOT go in a message

- Do not name his school, class year, or desk. None of it is in the export, and his profile was not retrieved.
- Do not say 'last summer'. The export shows the headline, not the program dates.
- Do not ask for a referral. That unlocks only after a real conversation.

## Address

No email. LinkedIn only (`channel: linkedin`). Kenneth sends by hand. Never automate.

## Draft (retired 2026-10-15, superseded by the call-ask draft below) - LinkedIn message, 2026-10-06 (send 2026-10-07)

**Channel:** LinkedIn DM to an existing 1st-degree connection, sent by Kenneth by hand. 294 characters, 54 words.

```
Hey Denzel, your profile has you as a Global Markets Summer Analyst at BBVA, which is the seat I'm chasing for summer 2028. I'm a sophomore in Mathematical Finance at Seton Hall. How did you land it? Happy to hear it over a quick 15-minute call if that's easier, Thursday 10/15 or Friday 10/16.
```

## Follow-up trigger

If no reply 7 days after the actual send, one nudge in the same thread: "Even a two-line answer helps: was it a campus event, a referral, or the online application?" Then stop.

## Touchpoints

- 2026-10-06: Entered from the LinkedIn export (1st-degree, never messaged). LinkedIn message drafted. Nothing sent.
- 2026-10-15 — Call-push rewrite (OUTCRY dispatch), Kenneth's 10-10 BBVA order (about him, a BBVA group fact, short intro, call): ends in a 10-minute call ask (Tue 10/20 or Wed 10/21). The old draft's Thu 10/15 / Fri 10/16 days were stale. Old draft retired, not deleted. Send 10-07 -> 10-15. Gate analyst: SEND. Nothing sent.

## Notes

The near-peer door named in the OUTCRY brief. If he replies, the second question is who ran BBVA US campus recruiting for his class. That fills the recruiter seat this pass could not source.

## Draft - call ask, LinkedIn message, 2026-10-15 (send 2026-10-15)

**Channel:** LinkedIn DM to an existing 1st-degree connection (never messaged). Kenneth sends by hand.
**Last real exchange on file:** None. 1st-degree, never messaged.

```
Hey Denzel, your profile has you as a Global Markets Summer Analyst at BBVA, the seat I'm chasing for summer 2028, and BBVA CIB just closed a record first half. I'm a Math Finance sophomore at Seton Hall. Could I call you for 10 minutes Tue 10/20 or Wed 10/21 on how you landed it?
```

*Length (len(), 2026-10-15):* 281 characters, 55 words.
*Gate, 2026-10-15 (score.py --level analyst): MASS 31 / SIGNAL 84 / boilerplate 0% / SEND.*
Call days are tied to send date 2026-10-15. If it goes out later, swap in the next Tue/Wed/Thu pair at least 4 days out before sending.
**Follow-up:** If no reply 7 days after it actually goes out, one nudge in-thread: "Even a two-line answer helps: was it a campus event, a referral, or the online application?" Then stop.
BBVA group fact: BBVA CIB closed H1 2026 with record revenues, https://www.bbva.com/en/economy-and-finance/bbva-cib-closes-the-first-half-of-2026-with-record-revenues-of-e4-251-billion/ (cited in david-fritz.md, read 2026-10-10). No school, class year, desk or 'last summer' asserted.
After sending: `py -3 bin/network/mark_sent.py denzel-boateng` (if the file already carries a `first_touch`, mark_sent reports SKIPPED; log the send as a touchpoint instead).

## 2026-10-21 (extro daily)
- Re-dated / rewritten in `connect/drafts/2026-10-21.md` (call days in the 10-15 text had passed or were too close). That section supersedes the 10-15 call-ask here. Nothing sent.

## 2026-11-04 (extro daily)
- Superseded by the text below (10/28-10/29 call days passed; 'just closed' was stale for a June half-year). **Send Tue 11-10.** Nothing sent.

> Hey Denzel, your profile has you as a Global Markets Summer Analyst at BBVA, the seat I'm chasing for summer 2028, and BBVA CIB posted a record first half. I'm a Math Finance sophomore at Seton Hall. Would a call Thu 11/12 or Tue 11/17 work, to hear how you landed it?

- Gate `--level analyst`: MASS 5 / SIGNAL 59, **REWRITE**. 52 words incl. greeting and sign-off, 268 characters (len()). Only flag is ANCHOR (cannot judge): stdin mode carries no recipient facts; the hook is the fact named in the Channel line.

## 2026-11-18 (extro daily re-fire)
- Superseded in place by the text below: 11/12 and 11/17 passed unsent, and the record-first-half line is cut (a June fact in late November). **Send Tue 11-24.** Nothing sent.

> Hey Denzel, your profile has you as a Global Markets Summer Analyst at BBVA, which is the seat I'm chasing for summer 2028. I'm in my sophomore year at Seton Hall, majoring in Math Finance. Would a call Tue 12/1 or Wed 12/2 work, to hear how you landed it?
> Kenneth

- 264 characters (len()). Gate `--level analyst`: only flag ANCHOR (stdin artifact). Pre-send: if his headline is no longer the summer seat, fix the seat line.
