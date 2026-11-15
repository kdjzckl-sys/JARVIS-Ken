---
title: LEAP (agentic formal theorem prover)
type: entity
created: 2026-11-14
last_updated: 2026-11-14
sources: [2026-11-14-leap-supercharging-llms-for-formal-mathematics-with-agentic]
tags: [formal-mathematics, theorem-proving, lean, agentic-framework]
status: stub
---

# LEAP (agentic formal theorem prover)

LEAP is an agentic framework enabling general-purpose LLMs to perform automated formal theorem proving in Lean. Core design: decompose problems into smaller units, bridge informal blueprints (natural language) with formal Lean syntax, use continuous compiler feedback for iterative self-refinement. First known system to close the gap between general-purpose and specialized IMO-level formal math models through scaffolding alone.

Key results (Lean-IMO-Bench): one-shot formal solve rate from <10% to 70%, surpassing the 48% benchmark of a gold-medal IMO specialist; all 12 Putnam 2025 problems solved; research-level proof for a Knuth Hamiltonian decomposition subproblem verified.

Founding source: [[2026-11-14-leap-supercharging-llms-for-formal-mathematics-with-agentic]] (arXiv:2606.03303v3).

## Sources

- [[2026-11-14-leap-supercharging-llms-for-formal-mathematics-with-agentic]] — founding source; abstract only

## Connections

- [[formal-theorem-proving]] — LEAP is an instantiation of this concept
- [[lean-imo-bench]] — benchmark introduced alongside LEAP
- [[higher-order-logical-reasoning]] — LEAP is a capability source for formal logical reasoning
- [[jarvis]] — scaffolding pattern applicable to JARVIS verification-gated workflows
- [[auctus-systems-and-ops]] — formal verification scaffolding pattern for Auctus pipeline builds
