---
title: Knowledge Work Benchmark Design
type: concept
created: 2026-11-05
last_updated: 2026-11-05
sources: [2026-11-05-designing-benchmarks-for-knowledge-work, 2026-11-05-using-profiles-of-cognitive-capability-to-assess-ai-suitabil]
tags: [benchmarking, knowledge-work, methodology, onet, validity]
status: stub
---

# Knowledge Work Benchmark Design

Framework for principled benchmark design when the agent task is knowledge work — professional or office-based cognitive labor. Founding source: arXiv:2605.23262.

## The problem

Most AI-agent benchmarks for knowledge work describe only three things: tasks, environments, and metrics. Four additional design choices are left implicit, preventing cross-benchmark comparison and hiding validity failures.

## Four-field representation (arXiv:2605.23262)

Derived from three research traditions (studies of professions, situated action theory, boundary objects and coordination) plus validity theory:

1. **Represented activity** — which work activity from the O*NET-derived 18-activity taxonomy the benchmark exercises. Addresses: what kind of knowledge work is actually being tested?
2. **Tested setting** — conditions under which work is performed (tool access, information availability, role context). Addresses: what does the agent have available?
3. **Required work product** — the full deliverable the work scenario demands. Addresses: what should be produced?
4. **Evaluated result** — what the test suite actually checks. Addresses: what does passing the test confirm?

The gap between (3) and (4) is the structural source of benchmark validity failure. See [[eval-safety-gap]].

## O*NET work activity taxonomy

18 shared work activities clustered from O*NET occupational task statements via unsupervised learning + human review. Provides a shared vocabulary for the "represented activity" field across disparate benchmarks, enabling side-by-side comparison.

## Empirical evidence

Across GDPval, OfficeQA Pro, and APEX-SWE: "the scope covered by the evaluated result is narrower than that of the required work product" in all three. APEX-SWE audit: 13/25 Integration tasks allow a deliverable to alter established source content while passing all tests.

## Connections

- [[eval-safety-gap]] — this framework provides a principled account of why evaluated result < required work product
- [[agentic-evaluation]] — benchmark design layer; this concept is a methodology framework for that domain
- [[gdpval-benchmark]] — benchmark entity analyzed using this framework
- [[apex-swe]] — benchmark entity with the strongest empirical finding (13/25 task audit)
- [[officeqa-pro]] — benchmark entity analyzed using this framework
- [[agents-last-exam]] — uses O*NET/SOC taxonomy from a different angle (task grounding vs. reporting vocabulary)
- [[cognitive-capability-profiling]] — adjacent pipeline: KWBD is about designing benchmarks to validly measure knowledge work; cognitive capability profiling is about using benchmark results to match AI capabilities against task requirements; complementary stages of the same deployment workflow
