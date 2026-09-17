---
name: Devin Fitzgerald
network: s-and-t
tier: md
entry: directed
role: MD
firm: JPM Priv. Bank
group: Wealth Management
how_kenneth_knows: ""
how_met: cold
status: cold
source: kenneth-sheet
sourced: 2026-09-15
first_touch: ""
planned_first_touch: "2026-10-08"
last_touch: ""
next_touch: "2026-10-08"
priority: high
pirate_overlap: false
email: ""
email_pattern: "devin.fitzgerald@jpmorgan.com"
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
headline: "Inst. FI sales to private bank - Stillman '29"
template: "md-t3"
queued_at: "2026-09-15"
gmail_draft_at: "2026-09-15"
---

# Devin Fitzgerald

**Firm:** JPM Priv. Bank
**Seat:** MD
**Group/desk:** Wealth Management
**Tier:** UNMAPPED — title did not map cleanly; do not guess one

## Why them

Learn about what he does & who is he as person

## Talking point (Kenneth's own note, verbatim from the sheet)

Did institutional fixed income sales at Lehman brothers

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
    python bin/network/email_patterns.py "Devin Fitzgerald" "JPM Priv. Bank"

A constructed address goes in `email_pattern:`, never in `email:`.

## Draft

**Channel:** email (constructed address — see `email_pattern:`). **Template:** `md-t3` from `docs/ib-outreach-templates.md`.
**Subject (45 chars):** Inst. FI sales to private bank - Stillman '29
**Body: 97 words.** Target for this template: 75–90.
**Send:** 2026-10-08, after 4:30pm ET. Never during market hours.

> **VERIFY BEFORE SENDING:** The Lehman institutional-fixed-income detail is from your sheet and is UNVERIFIED. The email's whole hook is that career move. Confirm it on his LinkedIn before sending — if it's wrong, the email is worse than generic.

> The observation in the opening sentence is written in Kenneth's voice but was
> drafted, not formed by him. It is the sentence he will be asked to defend if
> this person replies. Read it and either own it or change it — do not send a
> view you cannot hold for ten minutes on a call.

```
Mr. Fitzgerald —

The move from institutional fixed income sales into private wealth is the one I understand least — the product knowledge carries over, but the client's constraint changes from a mandate to a lifetime.

Sophomore at Seton Hall (Stillman), Math Finance '29 — sector coverage on our student fund, M&A deal sourcing at Acquisition Network. Summer 2028 Markets is the target.

Not asking for a referral or a résumé read — 15 minutes on what transferred from the institutional seat and what didn't.

If someone else at the Bank is better placed, that works too.
```

_Signature is appended by the transport (`signature` in st-emails.json) — it is
deliberately NOT part of the body, or it would be sent twice._
