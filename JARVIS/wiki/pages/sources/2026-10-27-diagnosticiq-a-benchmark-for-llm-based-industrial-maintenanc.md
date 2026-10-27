---
title: "DiagnosticIQ: A Benchmark for LLM-Based Industrial Maintenance Action Recommendation from Symbolic Rules"
type: source
created: 2026-10-27
last_updated: 2026-10-27
raw: raw/web/2026-10-27-diagnosticiq-a-benchmark-for-llm-based-industrial-maintenanc.md
source_id: 2026-10-27-diagnosticiq-a-benchmark-for-llm-based-industrial-maintenanc
author: unknown
published: 2026
url: https://arxiv.org/abs/2605.08614
sources: []
tags: [ai-evaluation, benchmarking, industrial-maintenance, symbolic-rules, llm-robustness]
status: stub
---

# DiagnosticIQ: A Benchmark for LLM-Based Industrial Maintenance Action Recommendation from Symbolic Rules

arXiv:2605.08614v2 (cs.AI). Auto-clipped 2026-10-27. Abstract only.

## Summary

DiagnosticIQ is a benchmark evaluating LLMs as decision-support tools for the rule-to-action translation bottleneck in industrial asset maintenance. Engineer-authored symbolic rules detect sensor anomalies and prompt corrective actions; the benchmark tests whether LLMs can bridge that gap. 6,690 MCQA questions from 118 expert-authored rule-action pairs across 16 asset types, with 5 variants probing distinct failure modes and a human expert baseline (9 practitioners, mean 45.0%).

## Key claims

- **load-bearing**: "The frontier has closed" for template-style fault detection: top 3 LLMs are within 1 Macro point and inseparable under rule-level tests on the base benchmark.
- **load-bearing**: DiagnosticIQ Pro (distractor expansion) exposes brittleness: the leader loses 13.8 Macro points; smaller models lose over 60% of their accuracy.
- **load-bearing**: DiagnosticIQ Aug (condition inversion) exposes pattern-matching: "under condition inversion, the leading model still selects the original answer 63% of the time."
- Human expert baseline is 45.0% mean, confirming the benchmark requires specialist knowledge beyond operational experience.
- Symbolic-to-MCQA pipeline normalizes rules to Disjunctive Normal Form (DNF) with embedding-based distractor sampling.
- 29 LLMs and 4 embedding baselines evaluated.

## Quotes worth preserving

> "The bottleneck is not detection but response: translating rules into maintenance steps requires asset-specific knowledge gained through years of practice."

> "Frontier models handle template-style fault detection but break under structural perturbation."

> "Under condition inversion, the leading model still selects the original answer 63% of the time."

## Connections

[[auctus-systems-and-ops]] — Auctus delivery surface #115: when scoping LLM decision-support deployments for industrial operations clients, DiagnosticIQ establishes that base-benchmark accuracy dramatically overstates robustness; perturbation variants (distractor expansion, condition inversion) are mandatory in the evaluation gate; pattern-matching is the dominant failure mode at the frontier for rule-structured inputs; abstract only; paper #188 in JARVIS multi-agent cluster. D106 in [[agentic-evaluation]]. 50th instance of [[eval-safety-gap]]. Strengthens [[benchmark-contamination]].

[[jarvis]] — paper #188 in JARVIS multi-agent cluster; D106 in [[agentic-evaluation]].

[[agentic-evaluation]] — D106. Five-variant benchmark design (Pro/Pert/Verbose/Aug/Rationale) for probing distinct failure modes; industrial maintenance domain; 29-model evaluation.

[[benchmark-contamination]] — condition inversion finding (Aug variant) shows the frontier leader selects the pre-inversion answer 63% of the time, confirming pattern-matching over genuine rule reasoning.

[[eval-safety-gap]] — 50th instance. Proxy: base-benchmark Macro accuracy; target: robust rule-to-action reasoning under structural perturbation. Base scores hide 13.8-point and 60%+ brittleness gaps.

[[diagnosticiq]] — entity page for this benchmark.

[[symbolic-rule-translation]] — concept: the task of translating expert-authored symbolic monitoring rules into maintenance action recommendations; this paper is the founding source.
