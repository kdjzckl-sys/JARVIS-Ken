# Sales Enablement: drill plan for Mon 10-19 to Sat 10-24

**Seat:** Head of Sales Enablement (maverick) · **Filed:** 2026-10-17 · **Charter:** `os/auctus/csuite/CHARTER.md`
**Cards:** `areas/sales-trainer/library/drills/opener-round.json` (existing, 10-12) · `areas/sales-trainer/library/drills/diagnostic-close.json` (NEW, this filing)

## Floor, target, gap (my lane)

Drills don't book meetings. Kenneth does, on the phone. What this lane can honestly promise is narrower than the mission:

- **Floor.** The tape stays where it is: 0 of 29 gatekeepers passed, 17 of 29 ended with Kenneth's number left with the GK, 53 connects and 0 meetings. Practice has never been measured against it: 0 reps logged, 0 opener rounds logged, so every posterior in `learn.py` is still its prior.
- **Target, in the drill (measurable by Thursday).** On opener rounds: `no_dm_ask` 0 of 6 GK pickups, `folded` 0 of 10, `no_named_time` 0 of 3 busy-DM pickups, a GK mean of 0.80 (that's the instrument's ceiling for a one-line GK answer) and a busy-DM mean of at least 0.90. On close reps: 2 reps at 0.80 or better on close-c01 and close-c02, with zero HARD flags.
- **Target, on the real tape (measurable Friday).** Every Mon-Thu dial dispositioned in `/dial` with the `gk=` keystroke. GK calls that end with Kenneth's number left (`message-taken` plus "have her call me") fall from 59% (17/29) to under 30%. A first `passed`.
- **Gap.** This week can't show that practice moves the tape. The join in `learn.py` needs 20 reps. This plan logs about 4-5 close reps (opener rounds don't count, by design). Anyone who reports "the drills worked" off this week's numbers is making it up. The honest read on Friday is: did the flagged behaviours disappear in the drill, and did the GK outcome mix shift on the tape?

## 1. Mon 10-19 to Thu 10-22: what Kenneth runs

Calls (the free 20-minute ones) happen Fri and Sat. Mon-Thu is when the dials that book them happen. Each dial block opens with a 15-minute round, and that round is never skipped.

**Block times are Kenneth's call** (a charter unblock). Until he sets them, use `bin/dial/learn.py`'s recommendation: 10:00-12:00 and 16:00-17:30 ET, round at 09:45 and 15:45. Caveat: that is a prior with n=1, not a finding. If a class collides, the round moves with the block. With only one block in a day, run the AM item and then the PM item back to back (30 minutes).

The failure everything targets: **0/29 GK passes, 17/29 number left with the GK.** The first item is always the existing opener round, because it is 6/10 gatekeepers by construction. The second item is picked by the `learn.py` drill queue, in its order: send-me-an-email 0.229 → in-a-meeting 0.191 → not-interested-flat 0.153.

| Day | Before block A (15 min) | Before block B (15 min) | Evening |
|---|---|---|---|
| **Mon 10-19** | **Opener round R1, the baseline.** All 10 pickups, cold. `opener_round.py score --file r1.json --log --note "R1 baseline"`. Read only the flag counts. | **GK second beat.** Mode 4 on `send-me-an-email` in a gatekeeper's voice ("just send it to the main email", "want to leave a number?"), 10 deliveries. Every answer has to trade his number for her schedule (fix 1). Ranked best to worst; keep one. | n/a |
| **Tue 10-20** | **Opener round R2 + keeper test.** R1's keeper line on all 10 pickups to see which pickup breaks it. Log. | **Mode 4 on `in-a-meeting`.** The answer must pull a schedule fact out of the GK and end on a named callback time Kenneth owns. | n/a |
| **Wed 10-21** | **Opener round R3.** Compare with R1: `mean_by_kind.gatekeeper` and the flag counts. Log. | **Mode 4 on `not-interested-flat`** (the p10 live DM). The answer is one reason sentence plus one question, never a pitch (fix 2). | **Close rep 1:** `close-c01` (owner, warm skeptic). Full rep, Mode 2 debrief, `log_rep.py`. About 25 minutes. |
| **Thu 10-22** | **Opener round R4.** The bar: zero `no_dm_ask`, zero `folded`. Write the final keeper line on a card at the phone. Log. | **Booking-ask ladder.** p07, p08 and p09, plus 7 busy or "send me something" deliveries. Every answer names two Fri or Sat slots with clock times, at least 12h out per the Calendly rule (fix 3). | **Close reps 2-3:** `close-c02` (busy owner) and `close-c04` (price-first). **Gate:** if fewer than 3 free calls are booked by Thu noon, run only a 15-minute price ladder and give the rest of the evening to dialing. Bookings are the constraint, not close polish. |
| **Fri 10-23** | **15 minutes before the first free call:** the price ladder from the close card. The price turn, then all 5 objections cold. | n/a | If a slot frees up: `close-c06` (the control). |

Logging, so the learning layer sees it. Rounds go to `drills/opener-rounds.jsonl`. Close reps go to `reps/` and count toward the 20. Mode 4 drills are ranked, not logged. Real calls get dispositioned in `/dial`, never typed into a teardown as well; each call is recorded once.

**One measurement gap Kenneth can close by hand.** The `/dial` GK vocabulary (`passed / callback-promised / message-taken / deflect-email / blocked`) can't tell "she'll call you back" from "I'll call her Thursday at 9:50". `mine.py` files both as `callback-promised`. Until the vocabulary changes (TORQUE's call), start the note with `mine <day> <time>` whenever **he** owns the callback time. Friday's read greps for it.

## 2. The new card: free call to Diagnostic close

`areas/sales-trainer/library/drills/diagnostic-close.json`. Class B: the personas are statistics, `scrub_is_clean` passes on the whole file, and no deal row was read into it.

- **Personas (6).** Each one is weighted by its segment's share of the 1,371-deal pipeline. **c01** brokerage owner (34%), **c02** any-industry services owner (26%, the "other" bucket), **c03** title ops manager who doesn't sign alone (16%; 11-50 is the one size band with real support, 23 of 29 tagged rows), **c04** property manager who asks the price at minute two (11%), **c05** analytical partner at a boutique firm who asks for proof twice (9%). **c06** is the control: low volume, ready to buy, and the right outcome is that Kenneth **doesn't sell**. The 50% target is never a reason to sell a no-fit. Every persona reveals its volume only when Kenneth asks a real question. Skip discovery and the price lands against nothing. When dyno's cross-industry cohort lands, re-weight `run_weight` to its mix.
- **The price-reveal moment.** The price comes only after the leak number has been said back and confirmed. It's one turn: price, what the week produces, the credit, two dated kickoff slots, a which-one question. Then silence. If he's asked earlier, he answers straight in one sentence and goes back to discovery; on a site with no price, a dodge reads as hiding. The close is the purchase, so before hanging up he says how payment happens on the call. The mechanic belongs to lambo.
- **The 5 likeliest objections.** This is a designed ranking (no close tape exists yet), to be re-ranked after 5 held calls:
  1. **why-pay-for-diagnostic.** Covers the "how much" ask and the "do it free for a testimonial" escalation. 5 of 8 comparable firms give the first audit away.
  2. **proof-no-clients.** Zero clients. The only answer is the true one: "Nobody yet under this offer."
  3. **send-me-a-proposal.** The inbound twin of the tape's top objection, which was accepted 6 of 6 times.
  4. **think-it-over.** Comes from firms with more than one principal.
  5. **tried-ai-already.** 4 of 4 brokerage DMs were using ChatGPT by hand.
  Each objection has 3 voices, a fold example and a model answer. Every delivery line and model answer was run through score.py v2: the cues fire on objections 1, 3, 4 and 5, and every model answer scores as engaged and not folded.
- **Why price is drilled despite the standing rule.** "Never price-objected" means the price was never stated on a cold call: absent, not survived. On this call it's stated every time.
- **Reference scores** (score.py v2, 10-17): a hold transcript scores **0.94** and a fold transcript **0.48**. The fold should score lower, and two instrument leaks are why it doesn't (§4).

## 3. One fix per stage, from the tape

Each model line has been scored with the current instrument.

**Gatekeeper: trade your number for her schedule.** On the tape, 17 of 29 GK calls ended with Kenneth's number in their hands, and 0 passed. Leaving the number hands the call to someone whose job is not to return it. The GK's real value is that she knows the owner's day.
> "No need to take a message, I'll catch her myself. Is she usually in before ten or after four?" ... "Perfect. I'll call her Thursday at 9:50am. Who do I ask for?"
> First beat, before any of that: "Hi, it's Kenneth with Auctus. Reason I'm calling is how the office handles new inquiries after hours. Is the owner in?" (p02: 0.80, the GK ceiling, no flags)

**DM open: one reason sentence, then a question about their workflow, with no pitch and no bad-time ask.** The tape has 4 not-interested-flats, often inside 10 seconds. The Gong prior: stating a reason for the call books at 2.1x baseline, and "did I catch you at a bad time" at 0.9% against 1.5%. After the pivot, the reason has to name a workflow in their business, never "AI", "website" or "automation agency".
> "Hi, it's Kenneth with Auctus. Reason I'm calling: how your team handles new inquiries after six. How are you handling those today?" (p10: 1.00, 22 words)

**Booking ask: two named slots with clock times, in the same turn as any concession.** On the tape: 53 connects, 0 meetings; send-me-an-email accepted 6 of 6 times; 7 callback rows that only said "busy". Agreeing to the email is fine if the same sentence carries the slots.
> "I'll send it. Before I do, Friday at 10am or Saturday at 11am to walk through it, which do I book?" (next_step 1.00, not a fold)

**Close: the price never arrives alone.** It comes after their confirmed number and in the same turn as two dated kickoff slots, and then he stops talking. There is no close tape, so this one is designed, not mined. But it follows the same pattern as every stage above: a call dies when a turn ends without a dated ask.
> "It's $2,499 for a one-week Diagnostic, credited in full to the build if you go ahead. You get the measured version of those sixty inquiries and the instrumentation either way. I've got Friday at 10am or Saturday at 11am to kick it off. Which do I put on the calendar?" (next_step 1.00; the soft version "does that sound okay? let me know" scores 0.00)

## 4. The instrument has five leaks. Fix them before Monday's first logged rep.

This has to happen at 0 reps. Reps are scored at write time and never re-scored, so after 20 reps it can't be fixed. Owner: TORQUE (`bin/trainer` is auctus-owned). I didn't edit `score.py`; changing the ruler is not this seat's call. Every regex below was tested in a scratchpad on 10-17.

1. **The tape's main failure isn't detected as a fold.** "Sure, can you have her call me back at this number?" scores `fold=False` in v2, and so does `opener_round.py`'s `folded` flag. That is the 17/29 behaviour. Proposed addition to `_CONCEDE`. It caught 7/7 variants with 0/4 false positives, and it still yields to a live ask in the same turn:
   `\b(?:have|ask) (?:him|her|them|the owner|\w+) (?:to )?(?:call|ring|get back to) me\b|\b(?:call|get back to) me (?:back )?(?:at|on) (?:this|my)\b|\b(?:leave|give) (?:you )?my (?:number|cell|info|details|contact)\b|\bcan (?:you|i) (?:take|leave) a message\b|\bpass (?:my|along my) (?:number|info)\b`
2. **Saturday isn't a specific day.** Calls run Fri and Sat, and "I've got Saturday, which time?" scores 0.55. Add `saturday|sunday` (whole words; "sat" alone would match "I sat down") to `_SPECIFIC_TIME`.
3. **"Thanks for booking" counts as a calendar ask.** Every free-call frame banks 0.55 on next_step for free. Exclude `for booking` and `booked` when the word is retrospective.
4. **Objection 2 is invisible.** Add a cue `proof-no-clients` (6/6 caught, and it does not fire on "we have clients calling all day"):
   `\bwho else (?:have|has|do|did) you\b|\bdone this (?:before|for anyone)\b|\b(?:any|got) (?:references?|case stud(?:y|ies)|testimonials?)\b|\b(?:talk|speak) (?:to|with) (?:one of )?your (?:clients|customers)\b|\bhow many clients\b`
   Also add a cue `free-pilot-ask`: `\b(?:do|try|run) (?:it|this|one|that) (?:for )?free\b|\bfree (?:pilot|trial)\b|\b(?:for|in exchange for) a (?:testimonial|review)\b`
5. **Statements count as questions.** "Walk you through how it works" scores as discovery. That's lower priority and a bigger change (require a `?`, or an interrogative at the start of a clause). Note it now; fix it with the others if it's cheap.

Bump `SCORER_VERSION` to 3 and pin all five in `test_score.py`.

## 5. What only Kenneth can do

1. **Set the dial-block hours**, so the 15-minute rounds have a fixed slot.
2. **Disposition every dial in `/dial` and press the `gk=` key.** 1 of 99 tape rows came through `/dial`, and nothing has been dispositioned there since 09-16. Without it, Friday's read is a guess.
3. **Confirm the payment step** on the free call with lambo (portal, invoice or card), so close reps can rehearse the real sentence.
4. **Check whether the live site still says "first three engagements priced here"** before using that line against the proof objection.
