# Routed to PRISM: Alt. Ego three-lane daily cadence + unflinching register

**From:** JARVIS, 2026-10-08, on Kenneth's instruction.

**Kenneth's words:** "for Alt. ego I want to do 1 b2c/d2c reel, 1 meme reel, 1 founder-led reel each day run statistics on this, yes switch to unflinching"

## What's already done (JARVIS)

- **Decision:** `decisions/2026-10-08-altego-unflinching-and-three-lane-daily.md`. Kill check 2026-10-25, with a mechanical kill condition.
- **Measurement:** `os/altego/cadence/daily.py` and its README. It plans the slot rotation, registers each hand-posted reel with its own `?via=altdotego-ep<N>` tag, records fixed-age snapshots (24h, 72h, 7d), and reads out per-lane stats. The readout pairs same-day reels, gives a bootstrap P(direction) and runs a Friedman test, using the lab's own n≥5 and P≥0.90 bars. The 72h numbers land on the reel's row in `areas/content/altego/performance.jsonl`, so `startup-reels-lab/analyze.py` scores our own posts once there are 20. Tested on a synthetic 14-day run in scratch only; the real store is untouched.
- **Relays:**
  - `areas/alt-ego/state.md`: register DECIDED, and the faceless confirmation superseded for the founder lane.
  - `areas/alt-ego/maybach/directives.md`: register CONFIRMED.
  - Kenneth's content-defaults memory: updated.

## What PRISM should do

1. **Map inventory to lanes.**
   - POST-PACK v1 holds about 10 memes, about 2 D2C reels (launch-interactive, receipts), 1 L3 film (chasing-greatness) and 0 founder reels.
   - At one per lane per day, D2C runs out on day 3 and memes around day 10.
   - Write the lane-tagged posting order for the first 14 days and the production plan for 7 per lane per week from week 2.
2. **Define the D2C lane** in STRATEGY terms: what it shows, its CTA, and its length. Note that H06 ("product UI lags", 1.07x vs 2.51x, P=0.82, open) leans against UI-heavy reels, and H06 also forbids UI on the cover. D2C is therefore the lane the external data is most skeptical of, which is the reason to measure it rather than skip it.
3. **Founder lane:** daily scripts for Kenneth to film, rotating STRATEGY v2's four episode types (my own test / what N people got / build log / one archetype). 30–60s, numbers on camera real or absent. Kenneth films every day, so keep each one shootable in about 15 minutes.
4. **Rewrite the remaining captions in the unflinching register.** "chasing greatness. your own." is the obvious holdout.
5. **Surface blockers to Kenneth; don't work around them.**
   - The web deploy (`integ/gtm-2026-10-08`: FF plus Render Manual Deploy) has to go first, or `?via=` counts 0.
   - @altdotego has to switch to a Professional account, or there are no insights to record.
   - `Downloads/altego-post-pack/` does not exist; POST-PACK.md points at it.

## Known / unknown

- **Known:** all three lanes post on @altdotego by default, so account size doesn't mix into the lane comparison. Kenneth posts every reel by hand. No agent posts or schedules.
- **Unknown:** whether Kenneth wants the founder lane on his personal account instead. The tool supports `--account kenneth`, but that breaks the one-account comparison. Ask; don't assume.
