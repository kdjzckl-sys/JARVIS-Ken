---
title: "Risk Is Not the Target: A Monotonic Framework for Evaluating Wildfire Operational Risk Signals"
type: source
created: 2026-08-06
last_updated: 2026-08-06
sources: []
tags: [evaluation-methodology, multi-agent, wildfire, operational-risk, llm-hybrid]
status: stub
raw: raw/web/2026-08-06-risk-is-not-the-target-a-monotonic-framework-for-evaluating.md
source_id: 2026-08-06-risk-is-not-the-target-a-monotonic-framework-for-evaluating
author: unknown
published: 2026-08-06
url: https://arxiv.org/abs/2607.21597
---

# Risk Is Not the Target: A Monotonic Framework for Evaluating Wildfire Operational Risk Signals

arXiv:2607.21597v2 (cs.AI, 2026-08-06). Abstract only. Comparative study of three wildfire operational risk signal evaluation approaches in the French Alpes-Maritimes department: DFE (expert-based index), GRU (predictive ML model), and FARS (hybrid multi-agent system combining predictive AI with LLM-based reasoning).

## Summary

Standard ML metrics (F1-score, IoU) measure event-prediction accuracy — they assess whether a risk system correctly classifies individual fire events. The paper argues this is fundamentally the wrong target for continuous risk signals: a risk score's job is to provide an ordinal scale that meaningfully correlates with operational load (number of fires, intervention time, deployed resources), not to predict individual fire events correctly.

The proposed **monotonic evaluation framework** measures whether increases in a predicted risk score consistently correspond to increases in observed operational load — a monotonicity property across the full risk scale.

Comparative results:
- **DFE** (expert-based): poor classification metrics but **most balanced monotonic behavior across the full risk scale**. The "dumb" model wins on the right metric.
- **GRU** (predictive ML): strong local monotonicity, fails to produce well-distributed risk levels across the scale.
- **FARS** (hybrid multi-agent + LLM reasoning): **inherits and reveals the structural limitations of upstream signals rather than correcting them.** LLM reasoning does not fix a poorly-constructed underlying risk signal.

## Key claims

- **load-bearing**: "A good risk model does not predict fires accurately, but one whose ordinal scale meaningfully explains operational dynamics." Paradigm shift from event-prediction accuracy to ordinal operational coherence as the evaluation criterion for continuous risk signals.
- FARS is the first documented case in the wiki of an LLM-augmented hybrid multi-agent system evaluated against an upstream-signal quality criterion. The finding is categorical: LLM reasoning does not fix bad upstream signals — it propagates and exposes their structural deficiencies.
- The monotonic evaluation framework is domain-agnostic in principle — it applies to any AI system producing a continuous risk or priority score consumed by operators who make capacity or resource allocation decisions.

## Connections

- [[auctus-systems-and-ops]] — 16th delivery checklist surface: LLM-augmented hybrid multi-agent systems cannot substitute for upstream signal quality; Auctus client builds that pair predictive AI + LLM reasoning must validate the upstream model before trusting LLM output quality
- [[jarvis]] — paper #66 in the JARVIS multi-agent cluster; monotonic evaluation framework as a new evaluation paradigm applicable to agent output quality where ordinal coherence matters
- [[agentic-evaluation]] — D21: monotonic evaluation methodology; ordinal coherence with operational load as an evaluation axis orthogonal to all prior 20 dimensions
- [[monotonic-evaluation-framework]] — concept hub for this evaluation paradigm
