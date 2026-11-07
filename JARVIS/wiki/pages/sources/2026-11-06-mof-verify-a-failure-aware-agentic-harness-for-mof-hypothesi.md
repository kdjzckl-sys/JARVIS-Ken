---
title: "MOF-VERIFY: A Failure-Aware Agentic Harness for MOF Hypothesis Verification"
type: source
created: 2026-11-06
last_updated: 2026-11-06
source_id: 2026-11-06-mof-verify-a-failure-aware-agentic-harness-for-mof-hypothesi
raw: raw/web/2026-11-06-mof-verify-a-failure-aware-agentic-harness-for-mof-hypothesi.md
author: unknown
published: unknown
url: https://arxiv.org/abs/2610.03056
sources: []
tags: [materials-science, mof, agentic-harness, scientific-verification, benchmark, failure-analysis]
status: stub
---

# MOF-VERIFY: A Failure-Aware Agentic Harness for MOF Hypothesis Verification

arXiv:2610.03056 (cs.AI). Auto-clipped 2026-11-06. Abstract only — no full text available. D126 in [[agentic-evaluation]]. Auctus delivery surface #139. Paper #214 in JARVIS cluster.

## Summary

Applies LLMs as reasoning components in AI-driven materials Co-Scientists for Metal-Organic Framework (MOF) hypothesis verification. MOFs are a challenging scientific domain: structures appear under different identifiers, synthesis outcomes depend strongly on experimental conditions, evidence is distributed across heterogeneous sources, and some hypotheses require computational verification rather than literature retrieval alone.

Introduces a four-task diagnostic benchmark: structural grounding (T-MOF-1), synthesis-condition verification (T-MOF-2), evidence-sufficiency verification (T-MOF-3), and MLIP-based computational verification (T-MOF-4). T-MOF-1–3 are evaluated under three settings — closed-book, retrieval-enabled, and oracle-evidence — to localize failures across knowledge access, evidence acquisition, and reasoning steps separately. T-MOF-4 evaluates computational verification independently.

Guided by diagnosed failure modes, MOF-Verify is a failure-aware agentic harness targeting structural, literature, evidence-sufficiency, and computational bottlenecks in sequence before producing a final verification verdict. Tested across multiple backbone LLMs; improves over direct inference and retrieval-based baselines; gains concentrated in structural grounding and evidence sufficiency. Benchmark and documentation: https://github.com/IMMS-Ewha/MOF-Verify-Benchmark.

## Key claims

- **load-bearing** Four-task diagnostic benchmark localizes failure modes across knowledge access, evidence acquisition, and reasoning before harness construction — the design methodology (diagnose first, build second) is the structural contribution, not the MOF domain alone.
- MOF-Verify harness targets structural, literature, evidence-sufficiency, and computational bottlenecks in sequence before issuing a verdict.
- Gains concentrated in structural grounding and evidence sufficiency — the retrieval and reasoning steps, not final verdict aggregation, are where failure-aware design yields improvement.
- Abstract only; no numerical baselines or specific performance deltas available in clipping.

## Quotes

> "Large language models are increasingly used as reasoning components in AI-driven materials Co-Scientists, yet the reliability of the resulting verification pipeline remains unclear."

> "Guided by these diagnosed failure modes, we develop MOF-Verify, a failure-aware agentic harness that targets structural, literature, evidence-sufficiency, and computational bottlenecks before producing a final verdict."

## Connections

- [[auctus-systems-and-ops]] — entity; Auctus delivery surface #139; the diagnose-first, harness-second methodology is a reusable design pattern for any Auctus verification pipeline build that handles heterogeneous evidence sources.
- [[jarvis]] — entity; the three-layer oracle-isolation framework (closed-book / retrieval-enabled / oracle-evidence) is a diagnostic template for JARVIS agent verification workloads.
- [[agentic-evaluation]] — D126; diagnostic benchmark with multi-setting oracle isolation is a novel methodology for localizing where in the pipeline failures arise.
- [[mof-verify]] — founding source for this entity stub (the MOF-Verify system + benchmark).
- [[eval-safety-gap]] — the oracle-isolation evaluation (replace a pipeline component with ground truth to isolate failure) is structurally equivalent to the eval-safety-gap pattern of separating proxy performance from target-layer failure.
