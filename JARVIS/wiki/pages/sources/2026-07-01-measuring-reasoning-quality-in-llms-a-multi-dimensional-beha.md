---
title: "Measuring Reasoning Quality in LLMs: A Multi-Dimensional Behavioral Framework"
type: source
created: 2026-07-01
last_updated: 2026-07-01
source_id: 2026-07-01-measuring-reasoning-quality-in-llms-a-multi-dimensional-beha
raw: raw/web/2026-07-01-measuring-reasoning-quality-in-llms-a-multi-dimensional-beha.md
author: unknown
published: unknown
url: https://arxiv.org/abs/2605.24661
sources: []
tags: [llm, evaluation, reasoning, benchmark, jarvis, auctus]
status: draft
---

# Measuring Reasoning Quality in LLMs: A Multi-Dimensional Behavioral Framework

arXiv:2605.24661v2 (cs.AI, announce type: replace). Abstract only — full paper not clipped.

Proposes a six-dimension behavioral framework for measuring LLM reasoning quality beyond final-answer correctness: Correctness (CQ), Consistency (CS), Robustness (RS), Logical Coherence (LS), Efficiency (ES), and Stability (SS). Tested across 7 LLMs, 975 items, 4 benchmarks. Discriminant validity confirmed for 11/15 dimension pairs (|r| < 0.50).

## Key claims

- **load-bearing** "logical coherence is orthogonal to correctness (r = -0.172, ns), confirming that correct answers can arise from incoherent reasoning." Accuracy-only benchmarking is structurally blind to process-level reasoning failures — a model can pass every accuracy metric while reasoning incoherently.
- Claude-Haiku-4.5 achieves the highest multi-dimensional score (Q_bal = 0.778) across all 7 tested LLMs. (One source, abstract only — full ranking table not in abstract; treat as preliminary.)
- DeepSeek-V3 ranks 2nd under accuracy-priority weighting but 5th under legal/compliance weighting — a ranking inversion single-metric evaluation cannot surface. Context-specific weighting produces materially different model selection outcomes.
- 11/15 dimension pairs are statistically independent (|r| < 0.50): psychometric support for treating each dimension as a distinct signal rather than a proxy for a shared latent trait.
- Three deployment decision classes supported by the framework: (1) identifying models whose reasoning traces would fail accountability audits despite correct final answers (LS–CQ orthogonality); (2) preventing ranking errors from accuracy-only benchmarking; (3) ensuring no single metric silently substitutes for the six independent signals.

## Connections

- [[jarvis]] — paper #20 in the JARVIS multi-agent cluster; reasoning quality of dispatched subagents; see [[llm-reasoning-quality]]
- [[auctus-systems-and-ops]] — 11th surface on Auctus delivery checklist: reasoning trace accountability audit + compliance-weighted model selection; see [[llm-reasoning-quality]]
- [[llm-reasoning-quality]] — concept hub for the six-dimension framework
- [[agentic-evaluation]] — sibling concept; JADE covers output-level claim validation (evidence-dependency gating); this framework covers process-level reasoning quality; orthogonal signals that together form a more complete evaluation picture
