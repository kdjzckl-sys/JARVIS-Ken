---
title: EngineAgent
type: entity
created: 2026-11-11
last_updated: 2026-11-11
sources: [2026-11-11-engineagent-agentizing-on-device-llm-inference-engines-with]
tags: [on-device-llm, mobile-inference, agentic-system, model-enablement]
status: stub
---

# EngineAgent

Agentic system for automating LLM model enablement on on-device inference engines (arXiv:2611.14356v1). Separates reusable engine/hardware knowledge from model-specific implementation via a hierarchy-aware engine index; builder + auditor agent split coordinates cross-layer changes (conversion → graph construction → operators → hardware backends) and iterative device-side debugging.

75% end-to-end success across 12 tasks (3 mobile LLMs × 4 engine–backend pairs on CPUs/GPUs/NPUs) vs. 33.3% coding-agent baseline. Success criterion: compilation + on-device execution + output-logit agreement with reference implementations.

## Connections

- [[auctus-systems-and-ops]] — delivery surface #141; builder+auditor pattern generalizes to multi-layer software coordination; hierarchy-aware pre-indexing is a reusable design pattern.
- [[alt-ego]] — mobile app deployment context; on-device inference enablement is upstream of Capacitor-based LLM features.
- [[on-device-llm-inference]] — the problem domain this system addresses.
- [[agentic-evaluation]] — D128; hardware-in-the-loop success criteria.

## Sources

- 2026-11-11-engineagent-agentizing-on-device-llm-inference-engines-with — founding source.
