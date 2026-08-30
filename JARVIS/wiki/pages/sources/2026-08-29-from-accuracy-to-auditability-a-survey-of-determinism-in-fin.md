---
title: "From Accuracy to Auditability: A Survey of Determinism in Financial AI Systems"
type: source
created: 2026-08-29
last_updated: 2026-08-29
raw: raw/web/2026-08-29-from-accuracy-to-auditability-a-survey-of-determinism-in-fin.md
source_id: 2026-08-29-from-accuracy-to-auditability-a-survey-of-determinism-in-fin
author: unknown
published: 2026-05
url: https://arxiv.org/abs/2605.23955
sources: []
tags: [financial-ai, determinism, reproducibility, audit, credit-risk, fraud-detection, aml, llm-agents, tabular-models, graph-networks]
status: stub
---

# From Accuracy to Auditability: A Survey of Determinism in Financial AI Systems

arXiv:2605.23955v4 (cs.AI). Survey paper on reproducibility failures in regulated financial ML (credit risk, fraud detection, AML). Paper #110 in the JARVIS multi-agent cluster. D45 in [[agentic-evaluation]]. Auctus delivery checklist surface #36. Abstract only.

## Summary

Deploying ML in regulated financial environments exposes audit-readiness vulnerabilities that go beyond prediction accuracy. The paper takes a systems perspective, arguing that deep neural networks and GenAI introduce **mechanical nondeterminism rooted in hardware and architecture** — distinct from the statistical overfitting challenges that dominated early financial ML. Three modalities are covered, each with a characteristic failure mode:

1. **Tabular models** — post-hoc explanation variance (explanation rank instability in credit scoring)
2. **Graph networks** — stochastic sampling and temporal asynchrony (prediction flip rates in GNN-based fraud detection)
3. **LLM-based agentic workflows** — batch-dependent divergence and trajectory drift (tensor-parallel-induced output divergence in LLM entity extraction)

The paper includes first-party experiments on public financial datasets quantifying each failure mode. It proposes a **layered evaluation framework** that links modality-specific metrics (RBO, D_cos, TDI, PSD) to audit readiness, and reports where these measures overlap rather than complement one another.

## Key claims

- **`load-bearing`** Mechanical nondeterminism from hardware and architecture creates audit readiness failures in all three dominant financial AI modalities — tabular, graph, and LLM-agentic.
- LLM-based agentic workflows exhibit batch-dependent divergence and trajectory drift that are specifically distinct from prediction-level nondeterminism in tabular/GNN models.
- A layered metric framework (RBO for explanation rank stability, D_cos for embedding drift, TDI for temporal decision instability, PSD for spectral divergence) links modality-specific nondeterminism to regulatory audit readiness.
- These metrics overlap rather than complement — the paper reports where: this is the "coverage vs. complementarity" finding, analogous to the multi-scanner finding in [[ml-model-security-scanning]].
- First-party experiments back the claims on public datasets (credit scoring, GNN fraud detection, LLM entity extraction).

## Connections

- [[auctus-systems-and-ops]] — Auctus delivers AI systems to clients in regulated sectors; nondeterminism in model explanations and agentic outputs is an audit risk for any Auctus production deployment; delivery checklist surface #36
- [[finance-career]] — regulated financial AI (credit risk, fraud detection, AML) is core territory for S&T and capital-markets technology; auditability is an axis Kenneth needs to understand for both career and venture work
- [[financial-ai-auditability]] — founding source for this concept; the layered metric framework (RBO / D_cos / TDI / PSD) and modality-specific failure taxonomy originate here
- [[supervised-financial-nlp]] — fourth evaluation axis: determinism/reproducibility (orthogonal to metric identifiability, protocol sensitivity, and sample efficiency); introduces a hardware/architecture-level measurement variable not covered by prior three axes
- [[eval-safety-gap]] — explanation rank instability and GNN prediction flip rates are proxy-target divergence instances: post-hoc explanation ranking is the proxy; true model decision logic is the target; LLM trajectory drift is another instance
- [[agentic-evaluation]] — D45; LLM-based agentic workflows exhibit batch-dependent divergence and trajectory drift as audit-readiness failure modes; new modality-specific dimension beyond prior D1–D44
