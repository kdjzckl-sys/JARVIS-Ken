---
title: Modality-Conditioned Evaluation
type: concept
created: 2026-08-07
last_updated: 2026-08-07
sources: [2026-08-07-what-current-ai-benchmarks-leave-unmeasured-modality-search]
tags: [ai-evaluation, benchmarking, modality, web-search, safety-evaluation, deployment-conditions]
status: stub
---

# Modality-Conditioned Evaluation

The practice of running LLM safety and capability evaluations under the specific access conditions the deployed system will actually use — including access modality (API vs. Chat UI), search availability, and repeated runs — rather than under a single standardized access mode. Founding source: arXiv:2608.06202 (paper #69 in the JARVIS multi-agent cluster, D23 in [[agentic-evaluation]]).

## Why standard evaluation conditions are wrong

Most benchmark evaluations use a single modality (API), a single run, and no web search. These three choices are evaluation artifacts, not deployment realities:

- **Access modality**: Chat UI and API return different results from the same underlying model. Chat UI was *less* accurate than API on BBQ and SafetyBench with search disabled. (arXiv:2608.06202)
- **Search conditions**: Enabling web search reduced accuracy by up to 8 percentage points and reversed modality performance trends for one benchmark. A safety claim validated without search does not hold under search.
- **Run-to-run consistency**: Repeated runs of the same prompt produced inconsistent responses in up to 21% of prompts. Single-run evaluations report a point estimate from a distribution the evaluator never characterized.

## The citation and abstention dimensions

Beyond accuracy, modality affects:
- **Citation grounding**: different modalities ground answers in different citations — a material concern for safety evaluations that require traceable evidence.
- **Abstention behavior**: whether the model answers or refuses a prompt is inconsistent across modalities — a safety-critical behavior that single-modality evaluations cannot detect.

## Design implication

From the founding source: safety evaluations should "systematically account for modality, multi-run consistency, search conditions, and response-level behaviors to better reflect how deployed AI systems behave in practice."

Operationally: every JARVIS or Auctus evaluation must document (a) which access modality was used, (b) whether search was enabled, (c) how many runs were collected, and (d) response-level consistency metrics. Collapsing to a single accuracy number without those four fields is not a valid safety claim.

## Position in the evaluation hierarchy

D23 in [[agentic-evaluation]] — the twenty-third dimension. Unlike the prior twenty-two dimensions (which evaluate reasoning quality, retrieval, bias, capability domains, calibration, coordination paradigm, benchmark quality, and evaluation-architecture integrity), D23 evaluates whether the evaluation *conditions* match deployment conditions. An evaluation that passes all twenty-two prior dimensions under API-only single-run conditions may produce results that reverse under deployed Chat UI + search conditions.

Relationship to adjacent concepts:
- **[[benchmark-contamination]]** — contamination is a training-data leakage pathway to proxy-target divergence. Modality mismatch is an access-condition pathway. Both produce divergence between reported benchmark performance and real deployed behavior.
- **[[eval-safety-gap]]** — behavioral robustness layer (layer 2 of the three-layer evidence framework). Modality-conditioned evaluation is the empirical methodology that populates that layer.
- **[[agentic-evaluation]] D11** (stochastic model-discovery experimental design) — also addresses single-run insufficiency; D11 frames it as distribution characterization for stochastic coding agents, D23 frames it as deployment-condition sensitivity for safety evaluations. Complementary axes.

## Connections

- [[jarvis]] — quality gates on subagent output must specify access modality and search conditions; single API run is not a deployment-representative evaluation
- [[auctus-systems-and-ops]] — Auctus delivery checklist surface: LLM evaluation supporting a client deliverable must document modality, search condition, run count, and consistency metrics
- [[agentic-evaluation]] — D23 in the 23-dimension evaluation hierarchy
- [[benchmark-contamination]] — parallel pathway to proxy-target divergence: contamination = training-data leakage; modality mismatch = access-condition mismatch
- [[eval-safety-gap]] — behavioral robustness layer; modality-conditioned evaluation is the methodology for populating it
- [[2026-08-07-what-current-ai-benchmarks-leave-unmeasured-modality-search]] — founding source
