---
title: "Taming the Agentic RAN: Stability-Guaranteed Arbitration of Autonomous AI Agents in O-RAN"
type: source
created: 2026-09-17
last_updated: 2026-09-17
sources: []
tags: [multi-agent, arbitration, o-ran, resource-contention, convergence, agentic-safety]
status: draft
raw: raw/web/2026-09-17-taming-the-agentic-ran-stability-guaranteed-arbitration-of-a.md
source_id: 2026-09-17-taming-the-agentic-ran-stability-guaranteed-arbitration-of-a
author: unknown
published: 2026-09-17
url: https://arxiv.org/abs/2609.18857
---

# Taming the Agentic RAN: Stability-Guaranteed Arbitration of Autonomous AI Agents in O-RAN

arXiv:2609.18857v1 (cs.AI) — abstract only. Implemented on OpenAirInterface (OAI) testbed.

Paper #145 in JARVIS multi-agent cluster. Auctus delivery surface #71.

## Summary

O-RAN's control plane is becoming agentic: autonomous AI agents (rApps, from different vendors) independently run closed-loop control over shared radio resources. The paper demonstrates on a live system that this independence is unsafe — and proposes AURA (Autonomous agent Use Robustness Architecture), a lightweight arbitration layer that provably resolves the conflict.

## Key claims

- **load-bearing** "Two agents with individually correct objectives — one protecting a latency SLA and one maximizing utilization for energy efficiency — jointly drive recurring opposing excursions of the shared resource partition that neither produces alone." Agent-level correctness does not imply system-level stability.
- Existing conflict-mitigation mechanisms presume a statically known application population; they cannot govern agents whose behavior emerges at run time.
- AURA admits agent actions only when they satisfy three gatekeeping conditions: (a) feasibility invariants (action cannot violate resource constraints), (b) per-variable dwell times (prevents rapid back-and-forth oscillation between agents), (c) deadband (action blocked if current state is already within acceptable range).
- The arbitrated system is formally proved to converge to a feasible operating point.
- Empirical results on live OAI testbed: shared-state excursions reduced >10× (8.4→0.4 PRB amplitude); cross-slice starvation eliminated (40-55%→0.3%); protected-slice latency compliance unchanged — "a trade-off the convergence guarantee makes explicit."

## Relationship to the safety stack

AURA is distinct from prior safety-stack layers. [[containment-verification]], [[nl-runtime-safety-compilation]], [[dynamic-safety-shielding]], [[agentic-transaction-processing]], and [[persona-execution-separation]] all address a single agentic system violating or escaping its own safety specification. AURA addresses a different failure mode: **two individually-correct systems producing joint instability** when sharing a resource without central coordination.

The failure mechanism is phase opposition — each agent's correct closed-loop response to the current resource state undoes the other agent's prior action, producing oscillation neither would generate alone. The fix is an arbitration layer (not a constraint on either agent's objective) that admits actions based on global feasibility, not just per-agent correctness.

This maps to a ninth distinct failure mode in the JARVIS containment/safety concept cluster. See [[agentic-resource-arbitration]] for the generalized concept.

## Relationship to social laws

[[social-laws-multi-agent]] addresses the same root problem (agent interference) via a different mechanism at a different temporal location:

| | Social Laws | AURA |
|---|---|---|
| When applied | Design time | Runtime |
| Mechanism | Pre-agreed behavioral restrictions | Admission control + dwell time + deadband |
| Guarantee | Agent utility retention (α-robustness) | System convergence to feasible point |
| Agent cooperation needed | Yes (all agents must comply with the law) | No (arbitration is external) |
| Handles emergent agents | No (static population assumed) | Yes (explicitly designed for run-time emergence) |

AURA's explicit advantage is handling emergent agents — the paper specifically notes this as the failure point of existing mechanisms. This makes AURA-style runtime arbitration the stronger pattern for multi-vendor, heterogeneous, or evolving agent populations.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #71: any Auctus multi-agent client build deploying multiple independently-operating agents over a shared resource (shared API quota, shared output buffer, shared state file, shared database write lanes) must account for the jointly-produced oscillation failure mode; AURA's three-gate admission pattern (feasibility invariant + dwell time + deadband) is the design template; convergence proof means the arbitration layer can be offered as a reliability guarantee; static conflict-mitigation assumes a known agent population — any build adding agents at runtime requires runtime arbitration
- [[jarvis]] — paper #145 in JARVIS multi-agent cluster; JARVIS overnight loop fleet shares resources (API quota, Obsidian file writes, deals.json); AURA's dwell-time mechanism maps to the existing per-agent mutex pattern; arbitration layer architecture is the design template for a future fleet-level resource governor
- [[agentic-resource-arbitration]] — founding source for this concept
- [[social-laws-multi-agent]] — contrasting approach: design-time vs runtime, utility-retention vs convergence-guarantee; runtime arbitration is more robust to emergent agent populations
- [[containment-verification]] — ninth safety-stack layer: multi-agent resource conflict failure mode (distinct from single-agent boundary violation)
- [[multi-agent-social-emergence]] — complementary: documents unintended governance emerging from survival pressure; AURA provides intentional governance via arbitration
