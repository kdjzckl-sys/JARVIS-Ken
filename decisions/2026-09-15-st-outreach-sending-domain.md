# Decision: S&T outreach sends from kenneth.lionel73@gmail.com, not the Seton Hall .edu

Date: 2026-09-15
**Status:** active
Scope: the `s-and-t` outreach lane only. Says nothing about the Auctus outbound lanes, which have their own transport and their own gate.

---

## The call

Cold outreach to bank addresses goes out from **kenneth.lionel73@gmail.com**. Drafts are created there by `bin/network/st_line.py gmail`; Kenneth sends by hand from that mailbox.

This was raised as an open flag on 2026-09-15 and Kenneth closed it the same day: *"keep it on gmail."*

## Why

The competing advice — send from an authenticated `.edu` — came out of the cold-email research brief (`JARVIS/wiki/raw/agents/ford/2026-09-15-banking-st-cold-email-craft.md`) and it does not survive being read closely.

- **The specific claim is unsourced.** "Gmail addresses get filtered to spam, use your .edu" is a vendor assertion with no cited data behind it. The brief flags it as such rather than endorsing it.
- **The underlying mechanism is already satisfied.** What secure email gateways actually score is authentication alignment, sender reputation, and bulk-sending pattern. A single, hand-written, hand-sent message from an authenticated Gmail account is not a bulk pattern. gmail.com's own domain reputation is not weak.
- **The mailbox is where the work already lives.** The drafts, the review, and the send are all one surface. Splitting the send to a second account adds a transport, a second session to keep logged in, and a place for the line to break — against an unquantified benefit.

## What we are accepting

**If gmail.com is in fact scored worse by bulge-bracket gateways, we will not be able to see it.** Gateways quarantine rather than reject: they answer `250 OK`, file the message where the recipient never sees it, and generate no bounce. There is no observable difference between "delivered and ignored" and "quarantined." This is a real, unmeasurable risk and it is accepted knowingly, not overlooked.

## Kill condition

**Asymmetric, deliberately.**

- **Settles GREEN on the first reply from any bank domain.** One reply proves delivery, which is the only thing actually in question. That can happen as early as the first batch.
- **The zero branch needs a real sample.** At the documented 5–10% cold reply rate, zero replies from the first 8 sends is meaningless — at 7.5%, P(zero | 8) ≈ 54%. A coin flip. Scoring this decision on the first batch would be reading noise as signal.

**Kill condition:** zero replies across the first **40** sends in this lane. At 7.5%, P(zero | 40) ≈ 4.4% — low enough to act on. At that point the sending domain becomes the first variable to change, ahead of the templates.

**Kill check:** 2027-02-15

That date assumes ~2 sends/week, the spacing the lane is designed around. If volume rises, the 40th send arrives sooner and the check can be scored early — the trigger is the send count, not the calendar.

## What would change this sooner

A verified reply-path signal that does not depend on reply rate: a bank contact confirming receipt of a message Kenneth knows he sent, or a bounce that names a policy block. Either settles the question immediately and outranks the count.

## Correction to a prior statement

On 2026-09-15 Kenneth was told "if the first batch comes back at zero replies, the sending domain is the first variable to change." **That was wrong on sample size** — 8 sends cannot distinguish a dead domain from an ordinary cold-outreach result. The threshold above replaces it.
