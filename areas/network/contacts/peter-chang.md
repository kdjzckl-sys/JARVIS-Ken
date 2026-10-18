---
name: Peter Chang
network: s-and-t
tier: analyst
tier_basis: "Export title 'Corporate Action Analyst' at Citi (Connections.csv, 2026-09-06). Operations-side analyst seat that sits next to the trading book; not a desk seat. Filed s-and-t because CRM-SPEC has no `finance` lane."
entry: sourced
role: Corporate Action Analyst, Citi
firm: Citi
how_met: cold
how_kenneth_knows: "LinkedIn 1st-degree since 2026-05-08. Never messaged (thread read 2026-10-05: 0 messages)."
status: cold
sourced: 2026-10-05
first_touch: ""
planned_first_touch: 2026-10-22
last_touch: ""
next_touch: 2026-10-22
priority: low
pirate_overlap: false
email: ""
linkedin: "https://www.linkedin.com/in/peterchang549"
channel: linkedin
channel_verified: verified
channel_source: "Kenneth's own LinkedIn data export, Connections.csv (Complete_LinkedInDataExport_09-06-2026)"
source_urls:
  - https://www.linkedin.com/in/peterchang549
queued_at: "2026-10-05"
crm: st
---

# Peter Chang

## Gate fields

| Field | Value | Source |
|---|---|---|
| Full name | Peter Chang | Connections.csv |
| Current firm | Citi | Connections.csv, as of 2026-09-06 |
| Current seat | "Corporate Action Analyst" | Connections.csv |
| Why-them | Corporate actions is where a closed merger, spin-off or tender becomes a change in the bank's positions. That's the other end of the M&A deal flow Kenneth sources at Acquisition Network, and it shows how the trading book is actually maintained. A named, answerable seat. | Connections.csv |
| Source URL | https://www.linkedin.com/in/peterchang549 | Connections.csv |

## Why this person matters
He's a junior Citi seat that will answer a precise question about his own job. That makes him a low-cost second view inside Citi, alongside `joshua-becker.md` (11-12) and `shreya-panisetty.md` (2027). The queue's routing hint (knows someone at Citi: li:gideon-zvulon) is a question for that person, not a hook, and isn't used.

## Draft - call ask, LinkedIn message, 2026-10-15 (send 2026-10-22)

**Channel:** LinkedIn message in the existing 1st-degree thread (no 300-character cap). Kenneth sends it by hand.

```
Hey Peter,

You're a corporate action analyst at Citi. When a merger closes or a company spins off a unit, how much lands on your team before the trading desk sees its position change?

I ran 300-plus M&A target screens as an intern at Acquisition Network, so I only saw deals before they closed. I'm a Seton Hall sophomore in Math Finance.

Could I call you for 10 minutes Tue 10/27 or Thu 10/29 to hear the other end of it?

Kenneth
```

*Length (len(), 2026-10-15):* 434 characters, 79 words (body, greeting and sign-off excluded).

*Gate (score.py --level analyst, 2026-10-15):* MASS 29 / SIGNAL 94 / boilerplate 0% scored alone, 12% across this pass's 27-draft batch / SEND. The COST note is the 10-minute call ask itself, which is the point of this rewrite.

Call days are tied to send date 2026-10-22. If it goes out later, swap in the next Tue/Wed/Thu pair at least 4 days out before sending.

**Before sending:** In-thread LinkedIn message (1st-degree since 2026-05-08, never messaged). The earlier text in areas/network/connect/drafts/2026-10-05.md is superseded by this one; send only this. Acquisition Network stays past tense.

**Follow-up:** If no reply 7 business days after it actually goes out, one in-thread follow-up with new information and no re-ask of the call; then stop. This replaces the absolute-dated trigger in the older section.

After sending: `py -3 bin/network/mark_sent.py peter-chang`. A reply or booked call: `py -3 bin/network/mark_reply.py peter-chang [--booked]`.

## Touchpoints
- 2026-05-08: Connected on LinkedIn. Never messaged.
- 2026-10-05: Entered from the connect queue (`li:peter-chang`, linkedin_note). Draft in `connect/drafts/2026-10-05.md`, send Thu 2026-10-22, three weeks clear of Citi's next send (Becker, 11-12). Nothing sent.
- 2026-10-15 — Call-push rewrite (OUTCRY dispatch): first touch now ends in a 10-minute call ask (Tue 10/27 or Thu 10/29). Old draft retired, not deleted. Send 2026-10-22 -> 2026-10-22. Gate: SEND. Nothing sent.

## Notes
- The 300-plus M&A screens figure comes from `os/career/connect/profile.json` ("300+ LMM companies screened"). That entry marks the Acquisition Network internship as NOT current, so the draft states it in the past tense.
