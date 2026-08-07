---
title: Monotonic Evaluation Framework
type: concept
created: 2026-08-06
last_updated: 2026-08-06
sources: [2026-08-06-risk-is-not-the-target-a-monotonic-framework-for-evaluating]
tags: [evaluation-methodology, operational-risk, ordinal-coherence]
status: stub
---

# Monotonic Evaluation Framework

Evaluation methodology for AI systems that produce **continuous risk or priority scores** consumed by operators making resource/capacity allocation decisions. Founding source: arXiv:2607.21597 (wildfire operational risk signals, French Alpes-Maritimes).

## Core claim

Standard ML metrics (F1-score, IoU, accuracy) assess event-prediction accuracy — whether a system correctly classifies individual events. For continuous risk signals, this is the wrong target. The right question is: **does an increase in the predicted risk score consistently correspond to an increase in observed operational load?**

The monotonic evaluation framework measures this directly: walk the full ordinal scale of predicted risk and check whether the monotonicity property holds across all levels, not just at local thresholds.

## Why this matters

A system with poor classification metrics (F1, IoU) can have excellent monotonic behavior — the DFE expert-based wildfire index in the founding study is exactly this case. Conversely, a system with strong local accuracy can fail to produce well-distributed risk levels across the full scale — the GRU model case.

Practically: if the output of an AI system will be used by a human operator to decide *how many resources to deploy* or *how to prioritize across competing demands*, monotonic evaluation is the appropriate gate. Event-prediction accuracy is the right gate only when the system's output directly classifies whether an event occurs.

## FARS finding (load-bearing for Auctus)

FARS (hybrid multi-agent LLM system for wildfire risk) "inherits and reveals the structural limitations of upstream signals rather than correcting them." LLM reasoning does not fix a poorly-constructed underlying signal. This generalizes: **pairing a predictive model with LLM reasoning does not improve the monotonic properties of the underlying score** — it exposes them.

## Application scope

- Any AI system producing a continuous score that determines operator dispatch, triage, prioritization, or resource allocation
- Auctus client builds: any LLM-augmented risk/priority pipeline (healthcare intake urgency scores, RE deal scoring, compliance risk tiers) should be validated on monotonic ordinal coherence with actual operational outcomes, not just classification accuracy against a labeled dataset
- JARVIS dispatch: quality scores for subagent outputs that determine routing priority

## Connections

- [[agentic-evaluation]] — D21; monotonic evaluation as a new evaluation axis orthogonal to all 20 prior dimensions
- [[auctus-systems-and-ops]] — FARS finding = 16th delivery checklist surface: upstream signal quality is a design gate in LLM-augmented hybrid builds
- [[jarvis]] — applicable to any JARVIS dispatch quality scoring where ordinal coherence matters more than classification accuracy
- [[2026-08-06-risk-is-not-the-target-a-monotonic-framework-for-evaluating]] — founding source
