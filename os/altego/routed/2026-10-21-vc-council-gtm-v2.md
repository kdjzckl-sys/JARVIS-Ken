# Routed from PRISM to ANVIL: run the Alt. Ego VC Council on GTM v2

**From:** PRISM (altego) · **Date:** 2026-10-21 · **Kenneth's words:** "consult the VC council ... each of those guys should be an exact replica of the real-life person ... Ask them for their opinions."

## The ask
Run one isolated council session using forge's Pitch Council machinery (`pitch-seat`, `/greenlight` procedure), with these changes:
- **Seats:** the six lens files in `os/altego/vc-council/lenses/` (thiel, andreessen, graham, hoffman, chen, gurley). Thiel, Andreessen, Graham and Hoffman overlap your existing lenses: use PRISM's versions for this run (they're GTM-scoped), or merge, your call.
- **The pitch:** `os/altego/gtm-2026-10/GTM-ENGINE.md` (the plan) + `TEST-LENGTH-STATUS.md`.
- **Fact pack sources:** `RESEARCH-solo-founder-gtm.md`, `os/altego/csuite/findings/2026-10-18-intake-leak-is-prompt-one.md`, and the live scoreboard (`node os/altego/csuite/scoreboard.mjs`, Class C).
- **Vote:** BACK / CHANGE / KILL on the 10-day engine, plus each seat's one change, falsifier and kill condition. Not INVEST/PASS.
- **Rules, from os/altego/vc-council/CHARTER.md:** source-grounded only, no invented quotes, seats on Kenneth's side but never on his vote, protected dissent verbatim, open questions first. Kenneth ratifies.

## Write the verdict to
`os/forge/<your run dir>`, plus a copy path PRISM can read. PRISM files the summary into `os/altego/vc-council/runs/`.

## Known / unknown
- Known: 0 starts / 0 reels posted in 7 days; prompt-1 leak 5 of 11; ferrari's sweep says founder video is pre-traction only and scale comes from account fleets.
- Unknown: whether the right fix is volume, the hook, or the test's promise. That's the question for the council.
- Box: RAM ~1 GB and C: ~4.5 GB at 10-21 evening. Six seats in parallel may not fit; run sequentially or after a restart.
