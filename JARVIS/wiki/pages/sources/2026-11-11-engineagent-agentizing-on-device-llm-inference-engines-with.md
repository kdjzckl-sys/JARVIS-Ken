---
title: "EngineAgent: Agentizing On-Device LLM Inference Engines with Inference Stack Hierarchy Awareness and Hardware Abilities"
type: source
created: 2026-11-11
last_updated: 2026-11-11
source_id: 2026-11-11-engineagent-agentizing-on-device-llm-inference-engines-with
raw: raw/web/2026-11-11-engineagent-agentizing-on-device-llm-inference-engines-with.md
author: unknown
published: unknown
url: https://arxiv.org/abs/2611.14356
sources: []
tags: [on-device-llm, mobile-inference, agentic-coding, model-enablement, mobile-ai, systems]
status: stub
---

# EngineAgent: Agentizing On-Device LLM Inference Engines with Inference Stack Hierarchy Awareness and Hardware Abilities

arXiv:2611.14356v1 (cs.AI). Auto-clipped 2026-11-11. Abstract only. D128 in [[agentic-evaluation]]. Auctus delivery surface #141. Paper #216 in JARVIS cluster.

## Summary

EngineAgent is an agentic system for automating the enablement of new LLM models on on-device inference engines — the recurring, costly work of updating conversion pipelines, graph construction, operators, and hardware backends each time a new mobile LLM must be supported on heterogeneous mobile hardware.

The core insight is to separate reusable engine and hardware knowledge from model-specific implementation. Before a new model is attempted, EngineAgent constructs a hierarchy-aware engine index that captures engine abstraction layers and cross-layer dependencies, and pre-validates backend-specific build, execution, and debugging workflows using already-supported models. For each new model, a **builder** uses this index to coordinate cross-layer changes; an **auditor** checks implementation completeness and drives iterative debugging through device-side validation.

Evaluated across 12 tasks spanning three mobile LLMs and four engine–backend pairs on CPUs, GPUs, and NPUs. Success requires end-to-end compilation, on-device execution, and output-logit agreement with reference implementations — a stricter criterion than most agentic code benchmarks.

## Key claims

- **load-bearing** 75% end-to-end success vs. 33.3% for the strongest coding-agent baseline — separation of reusable engine/hardware knowledge from model-specific implementation is the operative mechanism; existing coding agents miss cross-layer dependencies and fail to diagnose failures across host–device execution paths.
- Hierarchy-aware engine index captures cross-layer dependencies (conversion → graph construction → operators → hardware backends) pre-validated on known-good supported models before attempting new ones.
- Builder + auditor split: builder coordinates cross-layer changes using pre-indexed knowledge; auditor drives iterative device-side debugging with device-side validation signals.
- EngineAgent reduces average per-task time and model-API cost relative to baselines using the same underlying LLMs.
- Abstract only; specific mobile LLMs, engine–backend pairs, and numerical per-backend breakdowns not available in clipping.

## Quotes

> "Existing coding agents often miss these cross-layer dependencies and struggle to diagnose failures across host–device execution paths."

> "Its key insight is to separate reusable engine and hardware knowledge from model-specific implementation."

> "EngineAgent achieves 75% end-to-end success with either of two underlying LLMs, versus 33.3% for the strongest coding-agent baseline."

## Connections

- [[auctus-systems-and-ops]] — entity; Auctus delivery surface #141; the builder+auditor agentic pattern for cross-layer dependency automation generalizes to any multi-layer software system where changes cascade across abstraction levels (compliance automation, CI/CD pipeline adaptation, infrastructure provisioning).
- [[alt-ego]] — entity; Alt. Ego ships a mobile app via Capacitor and may integrate on-device LLM inference for latency-sensitive features (identity assessment, in-session coaching); EngineAgent's enablement automation is upstream of that path.
- [[jarvis]] — entity; JARVIS fleet runs coding agents for multi-layer systems; the hierarchical knowledge index + builder/auditor split applies to JARVIS coding-agent workflows requiring coordinated cross-layer changes.
- [[agentic-evaluation]] — D128; hardware-in-the-loop success criteria (output-logit agreement across CPUs/GPUs/NPUs) is a stricter evaluation regime than most agentic code benchmarks.
- [[engineagent]] — founding source for this entity stub.
- [[on-device-llm-inference]] — founding source for this concept stub.
