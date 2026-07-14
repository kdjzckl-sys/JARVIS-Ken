---
description: The usage control panel — inventory every loop/cron/project that spends Claude tokens, show the burn ceiling, and manage cadence/model/caps to run longer. Front door to docs/jarvis-usage-control.md.
---

# /usage [tighten | tier | show]

The single place to manage what JARVIS spends and cut the burn rate. Everything autonomous runs through `claude -p` (Anthropic budget); this command surfaces that whole surface and drives the dials. Reads `docs/jarvis-usage-control.md` for the framework.

Mode (default `show` if empty):
- **show** — regenerate the live inventory + burn ceiling.
- **tier** — walk cadence tiering (HOT/WARM/COLD) for the active goals.
- **tighten** — apply a cut tier (Conservative/Balanced/Aggressive) end to end.

## Read

- `docs/jarvis-usage-control.md` — the cost-surface map, dial cheatsheet, and cut menu.
- `bin/loops/configs/*.loop.json` — per-loop `model`/`maxIters`/`maxUsd`.
- `goals/*.md` vs `goals/done/` — what the nightly goal-runner actually fires.
- `bin/agents/registry.ps1` — autoresearch agents, `RefireEveryMinutes`, `PerAgentDailyBudgetUsd`, window/247 mode.
- The cron install scripts (`bin/**/install-*cron*.ps1`) — task names + `$At` + Daily/Weekly cadence.

## Steps

1. **Inventory (always).** Rebuild the loop table (loop · model · iters · $cap · goal · fires-nightly?) and the cron table (task · cadence · what-it-fires). Flag any goal in `goals/*.md` that maps to a blocked/dormant project, and any loop whose model/iters/cap look mis-sized against the dial cheatsheet.
2. **Compute the ceiling.** Nightly ceiling = Σ(goal-runner loop $caps that fire) + autoresearch (agents × daily budget) + reflect + chairman + misc crons. State it as a ceiling, note actuals run lower, and give the ×30 monthly figure. This is the "how fast we run out" number.
3. **Surface the top waste**, ranked by ceiling impact: dormant/blocked goals firing nightly, standing loops that should be event-triggered (ultron), redundant loop clusters (the 5 Auctus loops), over-wide autoresearch refire, iter caps set above real convergence.
4. **Mode branch:**
   - `show` → stop here: print inventory, ceiling, top-5 waste, and the cut menu from the control panel. Recommend a tier.
   - `tier` → propose a HOT/WARM/COLD assignment for the 14 active goals (infer heat from recent goal-file activity + known blockers; ask Kenneth to confirm/adjust the COLD list — that's his call). Then move COLD goals to `goals/done/` or gate them, and set WARM goals to a weekly cron.
   - `tighten <tier>` → apply the named tier's changes from the control panel's cut menu: edit loop configs (model/iters/cap), pause/retier goals, adjust autoresearch refire, re-run the affected cron installers. Show every diff.
5. **Verify + report.** After edits, re-run step 1–2 to show the new ceiling, and list exactly what changed (config diffs + cron re-registrations) vs what still needs Kenneth's go.

## Rules

- **Cadence is the biggest lever, and COLD is Kenneth's call.** Pausing a project's nightly fire is behavior-changing — infer a proposal, but confirm the COLD list before moving goals. Never silently stop a project from running.
- **Quality-neutral cuts first.** Every recommended cut must trim the tail, redundancy, or dormant firing — never the depth of a project that's actively moving. Flag any cut that trades quality for tokens and let Kenneth decide.
- **Reversible + declared.** All dials live in-repo (loop JSON, goal files, cron installers). Show diffs; nothing goes live without a visible change and, for cadence, a re-run of the installer.
- **Ceilings, not fabricated actuals.** Report caps × cadence as a ceiling; don't invent a spend number you can't measure. If real per-run spend logs exist (`bin/loops/lessons/`, night logs), cite them; otherwise say "ceiling."
- **Model modernization is a separate decision.** Don't bulk-swap Sonnet 4.6 → Sonnet 5 / Opus → 4.8 inside a tightening pass — the newer tokenizer counts ~30% more tokens; re-baseline first. Note it as a follow-up, don't auto-apply.
- Pairs with `/goals` (goal CRUD), `/token` (per-target audit), `/dash` (live agent status). Use those for their jobs; `/usage` owns the spend-vs-cadence view.
