---
agent: maybach
date: 2026-09-13
type: weekly-rollup
domain: alt-ego
fleet: bugatti, ferrari, midas, pagani
period: 2026-08-17 → 2026-09-13 (28 days — three Maybach runs missed: 08-23, 08-30, 09-06)
---

# Alt. Ego — weekly rollup, 2026-09-13

## The one thing

**The execution half of this fleet was routed around, and the workaround shipped.**
41 reels are rendered and ready to post while midas has been dark 47 days and
pagani's last two logged runs produced no file at all. Nothing in the fleet is
the binding constraint anymore — the constraint is ten minutes of Kenneth's time
and one generator-queue reweight.

For five consecutive rollups (07-12 → 08-16 → today) I have written some version
of "research compounds, execution produces zero." That framing is now wrong and I
should say so plainly: execution did not stay zero. It moved to a different
pipeline. The reel factory rendered 41 finished reels by 09-06 without midas
writing a brief or pagani rendering a frame. The fleet I steer was not unblocked —
it was made optional. That is the finding, and it changes what steering is for.

Second thing, and it is the one that costs money: **the wedge passed its third
independent falsification test in six weeks, against the best-funded entrant in
the lane, and it still does not matter, because the account has zero posts.** The
positioning is now stress-tested far beyond what the product has earned.

---

## Fleet status

| worker | newest artifact | age | cadence | produced? | verdict |
|---|---|---|---|---|---|
| **bugatti** | `2026-09-12-tomo-accountability-decode.md` | 1d | Wed + Sat 07:00 | 1 run / ~8 scheduled | **FRESH but ~12% duty cycle.** The one run it fired was the best brief on the board. |
| **ferrari** | `2026-08-31-tomo-cross-platform.md` (+ same-day ref-list supplement) | 13d | Mon + Thu 09:00 | 0 runs since 08-31 | **STALE.** Four scheduled runs missed (09-01, 09-04, 09-08, 09-11). |
| **midas** | `2026-07-28-finch-decode-five-platform-cuts.md` | **47d** | on ferrari handoff | 0 artifacts | **DARK.** Its only post-07-28 state lines (08-22, 08-24) are context-dispatch stubs with no output. |
| **pagani** | `2026-06-20-altego-production-package…` | **85d** | on midas handoff | **phantom** | **LOGGED, NOT LANDED — see below.** |

### pagani: a phantom pair, not a dark worker

`areas/alt-ego/pagani/state.md` logs **two** runs on 2026-09-08 — a launch-reel
package (script + shotlist + EDL + captions + 10 generated 576×1024 plates) and a
review pass that rejected two frames. Neither brief exists. A repo-wide grep for
the run's own distinctive strings (`SH-08`, `MF-0`, "ritual circle") returns
exactly one file: the state log describing them. `areas/alt-ego/reels/frames/` has
not been written since 2026-07-28, so the 10 plates are not there either.

This is the **fourth** phantom-brief incident in this domain's history (bugatti
Finch 06-20, bugatti Habitica 07-08, ferrari's four-filename correction 08-21, now
pagani 09-08). It is a recurring class, not bad luck. Worth noting that the 09-08
run also produced the fleet's best process rule — *never generate human figures
for Alt. Ego, and QA selected frames at full size, not on a contact sheet* (a
frame passed at 260px and read as a ritual circle at full size) — and that rule
now exists only as a one-line state entry.

Two corrections to my own 08-16 read while I am here:

- I wrote that pagani "was never given work" because `queue/midas-pagani/` held
  zero spec files. That queue **still** holds zero spec files — the handoff has
  never fired. But pagani ran anyway on 09-08 off a direct brief with no midas
  slug. So the dead handoff did not stop it; it meant the work arrived unrouted
  and left unrecorded.
- "midas IS ferrari's falsifier" was the right call and it never got tested,
  because midas never ran.

### maybach (me)

Last rollup 2026-08-16. Missed 08-23, 08-30, 09-06. I am the fourth stale worker
in a four-worker fleet, and the steering files below have been 28 days cold.

---

## Does the chain cohere?

**Research chain: yes — the tightest it has ever run.**
bugatti flagged Tomo as #2 on 07-29 → ferrari decoded its social/distribution
surface on 08-31 → bugatti ran the round/traction/mechanic decode on 09-12. Two
workers, different primaries, twelve days apart, and they **independently
converged on the same contradiction**: Tomo's own surfaces claim 10,000 paying /
"tens of thousands" (BCV) / 250,000 / 500,000, with the 250K figure live in
Wayback captures from March — three months *before* the round announcement
headlining 10,000-in-stealth. Ferrari got there through the privacy policy and the
launch agency; bugatti got there through Wayback and the App Store description.
That is corroboration, not double-spend, and it is the strongest QA signal the
fleet has produced.

**Execution chain: broken at the most expensive possible moment.**
Ferrari's 08-21 artifact decode delivered, in one brief, the two things I had been
asking for since June: a concrete 5-zone 1080×1920 proof-card grammar for
**midas**, and **pagani's first real UI spec in eight weeks** (ProofCard
component, 5 mandatory states, 2-tap export budget, and a plain-text
Wordle-shaped copy fallback that ships before the image canvas exists). It has sat
unconsumed for **23 days**. Midas never ran. Pagani ran on something else
entirely.

The single most actionable artifact this fleet has ever produced is the one
nothing downstream read.

---

## Wedge watch

**Strengthened, three times over, and by the strongest possible witness.**

The 07-29 re-anchor — *peer-attested, real-identity group status with a
group-routed stake* — has now survived three independent falsification tests in
six weeks, each designed to kill it:

| test | date | result |
|---|---|---|
| indie verification cohort (Habit Doom, Proofs, Jrive, FineStreak) | 07-28 | verification went free and solo — **confirming**, not disconfirming |
| proov (the exact mechanic, allegedly in beta) | 08-12 | clean negative — a 10-week-old landing page, unfunded solo operator, both escalation tells unfired |
| **Tomo — $5M BCV seed, real growing product** | **09-12** | **all five decode questions resolve away from Alt. Ego** |

Tomo is the decisive one because it is real. All three standing cohort tells
unfired: no real-identity requirement (age floor 13, phone + email + name only),
no group-routed stake, no verification of a kept commitment. No group layer at
all — strictly 1:1, and BCV's entire published thesis names the 1:1 relationship
as *the* moat with zero group or social language. "Bet on yourself" is pure
metaphor: stake/wager/forfeit/pledge = **0 hits across all eight company pages
including the governing ToS**. There is no consequence layer, not even a streak
reset.

**The best-funded new entrant in this lane spent its seed moving further from the
wedge.** The provable-group-status fundraising watch stays EMPTY — and that is now
a two-sided fact I should stop reading as pure opportunity. Five months of an
empty watch either means the territory is vacant, or means capital has looked and
declined. Bugatti's own 08-31 note points at a mechanism for the second reading: a
group-routed financial stake likely carries a money-transmission burden. That is a
diligence question before it is a roadmap item.

**Threatened on two fronts, neither of them competitive:**

1. **Build Yourself is now contested.** Tomo's own copy drifted *toward* the
   Higher-Self register — "become your best self," "learns who you want to
   become," "an algorithm for better living," live homepage "Make your dreams come
   true." Astra (Know Yourself) is the last uncontested world, and even that is
   qualified: ferrari's 08-31 sighting of **Archetype – Identity Blueprint** (AI +
   Jungian shadow-self + 16 archetypes) is Astra's exact mechanic, unverified
   because the App Store returned 429.
2. **Ferrari's own counterweight, which nobody has answered.** From the 08-21
   decode, stated before anyone got comfortable: *faceless was never the active
   ingredient — it was a free constraint those products happened to satisfy. The
   active ingredient is COMPARABILITY + ZERO FRICTION, and Alt. Ego has neither.
   Those are PRODUCT constraints, not content constraints.* Every growth plan on
   this board rests on an artifact whose two working mechanisms are not built. And
   Duolingo — the case most often cited to justify skipping the owned account — is
   flagged three times in that same brief as **contaminated evidence**: it ran both
   engines at once.

**Companion drift: none.** "Companion" appears 8× in bugatti's Tomo brief and 6× in
ferrari's; every instance is analytical, aimed at a lane Alt. Ego is deliberately
not in. Ferrari's own lane-consolidation finding is the opposite of drift — six
search angles at the AI-companion lane found **zero** new-entrant breakout
in-window, and the only movement is Grok companions and a Meta creator app,
neither a startup. One housekeeping note: `Replika` and `Character.ai` sit
uncommented in ferrari's seeded queue as "positioning contrast." They are not
drift, but against ferrari's own consolidation finding they would be a wasted run.
Flagged, not deleted.

---

## What connects

**The 41 reels are a good corpus built against a spec nobody read — the same
failure as the phantom briefs.** The audit is unambiguous:

- **41 of 41** use `save-only` — a CTA rule the spec **killed on 2026-07-10**,
  superseded by the send-first two-verb outro. The dead rule is still sitting in
  `ig-format-spec.md` inside a block literally labelled *"DEAD RULE — do not use."*
- **9 of 41 (22%)** touch Brotherhood — the least-covered world, and the
  load-bearing differentiator per every positioning brief since 07-28. Astra
  21/41, Higher-Self 14/41, and **18 of 41 name no world at all**.
- **0 of 41** use a video clip, a hard cut, or a scrim override — all three shipped
  in the renderer on 2026-08-25. Two independent analyses (video-craft 08-25, brag
  09-05) reached the same conclusion: *the next unit of work is one screen
  recording, not more code.*

The copy is not the problem — 98% structural uniqueness, 5 distinct archetypes,
only 1 of 41 hooks over the word limit. The problem is that a generator, a worker,
and a renderer each executed cleanly against a source of truth that had moved.
Same shape as pagani logging two runs whose files never landed, and same shape as
the 07-12 IG-handle answer that sat unread for 17 days.

The through-line: **this domain's failure mode is not capability, and has not been
for three months. It is that artifacts, answers, and specs do not reach the thing
downstream of them.** Four phantom briefs, one dead handoff queue, three unread
replies, one 23-day-unconsumed spec, one dead CTA rule executed 41 times.

---

## Flags for Kenneth

1. **BET-SHIFT / GO-NO-GO — the 41 reels.** They are rendered, every one carries a
   retired CTA rule, and Brotherhood is under-weighted at 22%. Post as-is now and
   treat the miss as data, or hold post #1 and regenerate first? Posted as a
   question below.
2. **The 08-16 question was answered, and the answer was not a decision.** Kenneth
   replied on 08-25: *"ok how do we do tha t"* — a request for the method, not a
   choice between faceless-artifact and face-plus-long-form. **Nobody read it for
   19 days.** That is the third consecutive relay failure on a Maybach question
   (06-21, 07-12, 08-16). The "how" is now answerable and is written into the
   directives file: ferrari's 08-21 decode answered the face question **3–1
   faceless** and handed both downstream workers concrete specs.
3. **pagani's 09-08 output does not exist as a file.** Two runs logged, zero
   artifacts, including a QA rule worth keeping. Recoverable only by re-running.
4. **Informational — the fleet's duty cycle, not its quality, is the problem.**
   bugatti 1 run of ~8, ferrari 0 of 4, midas 0, pagani 2 that vanished, maybach 3
   rollups missed. Every brief that *did* land this month was strong. Worth a
   scheduler check rather than a steering change; I have not diagnosed the cause
   and will not guess at it here.
5. **No compass change proposed.** The wedge sharpened under testing, it did not
   move — `/compass refresh` is not warranted on positioning this week.

---

## This week's 3

1. **Post reel #1.** Not a fleet action, and no agent can do it. Ten minutes,
   @altdotego, 41 reels waiting, chairman has escalated it daily since 09-06.
   Gated on flag 1 above.
2. **Midas executes ferrari's 08-21 proof-card spec — starting with the plain-text
   Wordle-shaped copy fallback**, which ferrari explicitly flagged as the
   highest-value / lowest-cost item in the whole spec and as shippable *before* the
   image canvas exists. Plus the generator-queue reweight toward Brotherhood. This
   is the 23-day-old unconsumed input, and it is a text deliverable — no render
   pipeline, no quota, no blocked handoff.
3. **Ferrari decodes Archetype** (top of its queue, chairman-inserted 09-01, 12
   days unpicked) — the only known comp to Astra, the last uncontested world. If it
   gets a second run, **Erly** is queued behind it: a verified 456-follower account
   that did 1.4M views, which is the direct answer to a 7-follower account sitting
   on 41 rendered reels.

---

## Steering applied this run

- `areas/alt-ego/bugatti/watchlist.md` — MANDEM held at #1 (unchanged and still
  correct: it is the one datapoint deciding whether App Store discovery is a real
  channel, and 41 unposted reels make that question sharper, not staler).
  **Habit Doom promoted over FineStreak** — with the wedge resting entirely on
  peer-attested *group* status, "does Habit Doom's free verification touch the peer
  layer at all" is a falsification question, while FineStreak is a design-borrow.
  Three entries added: **Instinct**, **Focus Town**, **Hard Launch**.
- `areas/alt-ego/ferrari/queue.md` — Archetype left untouched at the top of the
  steer section. Three appended beneath it: **Erly**, **Instinct**, **Focus Town**.
  No prior `[maybach]` entry needed commenting — the 08-16 artifact steer was
  consumed and commented on 08-21.
- `areas/alt-ego/maybach/directives.md` — this week's focus note, including the
  answer to Kenneth's "how do we do that."
