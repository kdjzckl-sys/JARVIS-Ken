---
title: AI Reliability Engineering
type: concept
created: 2026-11-05
last_updated: 2026-11-05
sources: [2026-11-05-reliability-engineering-for-ai-systems-challenges-methods-an]
tags: [ai-reliability, reliability-engineering, fmea, agentic-systems]
status: stub
---

# AI Reliability Engineering

Adaptation of classical reliability engineering (FMEA, operational envelopes, accelerated testing, field monitoring, reliability growth) to AI systems. Core claim: benchmark accuracy measures capability, not reliability — a reliable AI system must also perform consistently across retrieval, memory, tool use, permissions, human oversight, and reasoning.

## Four-level diagnostic framework

(2026-11-05-reliability-engineering-for-ai-systems-challenges-methods-an)

1. **Component** — failure of an individual model or module
2. **Operational-loop** — failure at the interaction, retrieval, or tool-use layer
3. **Agentic-conduct** — failure of autonomous action selection, permissions, or oversight compliance
4. **Network and governance** — failure at the multi-system or organizational layer

The agentic-conduct level is the layer most directly applicable to JARVIS fleet agents and Auctus client deployments.

## Evidence program

- **TEVV** (Test, Evaluation, Verification, Validation) — structured evidence creation at each level
- **FRACAS** (Failure Reporting, Analysis and Corrective Action System) — systematic failure tracking and corrective action
- **Sequential monitoring** — field evidence that refreshes reliability estimates post-deployment
- **SMART framework** — statistical guidance for measurement and test planning
- **NIST AI RMF** — organizational governance layer for evaluation, monitoring, and mitigation

## Connections

[[jarvis]], [[auctus-systems-and-ops]], [[agentic-evaluation]]

# TODO: source needed
Single source (abstract only). Expand when full text or related empirical papers are available.
