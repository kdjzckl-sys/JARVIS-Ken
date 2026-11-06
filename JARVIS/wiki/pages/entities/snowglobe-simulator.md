---
title: Snowglobe (CX Agent Simulator)
type: entity
created: 2026-11-06
last_updated: 2026-11-06
sources: [2026-11-06-screen-before-you-serve-simulation-for-production-customer-e]
tags: [simulation, cx-agents, pre-deployment, fintech]
status: stub
---

# Snowglobe (CX Agent Simulator)

Pre-deployment simulation framework developed at [[nubank]]. Architecture: synthetic customers react to agent responses; simulated tool outputs substitute for production backends. Enables multi-step agentic CX workflows to run without customer exposure or production system invocations.

Validated across 4 deployed versions of Nubank's Card Delivery and Card Management agents: simulated and production binary evaluator scores show high correlation, confirming simulation as a reliable pre-deployment screening layer.

# TODO: source needed beyond the Screen Before You Serve paper for implementation details (open-source availability, architecture specifics).

## Sources

- (2026-11-06-screen-before-you-serve-simulation-for-production-customer-e) — founding source; Snowglobe described as the simulator used across 4 agent versions at Nubank.

## Connections

- [[nubank]] — developed by Nubank.
- [[auctus-systems-and-ops]] — Snowglobe pattern (synthetic personas + simulated tool outputs) is the design template for Auctus pre-deployment CX agent gates.
- [[ab-test-simulation]] — Snowglobe is a concrete production implementation of the broader simulation-before-deployment paradigm.
