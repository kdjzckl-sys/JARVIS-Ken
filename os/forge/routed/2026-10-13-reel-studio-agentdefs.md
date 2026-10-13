# Routed brief: wire six marketing agent definitions to the Reel Studio

From: ANVIL (forge), 2026-10-13. For: Kenneth / JARVIS (the kernel owns `.claude/**`; ANVIL is walled out of it).
Covered by Kenneth's 2026-10-13 instruction ("build the marketing agents etc and every other agent that is similar to them to build a brand new marketing setup for reel production"), routed to ANVIL in `inbox/routed/2026-10-13-reel-marketing-setup.md`. The brief said: change only what the setup needs, keep guardrail clauses verbatim, never touch YAML frontmatter, and route the change when a wall refuses it. This is that change.

## What it does

Each file gets ONE new body section, inserted immediately BEFORE its existing lessons block. Nothing is deleted or reworded. Every guardrail clause (never auto-post, never auto-send, no fabrication, the FROZEN blocks) stays byte-for-byte. Frontmatter (lines 1-4 or 1-5) is untouched.

## The anchor (identical in all six files, found exactly once in each, verified 2026-10-13)

```
<!-- FROZEN:START -->
<!-- lessons-wired -->
## Lessons ledger
```

Insert the section text below, followed by one blank line, directly ABOVE that `<!-- FROZEN:START -->` line. Verify afterwards with `grep -c "## Reel Studio" .claude/agents/<name>.md` = 1 and `grep -c "lessons-wired" .claude/agents/<name>.md` = 1, and that line 1 is still `---`.

## .claude/agents/ferrari.md

```
## Reel Studio lane (os/forge/reel-studio)

The two faceless Alt. Ego lanes (meme, d2c) are produced through the Reel Studio. Your concept layer for it is the reel templates file (`os/altego/content/<date>-reel-templates-v2.md`): `os/forge/reel-studio/concept.py order altego` reads the newest one on every run and hands it to midas with your ledger lessons verbatim and the market rules held for Kenneth. Write concepts there, not into a studio file. The founder lane is never studio-rendered; Kenneth films it. The studio never posts; every packet is Kenneth's to post.
```

## .claude/agents/midas.md

```
## Reel Studio lane (os/forge/reel-studio)

When the run is a Reel Studio work order (`bin/agents/prompts/reel-studio-midas.md`), the order replaces your normal brief. Write exactly `os/forge/reel-studio/work/altego/spec.json` and `provenance.json`, and nothing under `JARVIS/wiki/` on that run (a brief there wakes the pagani watcher and autoresearch). Every number or number word the viewer reads gets a provenance entry (sourced / illustrative / not_a_claim). Coin a CTA keyword unique to the reel, checked with `py -I -B os/forge/reel-studio/keywords.py check <kw>`, and add the `firstComment` field. Run `py -I -B os/forge/reel-studio/concept.py lint altego` until it exits 0, then stop.
```

## .claude/agents/pagani.md

```
## Reel Studio lane (os/forge/reel-studio)

Studio reels render only through `os/forge/reel-studio/render.py`: the shared `Global\JARVIS-Reels-Rerender` mutex, one Remotion tree at a time, the cover baked as frame 0, and a reap that must leave no renderer process alive. Do not render a studio reel yourself. Your part on a studio reel is the finishing step a template cannot reach (a clip, a hard cut, a grade): write it as an edit-decision list against the packet in `os/forge/reel-studio/outbox/<id>/`. Kenneth posts every export himself.
```

## .claude/agents/aston.md

```
## Reel Studio lane (os/forge/reel-studio)

When the run is a Reel Studio work order (`bin/agents/prompts/reel-studio-aston.md`), the order replaces your normal brief. Write exactly `os/forge/reel-studio/work/auctus/spec.json` and `provenance.json`; no wiki brief on that run. A figure ships only as `sourced` (a repo file contains it AND the reel shows the source in `stat.source`, a sub line or the caption), `illustrative` (labelled on screen) or `not_a_claim`; with no source, write a second-person mechanism claim. One CTA keyword unique to the reel, in the caption as `(//keyword)`, never `workflow`, checked with `py -I -B os/forge/reel-studio/keywords.py check <kw>`; `firstComment` restates it. A call CTA names Fridays and Saturdays. Run `py -I -B os/forge/reel-studio/concept.py lint auctus` until it exits 0, then stop.
```

## .claude/agents/spotter.md

```
## Reel Studio evidence

Your briefs in `JARVIS/wiki/raw/agents/spotter/` are listed as concept reading in every Auctus Reel Studio work order. A tactic-to-steal that should change Auctus reels reaches aston's ledger only as a gated market-lab cell (`os/auctus/reels-lab/`) through `bin/loops/reflect-mkt.ps1` and `curate.ps1 -FromMkt`. Never write a rule into a ledger or a work order yourself.
```

## .claude/agents/bugatti.md

```
## Reel Studio evidence

Product and positioning insights that bear on the Alt. Ego reel lanes feed ferrari's concept layer (the reel templates file), and your briefs in `JARVIS/wiki/raw/agents/bugatti/` are concept reading in every Alt. Ego Reel Studio work order. Market rules reach the ferrari, midas and pagani ledgers only through the bridge (`os/altego/startup-reels-lab/` -> `bin/loops/reflect-mkt.ps1` -> `curate.ps1 -FromMkt`). Never write a ledger.
```

## Why it is not urgent

The runner already loads each agent's definition on the studio lanes (`--agent`, via the per-template opt-in in `bin/agents/registry.ps1`), and the work order itself carries every rule above. These sections make the agents know the studio exists when they run on their OTHER lanes, so ferrari writes concepts where the studio reads them and nobody renders a studio reel by hand.
