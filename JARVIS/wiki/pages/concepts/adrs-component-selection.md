---
title: ADRS Component Selection
type: concept
created: 2026-07-01
last_updated: 2026-07-01
sources: [2026-07-01-dont-gamble-gamble-analytical-framework-adrs]
tags: [ai-research-systems, component-selection, agentic-evaluation, multi-agent]
status: stub
---

# ADRS Component Selection

The problem of choosing generator, assessor, and discovery mechanism for an AI-Driven Research System (ADRS). Founding source: GAMBLe framework (arXiv:2606.02863).

## Core insight

The effective landscape L_eff = A∘G — the composition of assessor and generator — determines the per-problem optimization surface. Distinct generator-assessor pairs induce structurally different landscapes. Component selection is not a ranking problem (no total ordering exists across all tasks and budgets): the right pairing can yield 13–67% performance improvement and 6–39x search efficiency over the wrong pairing, under the same budget.

## GAMBLe decomposition

- **G** (generator): single LLM → dynamically-adaptive ensemble
- **A** (assessor): continuous scoring → cliff functions
- **M** (discovery mechanism): greedy selection → co-evolutionary meta-search
- **B** (budget): iteration count (studied down to 60/run)
- **L_eff = A∘G**: the compositional object that shapes the optimization landscape

## Why standard guarantees fail

Standard convergence guarantees rely on structural assumptions that do not hold under the ADRS process as formalized in GAMBLe. ADRS performance depends on component *interactions*, not component quality in isolation — expensive to explore and poorly captured by prior analytical tools.

## Implication: no model dominates

Frontier models can underperform open-source alternatives; simplest mechanisms sometimes outperform state-of-the-art meta-search. Any ADRS build that fixes the generator first and treats the assessor as secondary is likely leaving performance on the table.

## Relationship to other capability findings

- [[agentic-rl-training]] — LiteResearcher: training paradigm > model scale at training time; GAMBLe: component pairing > component identity at inference time. Same structural lesson from two directions.
- [[agentic-evaluation]] — JADE gates output evidence-grounding; multi-dimensional reasoning quality gates process coherence; ReplicatorBench identifies retrieval as the upstream bottleneck; GAMBLe identifies component pairing as the optimization-landscape determinant. Four complementary axes.

## TODO: source needed

Full paper (arXiv:2606.02863) for specific NP-hard benchmark names, generator/assessor configurations that were tested, and the formal ADRS process definition that breaks standard convergence assumptions.

## Connections

- [[jarvis]] — JARVIS dispatch (LLM + evaluation + iteration) is an ADRS instance; component pairing matters for research-agent effectiveness
- [[auctus-systems-and-ops]] — research-agent client deliverables face the ADRS component-selection problem; 13–67% performance gap is a delivery risk
- [[agentic-evaluation]] — parent concept hub for research-agent evaluation methodology
- [[agentic-rl-training]] — complementary finding from the training-time perspective
