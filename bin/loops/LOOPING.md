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

---

## Which agents to loop — and which not to

**Good autonomous-loop candidates** (a clean gate exists):
- **ultron** — code. The reference case.
- **bmw** — lead-gen. Gate on a leads validator. *(scope 2 — needs Firecrawl/Exa for real enrichment.)*
- **inbox-processor / clipper** — queue drain. Gate on an empty/clean queue. Cheap (haiku). *(scope 2.)*
- **kenny** — financial models, *only if* you write a model-validator (balances tie, no broken refs).
- **mercedes / bugatti** — research, *partially*. Gate on structure (required sections, ≥N sources),
  not insight quality. Loop the scaffolding, review the thinking.

**Do NOT loop unattended** (no honest machine gate — output is judgment or taste):
- **aston, ferrari, nissan** — copy/strategy/voice. A gate would measure word count, not persuasion.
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
