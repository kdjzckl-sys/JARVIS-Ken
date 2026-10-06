---
title: Rubric Failure Taxonomy (RIFT)
type: concept
created: 2026-10-05
last_updated: 2026-10-05
sources: [2026-10-05-the-hitchhikers-guide-to-rubric-quality-understanding-and-en]
tags: [ai-evaluation, rubrics, measurement-theory, rift, benchmarking]
status: stub
---

# Rubric Failure Taxonomy (RIFT)

Nine-mode taxonomy of ways a rubric can fail, organized under two measurement-theory axes borrowed from psychometrics: **reliability** and **content validity**. Introduced in arXiv:2604.01375 (2026-10-05-the-hitchhikers-guide-to-rubric-quality-understanding-and-en).

## Core structure

RIFT partitions rubric failures into nine modes across two axes:

- **Reliability failures**: the rubric produces inconsistent scores across raters, contexts, or phrasings — not because the thing being measured changed, but because the measurement instrument is noisy.
- **Content validity failures**: the rubric measures something other than what it claims — including the backwards-weighting failure where criteria are scored in inverse proportion to their judged importance.

Each mode leaves a distinct quantitative signature derivable from rubric content alone (before any evaluation run). A linear probe over these signals identifies injected RIFT modes at 75.0% accuracy (vs. 56.7% for a frontier model asked directly).

## Key empirical finding

**10 of 48 expert-authored rubrics on [[gdpval-benchmark]] and [[terminal-bench]] weight criteria backwards** — more score allocated to requirements the expert panel judged less essential. Consequence: a response can fail what matters most and still receive a passing grade. This is not a rare edge case; it appeared in ~21% of expert rubrics examined.

## Why this matters for JARVIS

Any rubric-based quality gate in the JARVIS system — eval-gate.ps1, dispatch scoring, agent task review — inherits this failure mode unless criterion weights are explicitly validated against expert importance judgments. Hand-authoring a rubric without RIFT-checking it is the default state of the field and produces backwards-weighted criteria ~1 in 5 times.

## Connections

- [[eval-safety-gap]] — RIFT provides the mechanism-level explanation for eval-safety-gap's LLM-as-a-judge evidence stream (stream #4): rubric quality is the upstream failure that propagates into proxy-target divergence
- [[agentic-evaluation]] — rubric quality is a prerequisite to valid evaluation; RIFT is the failure vocabulary
- [[jarvis]] — direct operational relevance to JARVIS quality gates
- [[gdpval-benchmark]] — one of the two benchmarks where backwards-weighting was found
- [[terminal-bench]] — the other benchmark

# TODO: source needed

Full nine-mode taxonomy with names and examples — abstract only available; full paper needed to enumerate all nine modes.
