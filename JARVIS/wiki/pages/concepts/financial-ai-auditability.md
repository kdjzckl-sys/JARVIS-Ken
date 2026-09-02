---
title: Financial AI Auditability
type: concept
created: 2026-08-29
last_updated: 2026-09-01
sources: [2026-08-29-from-accuracy-to-auditability-a-survey-of-determinism-in-fin, 2026-09-01-can-agentic-trading-systems-pay-for-their-own-intelligence]
tags: [financial-ai, auditability, determinism, reproducibility, credit-risk, fraud-detection, aml, regulated-ai]
status: stub
---

# Financial AI Auditability

The requirement that AI/ML systems deployed in regulated financial environments (credit risk, fraud detection, anti-money laundering) produce **reproducible, inspectable outputs** sufficient to satisfy regulatory audit. Founding source: arXiv:2605.23955 (paper #110 in JARVIS multi-agent cluster). Auctus delivery checklist surface #36.

## The problem: mechanical nondeterminism

Early financial ML addressed statistical reproducibility (backtest overfitting, data leakage). Deep neural networks and GenAI introduce a second, orthogonal failure mode: **mechanical nondeterminism** rooted in hardware and architecture — GPU floating-point non-associativity, stochastic CUDA kernels, tensor-parallel routing, batch-dependent transformer attention. These produce divergent outputs on identical inputs across runs, shards, or deployment configurations.

In regulated contexts (credit scoring, AML, fraud detection), divergent outputs are an **audit failure** even when the divergence is small in aggregate, because:
- Regulatory explainability requirements (ECOA, GDPR, SR 11-7) typically require reproducible per-decision explanations.
- Model risk management (MRM) frameworks require that models produce consistent, validatable outputs.
- Divergent explanations undermine the audit trail even if aggregate accuracy is unchanged.

## Three modality-specific failure modes

| Modality | Failure mode | Measurement metric |
|---|---|---|
| Tabular (credit scoring) | Post-hoc explanation variance — same prediction, different SHAP/LIME rank order across runs | RBO (Rank-Biased Overlap) |
| Graph networks (fraud detection) | Stochastic sampling + temporal asynchrony — neighborhood sampling produces different subgraphs; temporal edges arrive out-of-order across workers | TDI (Temporal Decision Instability) |
| LLM-based agentic workflows (entity extraction, AML) | Batch-dependent divergence + trajectory drift — tensor-parallel routing and attention approximations produce different outputs depending on batch composition and hardware layout | D_cos (cosine drift), PSD (spectral divergence) |

## Layered metric framework

The paper proposes mapping metrics to audit readiness by modality:

- **RBO** (explanation rank stability) — tabular; high RBO = stable feature attribution across runs
- **TDI** (temporal decision instability) — GNN; measures decision consistency under temporal edge ordering
- **D_cos** (embedding cosine drift) — LLM entity extraction; measures output vector drift across batches
- **PSD** (spectral divergence) — LLM trajectory; captures distributional shift in output token distributions

**Key finding from paper**: these metrics overlap rather than complement — some capture the same failure mode from different angles, so a full complement is not four independent checks. Abstract only; exact overlap structure requires full paper.

## Relationship to the broader evaluation discipline

Mechanical nondeterminism is the **fourth measurement variable** in the [[supervised-financial-nlp]] evaluation discipline:

1. Metric identifiability (arXiv:2604.27374) — rubric wording + metric choice
2. Protocol sensitivity (arXiv:2608.24551) — evaluation protocol design
3. Sample efficiency (arXiv:2608.24492) — labeled-instance threshold for supervised evaluation
4. **Algorithmic determinism** (arXiv:2605.23955 — this source) — hardware/architecture reproducibility

It is also a domain-specific instance of [[eval-safety-gap]] proxy-target divergence: post-hoc explanations (SHAP, LIME) are the proxy; the model's actual decision logic is the target. Explanation rank instability reveals the gap without any adversarial pressure.

## Relevance to Auctus + Kenneth

- Any Auctus AI deployment in a regulated sector (GLBA-covered financial services, healthcare) is subject to model risk governance that treats reproducibility as a floor requirement.
- LLM-based agentic workflows in financial contexts (AML screening, credit memo automation, contract review) face the batch-dependent divergence failure mode — relevant when Kenneth scopes agentic deliverables for financial-sector clients.
- The layered metric framework provides a concrete checklist for production audits.

## TODO: source needed

- SR 11-7 (Federal Reserve model risk management guidance) as a primary regulatory anchor
- ECOA/Regulation B adverse-action notice requirements (explainability floor)
- Full text of arXiv:2605.23955 when available — abstract-only currently

## Connections

## Viability-axis audit: intelligence-to-profit conversion (arXiv:2607.10286)

A second, orthogonal audit dimension introduced by arXiv:2607.10286v2 (paper #116 in JARVIS cluster). Where the founding source (arXiv:2605.23955) asks "do the model's outputs reproduce reliably?", this source asks "do the model's decisions justify their cost?".

[[tradelens]] operationalises the viability axis: reconstruct trading trajectories from records + runtime traces + deployment configs → attribute profit/cost to specific decisions → diagnose whether decision-attributed returns exceed inference costs. Failure modes are heterogeneous: asset selection (which instruments to trade) and timing (when to trade) are separate axes; different models fail on different axes.

Together the two sources frame a two-axis financial AI audit requirement:
- **Axis 1: Determinism/reproducibility** — do identical inputs produce identical outputs across runs, shards, and configurations? (RBO, D_cos, TDI, PSD metrics)
- **Axis 2: Economic viability** — do LLM-mediated decisions convert their inference costs into positive decision-attributed returns? (intelligence-to-profit conversion via trace-grounded attribution)

Both axes are required for a complete financial AI audit. An agent that passes Axis 1 (consistent, reproducible outputs) but fails Axis 2 (costs exceed decision-attributed returns) is audit-compliant but economically unviable.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery checklist surface #36 (determinism) and #42 (viability); regulated-sector AI deployments require audit readiness on both axes
- [[finance-career]] — financial AI audit discipline; S&T-adjacent technology context; two-axis framework applies to any LLM trading-system deployment
- [[supervised-financial-nlp]] — fourth evaluation axis (determinism); orthogonal to prior three axes; viability is a fifth, distinct axis
- [[eval-safety-gap]] — explanation rank instability as proxy-target divergence in financial AI (Axis 1); capability-centric benchmark scores as proxy for viability (Axis 2)
- [[agentic-evaluation]] — D45 (LLM-agentic workflow nondeterminism, Axis 1); D51 (intelligence-to-profit conversion, Axis 2)
- [[intelligence-to-profit-conversion]] — concept hub for Axis 2; economic viability criterion
- [[tradelens]] — diagnostic toolkit for Axis 2; trace-grounded cost/profit attribution
- [[2026-08-29-from-accuracy-to-auditability-a-survey-of-determinism-in-fin]] — founding source (Axis 1)
- [[2026-09-01-can-agentic-trading-systems-pay-for-their-own-intelligence]] — second source (Axis 2); arXiv:2607.10286v2; TradeLens; paper #116 in JARVIS cluster
