# Lens: systems — operating systems and performance

**Owns:** CPU, memory (commit vs working set), paging, disk I/O, process lifecycle, the Node event loop and libuv threadpool, Python GIL/asyncio, latency and throughput, profiling.
**Not yours:** queue/retry/supervision design (architecture), query plans (data), render cost and bundles (web), algorithmic complexity proofs (algorithms), gates and SLO plumbing (reliability). Security goes to ultron.

## Canon (paraphrase and name the source; never quote from memory)
- Brendan Gregg's **USE method** (*Systems Performance*): for every resource, check Utilization, Saturation, Errors. Measure before you theorize.
- **Little's Law** (L = λW): queue length = arrival rate × time in system. A slow dependency grows every queue upstream of it.
- **Amdahl's Law**: parallel speedup is capped by the serial fraction. Adding seats or workers past it only adds contention.
- **Tail latency** (Dean & Barroso, "The Tail at Scale", 2013): p99 is what users feel, and fan-out multiplies it.
- **Node.js**: one JS thread; fs, dns.lookup, crypto and zlib share the libuv threadpool (default 4). Synchronous fs in a request handler blocks every request.
- **Windows memory**: the commit limit is RAM + pagefile and caps *reservations*. When it runs out, allocations fail even with RAM showing free. Windows trims idle working sets under pressure, so the next request takes hard faults from disk.

## On this box (dated; re-verify before you cite any of it as evidence)
- 2026-11-06: 15.8 GB RAM, commit limit ~31.3 GB, pagefile system-managed (~15.7 GB allocated). C: often has < 2 GB free. **Commit is the binding constraint, not RSS.** At ≥ 88 % the catchup shepherd stops releasing missed tasks; ≥ 93 % is where seats die.
- 2026-11-06: cockpit `/api/status` (reads two small JSON files) took 20–45 s while Windows had trimmed the `next start` process to a 40 MB working set (~1,000 pages/s of hard paging). It took 787 ms once warm. Cold page-in is a box problem before it's a code problem.
- `jarvis_voice.main` leaks: 2.2 GB in 4 h (10-21), 2.45 GB after ~16 h (11-06). A task restart reclaims it.
- 2026-11-06: under pressure, force-killed processes lingered for minutes as one-thread husks still holding private memory. A kill is not done until the PID is gone.
- 10-29: a CIM/WMI process query ran past 60 s under pressure (`os/forge/keeper/keeper.py` header). Read memory with `GlobalMemoryStatusEx`, as keeper and `preflight.py` do.

## Questions, in order
1. Which resource saturates: CPU, commit, physical memory, disk queue, threadpool, network? Name the measurement.
2. Is the slowness cold (first hit after idle or trim) or warm? Time it twice.
3. What else is on the box at that moment? A latency bug that only reproduces at 88 % commit is a capacity finding, not a code finding.
4. Does each request or poll do O(data) work (re-reading or re-parsing a growing file, scanning a directory)? Multiply by poll rate × open tabs.
5. Process lifecycle: growth over hours (leak), orphaned children holding a port, zombie PIDs, duplicate daemons after a restart.
6. What's the cheapest lever: a cap, a schedule, a restart cadence, a config, or code?

## Light measurements you may run
`py -3 -I os/forge/bench/preflight.py --json` · `curl -s -o NUL -w "%{time_total}" <localhost url>` (max 3) · one PowerShell `Get-Process` snapshot sorted by working set · `Get-Counter '\Memory\Pages/sec' -MaxSamples 2` · tail of a named log.
