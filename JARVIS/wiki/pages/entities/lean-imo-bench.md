---
title: Lean-IMO-Bench
type: entity
created: 2026-11-14
last_updated: 2026-11-14
sources: [2026-11-14-leap-supercharging-llms-for-formal-mathematics-with-agentic]
tags: [benchmark, formal-mathematics, theorem-proving, lean, imo]
status: stub
---

# Lean-IMO-Bench

Benchmark of IMO-style problems formalized in Lean, introduced with LEAP (arXiv:2606.03303v3). Design goal: remain unsaturated as existing formal math benchmarks (miniF2F) approach ceiling. Features short problem statements with highly non-routine, multi-step proofs across a wide range of difficulty levels.

Baseline: general-purpose LLMs solve <10% one-shot; LEAP raises this to 70%; the specialized gold-medal IMO system achieves 48% — LEAP surpasses both.

## Sources

- [[2026-11-14-leap-supercharging-llms-for-formal-mathematics-with-agentic]] — founding source; abstract only

## Connections

- [[leap-theorem-prover]] — LEAP is the system evaluated on this benchmark
- [[agentic-evaluation]] — Lean-IMO-Bench extends the formal reasoning evaluation surface
- [[formal-theorem-proving]] — domain this benchmark measures
- [[higher-order-logical-reasoning]] — formal logical reasoning at the IMO/Putnam level
- [[auctus-systems-and-ops]] — benchmark design pattern (unsaturated by design) informs Auctus eval methodology
