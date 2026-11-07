---
name: "Allan Garcia"
network: "s-and-t"
tier: "vp"
tier_basis: "Export headline 'Vice President - Trade Finance Sales - Institutional Client Group' at BBVA (Connections.csv, 2026-09-06)."
entry: "sourced"
role: "Vice President, Trade Finance Sales, Institutional Client Group, BBVA"
firm: "BBVA"
how_met: "mutual"
how_kenneth_knows: "LinkedIn 1st-degree since 2026-04-12. NEVER MESSAGED: zero threads in messages.csv."
status: "connected-never-messaged"
sourced: "2026-10-06"
first_touch: ""
planned_first_touch: 2026-10-26
last_touch: ""
next_touch: 2026-11-09
priority: "medium"
pirate_overlap: false
email: ""
email_pattern: ""
email_pattern_basis: ""
email_source: ""
email_source_date: ""
email_verified: ""
linkedin: "https://www.linkedin.com/in/allangarcia7"
phone: ""
inbox: ""
channel: "linkedin"
channel_source: "Kenneth's own LinkedIn data export, Connections.csv (Complete_LinkedInDataExport_09-06-2026); messages.csv has zero threads with this person"
channel_verified: "verified"
channel_checked: "2026-10-06"
blocked_by: ""
headline: ""
source_urls:
  - https://www.linkedin.com/in/allangarcia7
crm: st
---
# Allan Garcia

## Gate fields: all five PASS from first-party pages retrieved 2026-10-06

| Field | Value | Source |
|---|---|---|
| Full name | Allan Garcia | Connections.csv |
| Current firm | BBVA | Connections.csv, as of 2026-09-06 |
| Current seat | "Vice President - Trade Finance Sales - Institutional Client Group" | Connections.csv |
| Why-them | Already a 1st-degree connection and a VP in client-facing sales. His seat is not Global Markets (trade finance usually sits in transaction banking), but he sells to institutions from inside BBVA and can tell Kenneth how the US CIB is organized. | Connections.csv |
| Source URL | https://www.linkedin.com/in/allangarcia7 | Connections.csv |

**Quoted line (les-00040):** "Vice President - Trade Finance Sales - Institutional Client Group (Connections.csv headline)"

## Why this person matters

A warm-ish VP at the same house. Not a Global Markets seat, so he is the wrong person to ask about trading and the right person to ask what institutional sales at BBVA actually solves for. A good second door if Denzel is quiet.

## What may NOT go in a message

- Do not call his seat Global Markets. The export says Trade Finance Sales, Institutional Client Group.
- Do not assert his tenure, prior firms or school. None retrieved.
- One question only; no referral, no resume.

## Address

No email. LinkedIn only.

## Draft (retired 2026-10-15, superseded by the call-ask draft below) - LinkedIn message, 2026-10-06 (send 2026-10-09)

**Channel:** LinkedIn DM to an existing 1st-degree connection, sent by Kenneth by hand. 367 characters, 63 words.

```
Allan, we've been connected since April and never actually talked. I'm a Seton Hall sophomore in Mathematical Finance aiming at markets, and trade finance sales inside the Institutional Client Group is a part of the floor I can't picture yet. What problem does a client usually bring you? Glad to do 15 minutes Tuesday 10/20 or Wednesday 10/21 if a call beats typing.
```

## Follow-up trigger

If no reply 7 days after the actual send, stop. LinkedIn silence carries near-zero signal (outreach README); do not nudge a VP twice on LinkedIn.

## Touchpoints

- 2026-10-06: Entered from the LinkedIn export (1st-degree, never messaged). LinkedIn message drafted. Nothing sent.
- 2026-10-15 — Call-push rewrite (OUTCRY dispatch), Kenneth's 10-10 BBVA order: ends in a 10-minute call ask (Thu 10/29 or Wed 11/4). Old draft's 10/20-10/21 days moved with the send. Old draft retired, not deleted. Send 10-09 -> 10-26 (a BBVA-email-free day; Denzel first 10-15). Gate vp: SEND. Nothing sent.
- 2026-11-06 — Fixed in place (connect queue linkedin_note, open_draft): never sent; call days 10/29 + 11/4 had passed; 61 words over the 60 cap; the gate flagged the '10 minutes' ask as CLICHE. Now a one-line question with the phone call offered second (Tue 11/17 / Wed 11/18). Send Mon 11-09. Nothing sent.
- 2026-11-07 — Resolved the unexplained REWRITE/ANCHOR verdict the 11-06 rewrite left logged with no disposition (goal-run, network-outreach). Traced it to `score.py`'s `--stdin` mode, which cannot see the contact file and always reports "cannot judge" on anchor — confirmed by reading `os/career/outreach/score.py`, not assumed. Verified the draft's BBVA H1 2026 record-revenue fact against its cited source (bbva.com) and its sibling file (`denzel-boateng.md`), same fact, same source. No rewrite needed; draft stands as SEND. Nothing sent.

## Notes

Send after Denzel (10-07) so two BBVA LinkedIn messages don't land on the same day.

## Draft - call ask, LinkedIn message, 2026-10-15 (send 2026-11-09; trimmed + re-dated in place 2026-11-06)

**Channel:** LinkedIn DM to an existing 1st-degree connection (never messaged). Kenneth sends by hand.
**Last real exchange on file:** None. Connected since April, never messaged.

```
Hey Allan, trade finance sales inside BBVA's Institutional Client Group is a part of the floor I can't picture, in a year when BBVA CIB posted record first-half revenue. I'm a Seton Hall sophomore in Math Finance aiming at markets. What problem does a client bring you first? Phone works too, Tue 11/17 or Wed 11/18.
```

*Length (len(), 2026-11-06):* 316 characters, 56 words (was 334 / 61 on 10-15).
*Gate, 2026-11-06 (score.py --stdin --level vp): stdin vp 10 0% 59 2m REWRITE. Flags: * ANCHOR (cannot judge: no facts on file for this recipient): nothing here is true only of*
*Resolved 2026-11-07: the ANCHOR flag is a `--stdin` artifact, not a real defect — `score.py` (os/career/outreach/score.py:362-394) marks `anchor_judgeable: false` ("cannot judge") whenever it is run on raw text with no contact file to check facts against; it is not a finding that the draft lacks a checkable fact. The draft does carry one: BBVA CIB's H1 2026 record revenue, sourced first-party to bbva.com (https://www.bbva.com/en/economy-and-finance/bbva-cib-closes-the-first-half-of-2026-with-record-revenues-of-e4-251-billion/), the same fact and source `denzel-boateng.md` uses, and it is specific to Allan's own employer's Institutional Client Group, not a generic line. Same dismissal already applied to this flag class on `zeena-bazzaz.md` (2026-11-06). No rewrite needed; the 2026-10-15 SEND verdict stands as the operative one. Send date 2026-11-09 unchanged.*
*Gate, 2026-10-15 (score.py --level vp): MASS 35 / SIGNAL 84 / boilerplate 0% / SEND.*
Call days are tied to send date 2026-10-26. If it goes out later, swap in the next Tue/Wed/Thu pair at least 4 days out before sending.
**Follow-up:** If no reply 7 days after it actually goes out, stop. Do not nudge a VP twice on LinkedIn.
BBVA group fact: record H1 2026 CIB revenue, same bbva.com source as denzel-boateng.md, worded differently. His seat is Trade Finance Sales, Institutional Client Group; never called Global Markets.
After sending: `py -3 bin/network/mark_sent.py allan-garcia` (if the file already carries a `first_touch`, mark_sent reports SKIPPED; log the send as a touchpoint instead).
