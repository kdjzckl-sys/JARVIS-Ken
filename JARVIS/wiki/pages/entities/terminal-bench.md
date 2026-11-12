---
title: Terminal-Bench
type: entity
created: 2026-10-05
last_updated: 2026-11-11
sources: [2026-11-11-tact-mitigating-overthinking-and-overacting-in-coding-agents, 2026-11-06-openjiuwen-beyond-static-harnesses-for-long-horizon-coding-a, 2026-10-05-the-hitchhikers-guide-to-rubric-quality-understanding-and-en]
tags: [benchmark, ai-evaluation, rubrics]
status: stub
---

# Terminal-Bench

AI evaluation benchmark. One of the two benchmarks examined in arXiv:2604.01375 (RIFT paper), where 10 of 48 expert-authored rubrics were found to weight criteria backwards relative to expert importance judgments.

## Known facts

- Expert-authored rubrics on this benchmark exhibit backwards criterion weighting at a ~21% rate (10/48 combined with [[gdpval-benchmark]])
- Used as a test bed for the RIFT causal rubric-quality analysis

## Terminal-Bench 2.1 (coding agent evaluation surface)

openJiuwen (arXiv:2608.27969v2) uses Terminal-Bench 2.1 as a long-horizon coding agent evaluation benchmark alongside SWE-bench Verified. openJiuwen achieves 87.19% on Terminal-Bench 2.1, +3.39pp over the prior official-leaderboard leader. This confirms Terminal-Bench 2.1 as a live competition surface for long-horizon coding agents, distinct from its rubric-quality role in the RIFT study.

## Sources

- (2026-11-11-tact-mitigating-overthinking-and-overacting-in-coding-agents) — TACT (arXiv:2605.05980v3): Terminal-Bench 2.0 used as evaluation surface for agent drift correction via activation steering; TACT improves resolve rate on Terminal-Bench 2.0. D132 in [[agentic-evaluation]]. Abstract only.
- (2026-10-05-the-hitchhikers-guide-to-rubric-quality-understanding-and-en) — RIFT rubric-quality analysis; 10 of 48 expert-authored rubrics exhibited backwards criterion weighting; Terminal-Bench used as a test bed
- (2026-11-06-openjiuwen-beyond-static-harnesses-for-long-horizon-coding-a) — openJiuwen achieves 87.19% on Terminal-Bench 2.1 (+3.39pp over prior leaderboard leader); first source contextualizing Terminal-Bench as a long-horizon coding agent eval surface

## TODO: source needed

Full description of Terminal-Bench organization and task-type taxonomy — both sources are abstract-only.

## Connections

- [[agent-drift]] — TACT (D132) corrects overthinking/overacting drift on Terminal-Bench 2.0 via activation steering
- [[claw-eval]] — third evaluation surface used alongside Terminal-Bench 2.0 in TACT study
- [[openjiuwen]] — SOTA result: 87.19% on Terminal-Bench 2.1 (+3.39pp); arXiv:2608.27969v2; D127 in [[agentic-evaluation]]
- [[swe-bench]] — sibling coding-agent evaluation surface used in the same openJiuwen study
- [[rubric-failure-taxonomy]] — RIFT analysis was applied to rubrics from this benchmark
- [[gdpval-benchmark]] — the other benchmark in the same RIFT study
- [[eval-safety-gap]] — benchmark validity evidence stream
