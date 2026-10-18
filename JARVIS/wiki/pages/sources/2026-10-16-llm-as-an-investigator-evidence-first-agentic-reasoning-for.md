---
title: "LLM-as-an-Investigator: Evidence-First Agentic Reasoning for Robust Interactive Problem Diagnosis"
type: source
created: 2026-10-16
last_updated: 2026-10-16
sources: []
raw: raw/web/2026-10-16-llm-as-an-investigator-evidence-first-agentic-reasoning-for.md
source_id: 2026-10-16-llm-as-an-investigator-evidence-first-agentic-reasoning-for
author: unknown
published: 2026-10-16
url: https://arxiv.org/abs/2606.13220
tags: [agentic-ai, diagnostic-reasoning, evidence-first, interactive-diagnosis, hypothesis-tracking]
status: draft
---

# LLM-as-an-Investigator: Evidence-First Agentic Reasoning for Robust Interactive Problem Diagnosis

Abstract-only ingest. Source: arXiv:2606.13220v2.

## Summary

Introduces LLM-as-an-Investigator, an evidence-first methodology for interactive problem diagnosis. Implemented as the Solution Investigator Agent (SIA). Addresses the failure mode where reasoning or interaction alone produces premature commitment to an incorrect hypothesis when problem descriptions are incomplete and multiple causes can explain the same symptoms.

SIA orchestrates three complementary reasoning behaviors through a **shared investigation state** (persistent evidence + hypothesis registry):

1. **Diagnostic Reasoner** — conducts and reassesses the diagnostic interview
2. **Hypothesis Investigator** — maintains and updates all competing hypotheses across turns
3. **Counterfactual Investigator** — challenges current explanations; generates discriminative follow-up questions to differentiate competing hypotheses

Final selection uses cited dialogue evidence and a separate verification step. Hypothesis and evidence records make the diagnosis traceable; unresolved alternatives are preserved, not discarded.

## Key claims

- **load-bearing**: "Reasoning or interaction alone may not prevent premature commitment to an incorrect hypothesis" — the problem SIA is designed to solve.
- Evidence-first selection (citing dialogue evidence + verification step) is architecturally distinct from chain-of-thought or tree-search approaches that select based on internal reasoning quality.
- 303 technical forum threads (mechanical, electrical, hydraulic) — structured corpus with source-grounded ground truth; user simulator answers without reference-solution access.
- Evaluation distinguishes final diagnostic quality from hypothesis coverage and oracle potential — two orthogonal axes.
- Ablations and paired stress tests assess robustness to plausible but misleading user hypotheses.

## Quotes worth preserving

> "Effective diagnosis requires acquiring discriminative evidence and selecting the explanation best supported by it."

> "Explicit hypothesis and evidence records make the diagnosis traceable and preserve unresolved alternatives."

## Connections

- [[jarvis]] — JARVIS dispatch agents operate on incomplete problem descriptions; the Counterfactual Investigator pattern is the structural gap in current JARVIS diagnostic dispatch (no live hypothesis registry, no discriminative-question generation); paper #171 in JARVIS multi-agent cluster; D90 in [[agentic-evaluation]]
- [[auctus-systems-and-ops]] — diagnostic AI client builds (IT triage, workflow failure, customer issue routing); evidence-citation requirement maps to Auctus objective-coherence gate; Auctus delivery surface #97
- [[evidence-first-agentic-diagnosis]] — founding source for concept stub; arXiv:2606.13220
- [[agentic-evaluation]] — D90; evaluated on 303-thread corpus; baselines include ReAct and Tree of Thoughts adaptations; paper #171 in JARVIS cluster
- [[tree-of-thoughts]] — directly compared as a baseline; SIA's counterfactual investigation is a diagnosis-specific complement to ToT's general tree search over solution paths
