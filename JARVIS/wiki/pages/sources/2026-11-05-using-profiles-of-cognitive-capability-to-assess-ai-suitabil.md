---
title: "Using profiles of cognitive capability to assess AI suitability for workplace tasks"
type: source
created: 2026-11-05
last_updated: 2026-11-05
raw: raw/web/2026-11-05-using-profiles-of-cognitive-capability-to-assess-ai-suitabil.md
source_id: 2026-11-05-using-profiles-of-cognitive-capability-to-assess-ai-suitabil
author: unknown
published: 2026-08
url: https://arxiv.org/abs/2608.25623
sources: []
tags: [ai-evaluation, workplace-automation, cognitive-capability, task-suitability, benchmarking, onet, psychometrics]
status: stub
---

# Using profiles of cognitive capability to assess AI suitability for workplace tasks

arXiv:2608.25623v2 (cs.AI). Abstract only. Web clipping auto-ingested 2026-11-05.

## Summary

Introduces a two-component pipeline for scoping AI automation in organizations: (1) cognitive capability profiling — inferring an AI agent's cognitive capabilities from performance on a benchmark battery annotated for cognitive demands; (2) task requirements weighting — surveying domain experts on the relative importance of the same cognitive dimensions for their work. Because both components use a shared set of cognitive dimensions, they can be updated independently as models evolve or roles change, and combined to estimate AI suitability at domain, organization, role, or individual-duty level. Validated on synthetic agents, 6 real AI systems, and 410 employees across 6 occupational domains.

## Key claims

- **load-bearing**: "AI systems differed more across cognitive dimensions than across model families, while workplace activities converged on a shared cognitive core." Model family (vendor/architecture) is a weaker predictor of task fit than cognitive dimension profile.
- The pipeline produces a comparative scoping tool for identifying which tasks are promising automation candidates and which current AI systems are unlikely to suit.
- Because both sides use a shared cognitive vocabulary, agent profiles and task requirement profiles can be updated independently as models improve or job descriptions change.
- The framework extends to profiling human workers alongside AI, enabling full human-machine task allocation (not just binary automate/don't-automate).
- 410 employees across 6 occupational domains surveyed — empirical grounding for the task-requirements weighting step.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #132. This paper's "which tasks can AI do" framing directly addresses the scoping question Auctus faces on every client engagement; the cognitive-dimension comparison tool is a principled methodology for client-facing AI suitability assessments. Paper #206 in JARVIS cluster.
- [[cognitive-capability-profiling]] — founding source for this new concept
- [[human-task-horizon]] — complementary framing: HTH measures AI task complexity as a human-time horizon (doubling every ~6 months); this paper measures AI suitability as a cognitive dimension match between agent capability profile and task requirements. Same practical question, different operationalization.
- [[knowledge-work-benchmark-design]] — adjacent methodology: KWBD describes principled benchmark design for knowledge work (four design fields); this paper describes a principled suitability matching pipeline that sits downstream of benchmarks.
