---
name: Micheal Brown
network: s-and-t
entry: directed
tier: md
role: MD
firm: JPM Chase
group: Head of Resi structured finance
how_kenneth_knows: ""
how_met: "referral path — Kenneth knows Dale (former professor); see HOLD below"
status: held
source: kenneth-sheet
sourced: 2026-09-15
first_touch: 2026-09-21
planned_first_touch: ""   # HELD — do not cold-send; the referral is live
last_touch: 2026-09-21
next_touch: "2026-10-06"  # re-decide after the ask to Dale resolves
priority: high
pirate_overlap: false
email: ""
email_pattern: "micheal.brown@jpmorgan.com"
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
headline: "Who holds the servicing call when a pool breaks"
template: "md-t3"
queued_at: "2026-09-15"
gmail_draft_at: "2026-09-15"
email_bounced: "micheal.brown@jpmorgan.com 2026-09-21 (550 User unknown)"
---

# Micheal Brown

**Firm:** JPM Chase
**Seat:** MD
**Group/desk:** Head of Resi structured finance
**Tier:** md

## Why them

Learn about what he does & who is he as person

## Talking point (Kenneth's own note, verbatim from the sheet)

Friends with Hank & Dale, '08 Crisis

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
    python bin/network/email_patterns.py "Micheal Brown" "JPM Chase"

A constructed address goes in `email_pattern:`, never in `email:`.

## HOLD — do not cold-send this (2026-09-22)

**Kenneth knows Dale personally: Dale was his professor.** That moves this contact
out of the cold lane entirely.

The cold draft below is **the fallback, not the plan.** Two reasons it should not
go first:

1. **Naming a mutual who does not know you are naming him is the weakest version
   of the strongest card.** If Brown forwards the note to Dale, Dale is answering
   a question he was never asked, and the first thing he learns about Kenneth's
   ask is that it went around him.
2. **The stronger move is one message to someone who already knows Kenneth.** A
   warm intro is `paddock`'s lane and the highest-converting channel in the
   stack. This lane has sent zero cold emails and has zero replies to show for
   it; a former professor is the lowest-friction channel Kenneth owns.

**The bigger point: Dale is worth more than this contact and is not in the CRM.**
A Seton Hall professor who is friends with a JPM MD in resi structured finance is
a repeatable door, not a one-off favour. `levels.json` on faculty: *"Introduce
you in person, in a building you both stand in ... a zero-cold-outreach
channel."* He should have his own contact file in the `faculty` lane.

**Release condition:** send the cold version only if the ask to Dale is declined
or goes unanswered for two weeks. If Dale makes the intro, this file becomes a
warm follow-up and the draft below is discarded, not edited.

## Draft - first touch (personalized batch, 2026-09-22) — HELD, fallback only

**Subject:** Who holds the servicing call when a pool breaks

**Personal hook:** KENNETH'S OWN NOTE (sheet row 3): 'Friends with Hank & Dale, '08 Crisis'. *** NOT USED - 'friends with Hank & Dale' is unsourced and naming a third party's friendships in a cold email is a serious misfire. Kenneth: if you know Hank or Dale personally, that is a REFERRAL, and this becomes a warm intro via paddock instead. *** ADDRESS SPELLING FIXED: the sheet says 'micheal.brown@' - corrected to michael.brown@ but BOTH are guesses.

**Hook source:** Kenneth's hand-typed column, S&T Networking.xlsx row 3 - NO source URL

> [!warning] ADDRESS IS CONSTRUCTED, NOT VERIFIED
> `michael.brown@jpmorgan.com` was built from a published firm format and has never been
> observed. Confirm it before sending. A non-reply from a guessed address
> may be a bounce, and a bounce scored as a rejection teaches the outreach
> ledger the wrong thing about the message.

```
Mr Brown -

Cold note. Resi structured finance post-2008 gets taught as risk moving off bank balance sheets, which is the version that fits in one slide.

My guess is the sharper change is who holds the servicing decision when a pool starts to break - and that this is the part nobody writes down.

Sophomore at Seton Hall, Math Finance, class of 2029. I sourced 100 deals to pre-LOI as an M&A intern and the servicer was never in the model.

Where does that guess break?
```

**Gate:** cleared `os/career/outreach` on 2026-09-22 as part of a 35-message batch (mean boilerplate share 5.1%).

## Touchpoints

- 2026-09-21 - **First touch SENT** by Kenneth (email, "Quick Question - Residential Structured Finance"). Read back from Gmail Sent by `bin/network/mail_sync.py`.
