---
title: Cognitive Capability Profiling
type: concept
created: 2026-11-05
last_updated: 2026-11-05
sources: [2026-11-05-using-profiles-of-cognitive-capability-to-assess-ai-suitabil]
tags: [ai-evaluation, cognitive-capability, task-suitability, workplace-automation, benchmarking, psychometrics]
status: stub
---

# Cognitive Capability Profiling

A framework for estimating AI suitability for workplace tasks by matching AI agent cognitive capability profiles against task cognitive requirement profiles, using a shared set of cognitive dimensions as the bridge between the two.

## The pipeline (arXiv:2608.25623)

Two components, both using a shared cognitive dimension vocabulary:

1. **Capability profiling**: infers an AI agent's cognitive capabilities from performance on a benchmark battery where each item is annotated for the cognitive demands it exercises. Output: a capability profile across N cognitive dimensions.
2. **Task requirements weighting**: elicits from domain experts the relative importance of the same N cognitive dimensions for their specific work tasks. Output: a requirements profile per task/role.

Because both use the same dimensions, components update independently as models improve or job descriptions change. Outputs combine to produce an AI suitability score at domain, organization, role, or individual-duty level.

## Founding empirical evidence

Validated on 6 AI systems + 410 employees across 6 occupational domains. **load-bearing**: "AI systems differed more across cognitive dimensions than across model families" — cognitive dimension profile is a stronger predictor of task fit than vendor/architecture family.

## Relationship to adjacent approaches

- [[human-task-horizon]] — HTH operationalizes AI capability as a human-time horizon; cognitive capability profiling operationalizes it as a cognitive dimension vector. Complementary, not competing.
- [[knowledge-work-benchmark-design]] — provides benchmark design methodology for knowledge work; cognitive capability profiling provides the matching pipeline for deployment scoping.

## Connections

- [[auctus-systems-and-ops]] — this framework is a principled methodology for the client scoping question Auctus answers on every engagement
- [[human-task-horizon]] — complementary operationalization of AI capability
- [[knowledge-work-benchmark-design]] — adjacent benchmark design methodology

# TODO: source needed
Primary publication with full methodology section and cognitive dimension taxonomy. Abstract only currently available.
