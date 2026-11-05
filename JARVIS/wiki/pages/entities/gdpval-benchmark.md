---
title: GDPval Benchmark
type: entity
created: 2026-10-05
last_updated: 2026-11-05
sources: [2026-10-28-hedge-bench-benchmarking-agents-on-hard-realistic-tasks-pert, 2026-10-05-the-hitchhikers-guide-to-rubric-quality-understanding-and-en, 2026-11-05-designing-benchmarks-for-knowledge-work]
tags: [benchmark, ai-evaluation, rubrics]
status: stub
---

# GDPval Benchmark

AI evaluation benchmark. One of the two benchmarks examined in arXiv:2604.01375 (RIFT paper), where 10 of 48 expert-authored rubrics were found to weight criteria backwards relative to expert importance judgments.

## Known facts

- Expert-authored rubrics on this benchmark exhibit backwards criterion weighting at a ~21% rate (10/48 combined with [[terminal-bench]])
- Used as a test bed for the RIFT causal rubric-quality analysis

## TODO: source needed

Full description of GDPval (task type, domain, organization behind it) — first mentioned in abstract of arXiv:2604.01375 (RIFT study). Also used as an OOD evaluation target in Hedge-Bench (arXiv:2606.03918): GRPO-trained Muse-Glimmer scores +3.94 improvement over base model on GDPval at high effort.

## Sources

- (2026-11-05-designing-benchmarks-for-knowledge-work): one of three benchmarks analyzed in the four-field knowledge-work benchmark audit; evaluated result found to be narrower than required work product

## Connections

- [[rubric-failure-taxonomy]] — RIFT analysis was applied to rubrics from this benchmark
- [[terminal-bench]] — the other benchmark in the same RIFT study
- [[eval-safety-gap]] — benchmark validity evidence stream
- [[knowledge-work-benchmark-design]] — analyzed using the four-field framework (arXiv:2605.23262)
- [[officeqa-pro]] — sibling benchmark in the same audit
- [[apex-swe]] — sibling benchmark in the same audit
