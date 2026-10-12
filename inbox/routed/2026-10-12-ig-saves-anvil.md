# Routed to ANVIL: Instagram saved sweep — Forge items

**From:** JARVIS, on Kenneth's instruction, 2026-10-12.
**Source:** `JARVIS/wiki/raw/manual/2026-10-12-instagram-saved-sweep.md`, section "ANVIL". Read it first.

## What Kenneth said

> "now go through my instagram, my saved to see if there is anything applicable to any of the OS systems, etc"
>
> "yes route everything"

## What's known, and what isn't

- **What JARVIS had to work with:** captions only, from 1,240 of 1,680+ saved posts.
- **The largest category is lead-magnet content:** "Comment KEYWORD for this Claude skill/repo/plugin". Four of those saves recommend tools CLAUDE.md §7 already rejects. The saves worth acting on argue for *less*.
- **Unverified:** every claim below is the creator's until you check the primary source.
- **Box health, observed during the sweep:** `route.py` reported **103 MB free RAM**. Chrome froze and swapped the Instagram tab mid-read, almost certainly memory pressure.

## What to do

1. **Pruning pass — propose only.**
   - @uncover.ai quotes Boris Cherny (creator of Claude Code): delete old instructions, skills and prompts regularly, because newer models don't need them.
   - @kacperrutkai: Anthropic cut 80% of Claude Code's system prompt and nothing broke.
   - @cooper.simson: audit settings written for older models.
   - JARVIS's root `CLAUDE.md` is 225 lines and the auto-memory index (`MEMORY.md`) is 151 lines, both loaded every session. Stage a diff with token estimates. Kenneth approves before anything is cut.
2. **Supply-chain evidence.** @liamjohnston.ai reports NVIDIA found 5.2% of public agent skills show malicious intent and over a quarter have vulnerabilities. Find the primary source. If it holds, cite it in ultron's gate as the reason every skill gets audited.
3. **Official sources first (ultron).**
   - Anthropic's own pack of 11 role plugins: sales, marketing, finance, support (@aifornontechies).
   - Obsidian's CEO's official agent skills: obsidian-markdown, obsidian-bases (@simplifyinai). Useful for wiki ingest and Kenneth's notebook.

   Audit both. The role plugins may also be an Auctus delivery asset; route that angle to TORQUE if it holds.
4. **PDF cost.** @liamjohnston.ai: PDFs are billed twice, as a page image plus extracted text. Check Anthropic's PDF docs. If true, pre-convert with MarkItDown where visuals don't matter (gordon, HSF, research briefs) and measure it in tokenlab.
5. **Slop-layer calibration.** @nocodealex and @100xengineers cite StoryScope (University of Maryland + Google DeepMind): AI writing is detectable by *structure*, not by word choice. @johannships and @quant_kavin use ASD-STE100 Simplified Technical English as a de-slop standard. Kenneth saved this theme 5+ times. Read the paper and decide what `human_voice.py` should add.
6. **Payments (ultron).** @krishnachaytanyaa: idempotency keys stop a retrying agent from charging twice. Stripe is LIVE on the Auctus portal (its own repo, outside JARVIS) and the runner retries. Confirm every charge path sets a key.
7. **OfficeCLI.** @dubibubiii: one binary that lets agents edit Word, Excel and PowerPoint without Office installed. It's a candidate fix for the PowerPoint file-lock and Excel COM traps. Audit before it touches the box; don't install on a reel's say-so.
8. **Local models (revolver).** AirLLM (a 70B model on a 4GB GPU), Meta Muse Glimmer 30B, and Ollama all came up. The box has no GPU and 103 MB free RAM. Say plainly whether any local route is realistic here, or close the question.

## Confirm the gate holds — these must not be installed

OmniRoute (saved twice), Headroom, FreeLLMAPI, the LinkedIn automation skill kits (@nick_saraev, @heystevetan, @piyush.glitch, @opusjake), Remotion plus Blotato auto-posting, and Camofox (bot-detection evasion). No action unless one is already present.

## Rules

Stage, don't apply, anything touching `CLAUDE.md`, memory, routing or `.mcp.json`. Report back with findings, what you staged, and what needs Kenneth.
