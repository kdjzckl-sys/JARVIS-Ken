---
title: "When Context Misleads: Intent-Guided Decoding for Robust Retrieval-Augmented Generation"
source: "https://arxiv.org/abs/2608.16515"
author:
published:
created: 2026-08-18
description:
tags:
  - "clippings"
  - "auto-feed"
---

## When Context Misleads: Intent-Guided Decoding for Robust Retrieval-Augmented Generation

_Auto-clipped from arXiv cs.AI (ai-research). Source: https://arxiv.org/abs/2608.16515_

arXiv:2608.16515v1 Announce Type: cross 
Abstract: Retrieval-augmented generation (RAG) improves large language models by grounding generation in external evidence, but it also introduces a source trust problem: retrieved context may be useful, irrelevant, or even misleading. Existing RAG systems often apply a fixed trust policy toward retrieved evidence, which can either over-trust incorrect context or underuse context when the user explicitly asks for context-following behavior. Therefore, we propose Intent-Guided Decoding (IGD), a framework that arbitrates between retrieved context and parametric memory according to user intent. IGD uses answer-level filtering and token-level correction to steer the final decoding trajectory between retrieved context and parametric memory. We evaluate IGD on three faithful QA benchmarks and three factual-conflict benchmarks across five LLMs, IGD substantially improves factual recovery, achieving gains of up to 65.4 percentage points on factual-conflict benchmarks over Direct RAG, while preserving or improving strict context-following behavior, this findings highlight the importance of balancing factuality and faithfulness in RAG.
