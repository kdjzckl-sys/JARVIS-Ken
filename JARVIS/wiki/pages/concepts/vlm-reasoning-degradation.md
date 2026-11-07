---
title: VLM Reasoning Degradation
type: concept
created: 2026-11-06
last_updated: 2026-11-06
sources: [2026-11-06-can-linguistic-reasoning-vectors-enhance-multimodal-reasonin]
tags: [vlm, multimodal, reasoning, alignment, degradation]
status: stub
---

# VLM Reasoning Degradation

The phenomenon that multimodal alignment — extending a pretrained LLM with visual modules and training on multimodal data — degrades the language-side reasoning capability originally encoded in the base LLM. The base LLM retains usable reasoning after visual scaling, but the aligned VLM cannot reliably access it.

Founding source: arXiv:2609.31140 (LIFT, 2026-11-06). Abstract only.

## What is degraded and why

Multimodal alignment forces the LLM backbone to integrate visual features into its activation space. This integration process displaces or suppresses the hidden-state representations encoding chain-of-thought reasoning — the activations that differ between a "Reasoner path" (explicit CoT) and a "Solver path" (no CoT). The base LLM backbone retains these representations; the aligned VLM cannot access them reliably during generation.

## Relationship to spatial reasoning gaps

Distinct from the spatial-reasoning failure mode in [[mllm-spatial-reasoning]]: spatial gaps arise from the inherent difficulty of spatial understanding tasks; reasoning degradation arises from the alignment process itself suppressing language-side reasoning capability that the base LLM already had.

## How LIFT addresses it

LIFT ([[lift-method]]) transfers Reasoning Vectors (answer-token hidden-state differences between Reasoner and Solver paths) from the base LLM into the language-side activations of the target VLM. The intervention is inference-time, requires no backbone retraining, and demonstrated consistent improvement across 2 VLMs and 6 benchmarks.

## Connections

- [[lift-method]] — the vector-injection method proposed to recover degraded reasoning
- [[mllm-spatial-reasoning]] — adjacent failure axis in VLMs (spatial reasoning gaps); this concept covers language-side reasoning degradation, not spatial competence
- [[jarvis]] — applies to any JARVIS agent using aligned VLMs
- [[2026-11-06-can-linguistic-reasoning-vectors-enhance-multimodal-reasonin]] — founding source
