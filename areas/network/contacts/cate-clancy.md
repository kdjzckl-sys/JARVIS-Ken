---
name: Cate Clancy
network: s-and-t
tier: md
entry: directed
role: MD
firm: JPMC
group: Equity Derivative Sales
how_kenneth_knows: ""
how_met: cold
status: cold
source: kenneth-sheet
sourced: 2026-09-15
first_touch: ""
planned_first_touch: "2026-09-16"
last_touch: ""
next_touch: "2026-09-16"
priority: high
pirate_overlap: false
email: ""
email_pattern: "cate.clancy@jpmorgan.com"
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
headline: "Equity derivatives sales - Seton Hall '29"
template: "md-t3"
queued_at: "2026-09-15"
gmail_draft_at: "2026-09-15"
---

# Cate Clancy

**Firm:** JPMC
**Seat:** MD
**Group/desk:** Equity Derivative Sales
**Tier:** UNMAPPED — title did not map cleanly; do not guess one

## Why them

Learn about what he does & who is he as person

## Talking point (Kenneth's own note, verbatim from the sheet)

Very knowledgable of products, lean into that . Talk about your knowledge of FS & Fintech prods.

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
    python bin/network/email_patterns.py "Cate Clancy" "JPMC"

A constructed address goes in `email_pattern:`, never in `email:`.

## Draft

**Channel:** email (constructed address — see `email_pattern:`). **Template:** `md-t3` from `docs/ib-outreach-templates.md`.
**Subject (41 chars):** Equity derivatives sales - Seton Hall '29
**Body: 107 words.** Target for this template: 75–90.
**Send:** 2026-09-16, after 4:30pm ET. Never during market hours.

> **VERIFY BEFORE SENDING:** No verification blocker. Your sheet says 'very knowledgable of products, lean into that' — this email does exactly that and stakes a view she can push back on. Be ready to defend it on the call.

> The observation in the opening sentence is written in Kenneth's voice but was
> drafted, not formed by him. It is the sentence he will be asked to defend if
> this person replies. Read it and either own it or change it — do not send a
> view you cannot hold for ten minutes on a call.

```
Ms. Clancy —

Equity derivatives sales looks to me like the one seat where product knowledge is the relationship — a client who can price it themselves is buying your read on flow, not your pricing.

Sophomore at Seton Hall (Stillman), Math Finance '29 — sector coverage on our student fund, and two companies I built across financial services and fintech. Summer 2028 Markets is the target.

Not asking for a referral or a résumé read — 15 minutes on how much of the job is the product and how much is the flow.

If you'd rather point me to someone on the desk, that works too.
```

_Signature is appended by the transport (`signature` in st-emails.json) — it is
deliberately NOT part of the body, or it would be sent twice._
