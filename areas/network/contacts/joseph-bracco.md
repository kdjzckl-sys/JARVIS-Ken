---
name: Joseph Bracco
network: s-and-t
tier: vp
entry: directed
role: ED
firm: JPMC
group: Insitutional Sales & Trading
how_kenneth_knows: ""
how_met: cold
status: cold
source: kenneth-sheet
sourced: 2026-09-15
first_touch: ""
planned_first_touch: "2026-09-17"
last_touch: ""
next_touch: "2026-09-17"
priority: high
pirate_overlap: false
email: ""
email_pattern: "joseph.bracco@jpmorgan.com"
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
headline: "Institutional S&T - Seton Hall '29 question"
template: "vp-t2"
queued_at: "2026-09-15"
gmail_draft_at: "2026-09-15"
---

# Joseph Bracco

**Firm:** JPMC
**Seat:** ED
**Group/desk:** Insitutional Sales & Trading
**Tier:** UNMAPPED — title did not map cleanly; do not guess one

## Why them

Learn about what he does & who is he as person

## Talking point (Kenneth's own note, verbatim from the sheet)

He does fundraising for St. Jude's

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
    python bin/network/email_patterns.py "Joseph Bracco" "JPMC"

A constructed address goes in `email_pattern:`, never in `email:`.

## Draft

**Channel:** email (constructed address — see `email_pattern:`). **Template:** `vp-t2` from `docs/ib-outreach-templates.md`.
**Subject (43 chars):** Institutional S&T - Seton Hall '29 question
**Body: 113 words.** Target for this template: 90–110.
**Send:** 2026-09-17, after 4:30pm ET. Never during market hours.

> **VERIFY BEFORE SENDING:** No verification blocker. The St. Jude's fundraising note in your sheet is deliberately NOT in this email — it's call material, not cold-email material.

> The observation in the opening sentence is written in Kenneth's voice but was
> drafted, not formed by him. It is the sentence he will be asked to defend if
> this person replies. Read it and either own it or change it — do not send a
> view you cannot hold for ten minutes on a call.

```
Mr. Bracco —

I'm a Math Finance sophomore at Seton Hall (Stillman), class of '29, targeting a Markets seat for Summer 2028.

I'm writing to you specifically because institutional sales and trading is the seat I keep being told a Math Finance background prepares you for, and I want to know what it actually prepares you for versus what you only learn on the desk.

Background: sector coverage on Seton Hall's Hall Street Fund, an M&A deal-sourcing internship at Acquisition Network, and two companies I built and still run.

I'm not asking for a referral — I'd like 20 minutes to hear how you'd tell a sophomore to spend the next 18 months.
```

_Signature is appended by the transport (`signature` in st-emails.json) — it is
deliberately NOT part of the body, or it would be sent twice._
