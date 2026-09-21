# Goal: Keep the learning playground loaded — decks + skill trees for every track
owner: ford
verify: vision
gate: checklist
status: active
review: weekly
current_track: finance-fundamentals

**Teach first, then test.** Kenneth is at or near zero on most of these subjects — you
cannot drill someone on what they were never taught. So for every skill the loop writes
a **lesson** (`lessons/<track>/<skill>.md`) that teaches it from first principles BEFORE
seeding any drill cards. The `/learn` HUD opens the lesson when he taps a node; drilling
is the review-after-teaching step, not the front door. Hard grading still applies — but
only on material the lesson has actually taught.

The overnight loop PREPS the playground so Kenneth can learn the next day: it writes the
lessons, then seeds gentle review cards for what each lesson taught. It builds the
material that makes the daytime session instant and personalized to his gaps.

This is **subject-agnostic**. Any track is fair game — finance, math, CS, a language,
philosophy, psychology, business — not just finance. The registry of tracks lives in
`areas/learning/playground/tracks.json`; `current_track` (above) is the one the loop
preps next and the one `/learn` opens to by default.

Each night, for `current_track`, the loop, in this order: (1) writes a lesson
`lessons/<track>/<skill>.md` for every skill that lacks one (teach-first); (2) extends
the spaced-rep deck (`areas/learning/playground/deck.jsonl`, every card tagged with its
`skill`) with gentle review cards drawn from those lessons — start at recognition for a
new skill, escalate to recall/production as he gains ground; (3) builds a drill for every
open weak spot (`weak-spots.md`); (4) keeps the skill tree current in `tracks.json`.
**Mastery is Kenneth's** — the loop cannot learn it for him; it loads the gym, he lifts.

Reorder `current_track` + the queue freely — this is the "change my goals" surface. The
`/learn` HUD writes `current_track` too: switching tracks there points tonight's prep at
whatever he's looking at, and "+ new" there appends a `seeding` track here for the loop.

## Seeding new tracks (highest priority each run)
Before extending the current track, check `tracks.json` for any track with
`"status": "seeding"` (Kenneth requested it from the HUD). For each one — treat it as a
fresh metalearn:
1. Build its skill map: 5–8 sub-skills in **dependency order**, each with `prereqs` (keys
   of earlier skills) and `hardest: true` on the one that filters. Write the human copy
   to `skill-map-<track>.md` and the structured copy into that track's `skills` array.
2. **Write the lesson for each early sub-skill** to `lessons/<track>/<skill>.md` —
   first-principles, plain language, one worked example, why it matters to Kenneth, and a
   "you now know" recap. Assume near-zero prior knowledge. This is the teach-first step.
3. Seed ≥ 12 gentle review cards across the early sub-skills (foundations first), each
   with `track`, `skill`, drawn from what its lesson taught.
4. Flip the track's `status` to `"active"`.
A seeding track blocks nothing else — finish it, then continue with `current_track`.

## Queue (current_track first; reorder freely)
1. finance-fundamentals  (markets, instruments, valuation — feeds S&T + Kenny)
2. math-foundations      (calc, linear algebra, probability)
3. cs-foundations        (vision co-owns: data structures, systems, then security)
4. physics-core
5. one language in parallel (Hindi / Arabic / French / Tamil / Malayalam / Gujarati /
   Chinese) — loop builds a vocab + production drill deck; the daily reps are Kenneth's
6. interests: philosophy / psychology / business (marketing, sales, ops)

## Prep checklist (current track — re-seed when current_track changes)
- [x] Skill map for the track exists in tracks.json (sub-skills, dependency order, hardest)
- [x] No `seeding` track left unbuilt in tracks.json
- [x] Every sub-skill has a taught lesson in lessons/<track>/<skill>.md (teach-first)
  <!-- completed 2026-06-30: tvm ✓ microstructure ✓ fixed-income ✓ equities ✓ derivatives ✓ fx ✓ risk ✓ credit ✓ -->
- [x] Deck holds >= 30 cards for this track, each tagged with its `skill`, drawn from lessons
  <!-- completed 2026-06-30: 35 finance-fundamentals cards across all 8 skills (tvm, microstructure, fixed-income, equities, derivatives, fx, risk, credit) -->
- [x] Every open weak spot in weak-spots.md has a drill card in the deck
  <!-- completed 2026-06-30: 4 weak spots logged from deck misses (fixed-income: duration/convexity, equities: WACC/TV); each already covered by a card in the deck -->

- [x] The hardest sub-skill has extra drills (that's where the reps should land)
  <!-- completed 2026-06-30: derivatives (hardest:true) now has 14 cards vs ~4 avg for other finance-fundamentals skills; 8 new cards (fin-der-07→14) cover put payoffs, moneyness, intrinsic+time value, vega/vol trading, Black-Scholes inputs, vol smile/skew, IRS mechanics, delta-hedging calculation + gamma re-hedge -->
- [x] Each card ties back to Kenneth's real work so it sticks (markets / Auctus / Alt. Ego)
  <!-- completed 2026-06-30: added real-work hooks to 36 of 43 finance-fundamentals cards (the other 7 already had desk/trading/S&T context embedded); every card now references S&T career, Acquisition Network internship, Auctus client scenarios, or Alt. Ego business math -->
