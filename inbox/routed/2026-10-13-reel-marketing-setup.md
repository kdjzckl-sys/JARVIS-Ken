# Routed brief: a new reel-production marketing setup, driven by the learning layer

Routed by JARVIS on Kenneth's instruction, 2026-10-13 (~14:30 ET). Seat: ANVIL (forge), dispatched in-session.

## Kenneth's words

> "i want you build the marketing agents etc and every other agent that is similar to them to build a brand new marketing setup for reel production etc, use data learning layer for this"

## What the seat should do

Design and build one reel-production setup that serves both brands (Alt. Ego and Auctus). Every stage is owned by the existing marketing agents and their siblings: ferrari, midas, pagani (Alt. Ego); aston (Auctus); spotter and bugatti (market evidence); stark and ultron (code and gate). The setup is driven by the agent learning layer (`bin/loops/LEARNING-SPEC.md`: [GT] > [MKT] > judge-taste; `curate.ps1` is the only ledger writer).

The loop to build, end to end:

1. **Evidence.** The OS labs feed [MKT] lessons into the marketing agents' ledgers through `reflect-mkt.ps1`, then `curate.ps1 -FromMkt`. The labs:
   - `os/altego/startup-reels-lab/` (222 posts)
   - `os/auctus/reels-lab/` (aston is building it now)
   - ferrari's saved-reels breakdown (`JARVIS/wiki/raw/agents/ferrari/2026-10-13-saved-reels-breakdown.md`, in progress)
   Rules that conflict with Kenneth's stated content defaults stay HELD in `bin/loops/mkt/mkt-bridge.json`.
2. **Concept → spec.** Each brand's concept agent drafts from its ledger plus the v2 templates (`os/altego/content/2026-10-13-reel-templates-v2.md`, `os/auctus/content/2026-10-13-reel-templates-v2.md`, both landing today). The spec contract is `.claude/commands/reel.md` step 2.
3. **Render.** One renderer only: `bin/reels/rerender-nightly.ps1` (global mutex, Remotion in `jarvis-reels/`).
4. **Gates.** Readability (`bin/reels/audit.py`), motion (`motion-audit.py`), brand (`brand-audit.py`), and sourcing/no-fabrication (the eval-gate `sourcing` criterion). Every gate is judged on its exit code, never on empty output.
5. **Publish packet.** Kenneth's human step should take under a minute: mp4, baked cover, caption, first comment, and a UNIQUE CTA keyword per reel, delivered where he'll see it on his phone. Never auto-post. LinkedIn and IG stay manual by hard rule.
6. **Capture → outcome → lessons.** `/posted` writes the ground-truth row. The [GT] adapters (`bin/loops/mkt/gt-adapt.py`) resolve the outcome. Reflect, curate, and the next concept reads it.

## Known facts the build must respect

- 209+ reels produced, 0 approved, 0 posted. The renderer is not the constraint (`areas/learning/video-craft/`); authorship and posting are. Volume must not go up. Cap production at what can be posted: Alt. Ego's content default is 3 reels/day.
- The attribution break is still open: 132/168 Auctus reels share the CTA keyword `workflow`.
- Fabricated figures are still live on 157 Auctus reels, and `goals/auctus-content.md` regenerates them daily. Only sourced numbers ship.
- Alt. Ego reels are Kenneth-built; agents support (feedback memory). Content defaults: dark and cinematic, faceless except the founder lane on his personal IG.
- The box is short on disk (~1.4 GB free) and memory. Run at most one render at a time and reap process trees by command line.

## Unknown

- Whether the two v2 template files and the saved-reels breakdown will have landed when the build reaches step 2. Build so the pipeline reads them when present.
- Which phone surface Kenneth actually checks for the publish packet (the cockpit `/reels` pane over Tailscale is the existing candidate).
