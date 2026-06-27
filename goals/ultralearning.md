# Goal: Keep the learning playground loaded — drills + deck for the current track
owner: ford
verify: vision
gate: checklist
status: active
review: weekly
current_track: finance-fundamentals

The overnight loop PREPS the playground so Kenneth can learn fast the next day; the
fast part (retrieval, drilling) happens when he runs `/playground`. The loop does NOT
write passive pages — that's the slow thing. It builds the material that makes the
daytime session instant and personalized to his gaps.

Each night, for `current_track`, the loop: extends the spaced-rep deck
(`areas/learning/playground/deck.jsonl`), builds a drill for every open weak spot
(`weak-spots.md`), and keeps a skill map current. **Mastery is Kenneth's** — the loop
cannot learn it for him; it loads the gym, he lifts.

Reorder `current_track` + the queue freely — this is the "change my goals" surface.

## Queue (current_track first; reorder freely)
1. finance-fundamentals  (markets, instruments, valuation — feeds S&T + Kenny)
2. math-foundations      (calc, linear algebra, probability)
3. cs-foundations        (vision co-owns: data structures, systems, then security)
4. physics-core
5. one language in parallel (Hindi / Arabic / French / Tamil / Malayalam / Gujarati /
   Chinese) — loop builds a vocab + production drill deck; the daily reps are Kenneth's
6. interests: philosophy / psychology / business (marketing, sales, ops)

## Prep checklist (current track — re-seed when current_track changes)
- [x] Skill map for the track exists (what to learn, dependency order, hardest sub-skill)
- [ ] Deck holds >= 30 cards for this track in areas/learning/playground/deck.jsonl
- [ ] Every open weak spot in weak-spots.md has a drill card in the deck
- [ ] The hardest sub-skill has extra drills (that's where the reps should land)
- [ ] Each card ties back to Kenneth's real work so it sticks (markets / Auctus / Alt. Ego)
