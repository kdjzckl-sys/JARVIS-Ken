---
title: "Mnemosyne: Agentic Transaction Processing for Validating and Repairing AI-generated Workflows"
type: source
created: 2026-09-01
last_updated: 2026-09-01
raw: raw/web/2026-09-01-mnemosyne-agentic-transaction-processing-for-validating-and.md
source_id: 2026-09-01-mnemosyne-agentic-transaction-processing-for-validating-and
author: unknown
published: 2026-09-01
url: https://arxiv.org/abs/2607.00269
sources: []
tags: [agentic-safety, workflow-validation, transaction-processing, formal-verification]
status: stub
---

# Mnemosyne: Agentic Transaction Processing for Validating and Repairing AI-generated Workflows

arXiv:2607.00269v3 (cs.AI). Abstract only. Paper #119 in the JARVIS multi-agent cluster. D54 in [[agentic-evaluation]]. Auctus delivery checklist surface #45.

## Summary

Introduces **Agentic Transaction Processing (ATP)** — a framework that treats LLM-generated workflow actions as untrusted proposals pending deterministic admission. The admission gate checks proposals against an executable constraint set C before committing; proposals that fail are discarded; unforeseen disruptions trigger bounded reactive repair whose output re-enters admission.

**Mnemosyne** is the realization of ATP, built on four mechanisms:
- Append-only transition log
- Effective-state projection
- Dependency-safe compensation
- Active contract records

## Key claims

- **load-bearing** "A proposal is not truth, and no proposal foresees every disruption. Anything may propose, but only the runtime admits and commits; unforeseen disruptions trigger bounded reactive repair whose output re-enters admission."
- Four formally proven safety properties: authority separation, serial-equivalent generative admission, evidence-preserving repair, and obligation containment.
- 5.2–6.6% incremental throughput cost over the same local durable commit path — the runtime enforcement overhead is small.
- Local repair edits nearly an order of magnitude fewer operations than global recompute — bounded repair is substantially cheaper than replanning from scratch.
- Nine safety benchmarks: ATP rejects every targeted violation while admitting valid work.
- Four-case Temporal SDK comparison confirms correctness.
- 12-scenario interruption stress test: rejects every stale recovery candidate without losing observations or producing invalid commits.
- Two bounded pilots: 80 proposals from four heterogeneous LLMs through the same gate; 24/40 mid-execution proposals admitted, 16 rejected (including 4 explicit safety rejections); zero invalid commits.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery checklist surface #45: any multi-agent Auctus deliverable that executes real-world actions (API calls, data writes, external service triggers) should treat LLM-generated actions as untrusted proposals and gate them through a deterministic admission layer; ATP's 5.2–6.6% throughput cost is operationally acceptable; bounded reactive repair is far cheaper than global recompute on disruption
- [[jarvis]] — JARVIS dispatch layer emits LLM-generated actions into the system; ATP's append-only log + effective-state projection + bounded repair are directly applicable design patterns for JARVIS agent dispatch reliability and recovery
- [[containment-verification]] — orthogonal and composable: containment verification (arXiv:2605.09045, paper #18) proves a framework-layer boundary policy holds for all model actions; ATP adds an execution-layer admission gate that rejects stale, infeasible, or conflicting proposals before they reach the boundary; both layers needed for full coverage
- [[agentic-transaction-processing]] — the concept page for this paradigm
- [[agentic-evaluation]] — D54; nine safety benchmarks; four-case Temporal SDK comparison; 12-scenario interruption stress test
