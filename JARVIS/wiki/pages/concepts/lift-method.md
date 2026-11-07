---
title: LIFT (Language-side reasonIng Facilitation and Transfer)
type: concept
created: 2026-11-06
last_updated: 2026-11-06
sources: [2026-11-06-can-linguistic-reasoning-vectors-enhance-multimodal-reasonin]
tags: [vlm, reasoning, activation-steering, hidden-states, vector-injection]
status: stub
---

# LIFT (Language-side reasonIng Facilitation and Transfer)

A lightweight inference-time vector-intervention method that transfers reasoning capability from a base LLM to an aligned VLM without retraining the backbone. Founding source: arXiv:2609.31140 (2026-11-06). Abstract only.

## Mechanism

1. Extract **Reasoning Vectors** from the base LLM: compute the difference in answer-token hidden states between a Reasoner path (with explicit reasoning trace) and a Solver path (without reasoning trace).
2. Inject these vectors into the language-side activations of the target aligned VLM at inference time.
3. Optionally: apply learnable vector adaptation while keeping the backbone frozen to tune injected vectors for the target distribution.

Result: the aligned VLM gains access to reasoning representations the base LLM retained but multimodal alignment suppressed. See [[vlm-reasoning-degradation]] for the failure mode this addresses.

## Evidence

- Evaluated on 2 VLMs across 6 reasoning benchmarks.
- LLM-derived Reasoning Vectors outperform VLM-derived vectors under matched extraction protocols — the base LLM is a richer reasoning source than the aligned VLM.
- Vectors influence intermediate reasoning behavior, not only final answer token selection.
- Backbone remains frozen; the intervention is lightweight.

## Connections

- [[vlm-reasoning-degradation]] — the failure mode LIFT addresses
- [[mllm-spatial-reasoning]] — adjacent VLM capability gap (spatial reasoning); LIFT targets language-side reasoning specifically
- [[jarvis]] — applies when JARVIS agents rely on aligned VLM reasoning
- [[2026-11-06-can-linguistic-reasoning-vectors-enhance-multimodal-reasonin]] — founding source
