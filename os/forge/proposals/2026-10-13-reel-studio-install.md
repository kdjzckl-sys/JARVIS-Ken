# Staged install: the Reel Studio's one scheduled lane (Auctus), with its token estimate

From: ANVIL, 2026-10-13. NOT installed. Per the brief: no new scheduled task and no raised cadence; the exact command and its per-day cost are staged for Kenneth.

## The command (run it only after both gates below hold; it refuses otherwise)

```
powershell -NoProfile -ExecutionPolicy Bypass -File os\forge\reel-studio\install-studio.ps1          # check: exit 3 today
powershell -NoProfile -ExecutionPolicy Bypass -File os\forge\reel-studio\install-studio.ps1 -Apply   # install
```

It registers `JARVIS-Forge-ReelStudio-Auctus`: daily 21:40, StartWhenAvailable, IgnoreNew, 1h limit, `py.exe -I -B os\forge\reel-studio\studio.py run auctus`. 21:40 sits inside the evening window that `bin/reels/rerender-nightly.ps1` renders in, and both take the same `Global\JARVIS-Reels-Rerender` mutex, so they can never overlap.

Gates the installer checks (verified refusing, exit 3, 2026-10-13 18:30):
1. ultron's verdict `os/forge/audits/2026-10-13-reel-studio.md` = SHIP (brief: `os/forge/routed/2026-10-13-reel-studio-ultron-audit.md`).
2. a ratified `agent:aston-reel-studio` in `routing/policy.json` (proposal: `os/forge/proposals/2026-10-13-reel-studio-workloads.md`). `resolve.ps1` answers every unknown workload with `"status": "default"` and exit 0, so the installer requires ratified / applied / live.

Alt. Ego gets no task. Kenneth builds Alt. Ego reels; the studio runs for it on demand only (`py -I -B os/forge/reel-studio/studio.py run altego`).

## Per-day cost, measured on this box

| step | measured 2026-10-13 | ceiling |
|---|---|---|
| concept agent run (one per reel) | midas, claude-sonnet-5: 8 turns, 85.8K cache-write + 745.8K cache-read + 5.5K output (4.3K thinking) = **$0.548**. The first attempt, before the order was tightened, hit the then-$1.00 ceiling at 13 turns (172.6K write + 684.4K read + 15.2K output = $1.02) and wrote nothing. | $2.00 per run (`-MaxBudgetUsd`, the ratified midas lane ceiling) |
| sourcing judge (one per reel that passed the Class C pre-pass) | claude-opus-5, 1 turn: $0.68 (10-13), $0.66 / $0.65 / $0.66 (10-14 set) | one `claude -p` call, max 3 turns |
| render, gates 1-3, packet, capture | Class C, $0 (Cloudflare FLUX stills are free tier) | - |

**Auctus lane, per day:** 1 reel/day at most = ~0.9M input-equivalent tokens (almost all cache-read) + ~6-15K output on Sonnet 5 for the agent, plus one Opus judge call (~$0.66). Expected ~$1.2-1.5/day, ceiling ~$2.7/day.
**Steady state while nothing is posted: $0/day.** The studio holds (`[HOLD]`, before any model call) once 2 packets sit unposted, so with 0 posts it makes 2 reels and then stops spending. It resumes only when `packet.py sync` sees a post in `areas/content/auctus/performance.jsonl`.
**Pool note:** aston has no `DailyBudgetUsd`, so the lane draws on the shared $30/day pool and the runner skips it (exit 0, `SKIPPED`) when the pool is spent. The studio reads that as DEFERRED (exit 3) and never passes `-IgnoreBudget`. On 2026-10-13 the pool was already at $31.48 by 18:13.
