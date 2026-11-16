---
name: John Rohe
network: s-and-t
tier: analyst
tier_basis: "Position 'CLO Operations Analyst' as printed in the export. Analyst maps to `analyst`."
entry: sourced
role: CLO Operations Analyst, Jefferies
firm: Jefferies
how_kenneth_knows: "LinkedIn 1st-degree connection since 13 Apr 2026; never messaged"
how_met: cold
status: connected
sourced: 2026-10-30
first_touch: ""
planned_first_touch: 2026-11-03
last_touch: ""
next_touch: 2026-11-03
priority: medium
pirate_overlap: false
email: ""
linkedin: "https://www.linkedin.com/in/john-rohe547"
channel: linkedin
channel_verified: verified
channel_source: "Kenneth's own LinkedIn export (Connections.csv, export dated 2026-09-06): 1st-degree, so the in-thread DM is open"
channel_checked: 2026-10-30
source_urls:
  - https://www.linkedin.com/in/john-rohe547
crm: st
---

# John Rohe

## Gate fields

| Field | Value | Source |
|---|---|---|
| Full name | John Rohe | LinkedIn export, Connections.csv |
| Current firm | Jefferies | same |
| Current seat | CLO Operations Analyst | same, as of the 2026-09-06 export |
| Why-them | He is a CLO operations analyst at Jefferies: a junior seat inside a sell-side house, the tier the s-and-t lane is short on, and an operations seat where Kenneth's Auctus automation work is a real give. 1st-degree since 13 Apr 2026, never messaged. | same |
| Source URL | https://www.linkedin.com/in/john-rohe547 | export URL column |

Seat is as of the 09-06 export. Before sending, Kenneth glances at the profile: if the title changed, fix the seat line in the message.

## Touchpoints

- 2026-10-30 - Entered by extro from the connect queue (`li:john-rohe`, linkedin_note). Draft below and in `connect/drafts/2026-10-30.md`. Nothing sent.

## Draft - 2026-10-30 (LinkedIn in-thread DM, send 2026-11-03)

> Hey John, we connected on April 13 and I never followed up. I'm a Math Finance sophomore at Seton Hall, and I run Auctus, a small shop that builds AI automations for back-office teams. You're a CLO operations analyst at Jefferies: in a CLO's monthly cycle, which step still eats the most hours by hand?

- 55 words, 302 characters. Gate `--level analyst`: MASS 8 / SIGNAL 59, REWRITE. Only flag: * ANCHOR (cannot judge: no facts on file for this recipient): nothing here is true only of this person. Add one retrieve
- After sending: `py -3 bin/network/mark_sent.py john-rohe`.

- 2026-11-15 (extro-daily): connect queue `linkedin_note`, give `auctus_build`. The 10-30 draft scored REWRITE and its send date (11-03) passed unsent. Superseded by the draft below. Nothing sent.

## Draft - 2026-11-15 (LinkedIn in-thread DM, send Fri 11-20) - LIVE, supersedes 2026-10-30

> Hey John,
>
> You're a CLO operations analyst at Jefferies; we connected on April 13 and I never followed up.
>
> I'm a sophomore at Seton Hall studying Mathematical Finance, and I run Auctus, where I build working AI automations for back-office teams.
>
> Which step in a CLO's monthly cycle still takes the most hours by hand? If it's easier to explain by phone, I'm free Mon 11/30 or Thu 12/3.
>
> Best regards,
> Kenneth Lionel

- 73 words incl. greeting and sign-off. Hook: rung 4, his seat (export title). Give first: the Auctus build.
- Gate `--level analyst` (2026-11-15, after trimming to 73 words and dropping the minutes ask): file mode: `john-rohe               analyst        8      0%      84     2m  SEND | no flags`; stdin: `stdin                   analyst        8      0%      59     2m  REWRITE | flags: * ANCHOR (cannot judge: no facts on file for this recipient): nothing here is true only of this person. Add one retrieved, checkable fact ab`
- Follow-up trigger: no reply 7 business days after it goes out, one followup-t1, then stop.
- After sending: `py -3 bin/network/mark_sent.py john-rohe`.
