# Goal: Keep the learning playground loaded — decks + skill trees for every track
owner: ford
verify: vision
gate: checklist
status: active
review: weekly
current_track: finance-fundamentals

The overnight loop PREPS the playground so Kenneth can learn fast the next day; the
fast part (retrieval, drilling) happens when he runs `/playground` or opens `/learn`.
The loop does NOT write passive pages — that's the slow thing. It builds the material
that makes the daytime session instant and personalized to his gaps.

This is **subject-agnostic**. Any track is fair game — finance, math, CS, a language,
philosophy, psychology, business — not just finance. The registry of tracks lives in
`areas/learning/playground/tracks.json`; `current_track` (above) is the one the loop
preps next and the one `/learn` opens to by default.

Each night, for `current_track`, the loop: extends the spaced-rep deck
(`areas/learning/playground/deck.jsonl`, every card tagged with its `skill`), builds a
drill for every open weak spot (`weak-spots.md`), and keeps the track's skill tree
current in `tracks.json`. **Mastery is Kenneth's** — the loop cannot learn it for him;
it loads the gym, he lifts.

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
2. Seed ≥ 12 cards across the early sub-skills (foundations first), each with `track`,
   `skill`, and ties to Kenneth's real work where it fits.
3. Flip the track's `status` to `"active"`.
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
- [ ] No `seeding` track left unbuilt in tracks.json
- [ ] Deck holds >= 30 cards for this track, each tagged with its `skill`
- [ ] Every open weak spot in weak-spots.md has a drill card in the deck
- [ ] The hardest sub-skill has extra drills (that's where the reps should land)
- [ ] Each card ties back to Kenneth's real work so it sticks (markets / Auctus / Alt. Ego)
