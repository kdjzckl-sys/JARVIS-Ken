---
name: Pete DeSantis
network: s-and-t
tier: analyst
tier_basis: "Export title 'Credit Analyst' -> analyst. Credit analysis, not a trading seat; recorded from the title, nothing inferred."
entry: connected
role: Credit Analyst, Bank of America Merrill Lynch (export firm string; seat as of 2026-09-06)
firm: Bank of America
how_met: linkedin
how_kenneth_knows: "LinkedIn 1st-degree since 09 Jan 2026. NEVER-MESSAGED (linkedin_graph.py thread: 0 messages)."
status: connected-no-message
sourced: 2026-10-18
first_touch: ""
planned_first_touch: 2026-11-04
last_touch: ""
next_touch: 2026-11-23
priority: medium
pirate_overlap: false
email: ""
linkedin: "https://www.linkedin.com/in/pete-desantis-990129134"
channel: linkedin
channel_verified: verified
channel_source: "Kenneth's own LinkedIn data export, Connections.csv (Complete_LinkedInDataExport_09-06-2026), via bin/network/linkedin_graph.py gap"
source_urls:
  - "https://www.linkedin.com/in/pete-desantis-990129134"
crm: st
---

# Pete DeSantis

## Gate fields

| Field | Value | Source |
|---|---|---|
| Full name | Pete DeSantis | LinkedIn export, Connections.csv |
| Current firm | Bank of America Merrill Lynch (export string; the firm now brands as BofA) | same, as of 2026-09-06 |
| Current seat | Credit Analyst | same. Self-reported |
| Why-them | Already a 1st-degree connection (accepted 2026-01-09) and never messaged: the cheapest open door at a bulge-bracket bank in the export. An analyst-tier seat, which is the end of the lane that has to grow. | linkedin_graph.py gap, connect queue 2026-10-18 |
| Source URL | https://www.linkedin.com/in/pete-desantis-990129134 | Connections.csv URL column |

## Why this person matters
A credit analyst sits next to the markets business without being on a desk. The question is about where that work lands, which he can answer in a line. He is junior, so he answers; and a Bank of America name that knows Kenneth is one more door into a Summer 2028 target house.

## Touchpoints
- 2026-01-09 — Connected on LinkedIn. No messages either way.
- 2026-10-18 — Entered by extro from the connect queue (`li:pete-desantis`, in_crm false). Draft below. Nothing sent.
- 2026-11-02 — open_draft reviewed and fixed in place: send date 10-30 had passed unsent, and its call days (Tue 11/3, Wed 11/4) would have been 1-2 days after a re-send. Re-dated: send Wed 11-04, call Tue 11/10 or Wed 11/11. Message line re-counted with len(): 272 characters. BofA's other November door (sarah-kouch) is 11-10. Nothing sent.

## Draft - first message, LinkedIn (accepted connection, send Mon 2026-11-23; re-dated 2026-11-17 from Wed 11-04, which passed unsent)

> Hey Pete, we connected in January but never actually talked. I'm a Seton Hall sophomore in Math Finance. How much of your credit analyst work at Bank of America ends up in front of the people trading the bonds? If it's easier by phone, Wed 12/2 in the morning or Wed 12/9 works for me.
> Kenneth

- 278 characters, 53 words (len()). Under the 300-character note cap even though this is an in-thread message.
- Gate `--level analyst` (stdin): MASS 5 / SIGNAL 59. Only flag: ANCHOR, which stdin mode raises on every message because it cannot read this file. The anchor is the export seat (Credit Analyst, Bank of America).
- Send date: 10-30, the light end of the lane's calendar (10-19..10-28 carries 9-14 touches a day).
- Follow-up trigger: no reply in 5 business days, one followup-t1 carrying a new fact; ten business days after that, one t2; then stop.
- After sending: `py -3 bin/network/mark_sent.py pete-desantis`.
