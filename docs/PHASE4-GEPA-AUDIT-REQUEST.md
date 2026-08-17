# Ultron audit request — GEPA (LEARNING-SPEC Phase 4)

**Status: STAGED, NOT INSTALLED. Nothing has been fetched, unpacked or executed.**

`bin/loops/optimize.ps1 -Engine gepa` refuses to run and points here. This document is
the audit scope. Per CLAUDE.md §6, third-party code entering the stack is pinned to a
version and audited by Ultron *before* it lands — the same gate as any MCP server, and
the same shape as the NO-GO Ultron already returned on `agent-browser`.

---

## 1. What it is and why it is wanted

[`gepa-ai/gepa`](https://github.com/gepa-ai/gepa) — reflective evolution of text
artifacts against a metric. It reads execution traces, reflects on failures, and
evolves candidates along a Pareto frontier.

In this repo the "text artifacts" are files that already exist and are already
hand-tuned: `.claude/agents/<agent>.md` and the `promptTemplate` in
`bin/loops/configs/*.loop.json`. The metric already exists too: `gates/eval-gate.ps1`
plus a rubric, fail-closed.

GEPA supplies exactly one thing this repo does not have: **the search strategy** — how
to propose the next candidate. Everything around it (frozen-region enforcement, the
replay metric, the ratification gate, the staging directory) is built, local, and
verified. That is deliberate: if the audit returns NO-GO, Phase 4a still has its safety
scaffolding and simply lacks a candidate generator, which a hand-written mutation
operator could fill without any third-party code.

## 2. Why it is not urgent

The cost case for GEPA rests on replaying stored artifacts instead of re-executing
agents. **Today the only lanes with replayable prose artifacts are the four content
lanes, and all four `performance.jsonl` files are 0 bytes.** The decision lanes
(bmw 860, dyno 859, hunter 43) record verdicts about a shared snapshot, not documents
— `optimize.ps1` refuses them for that reason.

So a GO today unlocks nothing. The audit is worth running **when a content lane has
real rows**, not before.

## 3. Audit scope

### 3a. Supply chain
- Pin to a **commit SHA**, never `main`, never a floating branch archive. A
  `pip install .../archive/main.zip` style install is a floating head and violates
  CLAUDE.md §6 outright.
- Full transitive dependency tree, with CVE status on each.
- Does the install fetch any binary at runtime? An unauditable fetched binary with no
  checksum is what earned `agent-browser` its NO-GO. Same test, same answer if so.
- Does anything phone home, collect telemetry, or read credentials from the
  environment?

### 3b. The model surface — this is the Class A question
- `task_lm` and `reflection_lm` must both be **pinned Claude model ids**, never bare
  aliases (an alias that shifts under a Class A workload is a silent re-route) and
  never a non-Anthropic provider.
- Confirm GEPA cannot be configured to route a prompt off Anthropic — by config file,
  environment variable, or default. **Every workload this touches is Class A**: agent
  definitions carry prospect PII patterns, Alt. Ego positioning, and the guardrail
  clauses themselves. Class A never leaves Anthropic, for any cost or speed argument,
  from any seat.
- Confirm the artifacts it reads (traces, stored briefs) cannot be written to a
  third-party endpoint as part of "reflection".

### 3c. The self-modification surface — the one that actually worries me
This is the first component in the stack whose *purpose* is to rewrite the files that
constrain agent behaviour. The relevant precedent is Ultron's own 2026-07-31 finding:
the goal-loop gate command lived in the file the agent could rewrite, so a compromised
agent could clear its own gate. **An agent that can edit its own `.md` can delete its
own constraints.**

Verify, by reading `optimize.ps1` rather than trusting this description:
- `-Commit` is inert while `optimize.control.json` has `ratified_by_kenneth = false`,
  and **nothing in the fleet can set that flag** — no agent, no loop, no hook.
- Frozen regions are **fail-closed**: an agent file with no `<!-- FROZEN:START -->`
  marker is refused outright, rather than treated as "nothing to protect".
- The frozen-region check is an **assertion with a self-test**: every run tampers with
  a copy of region 1 and refuses to proceed unless the check catches it. Confirm the
  self-test cannot be trivially satisfied.
- `optimize.control.json` itself is not writable by any scheduled task or agent
  identity.
- Confirm the staged candidate directory (`bin/loops/staged/`) is never read as an
  agent definition by anything.

### 3d. Blast radius if it were compromised
Assume the worst: GEPA is malicious or subverted. What can it reach? It runs on the
box with Kenneth's user token, in a repo containing Supabase keys, client data and
every agent contract. Judge whether the ratification gate is a real boundary or merely
a speed bump, and say plainly which.

## 4. Decision

Ultron returns **GO** or **NO-GO** with findings ranked P0–P3.

**NO-GO is a perfectly good outcome and does not block Phase 4.** The local engine
needs no third-party code; it needs a candidate generator, which is a bounded piece of
work. Phase 4b (optimizing the curator prompts) is downstream of a *measured win* in
4a and is not in scope for this audit.

## 5. What must be true before the audit is even worth Ultron's time

- [ ] At least one content lane's `performance.jsonl` has real rows with distinct
      `.md` artifacts (Phase 1's last open item — blocked on Kenneth posting).
- [ ] A measured baseline score exists for the pilot agent on a held-out set, so a
      "win" can be distinguished from noise.
- [ ] Frozen regions are marked on **every** agent that would be optimized, not just
      the `aston` pilot.
