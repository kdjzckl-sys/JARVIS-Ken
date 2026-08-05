# Looping agents + the live dashboard

An autonomous **plan → act → verify → repeat** harness for any agent whose "done" is a command that
exits 0, plus a real-time dashboard. Ported to Windows PowerShell 5.1 (the runtime the rest of
JARVIS uses) and wired so it never collides with the live JARVIS event bus.

Files (under `bin/loops/`):
- `agent-loop.ps1` — the generic harness. Every loopable agent is one `*.loop.json`.
- `guard.ps1` — deterministic PreToolUse guardrail (blocks protected paths + dangerous git). Scoped
  to loop runs only, via `--settings` — it does NOT touch your interactive Claude Code session.
- `configs/ultron.loop.json` — the reference (code) loop config.
- `templates/acceptance.template.md` — the definition-of-done contract; copy into a target repo.
- `dashboard/loop_dashboard.py` — the live FastAPI/SSE dashboard.

---

## Quick start (Ultron building in a target repo)

The loop builds software in a **target project** (an npm repo with typecheck/lint/test/build), not
in JARVIS itself. Example targets: the Auctus site, Alt. Ego (Next.js), PropSignal.

```powershell
# 1. In the TARGET repo, create the two state files the loop reads:
#    - acceptance.md  (copy bin\loops\templates\acceptance.template.md and fill it in)
#    - PLAN.md        (a checklist of "- [ ] task" lines)
#    Make sure the repo is a git repo (the loop checkpoints per iteration).

# 2. (optional) start the dashboard in its own terminal
pip install fastapi uvicorn
python C:\Users\lionelke\Downloads\JARVIS\bin\loops\dashboard\loop_dashboard.py   # http://localhost:8350

# 3. launch the loop
powershell -NoProfile -ExecutionPolicy Bypass `
  -File C:\Users\lionelke\Downloads\JARVIS\bin\loops\agent-loop.ps1 `
  -ConfigPath C:\Users\lionelke\Downloads\JARVIS\bin\loops\configs\ultron.loop.json `
  -ProjectDir C:\path\to\target-repo
```

The loop creates a branch `loop/ultron-<runId>`, commits each iteration, runs the gate after each
run, and stops when the gate is green AND `PLAN.md` has no unchecked items — or when it hits a
guardrail (cost cap, stall, hard error, max iters), in which case it writes `ESCALATION-ultron.md`.

---

## The dashboard

`loop_dashboard.py` ingests the events every loop emits and renders them live at
`http://localhost:8350`. Each run is a card: agent, status pill, iteration progress, spend vs cap,
a sparkline of failing-check count, and per-check pass/fail chips. The right rail is a live log.

> **Port note:** the default is **8350**, deliberately NOT 8300 — `:8300` is the JARVIS event bus
> (`jarvis-voice` / `jarvis-ui`). To re-emit loop events into your real bus too, run with
> `FORWARD_URL=http://localhost:8300/<ingest> python loop_dashboard.py`. To move the dashboard
> itself, set `DASH_PORT` and pass a matching `-NotifyUrl` to `agent-loop.ps1`.

Event schema (what the harness POSTs to `/event`):
```
iter_start  { agent, run_id, iter, max_iters, max_usd, branch, gate:[{name,pass}], spent, ts }
iter_end    { agent, run_id, iter, failing, total_checks, max_iters, max_usd, spent, gate, ts }
done        { agent, run_id, status, iter, spent, branch, ts }
```

---

## Config reference (`*.loop.json`)

| Field | Meaning |
|---|---|
| `agent` | codename; the harness tells the model to act as `.claude/agents/<agent>.md`. |
| `goalFile` | the contract the agent reads (e.g. `acceptance.md`). Must exist in the target. |
| `planFile` | the checklist (e.g. `PLAN.md`). `null` for queue/count agents. |
| `requirePlanComplete` | if true, "done" also requires zero unchecked `- [ ]` in `planFile`. |
| `gitCheckpoint` | branch + commit each iteration. Requires the target to be a git repo. |
| `model` | `opus` / `sonnet` / `haiku`. Cheap agents (inbox) → haiku. |
| `permissionMode` | **real CLI values only:** `default` / `acceptEdits` / `plan` / `bypassPermissions`. Unattended loops need `bypassPermissions` (headless `claude -p` can't answer a prompt); `guard.ps1` is the safety net. Legacy `auto`/`dontAsk` are auto-remapped to `bypassPermissions`. |
| `maxIters` / `maxUsd` / `maxTurns` | hard caps. The loop stops at any of them. |
| `stallWindow` | stop if failing-check count doesn't drop across this many iterations. |
| `gate` | array of `{name, cmd}` — **the definition of done.** Each `cmd` must exit 0. |
| `promptTemplate` | per-iteration instruction. `{gate}`, `{iter}`, `{agent}`, `{goalFile}`, `{planFile}` are substituted. |

The one field that makes or breaks a loop is `gate`. Three archetypes:

| Archetype | Gate is… | Example |
|---|---|---|
| **Code** | tests / typecheck / build pass | ultron building a feature (`ultron.loop.json`) |
| **Count + quality** | a validator hits a quota with no defects | bmw filling a qualified-leads quota *(scope 2)* |
| **Queue drain** | the work queue is empty | inbox-processor clearing inbox.md *(scope 2)* |
| **Eval-driven** | an LLM-judge scores the artifact ≥ threshold on a weighted rubric | aston writing a post (`aston-content.eval.loop.json`) |

### Eval-driven loops (the judge gate)

The first three archetypes need a machine fact — a command that exits 0. Taste, copy, and
strategy don't have one, which is why the section below used to say "do not loop aston/ferrari/nissan."
That's now false. `gates/eval-gate.ps1` is the fourth gate: it hands the freshest artifact plus a
weighted **rubric** (`rubrics/*.rubric.json`, template in `templates/rubric.template.json`) to a
judge model via headless `claude -p`, scores each criterion 0–100, weights them, and exits 0 only
above the threshold. The scorecard it prints (`score=87.7/82 [hook=85 specificity=92 …]`) is
substituted into `{gate}` next iteration, so the writer agent revises against its own weakest
criterion — a real self-improving loop, not a word-count check.

The honest caveat still holds, just relocated: an eval loop multiplies **exactly what the rubric
measures**. A sharp rubric (concrete "90 vs 60 vs 30" guides, right weights) produces sharp copy on
autopilot; a loose rubric produces confidently-mediocre copy faster. The gate is fail-closed — no
artifact, empty file, judge error, or unparseable score all exit 1, so a loop never goes green on
ambiguity. Write the rubric as carefully as you'd write a test.

### Self-improving loops (the lessons ledger)

An eval loop climbs to a *fixed* bar; a **self-improving** loop makes the bar-climbing get easier
over time because the agent's craft compounds. The mechanism is a **lessons ledger**
(`lessons/<agent>.md`): a short, capped list of concrete, evidence-tagged rules the agent reads as a
hard constraint before every draft, so it stands on prior craft instead of relearning it.

- **Read side (nightly, guaranteed):** the agent is told — in its loop prompt (standalone config) and
  in the goal body (goal-runner path) — to read `lessons/<agent>.md` first and obey every lesson.
- **Write side (`reflect.ps1`, weekly):** after a winning post, the reflector distills **at most one**
  new, non-duplicate, ASCII lesson (with its evidence) and prepends it; the ledger is capped at 12.
  Fail-safe + saturation-aware: on a CLI error, thin output, a dup, or genuinely nothing new it writes
  **nothing** and exits 0. `reflect-content.ps1` drives it across all content loops; the
  `JARVIS-Content-Reflect` task runs it Sunday 04:00.

**The limit, stated plainly:** with no ground truth (which posts actually booked calls), the reflector
is the same model family that judged — it distills what the **judge** rewards, not what the **market**
rewards. That's accumulated craft and consistency, *not* proven ROI. Until then, review the ledger like
a human editor — prune anything that stops being true.

### Ground truth (making improvement track booked calls)

The `[GT]` seam closes that gap. `log-post.ps1` records posts that actually went live and what they
produced (`performance.jsonl`, BOM-less, updated only via the helper — never hand-edited, per the
deals.json BOM bug). Attribution is the coined CTA keyword ("Reply 'seam'"), so an inbound reply maps
back to its post. `reflect-gt.ps1` then contrasts call-bookers against zero-call duds and writes
`[GT]`-tagged lessons that **override** judge-taste lessons — but only above a minimum sample
(`MinWinners`/`MinDuds`, default 2 each); below that it no-ops, because two posts aren't a pattern.
The Sunday `JARVIS-Content-Reflect` pass runs the judge-taste reflector, then the ground-truth
reflector, then prints which posted pieces still need an outcome logged. The loop is only as honest as
the outcomes Kenneth feeds it — the pending-list nudge exists so a dead log gets noticed.

**Flow:** mark the reel posted in the cockpit → the row is written automatically → (days later)
`log-post.ps1 outcome -Id <id> -Calls <n>` → Sunday reflect turns it into `[GT]` lessons aston
obeys on the next draft.

Registration is a **side effect of the cockpit's `mark_posted` action** (`/api/reels/[id]`, via
`lib/performance.ts`), writing to `areas/content/<brand>/performance.jsonl` — the same per-brand
paths `reflect-content.ps1` already passes as `-Store`. It is idempotent by reel id and returns a
`groundTruth` flag on the response rather than failing the review action.

> **Why it moved.** For its first months this lane captured nothing: `performance.jsonl` sat at 0
> bytes and not one `[GT]` lesson existed, so every ledger entry was judge-taste with no market
> signal behind it. The cause was wiring, not discipline — `log-post.ps1 register` read a flat
> `areas/content/auctus/drafts/post.md` that no part of the content pipeline writes, while the
> content loop's own gate counts reels in `areas/reels/queue/`. The manual verb still exists for
> posts that never pass through the cockpit.

`log-post.ps1 backfill` records posts that went live before this was wired. It takes explicit
values only — real `-Posted` date, real `-Draft` copy, real `-Calls` — and refuses a future or
malformed date. Nothing is inferred, because a fabricated row teaches the loop a lie that then
**overrides** judge-taste lessons. `reflect-gt` needs 2 call-bookers and 2 zero-call posts before
it will contrast them, so backfill is the only way to cross that floor from history.

---

## Which agents to loop — and which not to

**Good autonomous-loop candidates** (a clean gate exists):
- **ultron** — code. The reference case.
- **bmw** — lead-gen. Gate on a leads validator. *(scope 2 — needs Firecrawl/Exa for real enrichment.)*
- **inbox-processor / clipper** — queue drain. Gate on an empty/clean queue. Cheap (haiku). *(scope 2.)*
- **kenny** — financial models, *only if* you write a model-validator (balances tie, no broken refs).
- **mercedes / bugatti** — research, *partially*. Gate on structure (required sections, ≥N sources),
  not insight quality. Loop the scaffolding, review the thinking.

**Loop behind an EVAL gate** (judgment/taste — no machine fact, but a rubric works):
- **aston, ferrari, nissan** — copy/strategy/voice. Use `eval-gate.ps1` + a `*.rubric.json`.
  `aston-content.eval.loop.json` is the reference. The rubric IS the gate — sharpen it, don't loop
  a loose one. Still Kenneth-in-the-loop at publish (nothing auto-posts).

**Do NOT loop unattended** (looping is the wrong tool regardless of gate):
- **extro** — LinkedIn relationships. Looping outreach gets accounts banned. Stays manual.
- **rolls / maybach** — chief-of-staff synthesis. They judge other agents; they're the reviewer.

The honest line: looping multiplies whatever your gate measures. A sharp gate gets a sharp product
on autopilot; a loose gate gets a loose product faster. When you can't write the gate without lying
about what "done" means, that agent wants you in the loop, not out of it.

---

## Interactions with the rest of JARVIS (important)

- **Don't point a `gitCheckpoint:true` loop at the JARVIS repo root.** JARVIS's own Stop hook
  (`.claude/hooks/auto-commit.ps1`) auto-commits the whole tree every turn; combined with the loop's
  per-iteration branch+commit they'll step on each other. Loop on target product repos instead. If
  you must loop inside JARVIS, run in a `git worktree` (see `/worktree`).
- **The guard is per-run.** `agent-loop.ps1` writes a one-off `guard.settings.json` into the run's
  log dir and passes it via `claude --settings`, so the guardrail applies to the loop's `claude -p`
  calls only — never your interactive session, never the target repo's committed config.
- **Concurrency:** each loop writes to its own `.loops/<agent>/<runId>/`. Past ~3 concurrent code
  loops on the same repo, give each a git worktree so commits don't collide.

---

## Running several at once

Launch multiple loops in separate terminals; each lands as its own card on the dashboard. They share
nothing but the dashboard, so ultron (a build) and a future bmw/inbox loop can run side by side.
