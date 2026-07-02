---
title: "CoT-X: An Adaptive Framework for Cross-Model Chain-of-Thought Transfer and Optimization"
source: "https://arxiv.org/abs/2511.05747"
author:
published:
created: 2026-07-02
description:
tags:
  - "clippings"
  - "auto-feed"
---

## CoT-X: An Adaptive Framework for Cross-Model Chain-of-Thought Transfer and Optimization

_Auto-clipped from arXiv cs.AI (ai-research). Source: https://arxiv.org/abs/2511.05747_

arXiv:2511.05747v3 Announce Type: replace 
Abstract: Chain-of-Thought (CoT) reasoning enhances the problem-solving ability of large language models (LLMs) but leads to substantial inference overhead, limiting deployment in resource-constrained settings. This paper investigates efficient CoT transfer across models of different scales and architectures through an adaptive reasoning summarization framework. The proposed method compresses reasoning traces via semantic segmentation with importance scoring, budget-aware dynamic compression, and coherence reconstruction, preserving critical reasoning steps while significantly reducing token usage. Experiments on 7{,}501 medical examination questions across 10 specialties show up to 40% higher accuracy than truncation under the same token budgets. Evaluations on 64 model pairs from eight LLMs (1.5B-32B parameters, including DeepSeek-R1 and Qwen3) confirm strong cross-model transferability. Furthermore, a Gaussian Process-based Bayesian optimization module reduces evaluation cost by 84% and reveals a power-law relationship between model size and cross-domain robustness. These results demonstrate that reasoning summarization provides a practical path toward efficient CoT transfer, enabling advanced reasoning under tight computational constraints. Code will be released upon publication.
