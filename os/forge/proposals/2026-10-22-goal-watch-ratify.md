# Ratify: goal-watch (every active goal works nonstop)

**From:** ANVIL, 2026-10-22. Built from OUTCRY's routed proposal `os/career/proposals/2026-10-22-goals-nonstop.md` (option C). **Kenneth's words:** "i want every single goal thats active to be working nonstop".
**Status:** BUILT and TESTED. **NOT INSTALLED.** The one open input is a dollar number, and that is Kenneth's call.

## One correction to the proposal's premise

OUTCRY wrote that goal loops draw on the $30/day shared pool and that hourly firing would mostly skip on budget. **That isn't how it works.** agent-loop ledgers every iteration with `lane=loop`, and `_runner.ps1`'s pool sum skips every `lane=` line (on purpose, since 09-07). So goal loops have **no daily ceiling at all.** The only limit is each run's own `maxUsd` ($8, or the route cap). Option A or B as written would have been uncapped spend, not budget skips. So the watcher carries its own daily cap, and that cap is the decision.

Baseline goal-loop spend: **$122.58 from 10-01 to 10-21, about $6.81/day across 18 active days, with a peak of $14.44 on 10-20.** By goal: auctus-content-quality $43.40, network-outreach $43.27, wall-street-os $22.06, auctus-content $13.85.

## What was built (bin/loops, forge-owned)

| File | What |
|---|---|
| `bin/loops/goal-watch.ps1` | Hourly. A Class C gate check on every active goal. Green, hold, paused and not-due goals cost $0. A SHORT goal fires `goal-runner.ps1 -Live -Only <slug>`, which reuses the ratified route, the halt breaker and agent-loop. |
| `bin/loops/goal-watch.json` | Config. `ratified_by_kenneth: false`, `dailyGoalLoopCapUsd: null` (**proposed $20**), cooldown 3h, max 4 drives per goal per day, at most $8 per drive, error-streak 3. |
| `bin/loops/install-goal-watch-cron.ps1` | Registers `JARVIS-Goal-Watch` hourly at :07. No WakeToRun, so it won't wake the laptop 24x a night; the 02:00 pass still wakes it. It refuses (exit 3) until the config is ratified with a cap. |
| `bin/loops/goal-runner.ps1` | It now takes a **per-owner drive lock** (`.loops/_locks/<owner>.lock`), so the 02:00 pass and a watcher fire can't run the same agent twice (aston owns two goals). The cadence check moved into `goals-lib` `Test-Cadence` so the watcher and the runner agree. The dry-run makes the same decisions as before on all 11 goals. |
| `bin/tests/test-goal-watch.ps1` | **42/42** on a scratch repo at $0 (runner and agent-loop stubbed). **Mutation: 17 of 17 killed, and the unmutated control passes.** First pass: 5 of 5 (cooldown, cap, ratify gate, green-fired, hold-fired). 10-22 evening: 12 more covering the lock, error streak, drive cap, ledger-once and max-fires boundary. Two lock mutants first SURVIVED (ignore-alive, inverted 6h window): test L1 holds the file handle open, so the liveness check was never reached. Tests L1b (live pid, closed handle → busy) and L1c (live pid, 7h old → reclaimed) were added; all lock mutants now die. |

Guards on every short goal, in order: hold, then max drives per day, then cooldown (the last iteration or fire is less than 3h old), then error streak (the last 3 iterations today were all `status=error`, which is the extro max_turns burn pattern), then the cap. Each drive gets `min($8, cap - spent today)`, so the day can overshoot the cap by at most one drive's rounding. Cap and streak skips are ledgered once per goal per day under `<owner>-goalwatch`. Fires are ledgered at cost 0 because agent-loop already ledgers the real spend, and a second copy would double-count in /usage.

## What it would do right now (dry-run, 16:35)

3 short goals: auctus-content-quality (the post.md artifact is 53h stale), network-outreach (0/2 drafts today) and wall-street-os (tsc error `ContactExportRow`). 3 green, 1 hold (auctus-content, backlog 287 > 35), 4 paused. Each green goal costs $0 per tick.

## For Kenneth: one decision

**Approve, with a daily goal-loop cap.** ANVIL proposes **$20/day**: about 3x the measured mean and above the 10-20 peak, which leaves room for roughly 2-3 extra drives a day. To ratify, tell any seat "approve goal-watch at $N". ANVIL then sets `ratified_by_kenneth: true` and `dailyGoalLoopCapUsd: N` and runs the installer.

**Kill condition:** 7-day goal-loop spend more than 50% over the $6.81 baseline AND gate-green time flat against the first LIVE week -> uninstall `JARVIS-Goal-Watch` and keep the 02:00 pass. **Kill check: 2026-11-05.** The readout is Class C: `powershell -File bin\loops\goal-watch.ps1 -Report`.

## Addendum: OUTCRY's pull gate for network-outreach (staged, kernel edit)
OUTCRY (`os/career/proposals/2026-10-22-pull-gates.md`) proposes swapping the network-outreach gate line, so that extro refills only when Kenneth's sending drains the ready buffer:
```
gate: cmd `py -3 bin/career/send_day.py --gate --floor 40` exits 0
```
- **No goal-watch change is needed.** `goals-lib` `Test-Gate` already runs any `cmd` gate from the repo root. ANVIL timed the gate at 2.3 s, and it read `SHORT: ready first touches 39 < floor 40` (exit 1) at about 18:00 on 10-22. So the first tick after install would drive extro once.
- **Fixed by OUTCRY and verified by ANVIL on 10-22:** `--gate` used to write two git-tracked files on every call, which would have caused hourly commit churn. It now computes and exits without writing; both mtimes were unchanged across a run. Current read: GREEN, 40 ready (floor 40), exit 0.
- **The swap itself edits `goals/network-outreach.md`, which is kernel-owned.** Kenneth or JARVIS applies it; ANVIL doesn't.

## What nonstop won't fix (stated before the money, not after)

- **network-outreach:** the bottleneck is Kenneth's sends, not drafts (OUTCRY memory 10-16). LinkedIn stays interactive-only. More drafts are not more conversations.
- **wall-street-os:** stark hit max_turns 3 of 3 on 10-21 ($3.92, 0 progress). The error-streak guard stops re-burning it the same day, but the tsc error needs a scoped fix, not more loop passes.
- **auctus-content** is on HOLD until the 287-reel backlog gets posted. Firing it more does nothing, by design.

## Separate finding: today's nightly pass did nothing

`JARVIS-Goal-Runner` ran its catch-up at 09:39 (the box was asleep at 02:00) and ended `0xC000013A` (killed). The aston iteration it started at 09:43 died at 09:49 with no result envelope, so **its spend never reached the ledger** and there are zero lane=loop lines on 10-22. The killer is not identified: autoresearch ran at 09:42 and spent $0. The watcher would have re-driven the three short goals from 10:07 onward.
