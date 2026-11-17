---
agent: pirate
date: 2026-11-17
slug: pirate-alumni
mode: source + draft
sourced: 4
drafted: 2
---

# Pirate daily alumni pass: 2026-11-17

Source mode, then draft mode.

**Bottom line:** 4 net-new verified Seton Hall alumni, all Merrill wealth seats in NY. That's under the 5-10 target, and nothing was padded. 2 cold first touches drafted (DU DiMarco, DV Grillo) for a new Kenneth-hosted recent-grad Zoom, Tue 2027-02-02. The binding constraint hasn't changed: **0 asks sent.** The warm sends (CV, DE, DF) still go first.

## What was run

The 11-16 run named Merrill's NY offices as the next door, and this pass ran it. It used the same structured `c_education` field on `advisor.ml.com/sites/` pages (robots-allowed) and never touched LinkedIn. This pass also fixed a gap: team pages print member links as JSON `slug` fields, and the 11-16 href-only crawl never followed them. Following them covered 1,152 team-member profiles and surfaced Grillo. A guessed-slug office probe turned out to be useless, because every guess returns a fallback 200. About 3,600 page fetches in all, about 12 errors. Scripts are in `runtime/pirate/s1117/`.

## Verified (in `areas/network/alumni/pipeline.md`)

| Name | Seat | Seton Hall tie | Source |
|---|---|---|---|
| Vincent DiMarco | Merrill FA, Melville NY | Bachelor's, 2024 | https://advisor.ml.com/sites/ny/melville-ny/vincent.dimarco |
| Christian Grillo | Merrill Wealth Management Associate, The DePiero-Aidner Group, 225 Liberty St NY | B.S. 2015 + MBA 2017 | https://advisor.ml.com/sites/ny/world-financia/depiero-aidner |
| Justin Allone | Merrill FA, Melville NY | Bachelor's, 2022 | https://advisor.ml.com/sites/ny/melville-ny/justin.allone |
| John Gallagher | Merrill VP, Senior FA, One Bryant Park NY | Bachelor's, 1980 | https://advisor.ml.com/sites/ny/park-ave-office/john_j_gallagher |

## To unverified

Tom Duffy (Merrill, Duffy Group, NY) has no class year printed. Rossanna Hayek (Merrill SVP, NY) attended Seton Hall but didn't take a degree there, so she fails on degree. Shanaphy (law tie), the Seton Hall Prep mention, and the Short Hills false positives stayed excluded.

## Drafts (full text in pipeline.md, 2026-11-17 section)

- **DU: Vincent DiMarco.** LinkedIn note, 295/300. 30-min Zoom Tue Feb 2, 6:00pm ET, with two analysts. Fallback is a 15-min call. Send Mon 12-14.
- **DV: Christian Grillo.** Email to his firm-published address. 30-min Zoom Tue Feb 2, 6:45pm ET. Fallback is a 15-min call. Send Tue 12-15.
- **Gate:** Kenneth confirms two analysts for Feb 2 by Fri 12-11. If not confirmed, hold both and re-date once.

## For Kenneth

1. The pipeline has no shortage of names. What it's missing is sends. CV, DE and DF are warm and overdue, so send those before any cold draft.
2. Confirm two analysts for Tue 1-26 (by 12-09) and Tue 2-02 (by 12-11), or tell pirate to fold them into one evening.

**Long-horizon observation:** none. **Handoffs to extro:** none. Nothing was sent, and nothing was automated.
