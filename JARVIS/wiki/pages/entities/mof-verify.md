---
title: MOF-Verify
type: entity
created: 2026-11-06
last_updated: 2026-11-06
sources: [2026-11-06-mof-verify-a-failure-aware-agentic-harness-for-mof-hypothesi]
tags: [materials-science, mof, agentic-harness, benchmark, scientific-verification]
status: stub
---

# MOF-Verify

Failure-aware agentic harness and diagnostic benchmark for LLM-based Metal-Organic Framework (MOF) hypothesis verification. Developed by IMMS-Ewha. arXiv:2610.03056. Code and benchmark records: https://github.com/IMMS-Ewha/MOF-Verify-Benchmark.

## What it is

A system + benchmark pair for the materials science domain. The diagnostic benchmark (T-MOF-1–4) covers four task families:

- **T-MOF-1** — structural grounding (resolving MOF identifiers to structures)
- **T-MOF-2** — synthesis-condition verification (conditions dependent on experimental context)
- **T-MOF-3** — evidence-sufficiency verification (heterogeneous literature evidence)
- **T-MOF-4** — MLIP-based computational verification (requires computation, not retrieval)

T-MOF-1–3 run under three oracle-isolation settings — closed-book, retrieval-enabled, oracle-evidence — to localize failures at the knowledge-access, evidence-acquisition, and reasoning layers respectively. T-MOF-4 evaluates computational verification independently.

The MOF-Verify harness uses diagnosed failure modes to target structural, literature, evidence-sufficiency, and computational bottlenecks in sequence before issuing a final verdict. Gains over direct inference and retrieval-based baselines concentrate in structural grounding and evidence sufficiency.

## Sources

- 2026-11-06-mof-verify-a-failure-aware-agentic-harness-for-mof-hypothesi (founding source; abstract only)

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #139; the diagnose-first, harness-second design pattern generalizes to any verification pipeline with heterogeneous evidence sources.
- [[agentic-evaluation]] — D126; instance of multi-setting failure-localization benchmark design.
- [[eval-safety-gap]] — oracle-isolation evaluation (ground-truth injection per pipeline stage) exposes which stage is responsible for failure, structurally equivalent to the proxy-target decomposition pattern.

# TODO: source needed

Full paper needed to report numerical results (baseline comparisons, per-task performance deltas, backbone LLM breakdown).
