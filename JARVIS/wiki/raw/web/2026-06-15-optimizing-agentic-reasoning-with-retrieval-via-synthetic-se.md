---
title: "Optimizing Agentic Reasoning with Retrieval via Synthetic Semantic Information Gain Reward"
source: "https://arxiv.org/abs/2602.00845"
author:
published:
created: 2026-06-15
description:
tags:
  - "clippings"
  - "auto-feed"
---

## Optimizing Agentic Reasoning with Retrieval via Synthetic Semantic Information Gain Reward

_Auto-clipped from arXiv cs.AI (ai-research). Source: https://arxiv.org/abs/2602.00845_

arXiv:2602.00845v3 Announce Type: replace 
Abstract: Agentic reasoning enables large reasoning models (LRMs) to dynamically acquire external knowledge, but yet optimizing the retrieval process remains challenging due to the lack of dense, principled reward signals. In this paper, we introduce InfoReasoner, a unified framework that incentivizes effective information seeking via a synthetic semantic information gain reward. Theoretically, we redefine information gain as uncertainty reduction over the model's belief states, establishing guarantees, including non-negativity, telescoping additivity, and channel monotonicity. Practically, to enable scalable optimization without manual retrieval annotations, we propose an output-aware intrinsic estimator that computes information gain directly from the model's output distributions using semantic clustering via bidirectional textual entailment. This intrinsic reward guides the policy to maximize epistemic progress, enabling efficient training via Group Relative Policy Optimization (GRPO). Experiments across seven question-answering benchmarks demonstrate that InfoReasoner consistently outperforms strong retrieval-augmented baselines, achieving up to 5.4% average accuracy improvement. Our work provides a theoretically grounded and scalable path toward agentic reasoning with retrieval. The code is available at https://github.com/dl-m9/InfoReasoner
