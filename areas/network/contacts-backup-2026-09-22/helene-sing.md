---
name: Helene Sing
network: s-and-t
tier: md
entry: directed
role: MD
firm: JPMC
group: Transformation
how_kenneth_knows: ""
how_met: cold
status: cold
source: kenneth-sheet
sourced: 2026-09-15
first_touch: ""
planned_first_touch: "2026-09-30"
last_touch: ""
next_touch: "2026-09-30"
priority: high
pirate_overlap: false
email: ""
email_pattern: "helene.sing@jpmorgan.com"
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
headline: "AI in transformation - Seton Hall '29"
template: "md-t3"
queued_at: "2026-09-15"
gmail_draft_at: "2026-09-15"
---

# Helene Sing

**Firm:** JPMC
**Seat:** MD
**Group/desk:** Transformation
**Tier:** UNMAPPED — title did not map cleanly; do not guess one

## Why them

Learn about what he does & who is he as person

## Talking point (Kenneth's own note, verbatim from the sheet)

AI & the potential of it, talk about your projects you've done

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
    python bin/network/email_patterns.py "Helene Sing" "JPMC"

A constructed address goes in `email_pattern:`, never in `email:`.

## Draft

**Channel:** email (constructed address — see `email_pattern:`). **Template:** `md-t3` from `docs/ib-outreach-templates.md`.
**Subject (37 chars):** AI in transformation - Seton Hall '29
**Body: 101 words.** Target for this template: 75–90.
**Send:** 2026-09-30, after 4:30pm ET. Never during market hours.

> **VERIFY BEFORE SENDING:** 'Transformation' is the only seat detail on file and it is vague. Confirm what her team actually owns before sending — the observation assumes applied AI, not org change.

> The observation in the opening sentence is written in Kenneth's voice but was
> drafted, not formed by him. It is the sentence he will be asked to defend if
> this person replies. Read it and either own it or change it — do not send a
> view you cannot hold for ten minutes on a call.

```
Ms. Sing —

Most AI-in-transformation work fails in the same place: the model is fine, and the process around it was never redesigned to accept a probabilistic answer. I've hit that wall building my own systems, not reading about it.

Sophomore at Seton Hall (Stillman), Math Finance '29 — I run an AI consulting business that puts this infrastructure into other people's operations. Summer 2028 Markets is the target.

Not asking for a referral or a résumé read — 15 minutes on where that breaks inside a bank.

If you'd rather point me to someone on the team, that works too.
```

_Signature is appended by the transport (`signature` in st-emails.json) — it is
deliberately NOT part of the body, or it would be sent twice._
