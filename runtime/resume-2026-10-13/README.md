# Resume 2026-10-13: supervisor runbook

Written by JARVIS session jarvis-8d (2c67e79c), 17:55 ET. Read this first if anything below dies.

## What is running (as of 17:52 ET)

| Session | Peer name | Process | Transcript |
|---|---|---|---|
| Overnight + today's threads | `Overnight and Prism threads` | claude pid 33676 (bg) | 16ba7e0e-…jsonl |
| PRISM | `PRISM` | claude pid 29600 (bg) | b9eff082-…jsonl (20 MB) |

Inside 16ba7e0e, 7 resumed subagents plus 1 nested agent were all writing as of 17:52: ig-saves (ferrari), reel-studio (anvil), friday (stark), berkshire-backtest, launch-kit (anvil), job-feed (bugatti), career-changers (ferrari) + its channel-evidence helper. Each has a brief in `briefs/` and a progress log in `progress/`.

The "crash" at ~17:26 was the user's view of the session, not the session itself: the background process and its agents kept running.

## What actually kills sessions here

C: drive full. It hit 155 MB free at ~17:35 (5.8 GB at 16:55), the same failure as 10-12. Free RAM also dipped to 126 MB when siblings peaked. A watchdog in jarvis-8d alerts at disk < 800 MB or RAM < 500 MB.

Rules sent to both sessions at 17:50: run nothing heavy unless C: has 2 GB free and RAM has 1.2 GB free; spawn no new subagents; at most 2 heavy processes at once; delete scratch artifacts once used; keep progress files current.

## If a session dies

1. Confirm it's dead: `Get-Process -Id <pid>`, the transcript mtime, and `ListAgents`. Do not relaunch a live writer.
2. Check `(Get-PSDrive C).Free` first. Below 2 GB, free space before restarting anything.
3. Relaunch only the dead tasks, one at a time, from `briefs/<task>.md`. The resume point is the last line of `progress/<task>.md`.

## Needs Kenneth (cannot be done autonomously)

- Fix the disk for good. CORRECTED 19:50: do NOT fix pagefile.sys at 8 GB. About 33 GB is committed on 16 GB RAM (see STATUS.md "Box"), and an 8 GB cap limits commit to about 24 GB, so apps would crash. The pagefile regrows because too many apps are open: 49 msedgewebview2 (3.2 GB), Highlight 1.8, Comet 1.6, Cluely 0.7. Close those, or uninstall the unused apps on the 10-12 space map.
- Overnight items blocked on classifier denials: the eclub sends (external send) and the altego-yellow deploy. These need his explicit go-ahead; don't route around them.
