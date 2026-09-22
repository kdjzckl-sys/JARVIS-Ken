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
next_touch: "2026-11-04"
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
headline: "Coaching, and which accounts stay in a drawdown"
template: vp-t1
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

## Superseded draft — as written 2026-09-15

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


---

## 2026-09-17 — SCORED THROUGH THE OUTREACH GATE. THIS IS THE SEND COPY.

Run through `os/career/outreach` (`/pitch`), level `vp`, template `vp-t1`.

**The 2026-09-15 copy failed on three counts at once**, and only one of them was wording:

1. **Boilerplate share 40%.** A 40% overlap of 5-grams with the other seven messages in
   the same batch — the identical opening sentence, the identical `Background:` line,
   the identical closing ask. The measurement is on Kenneth's own tape: it is exactly
   what these recipients would see if they compared notes.
2. **Length** — over the 100-word cap for this level, against the one measured prior
   there is (reply rate falls monotonically with length, n=6337).
3. **The subject** — *"... - Seton Hall '29"* is the corpus's dominant subject pattern,
   school plus cohort plus intent. It sorts the email into a pile before it opens.

**What was kept.** His own second paragraph was already the right move and it survives almost intact -- *"the hard part isn't explaining a structure, it's knowing which accounts still own it in a drawdown."* That is a claim about his desk that a non-practitioner could not have written. It was buried under two paragraphs of template.

**What was cut.** the generic career ask -- *"20 minutes on how you'd tell a sophomore to spend the next 18 months"* -- which any of five hundred people could answer, and which is the 15-minute cliche wearing a different number

**Send copy, scored 2026-09-17: MASS 10.0 · SIGNAL 83.8 · 96 words · boilerplate 0% ·
zero cliche hits · verdict SEND.**

**Subject:** Which accounts still own it in a drawdown

## Draft - first touch (personalized batch, 2026-09-22)

**Subject:** Coaching, and which accounts stay in a drawdown

**Personal hook:** KENNETH'S OWN NOTE (sheet row 4): 'Sales: Talk about your BD internship, Volunteer (Basketball, Baseball, Football, Malaika Org.)'. The basketball/coaching angle is the one hit on Kenneth's named dimensions in the whole lane. *** UNSOURCED - confirm before sending. *** Address CONSTRUCTED.

**Hook source:** Kenneth's hand-typed column, S&T Networking.xlsx row 4 - NO source URL

> [!warning] ADDRESS IS CONSTRUCTED, NOT VERIFIED
> `jody.parker@jpmorgan.com` was built from a published firm format and has never been
> observed. Confirm it before sending. A non-reply from a guessed address
> may be a bounce, and a bounce scored as a rejection teaches the outreach
> ledger the wrong thing about the message.

```
Jody -

Cold note. You coach basketball, baseball and football on the side. I played basketball and lacrosse and now I run a student fund, and the thing coaching teaches that no class does is who holds up when it goes badly.

Securitized product sales looks like the same problem wearing a suit: the hard part is not explaining the structure, it is knowing which 3 accounts still own it in a drawdown.

Is that a sales read or a trading one? One line is plenty.
```

**Gate:** cleared `os/career/outreach` on 2026-09-22 as part of a 35-message batch (mean boilerplate share 5.1%).

## Date change — 2026-09-18 (extro daily pass)

**2026-09-24 -> 2026-11-04.** Moved off a J.P. Morgan house collision, not re-prioritised.

This file was the third of three consecutive-day J.P. Morgan doors — `jason-doneger.md` 09-22,
**`anthony-rizzo.md` 09-23 (`entry: warm`, replied in eleven minutes, offered a call Kenneth
cancelled and never rescheduled)**, this file 09-24. Two further JPM notes follow on 09-29
(`micheal-brown`) and 09-30 (`helene-sing`): **five J.P. Morgan notes inside nine days.**

**The warm door holds the date; the cold doors move.** `channel: ""`, `channel_verified: pattern`,
and `email_pattern_basis` reads **"HYPOTHESIS — never observed"** — not sendable on 09-24 regardless.
2026-11-04 is a free `s-and-t` weekday two days behind Doneger's new slot.

Secondary benefit: 09-24 also carried `albert-savastano.md`, the only contact Kenneth has met in
person. Clearing this file clears that day too.

`planned_first_touch` left at its original value as the audit trail. Draft unchanged. Nothing sent.
