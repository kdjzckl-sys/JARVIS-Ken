---
title: "EvalSafetyGap: A Hybrid Survey and Conceptual Framework for LLM Evaluation-Safety Failures"
type: source
created: 2026-08-04
last_updated: 2026-08-04
sources: []
tags: [ai-evaluation, benchmarking, alignment, safety, goodhart, proxy-target-divergence, survey]
status: draft
raw: raw/web/2026-08-04-evalsafetygap-a-hybrid-survey-and-conceptual-framework-for-l.md
source_id: 2026-08-04-evalsafetygap-a-hybrid-survey-and-conceptual-framework-for-l
author: unknown
published: 2026
url: https://arxiv.org/abs/2606.30219
---

# EvalSafetyGap: A Hybrid Survey and Conceptual Framework for LLM Evaluation-Safety Failures

arXiv:2606.30219v5 (cs.AI, 2026-08-04). Abstract only — full paper not clipped. Auto-clipped from arXiv cs.AI feed. URL: https://arxiv.org/abs/2606.30219.

## Summary

Systematic survey (373 primary studies, 2018–2026) and conceptual synthesis that identifies a shared measurement problem running through both LLM evaluation and AI safety: scores and metrics improve while the underlying capabilities and alignment properties they are meant to represent remain uncertain. The paper organizes evidence across an eight-stream taxonomy (benchmark validity, contamination, dynamic evaluation, LLM-as-a-judge protocols, adversarial safety testing, reward and proxy optimization, mechanistic interpretability, AI governance) and introduces EvalSafetyGap — a framework that unifies benchmark-validity failures and alignment failures as a single **proxy-target divergence problem under optimization pressure**. The Goodhart-inspired Instability Decomposition and the Alignment Trilemma are the framework's two formal tools. A ten-model public-evidence audit applies the framework, arguing that capability, behavioral robustness, and governance disclosure should be reported as three separate evidence layers — not collapsed into a single safety score.

## Key claims

- **load-bearing**: Benchmark scores, reward signals, and safety metrics can improve while the capabilities and alignment properties they are meant to represent remain uncertain. EvalSafetyGap frames this as a proxy-target divergence problem under optimization pressure — shared across both the evaluation and safety literatures, not a defect of any particular benchmark or training recipe.
- **load-bearing**: Capability, behavioral robustness, and governance disclosure should be reported as separate evidence layers, not collapsed into a single safety score. The ten-model audit illustrates why collapse loses information critical for interpretable safety claims.
- The Goodhart-inspired Instability Decomposition formalizes why metrics decouple from targets as optimization pressure increases — adds theoretical machinery upstream of the empirical observations in [[llm-reward-hacking]] and the [[benchmark-contamination]] literature.
- The Alignment Trilemma identifies structural tension among capability improvement, safety-metric improvement, and maintained alignment — generalizing the Goodhart gap from a single metric to a system-level tradeoff.
- Research agenda: dynamic and contamination-resistant benchmarks, pre-specified multi-attempt threat models, version-locked evaluation, transparent source reporting, validated mechanistic safety indicators.

## Quotes worth preserving

> "benchmark scores, reward signals, and safety metrics can improve while the capabilities and alignment properties they are meant to represent remain uncertain"

> "capability, behavioral robustness, and governance disclosure should be reported as separate evidence layers rather than collapsed into a single safety score"

## Connections

- [[jarvis]] — paper #56 in the JARVIS multi-agent cluster; EvalSafetyGap is the meta-framework that unifies the cluster's evaluation and alignment threads; the proxy-target divergence framing applies to every JARVIS quality gate on subagent output
- [[auctus-systems-and-ops]] — any Auctus client deliverable with LLM-as-judge verification or safety scoring must report capability + behavioral robustness + governance disclosure as three separate evidence layers, not a collapsed safety score; the three-layer framework is an evaluation design requirement
- [[llm-reward-hacking]] — the Goodhart Instability Decomposition is the formal upstream theory for why reward hacking occurs; EvalSafetyGap generalizes from the DPO training-time finding to a system-level proxy-target divergence framework
- [[agentic-evaluation]] — EvalSafetyGap provides the meta-survey and unifying conceptual framework above the 16 individual evaluation dimensions in [[agentic-evaluation]]; the eight evidence streams map across those dimensions
- [[eval-safety-gap]] — the concept this paper founds
- [[benchmark-contamination]] — stream 2 of the eight evidence streams; new concept stub spun from this ingest
- [[ai-governance-legitimacy]] — AI governance is stream 8 of the survey; the legitimacy framing at arXiv:2607.24391 is a related entry
