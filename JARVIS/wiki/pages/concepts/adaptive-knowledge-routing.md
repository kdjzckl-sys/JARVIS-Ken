---
title: Adaptive Knowledge Routing
type: concept
created: 2026-11-11
last_updated: 2026-11-11
sources: [2026-11-11-mmcomet-a-large-scale-multimodal-commonsense-knowledge-graph]
tags: [knowledge-augmentation, retrieval, routing, multimodal, vision-language]
status: stub
---

# Adaptive Knowledge Routing

Task-conditional mechanism that dynamically selects whether to inject external knowledge into a model's context or bypass it entirely. Introduced in the MMCOMET paper (arXiv:2603.01055v3) as a mitigation for the finding that naive knowledge integration introduces noise in "perception-dominated settings" — tasks where the model's direct visual interpretation is more reliable than retrieved commonsense.

The core insight: external knowledge is not uniformly helpful across task types. Reasoning-intensive tasks benefit from commonsense grounding; perception-dominated tasks are degraded by it. The router must classify the task type before deciding whether to retrieve.

## Connections

- [[mmcomet]] — founding source; MMCOMET introduces the adaptive router alongside the dataset
- [[atomic2020]] — the knowledge base the router gates access to
- [[mllm-spatial-reasoning]] — applies to the visual reasoning failure cluster
- [[auctus-systems-and-ops]] — design pattern for Auctus multimodal pipelines: scope retrieval augmentation to reasoning-intensive stages
- [[jarvis]] — routing-at-retrieval pattern applicable to any JARVIS subagent that augments multimodal tasks with external knowledge
