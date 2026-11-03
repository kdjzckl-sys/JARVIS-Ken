---
title: Google DeepMind
type: entity
created: 2026-11-03
last_updated: 2026-11-03
sources: [2026-11-03-fine-tuning-vlm-for-enhancing-ais-spatial-intelligence-under]
tags: [google, deepmind, ai-research, llm, vlm, gemma]
status: stub
---

# Google DeepMind

Google's primary AI research division (formed from the 2023 merger of Google Brain and DeepMind). Produces the Gemma model family (open-weight LLMs and VLMs), Gemini (proprietary flagship), and foundational AI research across RL, neuroscience-inspired AI, and multimodal systems.

## Relevance to Kenneth's stack

Gemma-4 (both generalist and MoE variants) is the model evaluated in the VLM spatial fine-tuning study (arXiv:2610.04206). The MoE architecture outperformed the generalist variant on rotation detection — relevant to [[mllm-spatial-reasoning]] and any Auctus/JARVIS VLM deployment decision.

## Sources

- 2026-11-03-fine-tuning-vlm-for-enhancing-ais-spatial-intelligence-under — founding source; Gemma-4 MoE vs generalist fine-tuning for 2D/3D rotation detection.

## Connections

- [[mllm-spatial-reasoning]] — Gemma-4 MoE evaluated as a candidate architecture for improving VLM spatial reasoning
- [[jarvis]] — Google DeepMind model capabilities inform JARVIS agent model selection decisions
