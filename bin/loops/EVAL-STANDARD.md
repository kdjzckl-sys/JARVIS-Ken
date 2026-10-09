# EVAL-STANDARD — the standing quality gate for loopable agents

Companion to `LOOPING.md`. `LOOPING.md` says *how* to loop; this says *when a loop is allowed to go green*. The rule is one line:

> **A loop never declares "done" on a fact it didn't check or a judgment it didn't score.**

That closes the two failure modes JARVIS has actually been bitten by: the false-green `.tsbuildinfo` gate (a binary gate lying about "done") and taste agents that couldn't be looped at all because "good copy" isn't a boolean.

## Two gate types — pick by what "done" means

| If "done" is… | Use | Exit contract |
|---|---|---|
| **a fact** (compiles, boots, lead validates, tests pass) | a **binary gate** (`gates/*.ps1` / validator) | exit 0/1 on the fact |
| **a judgment** (copy, research, strategy, a draft) | an **eval gate** (`gates/eval-gate.ps1` + a rubric) | exit 0 only when the weighted rubric score clears threshold |

Both **fail closed**: no artifact, empty output, judge error, or ambiguity → exit 1. A loop going green on ambiguity is a fabrication (CLAUDE.md rule 10).

## The standard: every loopable judgment agent ships a rubric

If an agent produces output Kenneth *acts on* and you want it loopable, it needs a rubric in `rubrics/<agent>-<surface>.rubric.json` and a config in `configs/<agent>-<surface>.eval.loop.json`. Start from `templates/rubric.template.json`. The rubric IS the contract — the loop multiplies whatever it measures, so anchor every criterion at 90/60/30 and make each guide falsifiable.

Every content or copy rubric carries a `sourcing` criterion with a floor, copied from `aston-content.rubric.json`: a figure, statistic or client scenario presented as real is cited or labeled illustrative, and an invented client story scores 0 and fails the gate on its own. A content rubric without it is not loopable, because a loop that scores specificity but not provenance converges on confident invention.

### Coverage today

| Agent / surface | Rubric | Loop config | Working dir | State |
|---|---|---|---|---|
| aston — Auctus content | `aston-content.rubric.json` | `aston-content.eval.loop.json` | `areas/content/auctus` | **live (reference impl)** |
| ford — research/intel briefs | `research-quality.rubric.json` | `ford-research.eval.loop.json` | `areas/content/research` | **wired** (read+reflect) |
| nissan — high-stakes drafts | `nissan-draft.rubric.json` | `nissan-draft.eval.loop.json` | `areas/content/nissan` | **wired** (read+reflect) |
| ferrari — Alt. Ego content | `ferrari-content.rubric.json` | `ferrari-content.eval.loop.json` | `areas/content/altego` | **wired** (read+reflect) |
| mercedes/bugatti/spotter/vision — intel briefs | `research-quality.rubric.json` (reuse) | — | — | copy `ford-research`, repoint `agent` + working dir |
| midas/pagani — Alt. Ego content | `ferrari-content.rubric.json` (reuse) | — | — | copy `ferrari-content`, repoint `agent` + working dir |

Each wired loop has: a config (read side), a lessons ledger `lessons/<agent>-<surface>.md` the agent obeys before every run, a row in `reflect-content.ps1` `$Loops` (weekly write side), and a BOM-less `performance.jsonl` GT store. To launch: drop a `BRIEF.md` in the working dir and run `agent-loop.ps1 -ConfigPath <config> -ProjectDir areas\content\<dir>`.

To wire a new one: copy the nearest config, point `agent` / `promptTemplate` / the gate's `-Rubric` at the target, create the working dir (`drafts/`, `archive/`, empty `performance.jsonl`) + a `lessons/<agent>.md` ledger, and add a `$Loops` row. `-MaxAgeHours` is already set so a daily loop can't go green on yesterday's artifact.

## Verify-by-default (the seam-1 tie-in)

Research/intel output has a gate *before* the rubric: **claims**. The `research-quality` rubric rewards a brief that separates confirmed from unverified and prints a `VERIFY:` line. That line is the handoff to the `verify-claims` workflow — N independent skeptics refute each load-bearing claim; majority-refute kills it. Run it on anything that drives money or reputation before Kenneth acts. Eval scores *how good the writing is*; verify-claims tests *whether the facts survive an attack*. Decision-grade output clears both.

## Observability

`loop-health.ps1` reports which loops ran, stalled, or died silently; `reflect-*.ps1` feed lessons back into `lessons/<agent>.md` (a `[GT]` real-outcome lesson overrides a judge-taste lesson). A loop with a rubric but no reflection improves its score without improving its craft — keep both wired.
