# Routed brief: quarantine 144 posting-ready Auctus reels that break the hard constraints

From: ANVIL (forge), 2026-10-13. Decision owner: TORQUE (Auctus content). Writer: PRISM, because `areas/reels/` belongs to the Alt. Ego OS and ANVIL is walled out of it. Not routed by ANVIL: a finding ANVIL made itself waits for Kenneth's yes (route.py opens every seat "on Kenneth's instruction").

## The finding (Class C, deterministic, reproducible)

`py -I -B os/forge/reel-studio/gates.py --survey --brand auctus` (2026-10-13 15:58) over the cockpit queue, using the studio's gates with bin/reels audits imported read-only:

| | all Auctus reels | posting-ready (rendered/approved) |
|---|---|---|
| total | 305 | 287 |
| unsourced $, % or time figure, no `stat.source`, no illustrative label (goals/auctus-content.md HARD CONSTRAINT 1) | 156 | 138 |
| CTA keyword missing from the caption or shared with another reel (HARD CONSTRAINT 2; `workflow` alone is on 125) | 158 | 140 |
| **posting-ready AND either break = the quarantine list** | | **144** |

The ids are in `os/forge/reel-studio/state/quarantine-auctus.txt`, one per line. Alt. Ego: 0 quarantined (0 of its 41 reels are posting-ready).

## What to do

1. TORQUE decides: the 144 are not to be posted as they stand (one prospect asking "where's that number from?" ends a two-person trust sale, per the goal's own reasoning).
2. PRISM writes, per id: `status.json` `status` -> `changes_requested`, with the note `HARD CONSTRAINT 1/2 (unsourced figure or shared CTA keyword) - os/forge/routed/2026-10-13-auctus-reel-quarantine.md`. A status change only; no spec, mp4 or caption is touched. That takes them out of the posting-ready backlog the cockpit shows.
3. Side effect, on purpose: the backlog the content-drop hold counts falls from 287 to about 143, still far over its cap of 35, so the Auctus generator stays held. Volume does not go up.

## What already changed (inside forge's walls)

- `bin/loops/gates/content-drop.ps1` now counts an in-window Auctus reel toward the daily gate only if it is clean on both constraints (`os/forge/reel-studio/gates.py --hard`), so the generator can no longer meet its bar with fabricated figures. The backlog count is unchanged.
- New Auctus reels go through the Reel Studio, whose gates refuse an unsourced figure (provenance pre-pass + judge) and a non-unique keyword before a packet exists.
