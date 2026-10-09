# Routed to PRISM: per-episode tracked link for founder-led reels

**Kenneth said:** "yes continue" — approving JARVIS's offer to route the tracked-link build ask to PRISM (2026-10-08).

## The ask
Build a per-episode attribution link for Kenneth's founder-led reels, of the form `https://www.alt-ego.org/?via=kenneth-ep<N>` (or equivalent), so we can measure **intake starts per 1,000 views** per episode.

## Context
- Ferrari's founder-led script bank is done: `os/altego/brand-books-lab/` (20 scripts, `scripts/INDEX.md`, `SERIES.md`). Every script's CTA assumes a tracked link.
- Ferrari flagged: no `?via=` link is verified today, so per-episode intake can't be measured. It should land **before episode 1** (week 1 opens with script 06).

## What's needed
1. `?via=` (or chosen param) captured on landing and persisted through intake start/complete.
2. A way to read counts per `via` value (dashboard row or a query Kenneth can run).
3. Verified end to end on the live site: hit the link, start intake, see it counted.

## Known / unknown
- Known: site is alt-ego.org; backend is Neon (not Supabase) per memory.
- Unknown: whether any UTM/referrer capture already exists in intake. Check before building.
- Live deploy may need Manual Deploy (memory: Alt. Ego brand v1).

Nothing external is sent by this. Any auth/data surface touched goes to ultron per the usual gate.
