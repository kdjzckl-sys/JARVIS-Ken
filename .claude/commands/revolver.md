---
description: The free-tier LLM pool — see chamber health, check what a payload would leak, measure which chamber is best per task, and stage a new firing order. Never routes Class A.
---

# /revolver

Front door to the free-tier chamber pool. Read `routing/REVOLVER.md` first — it is the constitution and it binds this run.

Argument (optional): `status` (default) · `doctor` · `guard <file>` · `eval` · `rank` · `ledger` · `promote <workload>`

$ARGUMENTS

---

## Before anything

1. Read `routing/REVOLVER.md` — the two fail-closed gates, what the revolver does *not* unlock, how the council picks a chamber.
2. Run `node bin/revolver/cli.mjs status` and read it before forming an opinion.

Do not start recommending routes before step 2. A routing argument without the current chamber health in front of it is a guess.

## The one thing to say out loud every time

**All 13 production loops are Class A. The revolver routes none of them.** If the ask is "cut the loop bill with free models," the answer is no — and the reason is the data, not the plumbing. The only free route that could ever carry a Class A loop is `local-ollama`, because nothing leaves the box. Say this before discussing savings, not after.

---

## Modes

### `status` (default)
Chamber health, quota burn, and which chambers are blocked and why. Report:
- how many chambers are live vs. blocked, and the specific blocker for each
- any chamber cooling down, and what tripped it
- `runtime/revolver/usage.jsonl` totals via `node bin/revolver/cli.mjs ledger --days 7`

Flag any chamber whose `limits.verified` is `false` and that has carried real traffic — an unverified limit that is now load-bearing is a pending 429.

### `doctor`
`node bin/revolver/cli.mjs doctor`. Live-probes every live chamber/model with a fixed public prompt.

A FAIL is a real finding, not noise: the model id drifted, the key died, or the free tier changed. Model ids change silently and a wrong id looks exactly like an outage. Update `chambers.json` — put the dead id in `denied_models` **with the reason and the date**, so nobody re-adds it in six months.

### `guard <file>`
`node bin/revolver/cli.mjs guard --file <path>`. Answers "would this payload leave the box."

Use it on real payloads before promoting any workload. If a payload only passes with `--allow`, that workload is not Class B — say so plainly rather than adding allowances until it goes green.

### `eval`
```
node bin/revolver/eval.mjs
powershell -NoProfile -ExecutionPolicy Bypass -File bin/revolver/judge.ps1 -EvalDir runtime/revolver/evals/<stamp>
```
Free chambers do the work; one anonymized Opus pass scores the rubric tasks. Report the deterministic pass rates and the judge scores separately — they measure different things and averaging them hides which one moved.

Before a judge's stated reason moves a rank, mechanically verify any checkable fact it asserts (bytes, sections, JSON validity, length). The rubric must state that non-ASCII typography is valid output — an LLM judge has penalized valid Unicode before.

### `rank`
`node bin/revolver/rank.mjs --eval-dir <stamp>` — stages a proposed firing order.

**Never pass `--commit` yourself.** Show the proposal, name what changed and on what evidence, and hand Kenneth the command. The council stages; Kenneth ratifies (`routing/COUNCIL.md` §4).

### `promote <workload>`
Propose moving a workload onto a revolver route. Every one of these is required before you recommend it — a missing item is a no, not a caveat:

1. **A named reason the input is non-sensitive.** "Probably fine" is Class A (`COUNCIL.md` §2).
2. **A guard run on a REAL payload**, not a sample you wrote to pass.
3. **An eval showing the chosen chamber holds quality** on that fit.
4. **What checks the output.** A free chamber is acceptable for extraction only behind a deterministic gate — the 2026-08-17 run found three of four chambers fabricating a field they were told to leave null.
5. **What happens when the pool is empty.** Exit 4 is not a fallback. Name the behaviour.

Write the proposal into `routing/policy.json → revolver.candidates`. Do not touch `bin/loops/configs/`.

---

## Hard rules (repeat, do not soften)

- Class A never reaches a hosted chamber. Not overridable.
- The guard runs on every call. Credential rules are never allowlistable.
- No global `ANTHROPIC_BASE_URL`. Per-workload, opt-in, direct HTTPS.
- No silent fallback to Claude. An empty pool fails loudly.
- Ultron audits the lane before it carries production traffic (`CLAUDE.md` §6).
- The estimated saving is an estimate. Never report it as a measurement.
- Never fabricate a chamber's limit, latency, or pass rate. If it is not in an eval directory or the ledger, say it is unmeasured.
