---
title: "FraudBench: Protocol-Sensitive Benchmarking of Adversarial Robustness for Financial Risk Assessment"
type: source
created: 2026-08-27
last_updated: 2026-08-27
raw: raw/web/2026-08-27-fraudbench-protocol-sensitive-benchmarking-of-adversarial-ro.md
source_id: 2026-08-27-fraudbench-protocol-sensitive-benchmarking-of-adversarial-ro
author: unknown
published: 2026-08-27
url: https://arxiv.org/abs/2608.24551
sources: []
tags: [financial-ml, adversarial-robustness, benchmarking, tabular-data, fraud-detection, credit-risk]
status: stub
---

# FraudBench: Protocol-Sensitive Benchmarking of Adversarial Robustness for Financial Risk Assessment

arXiv:2608.24551v1 (cs.AI). Auto-clipped 2026-08-27. Abstract only.

## Summary

FraudBench is a benchmark framework for adversarial robustness evaluation in financial fraud and credit-risk detection ML models. The central argument: robustness is not only a property of the model — it is also a property of the evaluation protocol. Three structural challenges distinguish the financial tabular domain from standard adversarial ML settings: domain-specific feature constraints (not every feature perturbation is financially plausible), severe class imbalance (fraud is rare), and asymmetric attacker capability (the adversary may not be able to change all features freely).

FraudBench evaluates the same dataset–model–attack–defence configuration under three matched protocols:

1. **Unconstrained attacks** — no domain constraints enforced
2. **Post-hoc feasibility filtering** — attacks run without constraints, infeasible examples removed afterward
3. **Deployment-aware constraint-integrated attacks** — domain constraints incorporated directly into attack generation (in-attack projection) with attacker mutability masking

Four public financial datasets: Lending Club Loan Data, IEEE-CIS Fraud Detection, and two others. Neural, tree-based, and ensemble models evaluated under three attack settings.

## Key Claims

- **load-bearing**: Protocol choice dominates the robustness assessment. On Lending Club Loan Data, white-box setting, same perturbation budget: post-hoc filtering → **3.7 feasible-flipped examples on average**; deployment-aware in-attack projection with attacker mutability masking → **2,832.3 feasible-flipped examples**. This is a ~765× difference under identical experimental conditions except evaluation protocol.
- On IEEE-CIS: feasibility and attacker capability are **separate axes** — the paper shows they can be independently varied. Collapsing them into a single evaluation conflates two distinct threat dimensions.
- Black-box evaluation: protocol choice can **reverse model-family rankings** — which model class is most robust depends on what protocol was used to measure robustness.
- Normative recommendation: fraud robustness evaluations should report predictive degradation and attack feasibility jointly; domain constraints must be incorporated into attack generation, not applied as post-hoc filters. Post-hoc filtering is not equivalent to deployment-aware constraint integration.

## Quotes worth preserving

"[R]obustness is not only an attribute of the model, but also an attribute of the evaluation protocol."

"[F]raud robustness evaluation should report predictive degradation and attack feasibility jointly, and should incorporate domain constraints into attack generation rather than treating them as post-processing checks."

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery checklist surface #27: any Auctus deliverable involving financial AI adversarial robustness evaluation must document the evaluation protocol (unconstrained / post-hoc / constraint-integrated); protocol-naive evaluations produce meaningless robustness claims under this paper's finding
- [[finance-career]] — adversarial robustness in credit-risk and fraud detection; relevant to AI-in-finance tooling and model selection for capital-markets workflows
- [[supervised-financial-nlp]] — second source on financial ML benchmark discipline: first source (arXiv:2604.27374) established metric identifiability as a measurement variable; this paper adds evaluation protocol as an orthogonal second variable
- [[eval-safety-gap]] — financial tabular domain instance of proxy-target divergence: the evaluation protocol is the proxy; true model robustness is the target; protocol choice produces ~765× variation under the same perturbation budget
- [[agentic-evaluation]] — D39 in the JARVIS multi-agent cluster; protocol-sensitive evaluation design in the financial ML domain
- [[jarvis]] — meta-relevance: any JARVIS quality gate using adversarial robustness as an evaluation criterion must document which protocol was used
