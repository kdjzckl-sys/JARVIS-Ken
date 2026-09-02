---
title: Agentic Transaction Processing
type: concept
created: 2026-09-01
last_updated: 2026-09-01
sources: [2026-09-01-mnemosyne-agentic-transaction-processing-for-validating-and]
tags: [agentic-safety, workflow-validation, runtime-enforcement, transaction-processing]
status: stub
---

# Agentic Transaction Processing

A safety paradigm for LLM-driven workflow systems that treats all LLM-generated actions as **untrusted proposals** until a deterministic admission layer validates and commits them. Founding source: arXiv:2607.00269v3 (Mnemosyne, paper #119 in JARVIS cluster).

## Core idea

**Two-sided principle**: (1) a proposal is not truth — LLMs may generate actions that are well-formed but stale, infeasible, conflicting, or destructive; (2) no proposal foresees every disruption — even valid proposals can be disrupted mid-execution. ATP's response: "Anything may propose, but only the runtime admits and commits."

Formally, ATP defines an executable constraint set C. Generated actions enter as proposals; a deterministic admission layer tests each proposal against C before execution. Proposals that fail admission are discarded. Disruptions (failures, collisions, environmental changes) trigger bounded reactive repair — the repair output re-enters admission, closing the loop.

## Mnemosyne (ATP reference implementation)

Four mechanisms:
1. **Append-only transition log** — immutable record of committed state transitions
2. **Effective-state projection** — derives current effective state from the log without mutation
3. **Dependency-safe compensation** — rolls back dependent actions before compensating a failed step
4. **Active contract records** — tracks in-flight obligations to prevent abandonment

Four proven safety properties (under stated assumptions, relative to C):
- Authority separation
- Serial-equivalent generative admission
- Evidence-preserving repair
- Obligation containment

## Performance

5.2–6.6% incremental throughput cost over the same local durable commit path. Local repair edits nearly an order of magnitude fewer operations than global recompute. The cost of admission gating is small; the cost savings from bounded repair vs. full replanning are large.

## Relationship to [[containment-verification]]

ATP and containment verification are **orthogonal and composable**, not competing:

| Layer | What it covers |
|---|---|
| [[containment-verification]] (arXiv:2605.09045) | Framework layer: proves boundary policy holds for all model actions, regardless of alignment |
| ATP / Mnemosyne (arXiv:2607.00269) | Execution layer: rejects stale/infeasible/conflicting proposals before they reach the boundary |
| [[dynamic-safety-shielding]] (arXiv:2505.22104) | Specification layer: adapts the safety spec itself at runtime without full recomputation |
| [[stateful-authorization-effects]] (arXiv:2608.21159) | Delivery layer: prevents duplicate real-world effects under retry/crash-recovery |

A complete safety stack for a production agentic system needs all four. ATP specifically closes the gap between "model outputs an action" and "action reaches the framework boundary" — the validation gap that containment verification assumes is already resolved.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery checklist surface #45; any Auctus deliverable executing real-world actions via LLM generation should gate through an ATP-style admission layer
- [[jarvis]] — JARVIS dispatch architecture; append-only log + effective-state projection + bounded repair are applicable to JARVIS agent dispatch reliability
- [[containment-verification]] — framework-layer complement; the two are composable, not competing
- [[agentic-evaluation]] — D54; Mnemosyne benchmarked across nine safety benchmarks + Temporal SDK + 12-scenario interruption stress test
