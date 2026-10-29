---
title: Finance Career
type: entity
created: 2026-05-20
last_updated: 2026-07-15
sources: [2026-10-28-hedge-bench-benchmarking-agents-on-hard-realistic-tasks-pert, 2026-10-13-creator-chase-enloe, 2026-10-13-creator-luke-stne, 2026-07-01-prospect-theory-behavior-from-bellman-optimality-in-mdps-wit, 2026-07-08-fomc-minutes-june-2026, 2026-07-14-berkshire-winmark-fire-safety-rollup, 2026-07-15-measurement-risk-in-supervised-financial-nlp-rubric-and-metr, 2026-08-27-fraudbench-protocol-sensitive-benchmarking-of-adversarial-ro, 2026-08-29-from-accuracy-to-auditability-a-survey-of-determinism-in-fin, 2026-09-01-can-agentic-trading-systems-pay-for-their-own-intelligence]
tags: [career, finance, sales-and-trading, asset-management, life-area]
status: stub
last_updated: 2026-10-28
---

# Finance Career

Domain entity for Kenneth's career path in finance. Career target: **S&T at an investment bank, or S&T in asset management.**

Role in Kenneth's thesis: long-term career rail running parallel to the two ventures ([[auctus-systems-and-ops]] and [[alt-ego]]). Coursework load is light during break; recruiting cycle is the active surface.

## Current state

- Mathematical Finance major, college freshman, NJ/NY area.
- Internships: Investment Banking Intern at Acquisition Network (M&A deal sourcing). Summer 2026 role: TBD.
- Network targets: S&T and asset-management recruiting (one of [[extro]]'s four networks).

## Frameworks and concepts indexed under this entity

- [[sales-and-trading]] — the target role family
- [[prospect-theory]] — Kahneman-Tversky; S-shaped value, loss aversion, reflection effect; foundational behavioral finance for S&T
- [[markov-decision-processes]] — formal framework; structural derivation of prospect-theory signatures from Bellman optimality

## Behavioral finance

First source ingested 2026-07-01: arXiv:2606.00970 ([[2026-07-01-prospect-theory-behavior-from-bellman-optimality-in-mdps-wit]]).

**Key insight**: prospect-theory signatures (S-shaped value function, λ* > 1, reflection-effect policy reversal) emerge from Bellman optimality when an MDP contains catastrophic absorbing states — no utility curvature or framing dependence required. The mechanism is the boundary condition imposed by the catastrophic absorber. Verified across 495 configurations; closed-form for asymptotic loss-aversion plateau λ̄ = f(p, r, β) at R² = 0.999.

S&T relevance: the behavioral account (Kahneman-Tversky, 1979) and the structural-control account (this paper) are now complementary explanations of the same market anomalies. Understanding the structural derivation clarifies when prospect-theory-like behavior is rational (agents facing catastrophic states) vs. a genuine cognitive bias (probability weighting, framing) — distinction matters for positioning and hedging strategy.

## AI in Finance / Financial NLP

As LLMs become credible readers of earnings calls, investor-relations Q&A, forward guidance, and disclosure language, supervised benchmarks increasingly function as model-selection evidence. A 2026 study (arXiv:2604.27374) establishes that the evaluation ruler is not objective:

- Rubric wording materially shifts label assignments (inter-rubric agreement 70.0%–83.4% on JF-ICR).
- Not every metric is identifiable under skewed class distributions — within-one accuracy is too easy, worst-class accuracy too noisy on sparse classes; the identifiable subset is exact accuracy, macro-F1, and weighted κ.
- Model rankings are defensible only after a metric-identifiability audit; full-metric sweep produces rank instability on close model pairs.

**S&T relevance**: any capital-markets tool that selects a model via supervised financial benchmark should run a metric-identifiability audit before treating the result as deployment evidence. See [[supervised-financial-nlp]] for the full concept entry.

A 2026 survey (arXiv:2605.23955) adds **algorithmic determinism** as a fourth evaluation axis: mechanical nondeterminism from hardware and architecture (GPU non-associativity, tensor-parallel routing, stochastic CUDA kernels) produces divergent outputs and post-hoc explanations across identical-input runs in all three dominant financial AI modalities — tabular credit scoring (explanation rank instability), GNN fraud detection (prediction flip rates), and LLM-based agentic workflows (trajectory drift). In regulated environments (credit risk, AML), divergent explanations are an audit failure regardless of aggregate accuracy. The paper proposes a layered metric framework (RBO / D_cos / TDI / PSD) for audit readiness. See [[financial-ai-auditability]] for the concept entry.

## Sources fed in so far

- [[2026-07-01-prospect-theory-behavior-from-bellman-optimality-in-mdps-wit]] — arXiv preprint; structural derivation of prospect-theory signatures from Bellman optimality + catastrophic absorbing states; behavioral finance core concept; abstract only.
- [[2026-07-08-fomc-minutes-june-2026]] — June 2026 FOMC minutes: hawkish hold at 3½–3¾%, easing bias removed, inflation re-accelerating in the staff May estimate, near-even rate-path split. Live macro input for the S&T track; feeds [[kenny]]. Attaches to the new [[federal-reserve]] hub.
- [[2026-07-14-berkshire-winmark-fire-safety-rollup]] — first [[berkshire]] investment-scout brief. Establishes this entity as the hub for Kenneth's investing / portfolio web (distinct from the operating-business webs under [[auctus-systems-and-ops]] / [[alt-ego]]). Surfaced [[winmark]] (Lane-3 watch) and the [[margin-of-safety]] discipline that governs the whole lane.
- [[2026-07-15-measurement-risk-in-supervised-financial-nlp-rubric-and-metr]] — arXiv:2604.27374; benchmark measurement risk in supervised financial NLP; metric-identifiability audit; rubric sensitivity on JF-ICR; abstract only.
- [[2026-08-27-fraudbench-protocol-sensitive-benchmarking-of-adversarial-ro]] — arXiv:2608.24551v1; FraudBench; evaluation protocol as a second measurement variable orthogonal to metric identifiability; ~765× feasible-flip gap between post-hoc filtering and constraint-integrated attack generation on Lending Club data (same budget, same model); model-family ranking reversals under black-box evaluation; abstract only.
- [[2026-08-29-from-accuracy-to-auditability-a-survey-of-determinism-in-fin]] — arXiv:2605.23955v4; financial AI auditability survey; mechanical nondeterminism (hardware/architecture-level) as a fourth evaluation variable in regulated financial AI; three modalities covered (tabular/GNN/LLM-agentic); layered metric framework (RBO, D_cos, TDI, PSD) for audit readiness; paper #110 in JARVIS cluster; abstract only.
- [[2026-10-28-hedge-bench-benchmarking-agents-on-hard-realistic-tasks-pert]] — arXiv:2606.03918v2; Hedge-Bench; 92 real-world hedge fund forecasting environments; frozen information snapshots paired with resolved predictions; joint success metric (correct forecast + >60% research coverage); best frontier joint rate: 31.52%; GRPO-trained Muse-Glimmer improves coverage from 17.17%→47.02% (effort-dependent); trained low-effort model exceeds base model extra-high-effort at 47.9% fewer tokens; OOD transfer to GDPval (+3.94), Harvey LAB (+7.07), Frontier Finance (+4.96); Trata Inc.; D109 in [[agentic-evaluation]]; abstract only.
- [[2026-09-01-can-agentic-trading-systems-pay-for-their-own-intelligence]] — arXiv:2607.10286v2; TradeLens diagnostic toolkit; intelligence-to-profit conversion as the operative viability criterion for LLM trading agents; two orthogonal failure axes: asset selection (DeepSeek-V3.2) and negative timing (GLM-4.7); capital scale and architecture are amplifiers, not primary levers; paper #116 in JARVIS cluster; D51 in [[agentic-evaluation]]; abstract only.

## Investing / portfolio (Berkshire scout feed)

The [[berkshire]] agent (weekly investment & venture scout) hangs its briefs here. Its job: originate asymmetric, moat-bearing, under-owned opportunities and track them toward a hold-for-life portfolio — always judged by [[margin-of-safety]]. First tracked name: [[winmark]]. The durable portfolio ledger lives in JARVIS at `areas/personal/berkshire/portfolio-ledger.md` (append-only), not in the wiki.

## Creator brain (added 2026-10-13)

Finance-recruiting creators Kenneth follows, with their claims graded: [[chase-enloe]], [[luke-stne]]. Hub: [[creator-brain]]. Sources: (2026-10-13-creator-chase-enloe), (2026-10-13-creator-luke-stne).

## Related

- [[kenneth]] — the operator
- [[federal-reserve]] — macro / monetary-policy hub feeding this track
- [[philosophy-domain]] / [[psychology]] — feed market reasoning over the long term
- [[auctus-systems-and-ops]] — cashflow business running in parallel
