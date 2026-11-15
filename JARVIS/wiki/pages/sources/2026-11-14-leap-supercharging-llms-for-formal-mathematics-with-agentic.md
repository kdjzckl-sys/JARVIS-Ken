---
title: "LEAP: Supercharging LLMs for Formal Mathematics with Agentic Frameworks"
type: source
created: 2026-11-14
last_updated: 2026-11-14
sources: []
tags: [formal-mathematics, theorem-proving, lean, agentic-framework, llm-reasoning, automated-theorem-proving]
status: draft
raw: raw/web/2026-11-14-leap-supercharging-llms-for-formal-mathematics-with-agentic.md
source_id: 2026-11-14-leap-supercharging-llms-for-formal-mathematics-with-agentic
author: unknown
published: 2026-11-14
url: https://arxiv.org/abs/2606.03303
---

# LEAP: Supercharging LLMs for Formal Mathematics with Agentic Frameworks

arXiv:2606.03303v3. Abstract only.

## Summary

LEAP is an agentic framework that enables general-purpose foundation models to achieve state-of-the-art performance on automated formal theorem proving in Lean. The core design: decompose complex proofs into smaller subproblems, bridge informal reasoning "blueprints" (natural language) with formal proof construction (Lean syntax), and use continuous Lean compiler feedback to drive iterative self-refinement. LEAP introduces Lean-IMO-Bench — IMO-style problems formalized in Lean, with short statements and highly non-routine multi-step proofs across difficulty levels, designed to remain unsaturated as older benchmarks (miniF2F) approach ceiling. Key results: all 12 Putnam 2025 problems solved; one-shot formal solve rate on Lean-IMO-Bench raised from below 10% to 70%, surpassing the 48% benchmark of a specialized gold-medal IMO system; research-level application demonstrated by autonomously formalizing a verified proof for a key subproblem in Knuth's Hamiltonian decomposition of even-order Cayley graphs.

## Key claims

- **load-bearing**: "LEAP boosts the one-shot formal solve rate of general-purpose LLMs from below 10% to 70%" on Lean-IMO-Bench, surpassing the 48% benchmark set by a specialized, gold-medal-caliber IMO system — the gap between general-purpose and specialized systems is closed by agentic scaffolding alone.
- LEAP solves all 12 problems in the 2025 Putnam Competition, matching results from frontier formal mathematical models.
- The three-part pattern driving the result: (1) problem decomposition into smaller formal units, (2) informal blueprint reasoning as a bridge to formal syntax, (3) continuous Lean compiler feedback loop enabling iterative self-refinement.
- Lean-IMO-Bench is introduced as a rigorous evaluation surface beyond saturating benchmarks: short problem statements, non-routine proofs, wide difficulty range.
- Research-level utility confirmed: verified proof for a key subproblem in Knuth's Hamiltonian decomposition of even-order Cayley graphs — not a competition problem, an open combinatorial challenge.

## JARVIS relevance

The decompose-blueprint-verify loop (informal reasoning → formal decomposition → compiler feedback → refinement) is the generalizable scaffolding pattern here. For JARVIS: any workflow requiring formal verification of AI-produced outputs — code generation with test-suite gates, structured data transformations with schema validators, compliance rule application with formal checkers — can use this same architecture. The result that a general-purpose model out-performs a specialized one when scaffolded correctly is consistent with the openJiuwen and harness-induced-belief-divergence findings in this cluster: model choice is secondary to scaffolding architecture.

The Lean-IMO-Bench design principle (short statements, non-routine multi-step proofs, unsaturated by design) is worth noting for JARVIS benchmark design: a good benchmark resists the saturation dynamic by requiring compositional, non-routine reasoning rather than pattern-matching.

## Connections

- [[jarvis]] — decompose-blueprint-verify loop applies to any verification-gated JARVIS agent workflow
- [[auctus-systems-and-ops]] — formal verification scaffolding pattern applies to Auctus compliance/validation pipeline builds
- [[agentic-evaluation]] — LEAP introduces Lean-IMO-Bench as a new formal mathematical reasoning evaluation surface
- [[formal-theorem-proving]] — founding source for this concept stub
- [[leap-theorem-prover]] — the entity this source describes
- [[lean-imo-bench]] — benchmark entity introduced by this paper
- [[higher-order-logical-reasoning]] — LEAP is the first capability source (not just a failure benchmark) in this cluster
