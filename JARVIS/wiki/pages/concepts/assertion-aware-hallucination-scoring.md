---
title: Assertion-Aware Hallucination Scoring
type: concept
created: 2026-11-14
last_updated: 2026-11-14
sources: [2026-11-14-a-contradiction-judge-counted-reported-teammate-errors-as-ha]
tags: [hallucination, llm-judge, multi-agent, agentic-evaluation, eval-methodology]
status: stub
---

# Assertion-Aware Hallucination Scoring

A judge scoring mode for multi-agent LLM systems that restricts hallucination flags to outputs where an agent *asserts a fact as its own claim*, as opposed to *reporting or attributing a wrong value to a teammate*. Founding source: arXiv:2606.21666v2 ([[2026-11-14-a-contradiction-judge-counted-reported-teammate-errors-as-ha]]).

## The problem it solves

Standard contradiction judges flag any statement that contradicts a reference fact. In a multi-agent system where agents inspect and report each other's outputs, a correct report of a teammate's wrong value ("Agent B said X, but X is wrong") satisfies this condition and gets counted as a hallucination. The result: systems that communicate and self-correct appear to hallucinate more than systems that do not.

Assertion-aware scoring adds a label step: for each output, classify each fact as one of:
- **asserted-wrong** — agent claims the fact is true; it is wrong (this is hallucination)
- **attributed-to-another-source** — agent correctly reports that a teammate stated a wrong value (not hallucination)
- **asserted-correct** — agent claims the fact is true; it is correct
- **absent** — fact not mentioned

Only the first category counts toward the hallucination rate.

## Quantified impact

Under mention-based scoring, the broadcast effect in one multi-agent harness was +0.1996. Under assertion-aware scoring, the same harness produced −0.0208 (95% CI [−0.0458, +0.0041]) — not distinguishable from zero. The entire apparent broadcast effect was an artifact of attribution counting.

## Connections

[[agentic-evaluation]] — the evaluation cluster this applies to
[[eval-safety-gap]] — instance of proxy-target divergence (mention-scored rate vs. own-assertion rate)
[[harness-induced-belief-divergence]] — judge design as a form of harness-level measurement distortion
[[auctus-systems-and-ops]] — entity hub
