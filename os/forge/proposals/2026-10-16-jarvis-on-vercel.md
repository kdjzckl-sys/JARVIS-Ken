# JARVIS on Vercel: recommendation

**Date:** 2026-10-16
**From:** ANVIL (forge). Routed by OUTCRY: os/career/routed/2026-10-16-jarvis-on-vercel.md
**Ask (Kenneth, verbatim):** "I want my jarvis on vercel so it can run faster"
**Status:** recommendation only. Nothing built, nothing deployed.

## Answer

Don't move it to Vercel. JARVIS is slow because this box has run out of memory, not because of where the cockpit is hosted. Vercel would make one read-only page fast and leave every agent run exactly as slow as it is now. Fix the box first (option A, about 15 minutes, $0), then re-measure.

## What I measured (2026-10-16, afternoon)

| Reading | Value |
|---|---|
| Free RAM | 1,331 MB of 15,817 MB |
| Commit charge | 28,722 / 29,767 MB (96.5%), so the pagefile is doing the work |
| C: free | 4.1 GB (the pagefile grows into this) |
| :3001 cockpit process | already `next start -p 3001`, a **production** build |
| /api/status, /os, /os/forge, /network, /dash | **0 bytes in 20 s, every route** (/dash also 0 bytes in 60 s) |
| `Get-Process` on the cockpit pid, and a plain `ls` of jarvis-ui/ | each stalled for more than 60-120 s |
| jarvis MCP server | failed to connect within its 30 s timeout this session |
| Cockpit pid 23064 (started 13:43) | **working set 16 MB against 190 MB private**: Windows has paged the server out almost entirely, so every request first has to page it back in from disk. CPU was flat (idle-blocked, not busy). |
| Biggest holders | Chrome ~2.1 GB across its top 5 processes, 3x claude ~1.2 GB, Outlook 406 MB, Grammarly 328 MB, Highlight 293 MB, 24 node processes 1.3 GB |

Two things follow from this:

1. OUTCRY's lever (a), "move to a production build", is **already in place**. The cockpit runs `next start`, so there's no dev-compile time left to cut.
2. A production Next server that can't return a single byte in 20 seconds is starved, not slow. The shell hangs the same way. Anything hosted on this box hangs with it, and agent runs, `claude -p` dispatches and scheduled tasks all run on this box whatever happens to the cockpit.

## Options

### A. Relieve the box (recommended, do first)
- **What:** reboot, which is the only thing that shrinks pagefile.sys (it was 21.6 to 23.1 GB in earlier readings). Run `powercfg /h off` as admin to free about 6.2 GB of disk. Close the always-on extras (Grammarly, Highlight, Outlook when it isn't needed, stale claude windows). Keep Chrome tabs down. Keep the standing seat cap: no more than 2 seats in parallel under ~1.5 GB free.
- **Cost:** about 15 minutes, $0, no code.
- **Speed gain:** the cockpit goes from hanging to answering, and it was tuned for sub-300 ms on a healthy box. It also speeds up the agent runs, render jobs and scheduled tasks, which no hosting change touches.
- **Risk:** none. It comes back if memory creeps up again, so it's a habit and not a one-time fix.
- **Structural version:** this is a 15.8 GB machine carrying a 30-task fleet, Chrome-over-CDP, several Claude seats and Next servers. If commit charge regularly sits above 90%, the durable fix is more RAM, if this laptop can take it (not checked), or moving the scheduled fleet onto a second always-on box. That's a capital call for Kenneth, not something ANVIL can stage.

### B. Tailscale-only cockpit (already live)
- **What:** `pf5j1vpp.tailbd7b13.ts.net:8080` already gives phone access with no public exposure.
- **Cost:** $0, nothing to build.
- **Speed gain:** **none on its own.** It's the same box behind a tunnel. It gives remote access, not speed, and becomes fast for free once A is done.

### C. Vercel cockpit + Neon state mirror + ultron gate
- **What:** a scheduled exporter pushes areas/, the contact markdown, agent-usage.log and the loop state into Neon. A Vercel build of jarvis-ui reads from Neon instead of the filesystem, and an auth layer sits in front of it.
- **Cost:** several days of stark build (exporter, a data layer swap across every file-reading route, auth). Then an ultron audit, which is a hard gate because it puts the full contact CRM and Kenneth-identifying data on a public URL. Putting Class A state in a cloud database for the first time is also a hard-to-reverse architecture call, so it probably goes to `/board` and not just ultron. On top of that, Vercel plan and auth costs, and one more system to keep in sync.
- **Speed gain:** page loads would be fast. But the page is **read-only and stale** by the length of the snapshot interval. Every write path (goals CRUD, notes, mark_posted, the flag-answer relay, dispatch) has to reach back to this box, so either those break or you build a write-back channel, which is a second auth surface. **Zero gain for agent runs, voice, `claude -p` or scheduled work**, which is most of what "JARVIS" does.
- **When it would make sense:** if Kenneth needs to see JARVIS state while this box is asleep or off (it has died on battery twice, 10-07 and 10-08). That's a reason based on availability, not speed, and it should be argued on that basis.

## Recommendation

Do A today. Re-measure the cockpit on a healthy box (`curl -w %{time_total}` on /dash and /api/status). If it's still above ~1 s with RAM free, that's a code problem for stark in fix mode, and hosting won't fix it. Keep B as the remote path. Open C only if the real need turns out to be "available while the laptop is off", and then send it through ultron and probably `/board`.

## Open (needs Kenneth)
- **What felt slow:** cockpit pages, agent runs or the voice path? Today's measurement says all three share one cause, but his answer decides whether C is ever worth scoping.
- **The reboot and the admin `powercfg /h off`** are his to run. ANVIL did not kill or restart anything.
