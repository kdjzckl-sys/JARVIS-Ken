# Overnight run 2026-10-12: how it works and how to pick it up

Kenneth's ask (10-12, ~23:10 ET): "continue the thread of the overnight tasks and the sterling infra, do it overnight
and make sure the threads don't die."

## What died, and why this run is built differently

At 23:05-23:09 both evening sessions ended: the STRL session (478d6560) and the overnight orchestrator (1c3b253d),
with all 12 of its in-session agents. Every agent was mid-task; almost nothing had been written. In-session agents
die with their parent session, and the API stalls ("no progress for 600s", "connection lost") had already killed two
of them once. The box was also starving. Four overlapping `git push` jobs from the watchdog held about 2.8 GB of
commit (fixed: single-flight guard in `bin/jarvis-watchdog.ps1`, and the older pushes were killed).

This run uses headless `claude -p` worker processes. Each has a fixed session id and a progress file. Neither the
supervising chat nor any terminal has to stay alive.

- `queue.json`: workers, priority, agent, model, MCP profile, status, session id, pid.
- `dispatch.ps1`: Class C. Task Scheduler `Overnight-Dispatch-20261012` runs it every 5 min until about 12:45 on 10-13.
  It launches queued workers (max 5 at once, max 2 per tick, and only while commit headroom is at least 1.5 GB and
  disk at least 1.5 GB). It resumes dead or stalled workers with `claude -p --resume <id>`, which brings back the
  full conversation; after 25 minutes of silence it treats a worker as stalled. It backs off after fast failures
  and usage limits, and wakes workers whose `WAITING-UNTIL` time has come.
- `RULES.md`: what every worker must do (progress file, never hang, build lock, boundaries).
- `briefs/<slug>.md`: each worker's task. `briefs/*.orig.md` are the dead agents' original briefs, verbatim.
- `progress/<slug>.md`: each worker's memory. The first line is its status. `STATUS.md` is the board.
- `logs/`: stream-json output per run (git-ignored). `cfg/`: MCP profiles (git-ignored; one holds tokens).

## Picking it up from a new session

1. Read `STATUS.md`, then the tail of `dispatch.log`.
2. Run the dispatcher by hand: `powershell -NoProfile -ExecutionPolicy Bypass -File runtime\overnight\2026-10-12\dispatch.ps1`
   (`-DryRun` shows what it would do). It is idempotent and lock-protected.
3. If a worker is `failed`, read its progress file and the last log. Fix the cause. Then set its `status` back to `resume`
   and `fails` to 0 in `queue.json`.
4. To stop the E-Club sends: create the empty file `runtime\overnight\2026-10-12\STOP-ECLUB-SENDS`.
5. To stop everything: `Unregister-ScheduledTask Overnight-Dispatch-20261012 -Confirm:$false`. Then kill the pids in
   `queue.json` (their process name is `claude`).

## Decisions taken for Kenneth tonight (also in the morning summary)

- E-Club invites are sourced and drafted overnight but sent in a 07:30-10:30 window, not at 3 a.m. (cap 25, at least 4 min
  apart, killswitch on bounces, receipts file prevents double sends). Ruchin Consal is excluded on Kenneth's instruction.
- STRL: Street inputs move to Bloomberg 10/7 ($534.13). The target is recomputed on the same method and never steered
  toward $635. If the Bloomberg rebuild moves it, both numbers go to Kenneth.
  The draft deck is a COPY. The team's deck and the `(1)` model file are not touched.
- Still declined: research into Winston Roberts' family. The S&T backlog of about 100 drafts stays unsent (drafts only, per Kenneth earlier).
