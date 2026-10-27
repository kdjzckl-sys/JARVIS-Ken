---
title: "NGM: A Plug-and-Play Training-Free Memory Module for LLMs"
type: source
created: 2026-10-27
last_updated: 2026-10-27
sources: []
raw: raw/web/2026-10-27-ngm-a-plug-and-play-training-free-memory-module-for-llms.md
source_id: 2026-10-27-ngm-a-plug-and-play-training-free-memory-module-for-llms
author: unknown
published: unknown
url: https://arxiv.org/abs/2605.16893
tags: [llm, memory, training-free, inference-time, cs-ai, arxiv]
status: stub
---

# NGM: A Plug-and-Play Training-Free Memory Module for LLMs

arXiv:2605.16893v2 (cs.AI). PioneerQYW lab. Abstract only. Auto-clipped 2026-10-27.

## Summary

NGM (N-gram Memory) proposes repurposing a backbone LLM's pretrained token embedding space as a training-free memory module. Two components:

1. **Causal N-Gram Encoder** — constructs N-gram representations by directly aggregating pretrained token embeddings. No additional training required.
2. **Cosine-Gated Memory Injector** — uses cosine similarity with ReLU gating to adaptively control how much retrieved N-gram memory is injected into contextual representations at inference time.

Unlike conventional memory-augmented architectures, NGM requires no embedding training, no separately learned memory bank, and no external retrieval infrastructure.

## Key claims

- **load-bearing**: "NGM requires neither additional embedding training nor a separately learned memory bank or external retrieval infrastructure." (abstract)
- Evaluated on 10 benchmarks across 6 backbones: 4 Qwen3 models (0.6B, 1.7B, 4B, 8B) and 2 Llama-3.2-Instruct models (1B and 3B).
- NGM consistently improves the ten-task average across all six backbones.
- GPQA-Diamond +6.56pp, HumanEval +4.26pp, HumanEval+ +2.41pp. (which backbone had peak gains: `uncited in source`)
- Extends to vision-language models: Qwen3-VL-2B improves across all 5 VLM benchmarks.

## Connections

[[auctus-systems-and-ops]] — delivery surface #113; relevant to Auctus client builds deploying open-weight LLMs without RAG infrastructure.
[[jarvis]] — relevant to fleet agent backbone selection; NGM applicable to open-weight seats (revolver lane, Hermes profiles on Qwen3/Llama backbones).
[[conversational-memory]] — 20th axis: training-free inference-time embedding-space memory injection.
[[ngm-memory-module]] — concept stub for the NGM architecture.
