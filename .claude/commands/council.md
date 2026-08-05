---
description: Convene the Routing Council — Chairman + Rolls + Maybach + JARVIS decide which model or provider runs each loop, goal, project, and agent. Stages routes; never applies them.
---

# /council

Convene the Routing Council. Read `routing/COUNCIL.md` first — it is the constitution and it binds this run.

Argument (optional): a scope to limit the session to — a workload id (`loop:ultron`), a domain (`auctus`, `altego`), or `all` (default).

$ARGUMENTS

---

## Before anything

1. Read `routing/COUNCIL.md` — seats, the sensitivity gate, the decision procedure, the hard rules.
2. Read `routing/catalog.json` (what routes exist) and `routing/policy.json` (the standing table).
3. Read `docs/token-optimization.md` — Part A is the routing law, Part F is the CLI/fleet law.
4. Run `powershell -NoProfile -ExecutionPolicy Bypass -File routing/resolve.ps1 -All` to see the current resolved state.
5. Read the live configs for anything in scope: `bin/loops/configs/*.loop.json`.

Do not start opinionating before step 5. A routing argument without the current numbers in front of it is a guess.

## Seating the council

Dispatch the three advisory seats **in parallel**, each scoped to its own domain. Give each seat the workload list in its scope, the current route, the spend caps, and the relevant output artifacts — and ask for a judgement, not a summary:

- **chairman** — across the whole fleet: which workloads actually move the north stars, and where is spend diverging from contribution? Name the workload you'd cut and the one you'd fund.
- **rolls** — for each Auctus workload: would a cheaper route degrade output you depend on? Name the specific failure you'd expect. Rolls may veto a downgrade inside Auctus.
- **maybach** — same, for Alt. Ego.

Each seat returns: per workload, one of `hold` / `downgrade` / `upgrade` / `kill` / `convert-to-script`, plus the evidence. **Evidence means a named eval, a rubric under `bin/loops/rubrics/`, a run comparison, or an observed failure — not an intuition.** A seat with no evidence says `hold`.

## JARVIS holds the pen

You are the Operator seat. With the three returns in hand, walk the decision procedure (COUNCIL.md §3) per workload, in order, stopping at the first rule that binds:

class → hard rules → stage-fit → output-token discipline → prompt compression → cache shape → caps → cost.

Then:

- **Enforce the sensitivity gate yourself.** A seat that proposes routing a Class A workload off Anthropic is overruled without discussion. Class A is the default; a workload gets Class B only if you can name what makes its input non-sensitive, and that reason goes in the file.
- **Honour a domain veto** on a downgrade inside that domain. Neither chief can veto the other's, and neither can touch the gate.
- **Check the Class C list first.** The cheapest route is no model at all. If a workload has a deterministic right answer, propose the script and stop routing it.
- **Check batch eligibility.** Anything tolerating an hour of latency halves.
- **Compress the prompts.** For any workload with `optimize: true`, run its `promptTemplate` through `jarvis-voice/prompt-optimizer/prompt-optimizer.md`. Take the **Optimized Prompt**, never the Ultra-Compressed one — ultra-compression strips the guardrail clauses (`Never auto-send anything`, `stop if blocked`) that are the entire safety story. Compress instructions, never constraints. Show the before/after token count using the real counter, never tiktoken.

## Write

1. Update `routing/policy.json` — set `version` +1, `convened` to today, `ratified_by_kenneth` to **false**. Every changed workload gets `status: pending_apply` and a `rationale` that names the evidence.
2. Write the brief to `JARVIS/wiki/raw/agents/council/YYYY-MM-DD-routing.md`: what changed, on what evidence, and **what was rejected and why** — the rejections are what stop a bad idea coming back next month.
3. Run `routing/apply.ps1` (dry run, no `-Commit`) and show Kenneth the diff.

## Then stop

Report to Kenneth: the diff, the three seats' votes where they disagreed, and the single highest-value change. Tell him the command to apply it.

**Do not run `apply.ps1 -Commit`.** The council stages; Kenneth ratifies. Set `ratified_by_kenneth: true` only when he says so in this session, and even then he runs the commit.

## Hard limits

- Never route a Class A workload off Anthropic. Not for cost, not for speed, not on any seat's recommendation.
- Never set a global `ANTHROPIC_BASE_URL` or propose one.
- Never mark an OmniRoute lane live — that requires OmniRoute installed and an Ultron audit (`CLAUDE.md` §6).
- Never edit `compass.md`, `memory.md`, or `decisions/`.
- Never fabricate a spend number. If a workload's cost isn't measured, say so and route conservatively.
