---
name: Ryan Rudnick
network: s-and-t
tier: analyst
tier_basis: "Export title 'Senior Data Analyst' -> analyst. A data seat, not investing; recorded from the title, nothing inferred."
entry: connected
role: Senior Data Analyst, Prudential Financial (seat as of 2026-09-06)
firm: Prudential Financial
how_met: linkedin
how_kenneth_knows: "LinkedIn 1st-degree since 28 Oct 2025. NEVER-MESSAGED (linkedin_graph.py thread: 0 messages)."
status: connected-no-message
sourced: 2026-10-18
first_touch: ""
planned_first_touch: 2026-11-02
last_touch: ""
next_touch: 2026-11-24
priority: medium
pirate_overlap: false
email: ""
linkedin: "https://www.linkedin.com/in/ryan-rudnick"
channel: linkedin
channel_verified: verified
channel_source: "Kenneth's own LinkedIn data export, Connections.csv (Complete_LinkedInDataExport_09-06-2026), via bin/network/linkedin_graph.py gap"
source_urls:
  - "https://www.linkedin.com/in/ryan-rudnick"
crm: st
---

# Ryan Rudnick

## Gate fields

| Field | Value | Source |
|---|---|---|
| Full name | Ryan Rudnick | LinkedIn export, Connections.csv |
| Current firm | Prudential Financial | same, as of 2026-09-06 |
| Current seat | Senior Data Analyst | same. Self-reported |
| Why-them | 1st-degree connection for a year, never messaged. Prudential is PGIM's parent, and PGIM is on Kenneth's insight-program list; an analyst inside the parent is a low-cost read on how the house hires. | linkedin_graph.py gap, connect queue 2026-10-18 |
| Source URL | https://www.linkedin.com/in/ryan-rudnick | Connections.csv URL column |

## Why this person matters
Junior, already connected, in the right building family. The message does not claim he sits at PGIM (the export says Prudential Financial), it asks whether his data reaches the investment side, which is a fact only he holds.

## Touchpoints
- 2025-10-28 — Connected on LinkedIn. No messages either way.
- 2026-10-18 — Entered by extro from the connect queue (`li:ryan-rudnick`, in_crm false). Draft below. Nothing sent.

## Draft - first message, LinkedIn (accepted connection, send Tue 2026-11-24; re-dated 2026-11-17 from Mon 11-02, which passed unsent)

> Hey Ryan, it's been a year since we connected here, and we've never spoken. I study Mathematical Finance at Seton Hall. As a senior data analyst at Prudential, which of your data actually reaches the investment side? Glad to hear it by phone Mon 11/30 or Wed 12/9 instead.
> Kenneth

- 280 characters, 50 words (len()).
- Gate `--level analyst` (stdin): only flag ANCHOR (stdin artifact; the anchor is the export seat). An earlier version said "quick call" and was flagged CLICHE; fixed.
- Follow-up trigger: no reply in 5 business days, one followup-t1; then t2; then stop.
- After sending: `py -3 bin/network/mark_sent.py ryan-rudnick`.
