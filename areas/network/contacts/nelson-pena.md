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
planned_first_touch: 2026-10-23
last_touch: ""
next_touch: 2026-11-03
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
crm: st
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
- 2026-10-15 — Call-push rewrite (OUTCRY dispatch): first touch now ends in a 10-minute call ask (Tue 10/27 or Thu 10/29). Old draft retired, not deleted. Send 2026-10-19 -> 2026-10-23. Gate: SEND. Nothing sent.

## Draft (retired 2026-10-15, superseded by the call-ask draft below) - direct fallback (LinkedIn message, existing 1st-degree connection, send ONLY if Savastano is silent through 2026-10-26)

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

## Draft - call ask, LinkedIn message, 2026-10-15 (send 2026-10-23)

**Channel:** LinkedIn message in the existing 1st-degree thread (no 300-character cap). Kenneth sends it by hand.

```
Hey Nelson,

We connected in April and have never actually spoken. I'm a Seton Hall sophomore in Mathematical Finance and co-VP of the Hall Street Fund.

You trade equities on the buy side at Lazard Asset Management. Could we do 10 minutes by phone Tue 11/17 or Thu 11/19 on what that seat decides that the portfolio manager never sees?

Kenneth
```

*Length (len(), 2026-10-15):* 345 characters, 58 words (body, greeting and sign-off excluded).

*Gate (score.py --level analyst, 2026-10-15):* MASS 30 / SIGNAL 84 / boilerplate 0% scored alone, 19% across this pass's 27-draft batch / SEND. The COST note is the 10-minute call ask itself, which is the point of this rewrite.

Call days are tied to send date 2026-10-23. If it goes out later, swap in the next Tue/Wed/Thu pair at least 4 days out before sending.

**Before sending:** Conditional. The warm Lazard AM door (albert-savastano) re-engages first. Send this only if Al has not replied by 10-23; if he replies, the intro route in areas/network/connect/drafts/2026-10-01.md replaces this note. Never both. Open linkedin.com/in/nelson-pena first: if the headline no longer reads Lazard, hold.

**Follow-up:** If no reply 7 business days after it actually goes out, one in-thread follow-up with new information and no re-ask of the call; then stop. This replaces the absolute-dated trigger in the older section.

After sending: `py -3 bin/network/mark_sent.py nelson-pena`. A reply or booked call: `py -3 bin/network/mark_reply.py nelson-pena [--booked]`.

## Notes
- Seat is self-reported on LinkedIn and five weeks old at entry. Nothing about this person beyond the export row is known; nothing may be invented. Draft lives in `areas/network/connect/drafts/2026-10-01.md`.
- 2026-10-04 — The intro ask to Savastano was rewritten in the new voice; live text is in `albert-savastano.md` (2026-10-04 section). Gate unchanged: only after Al replies, not before 10-19. Direct fallback unchanged. Nothing sent.

- 2026-11-01 - Connect queue served `ask_for_intro` via albert-savastano again (open_draft). Reviewed, not re-written. **The intro route can't fire:** Al's report-back (Draft B) has never been sent (`last_touch: 2026-03-19`), so there is no live Al thread to ask through. The 10-15 direct call ask is the move, and its days had passed (Tue 10/27 or Thu 10/29). Re-dated in place to Tue 11/10 or Thu 11/12, same character count. Send Tue 11-03. Check the Lazard headline first. Nothing sent (extro-daily).

- 2026-11-12 - Queue served `li:nelson-pea` (ask_for_intro via albert-savastano; the queue slug drops the n-tilde, so it read `in_crm: false` and this file was missed). Intro still cannot fire: no live Al thread. Direct note re-dated in place for the third time: call days Tue 11/17 or Thu 11/19, **send Fri 11-13**. Check the Lazard headline first. Nothing sent (extro-daily).
