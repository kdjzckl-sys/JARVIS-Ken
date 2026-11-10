---
name: Samuel Kihuguru
network: s-and-t
tier: analyst
tier_basis: "Seton Hall, 11 Nov 2022: 'Today, he works at JPMorgan Chase as a public finance products data analyst.' FINRA CRD 7632576 read 2026-10-10: Active, J.P. Morgan Securities LLC, New York NY, since 12/5/2022, no other employer. Roughly four years in, so `analyst` on the printed title. Not promoted to `associate` because no source prints a newer title."
entry: sourced
role: Public Finance Products Data Analyst, J.P. Morgan Securities
firm: J.P. Morgan Securities LLC
how_met: cold
how_kenneth_knows: "Kenneth sent a LinkedIn invitation with no note on 2026-04-08 (Invitations.csv, OUTGOING). He is not in Connections.csv as of 2026-09-06, so it was still unaccepted then. 0 messages. Handed to extro by pirate's alumni pipeline (row: 'RECRUITING LANE — extro drafts, not pirate')."
status: invite-pending
sourced: 2026-10-10
first_touch: ""
planned_first_touch: 2026-10-15
last_touch: ""
next_touch: 2026-10-15
priority: medium
pirate_overlap: true
email: ""
linkedin: "https://www.linkedin.com/in/samuel-kihuguru"
channel: linkedin
channel_verified: verified
channel_source: "Kenneth's own LinkedIn data export, Invitations.csv inviteeProfileUrl (Complete_LinkedInDataExport_09-06-2026)"
source_urls:
  - https://www.shu.edu/business/news/improving-supply-chain-management-with-data-science.html
  - https://api.brokercheck.finra.org/search/individual/7632576?wt=json
crm: st
---

# Samuel Kihuguru

## Gate fields

| Field | Value | Source |
|---|---|---|
| Full name | Samuel Kihuguru (FINRA also lists Samuel Asiimwe Kihuguru) | FINRA BrokerCheck CRD 7632576 |
| Current firm | J.P. Morgan Securities LLC, New York, Active | FINRA BrokerCheck, read 2026-10-10 |
| Current seat | Public finance products data analyst | SHU news, 2022-11-11 |
| Why-them | Same Stillman degree track as Kenneth (B.S. Mathematical Finance and Information Technology). Built a supply-chain data program under Prof. Orenstein that won an undergraduate research award, then went to JPMorgan's public finance business. A junior seat inside the firm the CRM is most concentrated on, reached through the alum door instead of a cold MD. | SHU news |
| Source URL | https://www.shu.edu/business/news/improving-supply-chain-management-with-data-science.html | first-party |

## Why them

Seton Hall's 2022 piece covers his supply-chain data science program, built under Prof. Orenstein, which won an undergraduate research award. He still collaborates with her research group. He went from that into public finance products at JPMorgan. Same major family as Kenneth (Mathematical Finance at Stillman). Hook rung 1, shared affiliation. Seat honesty: this is a data seat in public finance, not a trading desk. He's an internal-referral name at JPMorgan, not a desk voice.

## Draft (retired 2026-10-15, superseded by the call-ask draft below): works as a connection note OR a first message. Send Thu 2026-10-15.

> Hey Samuel, Seton Hall's 2022 piece on your supply-chain data work with Prof. Orenstein is how I found you. I'm in your program, Math Finance, as a sophomore. How did that data work lead you to public finance products at JPMorgan?

- Gate: see the 2026-10-10 score line in the brief. Under 300 characters, so the same text fits either channel.
- **On 10-15, open his profile (URL above). Three cases. "Message" button: he accepted, so send this as a message. "Pending": the April invite is still open, so do nothing and send this as a message the day he accepts. "Connect": the invite lapsed, so send a new request with this as the note.**
- Follow-up trigger: connected with no reply in 14 days means one line with the FOMC model's next-meeting call, then stop.
- Class year is derived, never printed. No draft may assert it.

## Touchpoints
- 2026-04-08: Kenneth sent a LinkedIn invitation with no note. Not accepted as of the 09-06 export.
- 2026-10-10: Sourced by extro (10-06 retry pass) from pirate's `recruiting-2027` handoff. FINRA re-read live. Draft above. Nothing sent.
- 2026-10-15 — Call-push rewrite (OUTCRY dispatch): the note now ends in a 10-minute call ask (Tue 10/20 or Wed 10/21). Old draft retired, not deleted. Still gated on the April invite: check the profile 10-15; send only as a message once he accepts, or as a new connection note if the invite lapsed. Gate analyst: SEND. Nothing sent.

## Draft - call ask, LinkedIn note or message, 2026-10-15 (send on accept)

**Channel:** LinkedIn. Same three cases as the retired draft: "Message" = send as a message; "Pending" = do nothing until he accepts; "Connect" = new request with this as the note. Under 300 characters, so it fits either.
**Last real exchange on file:** 2026-04-08, Kenneth sent an invitation with no note. Not accepted as of the 09-06 export. No message either way.

```
Hey Samuel, Seton Hall's 2022 piece on your supply-chain data work with Prof. Orenstein is how I found you. I'm a Math Finance sophomore in your program. Could I call you for 10 minutes Tue 10/20 or Wed 10/21 on how that data work led to public finance at JPMorgan?
```

*Length (len(), 2026-10-15):* 265 characters, 50 words.
*Gate, 2026-10-15 (score.py --level analyst): MASS 30 / SIGNAL 84 / boilerplate 0% / SEND.*
Call days are tied to send date 2026-10-15. If it goes out later, swap in the next Tue/Wed/Thu pair at least 4 days out before sending.
**Follow-up:** Connected with no reply in 14 days: one line with the FOMC model's next-meeting call, then stop.
NOT SENDABLE TODAY unless the profile shows "Message" or "Connect". Class year is derived, never printed.
After sending: `py -3 bin/network/mark_sent.py samuel-kihuguru` (if the file already carries a `first_touch`, mark_sent reports SKIPPED; log the send as a touchpoint instead).

## Draft - Stillman Exchange feature ask, 2026-10-27 (connect queue `exchange_feature`). SUPERSEDES the 10-15 call ask; send ONE.

**Channel:** LinkedIn, the same three cases as above ("Message" means send; "Pending" means wait; "Connect" means use this as the note, it's under 300 characters). **Send:** Wed 2026-11-11. **Follow-up:** connected with no reply in 7 business days, send one line with the FOMC model's next-meeting call, then stop.
**VERIFY before sending:** the Stillman Exchange editors will take the pitch. The draft says "pitch", not "I write for".
**Gate:** `cli.py score` hung on this box 2026-10-27; re-score before sending.

> Hey Samuel, Seton Hall's 2022 story on your supply-chain data program with Prof. Orenstein is how I found you. I'm a Math Finance sophomore in your program and want to pitch the Stillman Exchange a profile of your path to JPMorgan public finance. 15 minutes by phone Thu 11/12 or Tue 11/17?

- 2026-10-27 - Exchange-feature draft written by extro (daily pass). Nothing sent. Still gated on the April invite.
- 2026-11-10 - Call days re-dated by extro (daily pass): "Tue 11/10 or Thu 11/12" became "Thu 11/12 or Tue 11/17", and the send moved to Wed 2026-11-11. Text otherwise unchanged. Nothing sent.
