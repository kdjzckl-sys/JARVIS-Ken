# Automation Build — Activation Runbook

**Built 2026-06-23. Nothing here is live.** Every file below is inert: workflows are unwired `.js` specs, the two new cron entries sit in a commented block in `registry.ps1` and need `install-cron.ps1`, the Midas→Pagani watcher needs `install-watcher.ps1`, and **zero** `_CHAINS` keys were added (so no daemon restart is required). The build closed the two loops that actually move the north-stars — Auctus qualified-calls/wk and Alt.Ego content-reach/wk — without duplicating the research-to-draft spine that already runs on cron+bus. Flip switches in the order below. Read the Risks section before any of them.

---

## 1. Reusable workflow scripts

Inert `.js` files under `C:/Users/lionelke/Downloads/JARVIS/.claude/workflows/`. Nothing runs them on a schedule — they are on-demand, invoked by name from the main thread. All channel drafts are **draft-only**; apex/LinkedIn is a draft-only step that is explicitly **not** auto-sent and **not** headless-executed.

> **Post-build correction (2026-06-23):** the builders first wrote these to `claude/workflows/` (missing leading dot) and in a non-runnable API dialect (`export default function(ctx)`, `.brief_path` returns, unsupported `engine`/`context_brief` opts). Both fixed: files moved to `.claude/workflows/`, and every script rewritten to the real Workflow-tool API — top-level body, global `agent()/parallel()/phase()/log()`, a `{brief_path}` output schema threading paths forward, `parallel([() => agent(...)])` thunks, constraints folded into prompts. They now register as invocable skills and run as-is.

| File | Name | What it does | Invocation |
|------|------|--------------|------------|
| `auctus-outbound-pipeline.js` | `auctus-outbound-pipeline` | Full Auctus pipeline in one verified pass: mercedes research → bmw+aston (parallel) → dyno verify/route → cruise/apex/paddock/spark (parallel) channel drafts. aston's best-hooks brief is passed into cruise/apex **context** here (the controlled single-pass alternative to an aston→cruise/apex bus chain). Draft-only. | `Workflow({name:'auctus-outbound-pipeline', args:{industry?}})` |
| `altego-content-pipeline.js` | `altego-content-pipeline` | Sequential ferrari → midas → pagani (strategy → content → visuals). pagani works off Midas's **finished** shot-list, not a one-hop fan-out. FREE stack (Pollinations/Cloudflare images, manual Colab-LTX video). Draft-only. | `Workflow({name:'altego-content-pipeline', args:{competitor:'@handle'}})` |
| `competitive-intel-sweep.js` | `competitive-intel-sweep` | spotter (Auctus) + bugatti (Alt.Ego) competitor scans in parallel, then one chairman call synthesizes both into a combined gap-to-ramp fleet steer. Internal-only. | `Workflow({name:'competitive-intel-sweep', args:{auctusPeer?, altegoPeer?, focus?}})` |
| `morning-brief-aggregator.js` | `morning-brief-aggregator` | Rolls every overnight agent brief (default last 18h) into one chairman-synthesized, north-star-ranked digest written to `wiki/raw/agents/chairman/` with an `inbox.md` pointer. No re-dispatch. | `Workflow({name:'morning-brief-aggregator', args:{since_hours:24}})` |
| `weekly-fleet-rollup.js` | `weekly-fleet-rollup` | rolls + maybach chiefs in parallel, then chairman week-ahead synthesis. **Not** cron-registered (would double-run the Sunday chief crons). | `Workflow({name:'weekly-fleet-rollup', args:{}})` |
| `deal-deep-dive.js` | `deal-deep-dive` | Parallel mercedes+ford deep research on a named target → dyno verifies/synthesizes one account dossier + **draft-only** first-touch (email + manual-send LinkedIn note). | `Workflow({name:'deal-deep-dive', args:{target:'<company/person>', context:'<optional why>'}})` |

No activation step — these are callable as soon as the orchestrator picks them up. They are listed here so you know they exist.

---

## 2. New cron automations

Two registry entries + one folder watcher. **Cron only changes when `install-cron.ps1` runs** — it has not. Both registry entries draw the shared **$30/day** pool.

### Registry entries (appended to `bin/agents/registry.ps1`, in a `# ── NEW (build-not-activated 2026-06-23) ──` block)

| Agent | TaskName | Schedule | Prompt | Limits | Budget impact |
|-------|----------|----------|--------|--------|---------------|
| **dyno** | `JARVIS-Agent-Dyno` | Tue + Thu **06:30 ET** | `prompts/dyno-cadence.md` | 400K in / 20 turns, no Autoresearch | Shared $30 pool. NEW entry — dyno was bus-only before. Re-reads the deals kanban directly and re-routes stage 0–1 stragglers to cruise/apex/paddock/spark. Complementary to the existing bmw→dyno weekly-batch path. |
| **chairman** | `JARVIS-Agent-Chairman-Digest` | Daily **06:00 ET** | `prompts/chairman-morning-digest.md` | 300K in / 15 turns, Sonnet, `DailyBudgetUsd=2.00` (advisory) | Runs the morning-brief-aggregator as an unattended daily digest. SECOND chairman TaskName (allowed). **First-chairman-entry-wins:** the 05:00 steer entry's Model + $2 actually govern; the $2 is **shared across both chairman fires/day** — size the digest as a cheap single-call synthesis (hence MaxTurns 15). |

Prompt files already written: `bin/agents/prompts/dyno-cadence.md`, `bin/agents/prompts/chairman-morning-digest.md`.

**Activate (registers both Scheduled Tasks):**
```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\lionelke\Downloads\JARVIS\bin\agents\install-cron.ps1
```

### Watcher — Midas → Pagani (the registry.ps1 line-14 TODO, now built)

Files: `bin/agents/install-watcher.ps1` (registrar) + `bin/agents/midas-pagani-watcher.ps1` (runtime). Modeled on `clipping-watcher.ps1` + `install-clipping-watcher.ps1`. **Poll loop (5s), not FileSystemWatcher** — PS5.1 `Register-ObjectEvent` loses helper-function scope (documented at clipping-watcher line 382).

- **Watch dir:** `JARVIS/wiki/raw/agents/midas/`
- **Behavior:** on a new + stable `*.md` brief, appends ONE `agent.dispatch` line to `runtime/agent-bus.jsonl` (UTF-8 no-BOM, exact `append_dispatch` shape from `agent_bus.py`) dispatching **pagani** to produce Canva design assets off the finished shot-list.
- **Idempotency:** `queue/midas-pagani/.seen.log` scoped to brief leaf filenames → each brief fires pagani **exactly once** (the bus has no chain dedup). Pre-existing briefs are recorded as seen at start, so a restart won't re-fire the backlog.
- **Hard-rule safe to headless:** pagani-via-Canva touches no LinkedIn and sends nothing.

**Activate (registers logon-triggered task `JARVIS-Watcher-MidasPagani`):**
```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\lionelke\Downloads\JARVIS\bin\agents\install-watcher.ps1
Start-ScheduledTask -TaskName JARVIS-Watcher-MidasPagani
```
(Or just log off/on — it's logon-triggered.)

---

## 3. New bus chains

**None added.** All three candidate chains were evaluated and intentionally **not** wired into `agent_bus.py` `_CHAINS` (documented in a commented block at the end of `_CHAINS`). **Because zero keys were added, the jarvis-voice daemon does NOT need restarting.**

| Candidate | from → to | Trigger | Verdict |
|-----------|-----------|---------|---------|
| bmw → dyno | bmw weekly run completes | `_maybe_chain('bmw', result)` | **ALREADY WIRED** (agent_bus.py lines 64–70). Re-adding would double-fire dyno's entire cruise/apex/paddock/spark subtree (no dedup). NO ACTION. |
| aston → cruise/apex | aston Tue/Fri 08:00 completes | aston cron | **DROPPED.** Would double-fire cruise/apex (already dyno's children, no dedup) AND add a second headless dispatch path to apex (LinkedIn drafter). Correct fix already shipped: pass aston's brief into cruise/apex **context** inside `auctus-outbound-pipeline.js`. |
| kenny → ford | kenny 17:30 post-close | kenny read | **DROPPED (cadence foot-gun).** `_CHAINS` keys on agent **name**, not TaskName; kenny fires 6 reads/market-day, so a plain `kenny` key would fire ford 6×/day. Time-gating needs a code change in `_maybe_chain` (out of scope for a pure `_CHAINS` edit). Leave kenny terminal. |

**If you ever do add a `_CHAINS` key later,** the activation is a daemon restart of jarvis-voice. Caveat from memory: restarting spawns new PIDs (last known 7092/36156) and the daemon runs as a launcher+worker pair — the second process is **not** a duplicate, don't kill it; `JarvisWatchdog` self-heals both every 5 min. For this build, that restart is **not required** — nothing was chained.

---

## 4. Risks — before you flip it on

- **Draft-only is the wall, and it holds.** Every workflow channel step (cruise/apex/paddock/spark) and `deal-deep-dive`'s first-touch is draft-only, enforced at the send verb. Nothing in this build adds a send path. Before activating, eyeball the first dyno-cadence run's routing record and the first auctus-outbound-pipeline drafts to confirm they land as drafts, not sends.
- **No-headless-LinkedIn stays intact.** apex remains interactive-only — no headless apex dispatch was added (that's exactly why the aston→cruise/apex chain was dropped, not wired). The Midas→Pagani watcher is Canva-only and never touches LinkedIn. Do **not** add a midas→pagani bus chain on top of the watcher — that would be a third pagani fire (ferrari fan-out + watcher + chain) with no dedup.
- **spark needs logged consent.** dyno-cadence routes to spark (SMS) only with logged consent — verify the kanban actually carries a consent flag before letting the Tue/Thu cron route SMS drafts.
- **Budget — shared $30 pool.** Both new crons draw it. dyno adds two runs/wk (400K/20-turn). The chairman digest's $2 sub-budget is **shared across both chairman fires/day** and the 05:00 entry governs (first-entry-wins) — the digest must stay a cheap single-call synthesis or it starves the 05:00 steer. Watch `runtime/agent-usage.log` after the first day.
- **Watcher dedup is load-bearing.** If `queue/midas-pagani/.seen.log` is deleted or the scope changes from brief leaf filenames, a brief can re-fire pagani. Don't repoint it.
- **No new MCP / key required.** This build adds none. pagani's Canva path uses the already-OAuth'd MCP. No version pin / ultron audit triggered.
- **Activation order matters.** Run `install-cron.ps1` and `install-watcher.ps1` independently; they don't depend on each other. No daemon restart anywhere in this build.
