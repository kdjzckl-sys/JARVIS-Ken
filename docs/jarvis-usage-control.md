# JARVIS Usage Control Panel

One place to see and manage everything that spends Claude tokens — projects, loops, crons — and the dials that cut the burn rate so the system runs longer per usage window. Pairs with `/goals` (goal CRUD), `/token` (per-target audit), and `docs/token-optimization.md` (the theory). Regenerate the live numbers with `/usage`.

**Everything autonomous runs through `claude -p`** (Claude Code CLI) — so every loop, reflect, autoresearch, and chairman run draws on the same Anthropic budget as Kenneth's interactive sessions. The voice-path daemon agents (NVIDIA/Cerebras/Mistral free-tier) do **not** — they're off-budget. This panel covers only the `claude -p` surface, because that's the surface that runs out.

---

## ⚠ Every spend figure in this file dated before 2026-08-17 is an undercount

Not an estimate — an undercount by construction. `runtime/agent-usage.log` is the file `/usage`, the `/dash` AI-OPS panel (`jarvis-ui/apps/web/lib/usage.ts`), `jarvis-office`, and `_runner.ps1`'s own budget guard all read. Until 2026-08-17 **only `_runner.ps1` ever wrote to it.** Every other path that spends threw its cost envelope away.

Measured on the night of 2026-08-16: **45 autonomous sessions ran, 7 were ledgered ($14.16).** The other 38 spent 674,630 output tokens and 49.6M cache-read tokens and left no line at all. Re-baseline before trusting any nightly-ceiling number below.

### What writes to the ledger now

`bin/lib/usage-ledger.ps1` (PowerShell) and `jarvis-voice/jarvis_voice/usage_ledger.py` (Python) are the shared writers — identical line format, one shared hash chain, one shared Windows mutex, so the two languages serialise instead of racing. Wired into: the loop harness (per iteration), the eval-gate judge, `_score.ps1`, `_autoresearch.ps1`, all three reflectors, `optimize.ps1`, `clipping-watcher.ps1`, `reel-nightly.ps1`, `wow-nightly.ps1`, `subagent_client.py` (the voice/bus heavy dispatch), and `mail_triage_dispatch.py`. `_runner.ps1` keeps its own writer.

One known gap, deliberate: `app_bridge.py` connector lookups run with `--output-format text` because the voice layer speaks the raw stdout back. They ledger a row with `reason=cost_not_captured` — "a call happened, amount unknown" — rather than silently as free. Closing it means changing what the voice path parses.

### Attribution policy (a choice, not an accident)

Lane rows use a **suffixed agent token** — `agent=aston-loop`, `-judge`, `-score`, `-reflect`, `-dispatch` — never bare `agent=aston`. Consequences, all intended:

- **Totals are truthful** and each lane is a separate row, which is more diagnostic than one merged number: "aston cost $9" doesn't tell you $5 of it was judging aston's output rather than producing it.
- **Per-agent `DailyBudgetUsd` caps are NOT retuned behind you.** `_runner.ps1` compares `-eq`, so a lane row never counts against the agent's own cap. Those caps were calibrated against agent-run cost alone; folding lane cost in would roughly halve every effective cap overnight and start skipping agents with no warning. Visibility first — retune deliberately once there's a week of honest data.
- **Lane rows DO count against the $30/day shared pool.** That pool is the real ceiling and it should see real burn. Expect it to bind sooner than it used to; it fails loudly as `status=skipped reason=budget`.

To fold lanes into per-agent caps instead, drop the suffix in `Get-LedgerAgentToken` — one function, one place — and widen `Read-LatestSpendForAgent` in `_autoresearch.ps1` back to a substring match so the two guards keep agreeing.

### The per-call preamble floor

**A one-word Sonnet reply costs $0.299 from the repo root and $0.131 from a neutral `cwd`** — same prompt, same model, only the directory changed. `CLAUDE.md` plus every MCP tool definition loads into every headless call, so this is a per-*call* floor, not per-task: ~30 calls a night is ~$9 of pure preamble before any work happens. Haiku can't even fit it — a trivial prompt measured **260,269 tokens against a 200k limit** and hard-failed (with `--tools none` set, which did not strip the definitions).

**~56% of that floor is recoverable by moving the `cwd`**, which `app_bridge.py` already does deliberately. Any headless call that doesn't need to read repo files should too — it's a bigger lever than any model swap. Full breakdown in `docs/token-optimization.md` §F.10.

### If `ledger-seal.ps1 -Verify` says TAMPERING, diagnose before re-sealing

It cried wolf for 17 days (2026-07-31 → 08-17). Root cause was a **lost seal under concurrency**, not an edit: the ledger append was unlocked while the chain append was locked, so file order and seal order diverged and one hash never landed. Both writers now hold one mutex across normalise + append + seal, and seal failures append to `%LOCALAPPDATA%\jarvis\ledger\seal-failures.log` instead of a `Write-Host` nobody sees.

The diagnostic: for each chain slot `i`, compute `SHA256(chain[i-1] + "\n" + line_j)` for every ledger line `j` and see which line the slot actually attests to. A permutation or a gap means a race. Only a slot that matches **no** line is evidence of a real edit.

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

## Measured state, 2026-10-28 (supersedes the August tables below)

Read from `runtime/agent-usage.log`. The tables below are kept for history; their numbers are August-era.

- **Spend:** $314.56 over the 7 days to 10-27, about $45/day and $1,350/mo. Interactive sessions are not in the ledger. The $30/day shared pool only gates when a run *starts*, so spend topped $30 on 9 of the 14 days.
- **Loops:** 14 configs, not 22. Models are `claude-sonnet-5`, with `claude-opus-5` on auctus-content-quality and ultron and Haiku on inbox. Active goals that fire: auctus-content, auctus-content-quality, auctus-pipeline, career-pipeline, network-outreach, wall-street-os. Together they can spend up to $39/night. Autoresearch is 11 agents at $3/day, refiring every 180 minutes (cut on 07-14). Synthesis agents (rolls, maybach) already run weekly.
- **The real waste was failure, not cadence.** $73 of the $315 (23%) went to runs that hit `max_turns` and delivered nothing. Successful loop runs need 24–47 turns, and the loop harness capped them at 30.

**Reliability fixes, 2026-10-28.** No ratified route changed, and every dollar cap is the same as before.

| Fix | Where | What it does |
|---|---|---|
| maxTurns 30 → 60 | `bin/loops/agent-loop.ps1` | gives an iteration the room successful runs actually use |
| `--max-budget-usd` per iteration | same | each iteration may spend only what's left of the loop's `maxUsd`, so the money bound is unchanged |
| Handoff on max-turns | same (`Get-Handoff`) | the next iteration is told what was already read and edited, so it continues instead of restarting |
| 2-strike stop (`turn_cap_repeat`) | same | stops after two max-turns iterations in a row instead of paying for a third |
| 75-min iteration watchdog (`iter_timeout`) | same (`Start-IterWatchdog`) | kills a runaway iteration and stops that loop so later goals still run |
| Per-run cap = remaining daily pool | `bin/agents/_runner.ps1` | a single agent run can't overshoot its own day (bmw spent $18.70 vs $8 on 10-26) |
| MaxTurns raised: mercedes 40, extro/hunter/pirate 35, vision 40 | `bin/agents/registry.ps1` | these agents were dying at 20–30; the cap above bounds the cost |
| Goal-Runner limit 3h → 5h | `bin/loops/install-goal-runner-cron.ps1` (re-registered) | on 10-28 the 3h limit killed the night after one slow goal |

New ledger reasons to watch: `iter_timeout`, `turn_cap_repeat` (loop status), and `api_error_max_budget_usd`. bmw's MaxTurns of 20 is ratified in `routing/policy.json`. Raising it is a `/council` call.

The Auctus collapse in the cut menu is obsolete. Only three Auctus loops remain and each has its own job: reels, $0 in 7 days; the judged post; dyno routing. Merging any two drops a product.

## Loop inventory (the 22 loop configs, August-era)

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
