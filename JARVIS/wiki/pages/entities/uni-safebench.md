---
title: Uni-SafeBench
type: entity
created: 2026-08-19
last_updated: 2026-08-19
sources: [2026-08-19-does-unification-come-at-a-cost-uni-safebench-a-safety-bench]
tags: [benchmark, safety, multimodal, evaluation]
status: stub
---

# Uni-SafeBench

Safety benchmark for Unified Multimodal Large Models (UMLMs). Introduced in arXiv:2604.00547v2. Covers 6 major safety categories across 7 task types.

Companion: Uni-Judger, a framework that decouples contextual safety from intrinsic safety in UMLM evaluation.

Load-bearing finding: open-source UMLMs show substantially lower safety performance than specialized models — especially on generation tasks — and original base-LLM safety alignment is not consistently preserved after unification.

## Sources

- (2026-08-19-does-unification-come-at-a-cost-uni-safebench-a-safety-bench) — founding source

## Connections

- [[auctus-systems-and-ops]] — UMLM safety gap is delivery checklist surface #17
- [[jarvis]] — threat model for JARVIS agents using unified multimodal backends
- [[agentic-evaluation]] — D30 in the evaluation dimension taxonomy
- [[eval-safety-gap]] — empirical instance of proxy-target divergence under architectural unification
