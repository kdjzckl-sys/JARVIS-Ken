# wfloop: self-healing loops for the 2026-11-20 work. STAGED, nothing runs.

Kenneth, 2026-11-21: "can you create self healing loop automations for the tasks we were doing and I'll approve them"

Nothing here is live. A loop runs only when all four hold: the global switch in `wfloop.json` is approved with a weekly budget, the loop's own config is approved with a per-run cap, the headless smoke test passed within 7 days, and you ran the installer yourself.

## The loops

| Loop | What it does | When (ET) | Measured 11-20/21 | Est. per run | Proposed cap |
|---|---|---|---|---|---|
| `outcry-st-programs` | S&T programs sweep, verify, board, packets for the closest | Mon + Thu 07:00 | 2.84M tokens, 24 agents, 50 min | ~$2.30 | $8 |
| `outcry-jobs-open` | Paid internships + PT/FT roles, taste-ranked, packets | Tue 07:00 | 3.90M, 36 agents, 81 min | ~$3.20 | $12 |
| `outcry-events` | Free events, in person + live online for S&T, prep cards | Sun 17:00 | 1.44M, 19 agents, 29 min | ~$1.20 | $5 |
| `outcry-startup-programs` | Accelerator / grant board both funding loops read | Wed 07:00 | 3.23M | ~$2.60 | $10 |
| `outcry-packets-finish` | Reviews drafted-unreviewed packets, builds owed ones; $0 skip when nothing is owed | daily 13:00 | 2.26M, 17 agents, 33 min | ~$1.80 | $8 |
| `prism-funding-apply` | Alt. Ego funding drafts, claims checked | every 2nd Thu 09:00 | 0.77M, 12 agents | ~$0.65 | $4 |
| `torque-funding-apply` | Auctus funding drafts, claims checked | every 2nd Thu 12:00 | 0.78M, 10 agents, 26 min | ~$0.65 | $4 |
| `outcry-focus` | LinkedIn inbox + S&T + follow-ups | **never scheduled** | n/a | n/a | n/a |

Per-run estimates are measured tokens at the blended $0.81 per million from 369 real fleet runs (range $0.47-$1.99, so treat each estimate as up to about 2x). The first live run of each loop records its real `cost_usd` in `runtime/wfloop/ledger.jsonl`. A cap that's too low stops the run mid-way, and the next fire resumes it from cache, so a tight cap costs time, not work.

Proposed weekly budget: **$35** (estimated ~$18/week at the blended rate, ~$30 at the high end). Runs ledger as `lane=wfloop`, which sits outside the fleet's $30/day shared pool, so they never starve the nightly agents.

`outcry-focus` reads your logged-in Chrome and LinkedIn. CLAUDE.md section 6 bars headless LinkedIn, so it stays a manual run from the OUTCRY tab: the inbox lane daily, the st and network lanes Mon/Wed/Fri.

## What "self-healing" means here

Each task fires hourly inside its window. Each fire runs `wfloop.py`, which spends nothing until it decides to run:

- **Waits instead of failing:** under the 1,500 MB RAM floor, on battery under 40%, another copy running, or the in-session RAM guard refusing. The next hourly fire retries, and no attempt is counted.
- **Sizes itself:** `max_parallel` is 1 under 2.5 GB free, 2 under 4 GB, otherwise 3. That's the manual tuning from 11-20, done automatically.
- **Dry-runs at $0 first:** every agent is stubbed with fake data and the script executes. A crash or an `undefined` prompt holds the loop before any spend.
- **Resumes instead of restarting:** if a run stalls, times out or hits its cap, the next fire resumes the same run in the same session. Finished agents come back from cache.
- **Retries fresh** once when a run completes but its board is missing, empty, not written today or carries a stub smell.
- **Holds and tells you:** after 2 attempts a day for 3 days running, or on a script bug, the loop holds and writes one `inbox.md` line. `py -3 -I os/forge/wfloop/wfloop.py release <id>` clears it.
- **Keeps the box awake** only while a run is live.

Hard lines carried into every run:
- The guard hook and fleet denies, with no guard meaning no run.
- A hard deny on the Chrome and LinkedIn tools.
- Drafts only: nothing sends, submits, registers or posts.
- The workflows' own rules (Class A stays on Claude, no fabricated claims, the real May 2029 graduation date).

Tests: `py -3 -I os/forge/wfloop/test_wfloop.py`, 21 pass, covering every path above with the model call faked. All 7 schedulable loops pass the $0 dry run.

## Unknowns, stated before you approve

1. **Headless Workflow is untested.** No loop in this repo has run a Workflow from `claude -p` before. The smoke test (`run-wfloop.ps1 -Smoke`, one tiny call, well under $1) proves it or not, and the installer refuses until it passes. The runner raises the print-mode background wait to each loop's wall clock, bounded and never 0.
2. **Dollar figures are estimates** from tokens, not measured runs. The caps bound them.
3. **Model pins:** the workflow scripts pass `model: 'sonnet' | 'opus'` aliases to `agent()`, and the routing law says pin full ids. Whether `agent()` accepts full ids is unverified, so it's staged for the council in `routing/proposals/2026-11-21-wfloop.json`, not changed.
4. **Manifests:** loop entries for `os/career`, `os/altego` and `os/auctus` get added on approval, together with the routing proposal, so `registry.py check --strict` sees them ratified, not drifting.

## To approve

1. Tell me, for example: "approve all, $35 a week, caps as proposed" (or name loops and caps). I run:
   `py -3 -I os/forge/wfloop/wfloop.py approve all --weekly-usd 35 --run-usd outcry-st-programs=8 outcry-jobs-open=12 outcry-events=5 outcry-startup-programs=10 outcry-packets-finish=8 prism-funding-apply=4 torque-funding-apply=4`
2. Smoke test (I can run it when memory allows): `powershell -NoProfile -ExecutionPolicy Bypass -File os\forge\wfloop\run-wfloop.ps1 -Smoke`
3. You run the installer (an agent session can't register scheduled tasks):
   `powershell -NoProfile -ExecutionPolicy Bypass -File os\forge\wfloop\install-wfloop-cron.ps1`
   It prints each task's next run time. Use `-WhatIf` to preview and `-Uninstall` to remove all of them.

Watch: `py -3 -I os/forge/wfloop/wfloop.py status` · `runtime/wfloop/ledger.jsonl` · `runtime/wfloop/wfloop.log` · HELD lines in `inbox.md`.
