# The Engineering Bench (forge OS)

ANVIL's panel of computer-science specialists. Point it at one target: a bug, a slow surface, a design question or a code path. A CLERK maps the target. 2–4 lens seats diagnose it in isolation. One skeptic per seat tries to refute that seat's findings. A scribe writes one brief with the fix queue for stark and the security items for ultron. **Read-only.** The bench diagnoses; stark fixes; ultron gates.

Built 2026-11-06 on Kenneth's ask: "a workflow for anvil where he launches agents very versed in computer science engineering", "make sure everything runs with zero lag or latency on the local host".

## The latency contract
"Zero lag" isn't a measurable target. These are:
- **SLO:** cockpit `GET /api/status` (:3001) answers **warm in under 1000 ms**. `preflight.py` measures it before every run, and the scribe measures it again after.
- **The bench never becomes the lag.** Subagents run inside the ANVIL seat's process, not as new ~1.4 GB seats. What hurts localhost is concurrency and the heavy commands agents run. So the preflight sets concurrency (1, 2 or 4, or HOLD) from free RAM, commit, C: free and cockpit latency. One limiter in the workflow enforces it across every seat, skeptic and the scribe. And the seat contract bans `next build`, `npm run *`, a full `tsc`, `eslint .`, test suites, dev servers and repo-wide searches.
- **What the bench can't fix:** on 2026-11-06 the cockpit took 20–45 s cold because Windows had trimmed it to a 40 MB working set at 86–90 % commit. It took 787 ms warm. That's RAM headroom, not code. The levers are closing apps, restarting `JarvisVoice` when it leaks (2.45 GB after ~16 h), and keeping C: above ~3 GB so the pagefile can grow.

## How ANVIL runs it
Only when Kenneth asks for the bench or names `forge-eng-bench`. The Workflow tool needs that explicit ask.
1. `py -3 -I os/forge/bench/preflight.py --json`
   - exit **4 HOLD**: give Kenneth the numbers and the reasons, and launch nothing.
   - exit **3 DEGRADED**: the run is allowed at concurrency 1. Tell him the cockpit miss is itself a finding.
   - exit **0 GO**: concurrency 1, 2 or 4.
2. `Workflow({ name: "forge-eng-bench", args: { task: "<his words>", date: "YYYY-MM-DD", preflight: <the JSON>, target: ["path", ...], lenses: "auto" | "all" | ["systems", ...], max_lenses: 4 } })`. Only `task` and `preflight` are needed; without `preflight` the workflow spends one low-effort agent running it.
3. Read `os/forge/bench/runs/<date>-<slug>.md`. Hand the fix queue to **stark**, the security items to **ultron**, and any `needs_heavy_run` command to Kenneth to run with the box idle.

**Agent count:** 1 CLERK + N seats + up to N skeptics + 1 scribe, all on the session model. That's 10 at the default N = 4, and 14 with `lenses: "all"`. A seat that returns zero findings skips its skeptic.

## The six lenses (`lenses/<id>.md`)
| id | owns |
|---|---|
| systems | OS, memory/commit, paging, processes, I/O, event loop, latency |
| architecture | shared state and its single writer, queues/bus, retries, idempotency, supervision, failure modes, clocks |
| data | source of truth, Postgres/Neon/Supabase, migrations, query plans, file-backed state, atomic writes |
| web | Next.js App Router, client/server boundary, rendering, bundles, polling, caching, WebView |
| algorithms | contracts, edge cases, complexity vs real n, determinism, numerics, in-process races |
| reliability | SLIs/SLOs, health checks, gates that can't fail, torn artifacts, detection, rollback |

Security is deliberately not a lens. Every finding that touches auth, secrets, RLS, payments or a new MCP is routed to ultron with the bench's verdict attached, never adjudicated here.

## Rules the workflow enforces in code
- **Fail closed at the gate:** no preflight or HOLD means nothing launches.
- **Isolation:** seats never see each other. Two lenses landing on the same `path:line` get annotated as `corroborated_by`, never merged.
- **Only skeptic-confirmed findings reach the fix queue.** A dead skeptic leaves its seat's findings `unverified`, never confirmed.
- **No silent caps:** lenses dropped by `max_lenses`, failed seats and the agentType fallback are all logged and written into the brief's "could not resolve" section, which comes first.
- **A scribe failure loses nothing:** the compiled data comes back in the workflow's return value.
- `eng-seat` is registered at session start. A seat opened before `.claude/agents/eng-seat.md` existed falls back to the default subagent with the contract inlined by path. Its read-only tool list is then not enforced, and the brief says so.

## Files
`preflight.py` (gate; reuses `keeper.free_mb`, `keeper.revive_mb` → `bin/agents/ram-floor.json`, `handoff.commit_pct`) · `test_preflight.py` · `lenses/*.md` · `.claude/agents/eng-seat.md` (contract: CLERK / SEAT / VERIFY) · `.claude/workflows/forge-eng-bench.js` · `test_workflow.mjs` (Class C harness; `BENCH_WORKFLOW=<path>` runs it against a mutated copy) · `runs/` (briefs).

## Tests
`py -3 -I os/forge/bench/test_preflight.py` → 10/10. `node os/forge/bench/test_workflow.mjs` → 14/14. Mutations proving those greens can fail (2026-11-06): removing the limiter fails 2 tests, and disabling the HOLD gate fails 2.
