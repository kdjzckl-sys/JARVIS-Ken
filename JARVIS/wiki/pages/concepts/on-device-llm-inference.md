---
title: On-Device LLM Inference
type: concept
created: 2026-11-11
last_updated: 2026-11-11
sources: [2026-11-11-engineagent-agentizing-on-device-llm-inference-engines-with]
tags: [mobile-ai, on-device, llm-inference, edge-computing, mobile-llm]
status: stub
---

# On-Device LLM Inference

Running LLM inference directly on mobile or edge hardware (CPUs, GPUs, NPUs) rather than via server API. Avoids latency, bandwidth, and privacy costs of cloud inference at the expense of model capability ceiling and the engineering cost of adapting models to heterogeneous hardware backends.

The model-enablement problem — adding support for a new LLM architecture to an existing on-device inference engine — requires coordinated changes across conversion, graph construction, operators, and hardware backends. Each new model may require cross-layer changes that existing coding agents miss because they lack awareness of the engine's abstraction hierarchy. EngineAgent (arXiv:2611.14356v1) is the first agentic system to automate this work at 75% end-to-end success vs. 33.3% for coding-agent baselines.

## Connections

- [[auctus-systems-and-ops]] — Auctus consulting context: on-device inference automation is a deployable AI infrastructure service; hierarchy-aware pre-indexing pattern is generalizable.
- [[alt-ego]] — Alt. Ego ships via Capacitor mobile; on-device inference for latency-sensitive features (identity assessment, in-session coaching) is a future deployment option.
- [[engineagent]] — the primary system addressing model enablement in this domain.

## Sources

- 2026-11-11-engineagent-agentizing-on-device-llm-inference-engines-with — founding source (EngineAgent).
