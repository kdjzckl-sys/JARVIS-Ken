# Routed to ANVIL: jarvis_voice.main leaks ~1.5–2 GB an hour, and it's the root of today's localhost lag

**Routed by JARVIS on Kenneth's instruction** ("make sure everything runs with zero lag or latency on the local host", 2026-11-06). Forge owns `areas/jarvis-voice`.

## What was measured today (private bytes of the `pythonw -m jarvis_voice.main` interpreter)
| Instance started | Measured | Private MB | Elapsed |
|---|---|---|---|
| 11-05 18:42 | 11-06 ~10:35 | 2,450 | ~16 h |
| 11-06 11:25 (a restart replaced JARVIS's 10:41 restart; cause unknown) | ~14:00 | 2,146 | ~2.5 h |
| 11-06 15:04 (JARVIS restart) | 16:15 | 2,147 | 71 min |
| 11-06 16:16 (JARVIS restart) | ~17:50 | 2,446 | ~95 min |

On 10-21 the same daemon reached 2.2 GB in 4 h (memory "c-drive-space-map"). Today it's 2–3× faster.

## Why it matters
On a 15.8 GB box at 86–95 % commit, this one process is the swing factor. Each time it passed ~2 GB, Windows trimmed the cockpit to a 40 MB working set and `/api/status` took 20–45 s (memory "cockpit-cold-pagein-latency"). Each restart dropped commit 4–7 points (89.7 → 82.5 %, 92.8 → 86.3 %). It also blocked two cockpit rebuilds and ANVIL's own mutant run.

## What ANVIL should do
1. Find the leak; don't just schedule restarts. Good first move: the Engineering Bench, systems lens + architecture lens on `jarvis-voice/`, once preflight says GO. Or inline: `tracemalloc` snapshots 10 minutes apart on a dev instance, and diff the top allocators. Candidates to check first, as hypotheses: an unbounded in-memory history/queue, the StatusBus buffer, re-loaded audio/VAD models per request, the Hermes/agent subprocess pipes.
2. Until it's fixed, decide the stopgap and tell Kenneth: an hourly scheduled restart, or a memory-ceiling self-restart inside the daemon. That's a change to a scheduled task, so it's his OK.
3. Note that a restart at 11:25 replaced JARVIS's 10:41 restart. Find out what triggered it (watchdog? crash?).

## Known / unknown
- Known: the numbers above, measured with `Get-Process` PrivateMemorySize64; a `Stop-ScheduledTask` + `Start-ScheduledTask JarvisVoice` restart reclaims it.
- Unknown: the allocator, whether it scales with requests or with time, and whether the 11:25 replacement was a crash.
