---
name: Jason Doneger
network: s-and-t
entry: directed
tier: md
role: MD
firm: JPMC
group: Head of Americas ECM Syndicate
how_kenneth_knows: ""
how_met: cold
status: cold
source: kenneth-sheet
sourced: 2026-09-15
first_touch: ""
planned_first_touch: "2026-09-22"
last_touch: ""
next_touch: "2026-11-02"
priority: high
pirate_overlap: false
email: ""
email_pattern: "jason.doneger@jpmorgan.com"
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
headline: "ECM syndicate question - Seton Hall '29"
template: "md-t3"
queued_at: "2026-09-15"
gmail_draft_at: "2026-09-15"
---

# Jason Doneger

**Firm:** JPMC
**Seat:** MD
**Group/desk:** Head of Americas ECM Syndicate
**Tier:** md

## Why them

Learn about what he does & who is he as person

## Talking point (Kenneth's own note, verbatim from the sheet)

Head of Cash Sales trading, build a convo out of sales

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
    python bin/network/email_patterns.py "Jason Doneger" "JPMC"

A constructed address goes in `email_pattern:`, never in `email:`.

## Draft

**Channel:** email (constructed address — see `email_pattern:`). **Template:** `md-t3` from `docs/ib-outreach-templates.md`.
**Subject (39 chars):** ECM syndicate question - Seton Hall '29
**Body: 109 words.** Target for this template: 75–90.
**Send:** 2026-09-22, after 4:30pm ET. Never during market hours.

> **VERIFY BEFORE SENDING:** The sheet lists TWO seats for him: 'Head of Americas ECM Syndicate' and a talking point saying 'Head of Cash Sales trading'. Those are different desks. Confirm which is current before sending — the whole email is built on syndicate.

> The observation in the opening sentence is written in Kenneth's voice but was
> drafted, not formed by him. It is the sentence he will be asked to defend if
> this person replies. Read it and either own it or change it — do not send a
> view you cannot hold for ten minutes on a call.

```
Mr. Doneger —

Syndicate looks from outside like a pricing function. Running Americas ECM, I'd guess most of it is the gap between what the book says demand is and what it still is the morning after the deal frees to trade.

Sophomore at Seton Hall (Stillman), Math Finance '29 — sector coverage on our student fund, M&A deal sourcing at Acquisition Network. Summer 2028 Markets is the target.

Not asking for a referral or a résumé read — 15 minutes on how much of that call is data and how much is knowing the accounts.

If you'd rather point me to someone on the desk, that works too.
```

_Signature is appended by the transport (`signature` in st-emails.json) — it is
deliberately NOT part of the body, or it would be sent twice._

## Date change — 2026-09-18 (extro daily pass)

**2026-09-22 -> 2026-11-02.** Moved off a J.P. Morgan house collision, not re-prioritised.

`anthony-rizzo.md` — cross-asset derivatives at J.P. Morgan, `entry: warm`, a contact who replied to
Kenneth in **eleven minutes** and offered a call that was never collected — is dated **2026-09-23**.
This file sat the day before it and `jody-parker.md` (JPM Chase, Executive Director) the day after.
**Three J.P. Morgan doors on three consecutive days, with the only warm one in the middle.** The
09-17 pass ran that check on 437 Madison Avenue and never ran it on J.P. Morgan.

**The warm door holds the date; the cold doors move.** This one is the cheaper side of the trade:
`channel: ""` is empty, `channel_verified: pattern`, and `email_pattern_basis` says in terms
**"HYPOTHESIS — never observed."** It was not sendable on 09-22 either. 2026-11-02 is the first free
weekday in the `s-and-t` lane after Rizzo's week that carries zero other sends.

`planned_first_touch` deliberately left at its original value as the audit trail. Draft unchanged.
Nothing sent.
