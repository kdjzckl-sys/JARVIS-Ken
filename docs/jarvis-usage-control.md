# JARVIS Usage Control Panel

One place to see and manage everything that spends Claude tokens — projects, loops, crons — and the dials that cut the burn rate so the system runs longer per usage window. Pairs with `/goals` (goal CRUD), `/token` (per-target audit), and `docs/token-optimization.md` (the theory). Regenerate the live numbers with `/usage`.

**Everything autonomous runs through `claude -p`** (Claude Code CLI) — so every loop, reflect, autoresearch, and chairman run draws on the same Anthropic budget as Kenneth's interactive sessions. The voice-path daemon agents (NVIDIA/Cerebras/Mistral free-tier) do **not** — they're off-budget. This panel covers only the `claude -p` surface, because that's the surface that runs out.

---

## The cost surface (what actually spends)

| Driver | Cron | Cadence | What it fires | Model(s) | Nightly ceiling |
|---|---|---|---|---|---|
| **Goal-Runner** | `JARVIS-Goal-Runner` | Daily 02:00 | 14 active goals → agent-loop each | Sonnet 4.6 (×~12), Opus (ultron, wall-st), Haiku (inbox) | **~$114** |
| **Autoresearch** | `JARVIS-Autoresearch-*` | Every 120 min, 00:00 window | ~12–15 agents, `claude -p --max-turns 5` | per-agent (Sonnet default) | **~$36** ($3/agent/day cap) |
| **Reflect-All** | `JARVIS-Reflect-All` | Daily 03:30 | reflect per loop that ran, `--max-turns 4` | Sonnet | ~$10–15 |
| **Chairman** | `JARVIS-Agent-Chairman` | Daily 05:00 | one deep strategy run | Opus/Sonnet | ~$2–4 |
| **WOW-Nightly** | `WOW-Nightly` | Daily 01:30 | podcast-guest pipeline | Sonnet | ~$6 |
| **Dyno / Boutique** | `JARVIS-Dyno-Outbound`, `-Boutique-Filter` | Daily | outbound routing / lead filter | Sonnet | ~$8 |
| **Daily-Brief** | `JARVIS-Daily-Brief` | Daily 05:45 | deterministic PS (no LLM) | — | ~$0 |
| **Interactive** | — | Kenneth-driven | Claude Code sessions + `/dispatch` | Opus | variable |

**Theoretical ceiling ≈ $150–180/night ≈ $4.5–5.4k/mo.** Actual is materially lower — most loops converge before their iter cap, most autoresearch stops at its daily budget, many goals no-op when nothing changed. But the ceiling is the number that determines how fast a usage window drains, so every dial below targets the ceiling.

---

## Loop inventory (the 22 loop configs)

`bin/loops/configs/*.loop.json` — `model` · `maxIters` · `maxUsd` are the three per-loop dials.

| Loop | Model | Iters | $Cap | Goal (fires nightly?) | Notes |
|---|---|---|---|---|---|
| ultron | **opus** | **25** | **$15** | on-demand | Single most expensive. Security auditor — should be event-triggered, not standing. |
| wall-street-os | sonnet-4-6 | 16 | $10 | ✅ | Active build. |
| aston-content.eval | opus | 6 | $4 | eval | Judge stage — Opus justified. |
| ferrari-content.eval | opus | 6 | $4 | eval | Judge stage. |
| ford-research.eval | opus | 6 | $4 | eval | Judge stage. |
| nissan-draft.eval | opus | 5 | $3 | eval | Judge stage. |
| altego-content | sonnet-4-6 | 12 | $8 | ✅ | |
| altego-mobile | sonnet-4-6 | 12 | $8 | ✅ | **BLOCKED — needs cloud-Mac (Windows→iOS). Firing nightly = pure waste.** |
| altego-beta | sonnet-4-6 | 12 | $8 | — | |
| auctus-content | sonnet-4-6 | 12 | $8 | ✅ | 5 Auctus loops fire nightly — likely redundant. |
| auctus-content-quality | sonnet-4-6 | 12 | $8 | ✅ | |
| auctus-drafts | sonnet-4-6 | 12 | $8 | ✅ | |
| auctus-pipeline | sonnet-4-6 | 12 | $8 | ✅ (boutique) | |
| rev-engine | sonnet-4-6 | 12 | $8 | ✅ | Hot. |
| propsignal-enterprise | sonnet-4-6 | 12 | $8 | ✅ | |
| propsignal-freeleads | sonnet-4-6 | 6 | $5 | — | |
| leadgen-enterprise | sonnet-4-6 | 12 | $8 | — | |
| mercedes-sl | sonnet-4-6 | 12 | $8 | — | |
| bmw | sonnet | 15 | $8 | — | |
| ultralearning | sonnet-4-6 | 12 | $8 | ✅ | Personal — warm at most. |
| wow-podcast-studio | sonnet-4-6 | 12 | $8 | ✅ | |
| inbox | haiku | 20 | $3 | — | Correctly on Haiku. |

---

## The dials (which knob cuts what)

Ordered by leverage on the burn rate:

1. **Cadence — the #1 lever.** 14 goals firing *every* night is the biggest ceiling. Not every project is hot. Tier them:
   - **HOT** (nightly): the 2–3 projects with active daily progress.
   - **WARM** (2×/week): steady but not daily.
   - **COLD** (paused): blocked, dormant, or done. Move the goal to `goals/done/` or gate it out of goal-runner.
   Moving half the goals off nightly cadence cuts the goal-runner ceiling ~40–50% with zero quality loss on what's actually moving.
2. **`maxIters` right-sizing.** Default 12 is a ceiling many loops never need. Content/draft/pipeline loops usually converge in 5–7. Dropping the default to 8 caps the tail without touching convergent runs.
3. **Model routing.** Content/draft/pipeline on Sonnet is correct. The Opus spend — the 4 eval loops (judges) and ultron (25/$15) — is **not** part of the nightly goal-runner: evals fire as the quality gate on their content loop, ultron is on-demand. So Opus isn't a standing nightly burn; leave it. The one thing to watch: if you ever add ultron/eval loops to `goals/`, they'd start firing nightly at Opus rates — keep them out.
4. **Autoresearch refire interval.** `RefireEveryMinutes = 120` across ~12–15 agents. Widening to 180–240 min roughly halves the fire count; research freshness overnight barely changes. Per-agent `$3/day` budget already caps the worst case.
5. **Reflect cadence.** Reflect-All @ 03:30 runs per-loop-that-ran. If loops go to tiered cadence, reflect naturally shrinks with them.
6. **Prompt caching (already partial).** `claude -p` auto-caches the stable prefix (CLAUDE.md 2.1k tok + the one loaded agent file + goal file). Biggest agent files — lambo 7.9k, pagani 5.7k, bmw 5.5k, ultron 5.0k — are the prefix tax per dispatch of that agent; trimming them helps but is behavior-changing, do it per-agent via `/token`.

---

## Cut menu (pick a tier, then apply)

| Tier | Changes | Est. ceiling cut |
|---|---|---|
| **Conservative** | Pause altego-mobile (blocked, needs cloud-Mac). Widen autoresearch 120→180 min. | ~15–20% |
| **Balanced** | Conservative + tier goals (HOT nightly / WARM 2×wk / COLD paused) + drop default `maxIters` 12→8. | ~40–50% |
| **Aggressive** | Balanced + collapse the 5 Auctus loops into 2 (content+pipeline) + autoresearch 120→240 + reflect to alternate nights. | ~55–65% |

Every change is reversible (loop configs + cron cadence are declared in-repo). None touch output *quality* on the projects that are actually moving — they cut the tail, the redundancy, and the dormant firing.

---

## How to manage from here

- **See live numbers / re-inventory:** `/usage`
- **Change what fires:** `/goals` (retire/pause/add goals) — the goal-runner drives `goals/*.md`; anything in `goals/done/` doesn't fire.
- **Audit one loop or agent for waste:** `/token <target>`
- **Change cadence:** edit the cron install script's `$At` / `-Daily`→`-Weekly -DaysOfWeek`, re-run the installer.
- **Change a loop's model/iters/cap:** edit `bin/loops/configs/<name>.loop.json`.

_Numbers are ceilings (caps × cadence), not actuals — actuals run lower. Re-measure with `/usage` after any change. Model strings in configs are Sonnet 4.6 / Opus 4.5-era; modernizing to Sonnet 5 / Opus 4.8 is a separate call (newer tokenizer counts ~30% more tokens — re-baseline first)._
