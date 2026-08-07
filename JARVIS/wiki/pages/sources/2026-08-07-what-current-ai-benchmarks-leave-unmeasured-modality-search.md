---
title: "What Current AI Benchmarks Leave Unmeasured: Modality, Search, Citations, and Implications (for Safety Evaluations)"
type: source
created: 2026-08-07
last_updated: 2026-08-07
source_id: 2026-08-07-what-current-ai-benchmarks-leave-unmeasured-modality-search
raw: raw/web/2026-08-07-what-current-ai-benchmarks-leave-unmeasured-modality-search.md
author: unknown
published: 2026-08-07
url: https://arxiv.org/abs/2608.06202
sources: []
tags: [ai-evaluation, benchmarking, modality, web-search, safety-evaluation, llm]
status: stub
---

# What Current AI Benchmarks Leave Unmeasured: Modality, Search, Citations, and Implications (for Safety Evaluations)

arXiv:2608.06202v1 (cs.AI, 2026-08-07). Abstract only. Paper #69 in the JARVIS multi-agent cluster. D23 in [[agentic-evaluation]] — modality-conditioned and search-conditioned benchmark evaluation.

## Summary

An empirical audit of evaluation assumptions widely used in LLM safety assessments. The study compares two access modalities — ChatGPT's Chat UI and OpenAI's API — with and without web search enabled, across a stratified total sample of 401 prompts drawn from two popular benchmarks (BBQ and SafetyBench). 4,812 total responses collected across three repeated runs per prompt. Evaluation targets five output dimensions beyond standard accuracy: response consistency, response text similarity, citation grounding, abstention behavior, and accuracy.

The study establishes empirically that benchmark results are not stable across deployment-relevant conditions that most evaluations hold constant or ignore.

## Key claims

- **load-bearing**: Chat UI responses were *less* accurate than API responses on both benchmarks with search disabled — contradicting the assumption that the same underlying model produces equivalent results across access modalities.
- **load-bearing**: Enabling web search reduced accuracy by up to 8 percentage points, and for one benchmark *reversed* the direction of the modality performance trend. A finding that held in one modality direction can reverse direction in another when search is enabled.
- **load-bearing**: Repeated runs of the same prompt produced inconsistent responses in up to 21% of prompts — a run-to-run instability invisible to single-run evaluations.
- The two modalities grounded answers in *different citations* — a result that matters for safety and accountability evaluations where citation traceability is required.
- Abstention behavior was inconsistent across both modalities — the same prompt could produce an answer in one condition and a refusal in another.
- "Even within a model family, reporting only simple accuracy metrics can obscure important forms of model behavioral variation relevant to AI safety assessments."
- **Design implication**: AI safety evaluations should "systematically account for modality, multi-run consistency, search conditions, and response-level behaviors to better reflect how deployed AI systems behave in practice."

## Quotes worth preserving

> "Enabling web search reduced accuracy by up to 8 percentage points, and even reversed the direction of modality performance trends for one benchmark." (abstract)

> "Repeated runs of the same prompt produced inconsistent responses in up to 21% of prompts." (abstract)

> "AI safety evaluations should systematically account for modality, multi-run consistency, search conditions, and response-level behaviors to better reflect how deployed AI systems behave in practice." (abstract)

## Connections

- [[jarvis]] — modality-conditioned evaluation applies to any JARVIS quality gate that uses a single API run as the benchmark; run-to-run instability affects all dispatch quality assessments
- [[auctus-systems-and-ops]] — fifteenth Auctus delivery checklist surface: any LLM evaluation supporting a client deliverable must specify access modality and search condition; single-run API accuracy is not a reliable proxy for deployed Chat UI behavior
- [[agentic-evaluation]] — D23: modality × search-condition evaluation; adds the deployment-access-condition axis to the 22-dimension hierarchy
- [[modality-conditioned-evaluation]] — new concept stub; founding source
- [[benchmark-contamination]] — modality-induced performance variation is a non-contamination proxy-target divergence mechanism; pairs with contamination (training-data leakage) and YLE (benchmark saturation) as a third pathway where benchmark accuracy diverges from deployed behavior
- [[eval-safety-gap]] — behavioral robustness layer (the second of three evidence layers) now has direct empirical grounding: accuracy measured under API-only, single-run, no-search conditions systematically differs from deployed Chat UI behavior
