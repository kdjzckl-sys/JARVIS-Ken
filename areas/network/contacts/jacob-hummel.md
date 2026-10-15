---
name: Jacob Hummel
network: college
entry: sourced
role: Investment Analyst — Prudential Financial
firm: Prudential Financial
how_kenneth_knows: "LinkedIn 1st-degree connection since 2026-04-08 (Kenneth's own export, 09-06-2026). Never messaged (linkedin_graph.py thread: 0 messages)."
how_met: cold
status: cold
sourced: 2026-10-15
first_touch: ""
planned_first_touch: 2026-10-29
last_touch: ""
next_touch: 2026-10-29
priority: medium
pirate_overlap: false
linkedin: "https://www.linkedin.com/in/jacob-hummel1"
channel: linkedin
channel_source: "Kenneth's LinkedIn export Connections.csv (09-06-2026)"
channel_verified: verified
channel_checked: 2026-10-15
source_urls:
  - https://www.linkedin.com/in/jacob-hummel1
---

# Jacob Hummel

## Gate fields: all five from Kenneth's own LinkedIn export (connect queue `li:jacob-hummel`)

| Field | Value |
|---|---|
| Full name | Jacob Hummel |
| Current firm | Prudential Financial |
| Current seat | "Investment Analyst" (Position column, export dated 09-06-2026) |
| Why-them | An early-career finance analyst one hop ahead, at one of the largest financial employers headquartered in NJ. The honest ask is what the seat covers day to day, not a claim about what it covers. |
| Source | https://www.linkedin.com/in/jacob-hummel1 (1st-degree, connected 08 Apr 2026) |

**Lane:** filed as `college` (an early-career peer), not `s-and-t` — the export tags him `markets: False`, and "Investment Analyst" at a large insurer's corporate investment arm is not asserted to be a trading or markets desk. **Not asserted anywhere:** his school, group, or how Kenneth connected with him. None of that is on file.

**One-door check:** Prudential Financial already has contacts in this CRM (`michael-gormally.md` at PGIM, `jordan-rosenhouse.md`, `jack-markowski.md`, `rory-cummings.md`), but Prudential is a tens-of-thousands-employee NJ financial complex with multiple distinct businesses (PGIM asset management vs. the corporate/insurance side) — same scale exception already applied to JPM, Citi and Santander in the `s-and-t` lane (`goals/network-outreach.md`, "Source down five desks" closure). Not a small-firm one-door case.

## Draft

**Channel:** LinkedIn message (already connected). 174 characters (`len()`-derived against the literal string below).
**Send:** Thu 2026-10-29 (`college`-lane `next_touch` sweep: clear — nearest neighbors 10-28 `aman-nimse.md` and 10-30 `henry-demetrius.md`, no shared firm or recipient, per `les-00007`). **Follow-up trigger:** no reply 10 business days after send -> one follow-up with a new, specific thing, then stop.

> Hey Jacob, I'm a Math Finance sophomore at Seton Hall trying to see where in finance I want to land. What does an Investment Analyst at Prudential actually spend a day doing?

**Honesty check.** Only the name, firm, title and connection date come from Kenneth's own export; nothing about Jacob's background, school or how they connected is claimed. The question asks for information Kenneth doesn't have rather than commenting on his seniority or credentials (`les-00052`).

## Touchpoints

- 2026-10-15: Entered from the `connect/queue.json` 2026-10-14 generation (`li:jacob-hummel`, `in_crm: false`), a 1st-degree LinkedIn connection Kenneth has never messaged. Pulled the real export row directly via `bin/network/linkedin_graph.py build()` rather than trusting the queue's name-derived slug (same check `aniyah-moses.md` used, per `les-00019`/`les-00030` — never construct a channel URL to force a draft). First message drafted above. Nothing sent.

## Notes

- Private to Kenneth.
- Sibling queue entry `li:jacob-douglas-walker` (BNY, Summer Analyst) was deliberately left for a future pass to keep this increment at one verified draft.
