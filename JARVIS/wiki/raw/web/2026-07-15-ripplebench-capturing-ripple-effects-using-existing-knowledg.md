---
title: "RippleBench: Capturing Ripple Effects Using Existing Knowledge Repositories"
source: "https://arxiv.org/abs/2512.04144"
author:
published:
created: 2026-07-15
description:
tags:
  - "clippings"
  - "auto-feed"
---

## RippleBench: Capturing Ripple Effects Using Existing Knowledge Repositories

_Auto-clipped from arXiv cs.AI (ai-research). Source: https://arxiv.org/abs/2512.04144_

arXiv:2512.04144v3 Announce Type: replace 
Abstract: Targeted interventions on language models, such as unlearning or model editing, aim to modify specific information, but their effects often propagate to related, unintended areas (e.g., removing virology content may degrade performance on allergies); these side-effects are commonly referred to as the ripple effect. We introduce RippleBench-Maker, an automatic pipeline that retrieves semantic neighbors of any source concept from a knowledge repository and generates multiple-choice questions at varying semantic distances. We instantiate this framework using WikiRAG, an open-source RAG system over English Wikipedia, to construct RippleBench-WMDP-Bio (584 seed topics, 352,961 questions), and evaluate eight unlearning methods on Llama3-8B-Instruct. All eight exhibit accuracy drops that are largest near the unlearned target and decay with semantic distance, each with a distinct propagation profile. We replicate these findings across Mistral-7B, Zephyr-7B, and Yi-34B; cross-model delta curves are nearly identical, suggesting ripple effects are a property of the unlearning method rather than the base model. We validate all major pipeline stages using a four-experiment Mechanical Turk study (5,200+ responses, 61 workers). We release all code, data, and infrastructure.
