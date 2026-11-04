# push-relay: free phone push for JARVIS

Kenneth picked this on 2026-11-04 ("o1") over Web Push and ntfy. Claude Code's PushNotification tool reaches his phone
when Remote Control is connected, and the seats run with `--remote-control`. Push text goes through Anthropic only, so
Class A never leaves and no /board is needed. It costs $0 and has no new vendor.

## How a message gets to the phone
1. Any loop or script: `py -3 -I os/forge/push-relay/relay.py notify --from <source> "<one line>"`. It exits 0 even when
   the line is dropped for a cap or a dupe, so a caller never breaks on the relay.
2. The ANVIL seat keeps `relay.py wait` running in the background. It exits when new lines land and prints `PUSH <src>: <msg>`.
3. The seat calls PushNotification with each line, then re-arms `wait`. When Kenneth is at the terminal the tool skips the
   push as redundant, and the line shows in the seat's chat instead.

## Guards
One line, 200 chars max. Same source + message within 30 min is dropped. At most 6 per source per hour and 20 a day overall.
At most 5 lines per wake (4 plus "N more queued"). One watcher at a time, with a live-pid lock that never signals the pid.
State (outbox, cursor, lock) is in `%LOCALAPPDATA%\jarvis\push-relay`, outside the repo. The first arm starts at the end of
the outbox and never replays history.

## Limits
- **Needs a live ANVIL seat.** If the seat dies, the keeper revives it, and the seat re-arms on open (forge MEMORY).
  Lines queued in between are delivered on re-arm.
- **Claude Code can reap an idle background shell under memory pressure.** It did that to a RAM watch on 2026-11-04. Then
  `relay.py status` says `watcher: NONE` until the seat re-arms.
- **The laptop has to be on**, same as everything else.
- **Nothing calls `notify` yet** except the end-to-end test. Which events deserve a buzz is Kenneth's call (see below).

Tests: `py -3 -I os/forge/push-relay/test_relay.py`, 14/14. Mutation check 2026-11-04: 10/10 caught against a passing control
(dedupe, source cap, daily cap, history replay, batch cap, cursor advance, length cap, source check, live-watcher lock,
newline collapse). One mutant is deliberately not run: swapping the ctypes liveness check for `os.kill(pid, 0)` terminates
the pid on Windows, and the test probes its parent. `test_pid_check_does_not_kill` covers that property.

## Candidate sources (none wired; Kenneth picks)
keeper HELD (a seat stopped reviving after 3 tries), a new command-channel approval waiting, a kill check that came due, a
loop that failed twice in a row, battery under 20% with seats open.
