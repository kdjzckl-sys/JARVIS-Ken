---
title: NGM Memory Module
type: concept
created: 2026-10-27
last_updated: 2026-10-27
sources: [2026-10-27-ngm-a-plug-and-play-training-free-memory-module-for-llms]
tags: [llm, memory, training-free, inference-time, arxiv]
status: stub
---

# NGM Memory Module

Training-free, plug-and-play LLM memory module (arXiv:2605.16893). Repurposes the backbone model's own pretrained token embedding space as memory — no additional embedding training, no separately learned memory bank, no external retrieval infrastructure.

Two components:

1. **Causal N-Gram Encoder** — aggregates pretrained token embeddings into N-gram representations without any additional training.
2. **Cosine-Gated Memory Injector** — uses cosine similarity + ReLU gating to adaptively inject N-gram memory into contextual representations at inference time.

Operates inside the model's forward pass. Unlike RAG-based approaches, NGM does not consume context-window tokens on retrieved content.

Tested on Qwen3 (0.6B–8B) and Llama-3.2-Instruct (1B, 3B). Extends to VLMs (Qwen3-VL-2B). API-accessed proprietary models (Claude, GPT) are out of scope.

## Entity links

[[auctus-systems-and-ops]] — relevant to Auctus client builds deploying open-weight LLMs without RAG infrastructure budget.

## Sources

- (2026-10-27-ngm-a-plug-and-play-training-free-memory-module-for-llms) — founding source.
