---
title: "Can Linguistic Reasoning Vectors Enhance Multimodal Reasoning Ability?"
type: source
created: 2026-11-06
last_updated: 2026-11-06
sources: []
raw: raw/web/2026-11-06-can-linguistic-reasoning-vectors-enhance-multimodal-reasonin.md
source_id: 2026-11-06-can-linguistic-reasoning-vectors-enhance-multimodal-reasonin
author: unknown
published: 2026-11-06
url: https://arxiv.org/abs/2609.31140
tags: [vlm, multimodal, reasoning, activation-steering, hidden-states]
status: draft
---

# Can Linguistic Reasoning Vectors Enhance Multimodal Reasoning Ability?

arXiv:2609.31140v2 (cs.AI). Authors not listed in clipping. Proposes LIFT (Language-side reasonIng Facilitation and Transfer), a lightweight vector-intervention method for recovering reasoning capability in aligned VLMs by transferring hidden-state Reasoning Vectors from the base LLM backbone — without retraining. Abstract only.

## Summary

Vision-Language Models (VLMs) are built by extending pretrained LLMs with visual modules and multimodal alignment — but that alignment process degrades the language-side reasoning capability originally encoded in the base LLM. The base LLM retains usable reasoning even after visual scaling; the aligned VLM cannot reliably access it. LIFT defines **Reasoning Vectors** as the difference in answer-token hidden states between a "Reasoner path" (with an explicit reasoning trace) and a "Solver path" (without one). These vectors are extracted from the base LLM and injected into the language-side activations of the target VLM at inference time, transferring reasoning capability without touching the backbone. LIFT also supports learnable vector adaptation while keeping the backbone frozen. Evaluated on two VLMs across six reasoning benchmarks, LLM-derived vectors consistently outperform VLM-derived vectors, confirming the base LLM as a richer reasoning source. Further analyses show Reasoning Vectors influence intermediate reasoning behavior, not just final answer token selection. Paper #211 in JARVIS cluster.

## Key Claims

- **load-bearing**: "LLM-derived vectors consistently outperform VLM-derived vectors, confirming that the base LLM is a more effective source for recovering reasoning." Multimodal alignment degrades the base LLM's reasoning signal; the base LLM backbone retains it.
- Reasoning Vectors = answer-token hidden-state differences between Reasoner path (explicit CoT) and Solver path (no CoT) — a lightweight proxy for the reasoning capability differential.
- LIFT performs lightweight language-side activation injection; no backbone retraining required; supports learnable adaptation while keeping backbone frozen.
- Reasoning Vectors influence intermediate reasoning behavior, not merely final answer token selection — vectors are probing and modifying internal reasoning state.
- Evaluated on 2 VLMs across 6 benchmarks; LLM-derived > VLM-derived under matched extraction protocols.

## Connections

- [[vlm-reasoning-degradation]] — founding source for this concept: the phenomenon that multimodal alignment degrades base LLM reasoning capability.
- [[lift-method]] — founding source for this concept: the LIFT vector-injection method for language-side reasoning recovery.
- [[mllm-spatial-reasoning]] — adjacent concept; this paper adds a new VLM failure axis (reasoning degradation during multimodal alignment) orthogonal to the spatial-reasoning gap documented there.
- [[jarvis]] — JARVIS's VLM-based subagents operate on aligned VLMs; LIFT provides the design pattern for recovering any reasoning capability lost during multimodal fine-tuning of base LLMs used in the fleet.
