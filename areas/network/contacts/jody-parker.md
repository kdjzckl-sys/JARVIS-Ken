---
name: Jody Parker
network: s-and-t
entry: directed
tier: vp
role: Executive Director
firm: JPM Chase
group: Sales of Securitized Product
how_kenneth_knows: ""
how_met: cold
status: cold
source: kenneth-sheet
sourced: 2026-09-15
first_touch: ""
planned_first_touch: "2026-09-24"
last_touch: ""
next_touch: "2026-09-24"
priority: high
pirate_overlap: false
email: ""
email_pattern: "jody.parker@jpmorgan.com"
email_pattern_basis: "jpmorgan published format (medium confidence), constructed 2026-09-15 by bin/network/email_patterns.py. HYPOTHESIS — never observed."
linkedin: ""
channel: ""
channel_verified: pattern
email_source: ""
email_verified: ""
phone: ""
inbox: ""
channel_source: ""
channel_checked: ""
headline: "Securitized product sales - Seton Hall '29"
template: "vp-t2"
queued_at: "2026-09-15"
gmail_draft_at: "2026-09-15"
---

# Jody Parker

**Firm:** JPM Chase
**Seat:** Executive Director
**Group/desk:** Sales of Securitized Product
**Tier:** vp

## Why them

Build a relationship & see who he is

## Talking point (Kenneth's own note, verbatim from the sheet)

Sales: Talk about your BD internship, Volunteer (Basketball, Baseball, Football, Malaika Org.)

> Entered from `S&T Networking.xlsx` on 2026-09-15 via `bin/network/sheet_sync.py`.
> `entry: directed` — Kenneth named this target himself, so there is no
> fabrication risk, but he has not met them: the relationship is cold and
> `how_kenneth_knows` stays empty. The talking point above is his research,
> not a retrieved first-party claim. **Anything in it that would go into an
> outgoing email must be verified against a public source first** — a detail
> that is wrong in a cold email to an MD is unrecoverable.

## Channel

No address retrieved yet. Run:

    py -3 bin/network/sheet_sync.py --status
    python bin/network/email_patterns.py "Jody Parker" "JPM Chase"

A constructed address goes in `email_pattern:`, never in `email:`.

## Draft

**Channel:** email (constructed address — see `email_pattern:`). **Template:** `vp-t2` from `docs/ib-outreach-templates.md`.
**Subject (42 chars):** Securitized product sales - Seton Hall '29
**Body: 111 words.** Target for this template: 90–110.
**Send:** 2026-09-24, after 4:30pm ET. Never during market hours.

> **VERIFY BEFORE SENDING:** Confirm honorific — 'Jody' is used by men and women. Check the LinkedIn photo/pronouns before sending; a wrong Mr./Ms. is unrecoverable.

> The observation in the opening sentence is written in Kenneth's voice but was
> drafted, not formed by him. It is the sentence he will be asked to defend if
> this person replies. Read it and either own it or change it — do not send a
> view you cannot hold for ten minutes on a call.

```
Mr. Parker —

I'm a Math Finance sophomore at Seton Hall (Stillman), class of '29, targeting a Markets seat for Summer 2028.

I'm writing to you specifically because securitized product sales is the seat where structuring and distribution have to agree, and I've only seen one side of that. My read is the hard part isn't explaining the structure — it's knowing which accounts still own it in a drawdown.

Background: sector coverage on the Hall Street Fund, an M&A deal-sourcing internship at Acquisition Network, and two companies I built.

I'm not asking for a referral — 20 minutes on how you'd tell a sophomore to spend the next 18 months.
```

_Signature is appended by the transport (`signature` in st-emails.json) — it is
deliberately NOT part of the body, or it would be sent twice._
