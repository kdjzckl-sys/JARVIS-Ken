---
name: Amanda Brogan
network: s-and-t
tier: recruiter
tier_basis: "Title 'Senior Campus Recruiter' is printed; README maps campus recruiting to `recruiter`."
entry: sourced
role: Senior Campus Recruiter, Global Corporate & Investment Banking, Bank of America
firm: Bank of America
how_kenneth_knows: "LinkedIn 1st-degree connection since 26 Jan 2026; never messaged"
how_met: cold
status: connected
sourced: 2026-11-04
first_touch: ""
planned_first_touch: 2026-12-01
last_touch: ""
next_touch: 2026-12-01
priority: medium
pirate_overlap: false
email: ""
linkedin: "https://www.linkedin.com/in/amanda-brogan-2089b5114"
channel: linkedin
channel_verified: verified
channel_source: "Kenneth's own LinkedIn export (Connections.csv, 2026-09-06): 1st-degree, in-thread DM open"
channel_checked: 2026-11-04
source_urls:
  - https://www.linkedin.com/in/amanda-brogan-2089b5114
crm: st
---

# Amanda Brogan

## Gate fields

| Field | Value | Source |
|---|---|---|
| Full name | Amanda Brogan | LinkedIn export, Connections.csv |
| Current firm | Bank of America | same |
| Current seat | Senior Campus Recruiter, Global Corporate & Investment Banking | same, as of the 2026-09-06 export |
| Why-them | She is a Senior Campus Recruiter for Bank of America's Global Corporate & Investment Banking: she controls a campus funnel directly and can say who runs Global Markets campus recruiting. 1st-degree, never messaged. | same |
| Source URL | https://www.linkedin.com/in/amanda-brogan-2089b5114 | export URL column |

Seat is as of the 09-06 export. Before sending, Kenneth glances at the profile: if the title changed, fix the seat line in the message.

## Touchpoints

- 2026-11-04 - Sourced by extro (daily pass) from Kenneth's LinkedIn export; checked against `areas/network/` by grep (no prior file). Draft in `connect/drafts/2026-11-04.md`. Nothing sent.

## Draft - 2026-11-04 (LinkedIn in-thread DM, send 2026-12-01)

> Hey Amanda,
>
> You recruit campus classes for Global Corporate & Investment Banking at Bank of America. I'm a Seton Hall sophomore in Math Finance aiming at Global Markets for summer 2028.
>
> Is Global Markets campus recruiting part of your group, or should I be talking to a different team? And is there sophomore programming this winter I should be on the list for?
>
> Kenneth

- Gate `--level recruiter`: MASS 3 / SIGNAL 59, **REWRITE**. 64 words incl. greeting and sign-off, 372 characters (len()). Only flag is ANCHOR (cannot judge): stdin mode carries no recipient facts; the hook is the fact named in the Channel line.
- After sending: `py -3 bin/network/mark_sent.py amanda-brogan`.
