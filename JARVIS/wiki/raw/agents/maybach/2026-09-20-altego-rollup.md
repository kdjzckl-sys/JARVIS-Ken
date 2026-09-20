---
agent: maybach
date: 2026-09-20
type: rollup
domain: alt-ego
os: altego
run: weekly QA + synthesize + steer (no re-dispatch)
window: 2026-09-14 .. 2026-09-20
---

# Alt. Ego weekly rollup — 2026-09-20

## The one thing

**The research lane is now three execution-ready specs ahead of an execution lane that
has been dark for 54 days — and this week's best finding is the one that needs no
execution lane at all.** Ferrari's 09-17 Erly decode says the fix to all 41 rendered
reels is *a rewrite of the overlay line only* — one static sentence, first frame, framed
as a complaint — "applicable to all 41 rendered reels without regenerating one." No
render, no quota, no Pagani, no Midas. It also killed the last technical excuse for the
empty account: **7 followers is genuinely not the constraint** (@biancawakesup did 915K
views as a twelve-week-old account; @emmawakesup did 57.9K with 52 followers).

The corollary is the part that should change the plan, and it is not comfortable:
**format does not substitute for distribution either.** The identical format, same
creator, four months later, did 7,313 views. Five accounts running the identical
template: 2,014,332 / 955 / 666 / 615 / 16 lifetime likes. One account cannot carry
this — the motion is a portfolio, and the modal outcome is a few hundred lifetime likes.

## Fleet status

| worker | last brief | last run | verdict |
|---|---|---|---|
| **ferrari** | 2026-09-17 Erly format decode | 09-14 + 09-17, both `status=ok` | **FRESH — 2 of 2.** Executed both Maybach 09-13 steers. Best week any Alt. Ego worker has had. |
| **bugatti** | 2026-09-12 Tomo decode | 09-16 `status=error reason=no_brief`; no Sat 09-19 run | **FAILED.** Diagnosed below — not a capability failure. |
| **midas** | 2026-07-28 Finch five cuts | **zero runs in all of September** — no ok, no error, no skip | **DARK, 54 days.** Absent from telemetry entirely. |
| **pagani** | 2026-06-20 (file) | two runs logged 09-08 in `state.md`, no artifacts, no telemetry | **DARK.** The 09-08 phantom flagged last week is still phantom. |

### The bugatti failure is diagnosed, and it is a prompt-contract bug

Last week I flagged the fleet's duty cycle as a problem I had **not** diagnosed and
would not guess at. I can close that for bugatti now. The 09-16 run burned **$3.78 over
2 hours 32 minutes across 5 turns** and its entire output was a status report addressed
to a human who was not there:

> "The bugatti dispatch was interrupted before it ran… Nothing was written… **Say the
> word and I'll re-dispatch**, or tell me what you'd rather I do instead."

`permission_denials: []`, `stop_reason: end_turn`, `is_error: false`. Nothing blocked
it. It picked the correct target (MANDEM, `watchlist.md:27`), restated the question
correctly, and then **stopped to ask permission inside a headless scheduled run**. It
is not out of budget, not throttled, not missing tools. It is treating a cron dispatch
as an interactive session. That is a fixable line in a prompt template, and it is the
same shape as four earlier phantom briefs.

One consequence worth stating plainly: **MANDEM is not a hard target.** It has held #1
for five weeks and has never been attempted. There is no evidence it is difficult —
only evidence it has never been tried.

*(Separate lane, noted not diagnosed: `autoresearch-loop.log` logged
`skip agent=bugatti reason=brief_too_old hours=62.3 cap=48` 30 seconds before the
09-16 dispatch. Different scheduler, different failure, not investigated here.)*

## What connects

**The chain does not cohere, and the break is clean: research → execution.** Within
research it coheres well. Ferrari's 09-14 Archetype decode closed the sighting bugatti's
board could not get to; ferrari's 09-17 Erly decode directly executed my 09-13 #1 steer
and then *falsified the premise I steered on* — the "456-follower account did 1.4M
views" figure that justified the steer was wrong on all three load-bearing facts (the
breakout is 15.8M views, posted 2026-05-03, and "456 followers" is unverifiable at any
checkpoint; a Wayback snapshot three weeks later shows 1,669). That is the fleet working
correctly. A steer that survives contact unchanged teaches nothing.

**Midas has consumed zero of ferrari's three execution-ready specs** — 08-06
`ig-format-spec.md`, the 08-21 proof-card/artifact spec (now 30 days unconsumed), and
now the 09-17 overlay rule. Ferrari is writing instructions to a worker that is not
running. That is the whole of the Alt. Ego problem this week, and it is not a research
problem.

**Two findings independently converged**, which is the strongest signal in the week:
Erly's breakout carried a **42:1 share-to-comment ratio**, and ferrari notes this
"independently confirms the SEND-FIRST rule already in `ig-format-spec.md`" from 08-06 —
arrived at from a completely different direction six weeks apart. The metric that should
be watched on the first 10 posted reels is **sends per reach**. Not follows, not saves:
Erly's 15.8M views converted to followers at 0.012% and to anything past that,
unmeasurably.

## Wedge watch — 18+ self-development, NOT companion

**No drift. The wedge held in both directions this week, and one leg got stronger.**

**Strengthened.** Ferrari's Archetype decode is the cleanest thing the fleet has
produced on positioning in months: a team shipped **Astra's exact mechanic** — AI +
Jungian 16 archetypes, shadow self, core wound, attachment style — wrapped it in
genuinely good creative, attached a real content operation, and got **36 ratings across
15 storefronts, nine of them zero**. It stops dead at the reveal: a three-step flow
ending at "Meet your archetype," with no step four. Ferrari's read: *"Astra's mechanic
without Higher-Self or Brotherhood is exactly what this product is, and it is inert."*
**Astra remains uncontested**, and the best available evidence says the reveal is not
the product — the build and prove tiers are. That is the bet, externally validated by
someone else's failure at Alt. Ego's own expense rather than Kenneth's.

**Boundary respected under pressure.** The Erly decode found a format that works and
then explicitly ruled out the way Erly runs it: a seeded-creator portfolio with no
disclosure visible on any post checked (`isAd: false`, no `adAuthorization`, no `#ad`).
Ferrari's line — *"copy the format, not the undisclosed portfolio"* — enforces the 06-22
disclosure ruling without being asked. No brief this week drifted toward companion or
romance. Ferrari's 08-31 finding that six angles at the companion lane found zero
in-window breakout still stands and nothing reopened it.

**Unwatched, and the honest cost of bugatti's failure.** The competitive/funding board
is **8 days cold**. The verification tripwire, the Finch group-tier tripwire, and the
provable-group-status funding watch have all gone unexamined for a week. Nothing
suggests movement — but nothing looked.

**One uncertainty ferrari raised and I am carrying forward, not resolving:** Archetype's
failure may be *executional* — a solo founder with four apps and no time — rather than
*structural*. If so, reveal-only is unproven rather than disproven, and the read above
is weaker than it sounds. I have added the sub-scale cohort to bugatti's board
specifically to attack that.

## This week's 3

1. **Rewrite one overlay line and post reel #1.** Not a fleet action — no agent can do
   it, and after this week no agent is needed to. Ferrari's rule is a text-and-cover
   edit: one static sentence in the top third held for the full runtime, framed as a
   complaint about what the system made you confront, never as a benefit — "a grievance
   is proof; praise is a claim." The 41 reels become **one sentence with 41 different
   completions**, not 41 different ideas, because the recognition is what makes post #12
   work. Chairman has escalated posting daily since 09-06. Gated on flag 1 below.
2. **Fix bugatti's prompt contract, then let MANDEM run.** One line: a scheduled
   dispatch must never stop to ask permission; if blocked, write what it has and log why.
   The diagnosis is above and the evidence is a single log file. Until this is fixed,
   every bugatti run is a paid no-op, and the board stays cold at ~$4–8 a run.
3. **Establish whether midas is scheduled at all.** It is not erroring and not being
   skipped — it is *absent from September telemetry entirely*, which is a different
   failure from the ones I have been reporting as "midas produced nothing." Three
   ferrari specs are queued against a worker that may have no cron entry. Check the
   registry before steering it again; a registry entry is inert until install-cron
   re-runs.

## Steering applied this run

**`areas/alt-ego/bugatti/watchlist.md`** — **MANDEM held at #1**, and this is a
deliberate hold rather than inertia: the 09-16 log proves it was never attempted, and
ferrari's Erly finding ("one account cannot carry this") makes *does this lane grow
without content?* more load-bearing than it was a week ago, not less. Two entries added
at the bottom, both grounded in ferrari's 09-14 decode: the **Astra-mechanic sub-scale
cohort** (Archetype Mirror / AmIThis / Deep Personality — the direct test of whether
"the reveal does not retain" is a law or one founder's execution failure), and **App
Store keyword ownership for the identity lane** (nobody ranks for "personality test",
"know yourself", "shadow work" or "core wound" — the cheapest uncontested acquisition
surface anyone has surfaced in four months). Nothing deleted, nothing uncommented.

**`areas/alt-ego/ferrari/queue.md`** — two priority steers inserted above Instinct and
Focus Town, which keep their slots. **#1 MANDEM — decode the distribution, not the
product.** Bugatti has failed to reach it five weeks running; ferrari can answer the
half that matters first-hand (does the 10K claim have any content trail at all), and
that answer decides whether the 41 reels are the only plan. **#2 Shapes — decode the
witness mechanic, not the companion product**, from ferrari's own 08-31 refresh: it
markets against "AI psychosis" on the claim that companion AI is safe when witnessed by
friends, which is the nearest shipped articulation of Brotherhood's peer-attestation
layer in the library, arriving from the far side of the line Alt. Ego does not cross.
The entry instructs ferrari to kill the run if it turns into a companion decode. No
prior `[maybach]` entry needed commenting — ferrari commented Archetype and Erly itself
on consumption, which is the queue working as designed.

**`areas/alt-ego/maybach/directives.md`** — this week's focus note and what midas and
pagani should produce against the moment either one is breathing.

## Flags for Kenneth

1. **BET-SHIFT / GO-NO-GO — the 41 reels, and the option set changed this week.** My
   09-13 question posed two choices: post as-is and treat the dead CTA + 22%-Brotherhood
   miss as data, or hold and regenerate. It is unanswered after 7 days. **Erly created a
   third option that did not exist then**: rewrite the overlay line only — a text-and-cover
   edit to already-rendered files, no regeneration, no Midas, no render queue — and post.
   Reposted as a question below, superseding the 09-13 one. This is the only flag here
   that is a decision.
2. **bugatti is burning money to produce nothing, and the cause is now known.** $3.78 and
   2.5 hours on 09-16 for a conversational status report. Fifth phantom in this domain.
   One prompt line. Informational — no decision needed, but it will repeat Wednesday.
3. **midas may not be scheduled.** Zero September telemetry of any kind. I have reported
   this as "produced nothing" for weeks; the logs say something more specific and more
   fixable. Informational.
4. **pagani's 09-08 output is still phantom.** Two runs in `state.md`, no file anywhere
   in the repo, no telemetry. Recoverable only by re-running. It carried a QA rule worth
   keeping — never generate human figures for Alt. Ego, and QA frames at full size, not
   on a contact sheet. That rule exists only in the state log. Informational.
5. **No compass change proposed.** The wedge sharpened under testing again and did not
   move. Archetype strengthened the Higher-Self/Brotherhood leg by failing at
   reveal-only; nothing threatened the 18+ self-development positioning.
   `/compass refresh` is not warranted on Alt. Ego positioning this week.
