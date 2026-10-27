---
title: Symbolic Rule Translation
type: concept
created: 2026-10-27
last_updated: 2026-10-27
sources: [2026-10-27-diagnosticiq-a-benchmark-for-llm-based-industrial-maintenanc]
tags: [industrial-maintenance, symbolic-ai, llm-capabilities, expert-systems]
status: stub
---

# Symbolic Rule Translation

The task of converting expert-authored symbolic monitoring rules (IF-sensor-condition THEN action) into appropriate maintenance steps for industrial assets. The bottleneck: rules are written by engineers; translating them into corrective actions requires years of asset-specific operational experience that LLMs have not reliably acquired.

DiagnosticIQ (arXiv:2605.08614) is the founding benchmark for this task. Key finding: frontier LLMs pattern-match on template-style rule inputs but break under structural perturbation (distractor expansion, condition inversion). The gap between base-benchmark scores and perturbation-variant scores is the diagnostic signal.

## Connections

[[auctus-systems-and-ops]] — relevant for Auctus client deployments in industrial operations.

[[diagnosticiq]] — founding entity; the benchmark measuring LLM performance on this task.

[[benchmark-contamination]] — pattern-matching over genuine rule reasoning is the dominant frontier failure mode on this task.

[[eval-safety-gap]] — base accuracy overstates LLM capability for symbolic rule translation; perturbation variants are the reliable gate.

# TODO: source needed

Additional primary sources on symbolic AI rule systems, expert system knowledge representation, and LLM-vs-symbolic-reasoning comparisons.
