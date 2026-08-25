---
title: "Does Unification Come at a Cost? Uni-SafeBench: A Safety Benchmark for Unified Multimodal Large Models"
type: source
created: 2026-08-19
last_updated: 2026-08-19
sources: []
raw: raw/web/2026-08-19-does-unification-come-at-a-cost-uni-safebench-a-safety-bench.md
source_id: 2026-08-19-does-unification-come-at-a-cost-uni-safebench-a-safety-bench
author: unknown
published: 2026-04
url: https://arxiv.org/abs/2604.00547
tags: [ai-safety, multimodal, benchmarking, agentic-evaluation]
status: stub
---

# Does Unification Come at a Cost? Uni-SafeBench

arXiv:2604.00547v2 (cs.AI, 2026-04). Abstract only. Paper #85 in JARVIS multi-agent cluster.

## Summary

Unified Multimodal Large Models (UMLMs) integrate understanding and generation within a single architecture. This paper introduces Uni-SafeBench — a comprehensive safety benchmark covering 6 major safety categories across 7 task types — and Uni-Judger, a framework that decouples contextual safety from intrinsic safety. Evaluation across Uni-SafeBench finds: (1) the original safety alignment of the underlying LLM is not consistently preserved in current unified models; (2) open-source UMLMs exhibit substantially lower safety performance than specialized models, particularly on the generation side.

## Key claims

- **load-bearing**: "the original safety alignment of the underlying LLM is not consistently preserved in current unified models" — unification erases safety alignment that the base LLM had established.
- Open-source UMLMs are substantially weaker than models specialized for either generation or understanding alone; the gap is largest on generation tasks.
- Uni-Judger decouples contextual safety (safety conditioned on context) from intrinsic safety (base model safety properties) — a methodological contribution enabling cleaner attribution of safety failures.
- Existing safety benchmarks focus on isolated understanding or generation tasks and fail to evaluate holistic safety across the unified task distribution.

## Connections

- [[jarvis]] — JARVIS dispatches and runs multimodal-capable models; safety alignment degradation under unification is a direct threat model for any JARVIS agent using a UMLM backbone.
- [[auctus-systems-and-ops]] — Auctus client deliverables that use or evaluate multimodal models need to account for unification-induced safety regression; delivery checklist surface #17 (UMLM safety gap).
- [[uni-safebench]] — the benchmark entity introduced by this paper.
- [[agentic-evaluation]] — D30: UMLM safety alignment under unification; orthogonal to prior 29 dimensions which address reasoning, retrieval, code, and process-level evaluation; safety-alignment preservation under architectural unification is unmeasured by any prior axis.
- [[eval-safety-gap]] — unification-induced safety regression is a concrete proxy-target divergence instance: the proxy (standard LLM safety alignment) diverges from the target (holistic UMLM safety across understanding + generation tasks).
