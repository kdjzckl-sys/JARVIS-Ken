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

**Theoretical ceiling ≈ $150–180/night ≈ $4.5–5.4k/mo — but measured reality is far lower, and the shape matters more than the number.**

A dry-run of the goal-runner shows the key fact: **most nightly goals are already gate-green and no-op at ~$0.** On a representative night only ~3 of the 14 goals (all Auctus) were SHORT and actually spent; the rest were green. Goals are *self-limiting* — they cost nothing when there's nothing to do.

So the real recurring burn is the stuff that fires **unconditionally**, regardless of whether there's new work:

1. **Autoresearch** — every 120 min, all night, ~12–15 agents, whether or not there's fresh signal. Bounded only by the $3/agent/day cap. This is the **largest unconditional spend** and the highest-value cut.
2. **The 3–6 genuinely-short goals** — dominated by the **5 overlapping Auctus loops** (content, content-quality, drafts, pipeline, boutique), several churning every night.
3. **Reflect-All** on whatever ran.

**Corollary:** pausing "dormant" goals barely helps — they're already green and free. The cut targets are (1) autoresearch cadence and (2) Auctus loop redundancy, not the goal list.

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

Ordered by leverage on the *measured* burn rate (unconditional spend first):

1. **Autoresearch cadence — the #1 real lever.** It fires every 120 min all night across ~12–15 agents whether or not there's new signal — the largest unconditional spend. Two knobs: widen `RefireEveryMinutes` 120→180/240 (fewer fires/night, overnight freshness barely changes), and/or trim *which* agents autoresearch (synthesis agents like rolls/maybach/chairman don't need to research every night). Both in `bin/agents/registry.ps1`.
2. **Auctus loop redundancy.** 5 Auctus loops (content, content-quality, drafts, pipeline, boutique) — several SHORT and spending every night on overlapping work. Collapsing to 2 (a content loop + a pipeline loop) cuts the largest chunk of *actual* goal spend. Business-priority call.
3. **`maxIters` right-sizing.** Default 12 is a ceiling the SHORT loops run toward. Content/draft loops usually converge in 5–7. Dropping the default to 8 caps the tail on exactly the loops that spend.
4. **Cadence tier (WARM), now available.** `goal-runner` reads a `cadence:` frontmatter field: absent/`nightly` = every night (default); `weekly:Mon,Thu` = only those days. Use it to move steady-but-not-daily projects to 2–3×/week. *Note: this is a secondary lever — green goals are already free, so tiering only helps for goals that actually spend on the nights they'd otherwise fire.* COLD stays `status: paused`.
5. **Reflect cadence.** Reflect-All @ 03:30 runs per-loop-that-ran; shrinks automatically as the above cut what runs. Could also move to alternate nights.
6. **Opus routing — leave it.** The 4 eval loops (judges) and ultron (25/$15) are **not** in the nightly goal-runner — evals gate their content loop, ultron is on-demand. Opus is not a standing nightly burn. Just keep ultron/eval loops out of `goals/`.
7. **Prompt caching (already partial).** `claude -p` auto-caches the stable prefix (CLAUDE.md 2.1k tok + the one loaded agent file + goal file). Biggest agent files — lambo 7.9k, pagani 5.7k, bmw 5.5k, ultron 5.0k — are the prefix tax per dispatch of that agent; trim per-agent via `/token`, behavior-changing.

---

## Cut menu (pick a tier, then apply)

Targets *actual* spend (autoresearch + short goals), not the ceiling:

| Tier | Changes | Est. actual cut |
|---|---|---|
| **Conservative** | Autoresearch refire 120→180 min. Drop default loop `maxIters` 12→8. | ~20–30% |
| **Balanced** | Conservative + drop autoresearch for the 3 synthesis agents (rolls/maybach/chairman → weekly, not every 2h) + collapse the 5 Auctus loops to 2. | ~40–55% |
| **Aggressive** | Balanced + autoresearch 120→240 + reflect to alternate nights + WARM-tier the non-cashflow projects (altego/ultralearning → 2–3×/week via `cadence:`). | ~55–65% |

Every change is reversible (loop configs, `registry.ps1`, and goal frontmatter are declared in-repo). None touch output *quality* on the cashflow projects that are actively moving — they cut the unconditional research churn, the Auctus redundancy, and the iter tail.

---

## How to manage from here

- **See live numbers / re-inventory:** `/usage`
- **Change what fires:** `/goals` (retire/pause/add goals) — the goal-runner drives `goals/*.md`; anything in `goals/done/` doesn't fire.
- **Audit one loop or agent for waste:** `/token <target>`
- **Change cadence:** edit the cron install script's `$At` / `-Daily`→`-Weekly -DaysOfWeek`, re-run the installer.
- **Change a loop's model/iters/cap:** edit `bin/loops/configs/<name>.loop.json`.

_Numbers are ceilings (caps × cadence), not actuals — actuals run lower. Re-measure with `/usage` after any change. Model strings in configs are Sonnet 4.6 / Opus 4.5-era; modernizing to Sonnet 5 / Opus 4.8 is a separate call (newer tokenizer counts ~30% more tokens — re-baseline first)._
