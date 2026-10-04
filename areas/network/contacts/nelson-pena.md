---
name: Nelson Peña
network: s-and-t
tier: analyst
entry: sourced
role: Equity Trader, Lazard Asset Management
firm: Lazard Asset Management
how_met: mutual
how_kenneth_knows: "LinkedIn 1st-degree since 2026-04-13 (Kenneth's own export)."
status: cold
sourced: 2026-10-01
first_touch: ""
planned_first_touch: 2026-10-19
last_touch: ""
next_touch: 2026-10-19
priority: medium
pirate_overlap: false
email: ""
linkedin: https://www.linkedin.com/in/nelson-pena
channel: linkedin
channel_verified: verified
channel_source: "Kenneth's own LinkedIn data export, Connections.csv (Complete_LinkedInDataExport_09-06-2026); seat current as of 2026-09-06"
source_urls:
  - https://www.linkedin.com/in/nelson-pena
queued_at: "2026-09-30"
---

# Nelson Peña

## Gate fields

| Field | Value | Source |
|---|---|---|
| Full name | Nelson Peña | LinkedIn export, Connections.csv |
| Current firm | Lazard Asset Management | same, as of 2026-09-06 |
| Current seat | Equity Trader | same, as of 2026-09-06 — LinkedIn-stated, not FINRA-checked |
| Why-them | see below | — |
| Source URL | https://www.linkedin.com/in/nelson-pena | Connections.csv `URL` column |

## Why this person matters
Buy-side equity trader at Lazard Asset Management, the one house where Kenneth has a met-in-person relationship (`albert-savastano.md`, Director Financials Research, hosted Kenneth at 30 Rock 2026-03-19). A trader on the buy side is the execution seat Kenneth's S&T target sits across from. Tier `analyst` derived DOWNWARD: 'Equity Trader' states no rank. LinkedIn display name carries ', MBA'.

## Touchpoints
- 2026-04-13 — LinkedIn 1st-degree connection. Never messaged.
- 2026-10-01 — Entered from the connect queue (move: ask_for_intro via Savastano). **Gated: the intro ask rides only on a Savastano reply to his Draft B report-back.** Note the rung is generous: Kenneth is already 1st-degree, so the intro buys warmth, not access. Fallback if Savastano is silent 21 days after Draft B: drafted 2026-10-03, see "Draft - direct fallback" below (gate analyst 7/74 SEND).

## Draft - direct fallback (LinkedIn message, existing 1st-degree connection, send ONLY if Savastano is silent through 2026-10-26)

Fires only if Albert Savastano has not replied to his Draft B by 2026-10-26 (21 days after its 10-05 send). If Al replies, use the ask_for_intro in `areas/network/connect/drafts/2026-10-01.md` instead and delete this section. Never send both. This note doesn't mention Al: an unanswered contact isn't a reference.

> Hey Nelson,
>
> We connected in April and have never actually spoken. I'm a Seton Hall sophomore in Mathematical Finance and co-VP of the Hall Street Fund, and I built a model of 36 years of FOMC decisions.
>
> You trade equities at Lazard Asset Management, on the buy side. What does that seat decide that the portfolio manager never sees? A short call Tue-Thu would be great. No worries if one line here is easier.
>
> Best regards,
> Kenneth Lionel

- 78 words with greeting and sign-off. LinkedIn message to an existing connection, so the 300-character note limit doesn't apply (440 characters).
- Hook rung 4 (his seat): "Equity Trader, Lazard Asset Management" from Connections.csv, 2026-09-06. **Check before sending:** open https://www.linkedin.com/in/nelson-pena. If the headline no longer reads Lazard, rewrite the second paragraph around the new seat or hold the note.
- Gate: `py -3 os/career/outreach/cli.py score --stdin --level analyst` -> **MASS 7 / SIGNAL 74, SEND** (2026-10-03).
- Kenneth facts used: Seton Hall, Math Finance, HSF co-VP (2026-09-01), and the FOMC engine (`os/career/connect/profile.json` gives.fomc).
- **Follow-up trigger:** none. If there's no reply by 2026-11-16, park him until January 2027.

## Notes
- Seat is self-reported on LinkedIn and five weeks old at entry. Nothing about this person beyond the export row is known; nothing may be invented. Draft lives in `areas/network/connect/drafts/2026-10-01.md`.
- 2026-10-04 — The intro ask to Savastano was rewritten in the new voice; live text is in `albert-savastano.md` (2026-10-04 section). Gate unchanged: only after Al replies, not before 10-19. Direct fallback unchanged. Nothing sent.
