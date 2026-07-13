---
title: "Prompt-Adapter Context Routing for Parameter-Efficient Multi-Shot Long Video Extrapolation"
source: "https://arxiv.org/abs/2607.06481"
author:
published:
created: 2026-07-08
description:
tags:
  - "clippings"
  - "auto-feed"
---

## Prompt-Adapter Context Routing for Parameter-Efficient Multi-Shot Long Video Extrapolation

_Auto-clipped from arXiv cs.AI (ai-research). Source: https://arxiv.org/abs/2607.06481_

arXiv:2607.06481v1 Announce Type: cross 
Abstract: We present PACR-Video, a parameter-efficient framework for multi-shot long video extrapolation that preserves recurring entities, scene structure, visual style, and causal progression without full generator fine-tuning. PACR-Video keeps a text-to-video diffusion transformer frozen and augments it with low-rank temporal adapters conditioned by learned shot-role prompt tokens. To maintain long-horizon coherence, it builds a recursive prompt bank that stores compact entity, location, action, and style prompts from previous shots, then routes them through adapter gates according to predicted narrative dependencies. A Shot-Local/Story-Global tuning objective combines next-shot reconstruction, cross-shot identity contrast, and prompt sparsity regularization, while an adapter composition schedule balances early-shot visual consistency with later-shot event progression and viewpoint change. Across six multi-shot and long-video benchmarks, PACR-Video outperforms text-to-video, tuning-based, memory-augmented, streaming, and recursive-context baselines on distributional quality, semantic alignment, identity consistency, temporal smoothness, motion stability, transition coherence, and human preference. These results show that compact prompt routing and lightweight temporal adaptation provide sufficient controllable capacity for stable long video extrapolation.
