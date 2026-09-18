---
title: Agentic Resource Arbitration
type: concept
created: 2026-09-17
last_updated: 2026-09-17
sources: [2026-09-17-taming-the-agentic-ran-stability-guaranteed-arbitration-of-a]
tags: [multi-agent, arbitration, resource-contention, convergence, agentic-safety]
status: stub
---

# Agentic Resource Arbitration

The problem: two or more AI agents with individually-correct, individually-verified objectives share a resource. Neither agent's individual behavior is wrong — both close valid control loops — but their joint behavior produces instability (oscillation, starvation, interference) that neither would cause alone.

The solution class: a runtime arbitration layer that sits between agents and the shared resource. The arbitrator admits an agent's action only when it satisfies global feasibility conditions. The arbitration layer — not the agents — is responsible for system-level stability.

## Founding source: AURA (arXiv:2609.18857)

Demonstrated on a live O-RAN system with two competing rApps (latency SLA protection vs. energy efficiency). The paper names this the *agentic RAN* problem but the abstraction generalizes.

AURA's three-gate admission pattern:
1. **Feasibility invariant** — the action must not violate a pre-defined resource constraint (e.g., PRB count bounds)
2. **Per-variable dwell time** — the resource variable cannot be changed again until a minimum time has elapsed; prevents back-and-forth oscillation between agents
3. **Deadband** — the action is blocked if the current resource state is already within an acceptable operating range; prevents unnecessary churn

Convergence guarantee: the arbitrated system provably converges to a feasible operating point. This is stronger than empirical stability — it is a formal property of the arbitration layer independent of which specific agents it mediates.

Empirical results (live OAI testbed): excursions 8.4→0.4 PRB amplitude (>10×); starvation 40-55%→0.3%.

## Why this is distinct from related concepts

- **[[containment-verification]]**: containment verification addresses a *single* agent that might act outside its boundary. Resource arbitration addresses *multiple correct* agents whose joint action produces instability — different failure mode entirely.
- **[[social-laws-multi-agent]]**: social laws are pre-agreed design-time behavioral restrictions. Runtime arbitration is an external admission-control layer applicable to emergent, multi-vendor, or heterogeneous agent populations where pre-agreement is not possible. AURA explicitly targets "agents whose behavior emerges at run time" as its design case.
- **[[agentic-transaction-processing]]**: ATP validates a single agent's proposal against a constraint set. Resource arbitration manages state-transition interference across multiple agents writing the same shared variable.

## Application pattern for JARVIS and Auctus

Any multi-agent system sharing a stateful resource is in scope:
- JARVIS fleet: API quota, Obsidian file writes, `deals.json`, `inbox.md`, daily note
- Auctus multi-agent deliverables: parallel research agents writing to a shared output file, constraint-checking pipelines with shared state, concurrent deal-enrichment passes

Design recipe: (1) identify shared variables, (2) define feasibility invariants for each, (3) set dwell times to prevent oscillation, (4) add a deadband threshold per variable, (5) route all writes through the arbitration layer.

## Connections

- [[auctus-systems-and-ops]] — design pattern for Auctus multi-agent deliverables with shared resources; Auctus delivery surface #71
- [[jarvis]] — fleet resource governance; applies to JARVIS overnight loops sharing API quota and file writes; paper #145 in JARVIS cluster
- [[social-laws-multi-agent]] — contrasting design-time approach; AURA is the runtime counterpart for emergent agent populations
- [[containment-verification]] — adjacent safety concept; different failure mode (multi-agent conflict vs. single-agent boundary violation); ninth safety-stack layer
- [[multi-agent-social-emergence]] — emergent governance from survival pressure; resource arbitration provides intentional governance
