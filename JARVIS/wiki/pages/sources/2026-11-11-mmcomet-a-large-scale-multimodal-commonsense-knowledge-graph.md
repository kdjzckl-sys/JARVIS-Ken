---
title: "MMCOMET: A Large-Scale Multimodal Commonsense Knowledge Graph for Visual Reasoning"
type: source
created: 2026-11-11
last_updated: 2026-11-11
sources: []
raw: raw/web/2026-11-11-mmcomet-a-large-scale-multimodal-commonsense-knowledge-graph.md
source_id: 2026-11-11-mmcomet-a-large-scale-multimodal-commonsense-knowledge-graph
author: unknown
published: unknown
url: https://arxiv.org/abs/2603.01055
tags: [multimodal, commonsense-reasoning, knowledge-graph, vision-language, benchmarking]
status: draft
---

# MMCOMET: A Large-Scale Multimodal Commonsense Knowledge Graph for Visual Reasoning

arXiv:2603.01055v3 (cs.AI). Abstract-only clipping. Auctus delivery surface #145. Paper #220 in JARVIS cluster.

## Summary

MMCOMET extends ATOMIC2020 — a text-only commonsense knowledge graph — by associating each commonsense triple with representative images through a hybrid alignment pipeline. The result is 900K+ multimodal tuples spanning 19 relation types covering physical, social, and eventive commonsense knowledge. The paper establishes a unified evaluation framework across five vision-language tasks (visual commonsense reasoning, visual question answering, visual storytelling, image editing, image captioning), and introduces an adaptive knowledge router that dynamically selects whether to use the external knowledge or bypass it based on task type.

## Key claims

- **load-bearing**: "multimodal grounding provides more contextually aligned and reliable knowledge compared to both text-only knowledge graphs and LLM-based knowledge generation, particularly in reasoning-intensive scenarios." Text-only KGs and LLM-generated knowledge both underperform visually grounded retrieval on tasks where visual context matters.
- Existing commonsense resources are "predominantly text-only and lack grounding in visual context," which leads to "semantically related but visually misaligned knowledge" retrieval — a structural failure, not a retrieval quality problem.
- Naive knowledge integration degrades performance in "perception-dominated settings" — settings where the model's direct visual interpretation is more reliable than retrieved textual commonsense. The adaptive knowledge router is the proposed fix.
- The paper proposes MMCOMET as "a scalable multimodal commonsense resource and a benchmark for studying the role of grounded knowledge in multimodal systems."

No numeric benchmark results are present in the clipping (abstract only).

## Connections

- [[mmcomet]] — the dataset entity; founding source
- [[atomic2020]] — the base commonsense KG that MMCOMET extends; founding source for entity stub
- [[adaptive-knowledge-routing]] — new concept; the per-task knowledge bypass mechanism
- [[mllm-spatial-reasoning]] — commonsense grounding is the third distinct failure axis (text-only KG → visually misaligned retrieval → reasoning errors) alongside the spatial planning and alignment-degradation axes already documented
- [[auctus-systems-and-ops]] — Auctus delivery surface #145: for Auctus client builds deploying multimodal AI systems over knowledge bases, MMCOMET establishes that text-only commonsense KGs are architecturally mismatched to vision-language tasks; the adaptive router pattern (task-conditional knowledge bypass) is the design principle — scope retrieval augmentation to reasoning-intensive stages and bypass it in perception-dominated stages; the text-KG vs. multimodal-KG performance gap is the client-facing argument for grounded knowledge resources over text-only alternatives
- [[jarvis]] — paper #220 in JARVIS cluster; adaptive-routing insight applies to any JARVIS multimodal subagent that retrieves commonsense or background knowledge to support visual reasoning
