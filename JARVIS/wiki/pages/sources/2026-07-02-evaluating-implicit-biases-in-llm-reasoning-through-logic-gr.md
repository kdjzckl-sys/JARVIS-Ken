---
title: "Evaluating Implicit Biases in LLM Reasoning through Logic Grid Puzzles (PRIME)"
type: source
created: 2026-07-02
last_updated: 2026-07-02
sources: []
tags: [llm, bias, reasoning, evaluation, benchmark, fairness]
status: draft
raw: raw/web/2026-07-02-evaluating-implicit-biases-in-llm-reasoning-through-logic-gr.md
source_id: 2026-07-02-evaluating-implicit-biases-in-llm-reasoning-through-logic-gr
author: unknown
published: 2024-11 (arXiv:2511.06160v2, replace 2026)
url: https://arxiv.org/abs/2511.06160
---

# Evaluating Implicit Biases in LLM Reasoning through Logic Grid Puzzles (PRIME)

arXiv:2511.06160v2 (cs.AI). Abstract only — full paper not clipped. Auto-clipped from arXiv cs.AI feed 2026-07-02.

## Summary

Introduces PRIME (Puzzle Reasoning for Implicit Biases in Model Evaluation), a benchmark framework that uses logic grid puzzles to probe how social stereotypes influence LLM logical reasoning and decision-making. Core design: three puzzle variants (stereotypical, anti-stereotypical, neutral) share the same logical structure but differ only in stereotype alignment — isolating social bias as the sole experimental variable. Multiple model families evaluated across puzzle complexity levels. Primary test domain is gender stereotypes. Automatic generation and verification enables scalable, reproducible evaluation. Finds that implicit social biases survive safety guardrails and persist at the deductive-reasoning level.

## Key claims

- **LLMs consistently reason more accurately when puzzle solutions align with stereotypical associations** — stereotype-congruent solutions yield higher accuracy than stereotype-incongruent or neutral ones, across multiple model families and puzzle sizes. **load-bearing**
- Current safety guardrails effectively suppress overtly biased outputs but fail to eliminate subtler bias operating at the logical-reasoning layer — a blind spot in existing evaluation benchmarks.
- PRIME's controlled three-variant design (same logical structure, different stereotype alignment) enables fine-grained, causal attribution of accuracy differences to stereotype influence rather than task difficulty.
- Prompt-based mitigation strategies are tested across model families; results not disclosed in abstract — full paper needed.

## Quotes worth preserving

> "While recent safety guardrails effectively suppress overtly biased outputs, subtler forms of social bias emerge during complex logical reasoning tasks that evade current evaluation benchmarks."

> "Our findings highlight that models consistently reason more accurately when solutions align with stereotypical associations."

> "This demonstrates the significance of PRIME for diagnosing and quantifying social biases perpetuated in the deductive reasoning of LLMs, where fairness is critical."

## Connections

- [[jarvis]] — JARVIS dispatches Claude-based agents whose reasoning is subject to PRIME's stereotype-alignment accuracy bias. Quality gates on output correctness or six-dimension process quality (see [[llm-reasoning-quality]]) are blind to this structural bias because it operates at the deductive reasoning level, not the output-filtering level. Paper #25 in the JARVIS multi-agent cluster.
- [[auctus-systems-and-ops]] — Auctus client-facing pipelines that support decisions about human individuals (healthcare intake, RE screening) may exhibit stereotype-aligned reasoning bias without any overt bias in final outputs. The existing eleven-surface delivery checklist does not include social-bias evaluation; PRIME surfaces this as an orthogonal gap.
- [[llm-implicit-bias]] — concept hub for implicit social bias in LLM reasoning; founding source.
- [[llm-reasoning-quality]] — PRIME adds a social-stereotype-alignment axis orthogonal to the six behavioral dimensions (CQ/CS/RS/LS/ES/SS) in arXiv:2605.24661. Both the LS–CQ orthogonality finding and PRIME's stereotype-accuracy finding expose failure modes invisible to output-correctness-only evaluation — they are complementary, not redundant.
- [[agentic-evaluation]] — PRIME extends the evaluation cluster (JADE output evidence-grounding + multi-dimensional process coherence + ReplicatorBench retrieval capability + GAMBLe component-selection) with a social-fairness evaluation axis at the reasoning layer.
