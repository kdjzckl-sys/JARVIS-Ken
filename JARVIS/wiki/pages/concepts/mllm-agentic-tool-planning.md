---
title: MLLM Agentic Tool Planning
type: concept
created: 2026-08-25
last_updated: 2026-08-25
sources: [2026-08-25-atp-bench-towards-agentic-tool-planning-for-mllm-interleaved]
tags: [mllm, tool-planning, agentic, evaluation, multimodal, interleaved-generation]
status: stub
---

# MLLM Agentic Tool Planning

Paradigm in which a Multimodal LLM acts as a central controller autonomously deciding when, where, and which tools to invoke to produce interleaved text-and-image responses for visual-critical queries. Proposed in ATP-Bench (arXiv:2603.29902) as the next milestone beyond current paradigms.

**The problem current systems fail at**: image generation (creative) and image retrieval (factual) are treated as mutually exclusive pipelines. ATP requires the model to unify both under a single autonomous decision process — selecting generation vs. retrieval at every visual slot in a response, conditioned on query type and context.

**Capability finding (founding source arXiv:2603.29902)**: 10 SOTA MLLMs show significant struggles with coherent interleaved planning and exhibit large variation in tool-use behavior.

**MAM evaluation methodology**: Multi-Agent MLLM-as-a-Judge evaluates tool-call precision and missed tool-use opportunities without ground-truth references, independent of execution and tool backends. Prior tool-use evaluations conflate planning quality with execution outcomes — MAM is the structural fix.

# TODO: source needed
Full paper for quantitative breakdown by model, category, and intent type.

## Connections

- [[atp-bench]] — benchmark entity measuring this paradigm
- [[agentic-evaluation]] — D37 in the evaluation hierarchy
- [[mllm-spatial-reasoning]] — adjacent MLLM capability ceiling (spatial/planning); tool-planning failure is orthogonal — different capability, different task class
- [[auctus-systems-and-ops]] — Auctus multi-agent pipelines mixing generation and retrieval tools
- [[jarvis]] — JARVIS dispatch chains requiring interleaved tool selection
