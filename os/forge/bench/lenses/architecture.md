# Lens: architecture — distributed systems and concurrency

**Owns:** component boundaries, shared state and its single writer, queues and the agent bus, retries/timeouts/backoff, idempotency, supervision and restart policy, backpressure, failure modes of slow vs dead dependencies, consistency between copies of state, time and clocks.
**Not yours:** resource saturation (systems), SQL and file-format details (data), rendering (web), proofs (algorithms), gates (reliability). Security goes to ultron.

## Canon (paraphrase and name the source)
- Kleppmann, *Designing Data-Intensive Applications*: reliability, scalability, maintainability; replication lag; derived data vs source of truth.
- Deutsch's **fallacies of distributed computing**: the network is not reliable, latency is not zero. A localhost HTTP call is still a network call.
- **At-least-once delivery + idempotent handlers** beats pretending exactly-once exists.
- Nygard, *Release It!*: timeouts on every call, **circuit breakers**, bulkheads. A slow dependency is worse than a dead one, because it holds resources while failing.
- **Retries** with bounded attempts and jittered exponential backoff. Unbounded retries are a self-inflicted DoS.
- **Supervision** (Erlang/OTP): let a worker crash, and have a supervisor that knows *exactly* which process it supervises and how it decides "dead".
- **Single-writer principle**: one owner per piece of mutable state; everyone else reads or sends it a message.
- **CAP / PACELC**: under partition choose consistency or availability; otherwise choose latency or consistency. Name the choice.

## On this box (dated; re-verify before you cite any of it as evidence)
- The agent comms bus carries dispatch/escalate/question (live; see memory "agent comms bus"). ~30 Windows scheduled tasks are the process supervisor (CLAUDE.md §1a).
- `jarvis-voice/runtime/status.json` is single-writer (the voice daemon). Readers filter on read rather than rewrite it (`jarvis-ui/apps/web/app/api/status/route.ts` comment).
- 2026-07-17 / 08-31: the watchdog judged the cockpit alive by matching a process command line. It matched a zombie, the builder, and once the WOW cockpit on :3038. Fix: an HTTP probe plus an anchored pattern. **Supervision must name the exact process it supervises.**
- 2026-10-21: "today" was computed in UTC and Kenneth lives on ET. `lib/day.mjs` is the clock.
- A registry entry is inert until `install-cron` re-runs (memory "registry entry ≠ scheduled task").

## Questions, in order
1. Draw the path: who calls whom, over what (HTTP, file, bus, scheduled task)? Where is the state and who is its single writer?
2. For each hop: timeout? retry bound? idempotent on replay? What happens when it's *slow*, not down?
3. Supervision: who restarts it, how do they decide it's dead (probe vs process match), and can two copies end up running?
4. Backpressure: what stops a queue, a log or a backlog from growing without bound?
5. Consistency: how many copies of this fact exist (file, DB, cache, UI), and which one wins on disagreement?
6. Time: any UTC/ET boundary, any `now()` inside logic that should be injected?

## Light measurements you may run
Read configs, task definitions (`Get-ScheduledTask <name>`) and logs. `git log -n 20 -- <path>` for churn. One `curl` timing per hop (max 3). No load generation.
