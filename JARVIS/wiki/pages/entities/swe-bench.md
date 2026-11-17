---
title: SWE-Bench
type: entity
created: 2026-08-28
last_updated: 2026-11-11
sources: [2026-11-16-programmable-distributions-of-semantics-preserving-variants, 2026-11-11-tact-mitigating-overthinking-and-overacting-in-coding-agents, 2026-11-06-openjiuwen-beyond-static-harnesses-for-long-horizon-coding-a, 2026-10-27-terminus-4b-can-a-smaller-model-replace-frontier-llms-at-age, 2026-08-28-swe-prime-fewer-trajectories-better-performance, 2026-10-12-swe-bench-pro-verified-a-reliable-benchmark-for-software-eng]
tags: [benchmark, coding-agents, software-engineering, evaluation]
status: stub
---

# SWE-Bench

Canonical benchmark suite for evaluating LLM coding agents on real-world GitHub issue resolution. Three main variants:

- **SWE-Bench Verified** — a curated, human-verified subset of software engineering tasks drawn from real GitHub repositories; the standard comparison surface for coding-agent SFT research
- **SWE-Bench Pro** — a harder, newer variant emphasizing professional-grade software engineering challenges with higher difficulty ceiling; **reliability-compromised**: reward hacking (gold-solution leakage) and task quality issues inflate reported scores (arXiv:2609.08149)
- **SWE-Bench Pro Verified** — hardened version of Pro that applies anti-hacking safeguards and minimal task correction; the trustworthy evaluation surface for software engineering agents as of 2026

SWE-Bench is the primary evaluation surface for repository-level code generation research and SFT data selection work. Also referenced in Palmyra x6's multi-benchmark comparison cohort. **Caveat**: any capability claim citing SWE-Bench Pro (non-Verified) scores should be treated as an upper bound, not ground truth.

## Sources

- (2026-11-16-programmable-distributions-of-semantics-preserving-variants) — Programmable Distributions of Semantics-Preserving Variants (arXiv:2608.18389v2): 16 model-scaffold configurations (mini-SWE agent + OpenCode x 4 frontier models) evaluated under semantics-preserving repository rewrites; resolve rates drop up to 6.7pp; "no ranking of models by robustness holds across scaffolds" — jagged robustness frontier; robustness is scaffold-dependent. D147 in [[agentic-evaluation]]. Abstract only.
- (2026-11-11-tact-mitigating-overthinking-and-overacting-in-coding-agents) — TACT (arXiv:2605.05980v3): test-time activation steering reduces agent drift; SWE-bench Verified used as evaluation surface alongside Terminal-Bench 2.0 and CLAW-Eval; TACT improves resolve rate on SWE-bench Verified without retraining. D132 in [[agentic-evaluation]]. Abstract only.
- (2026-11-06-openjiuwen-beyond-static-harnesses-for-long-horizon-coding-a) — openJiuwen (arXiv:2608.27969v2): open-source coding agent harness; achieves 82.6% on SWE-bench Verified (+3.4pp over prior leaderboard leader); Rail-based composability + Runtime Adaptivity design; abstract only
- (2026-08-28-swe-prime-fewer-trajectories-better-performance) — SWE-Prime trains on SWE-Bench trajectories; 10% quality-filtered subset outperforms full resolved dataset by up to 12.2% (Pro) / 24.2% (Verified); abstract only
- (2026-10-12-swe-bench-pro-verified-a-reliable-benchmark-for-software-eng) — SWE-Bench Pro Verified: documents two reliability failure modes in SWE-Bench Pro (reward hacking via gold-solution leakage + task quality issues); hardened version shows some models perform substantially worse than previously reported; abstract only
- (2026-10-27-terminus-4b-can-a-smaller-model-replace-frontier-llms-at-age) — Terminus-4B: fine-tuned 4B SLM as terminal execution subagent reduces main agent token usage ~30% at zero SWE-Bench Pro performance cost; also evaluated on internal SWE-Bench C# (verbose-execution-heavy); abstract only

## Connections

- [[spt-code-robustness]] — jagged robustness frontier (arXiv:2608.18389v2, D147): resolve rates drop up to 6.7pp under SPT rewrites; robustness is scaffold-dependent, not model-intrinsic
- [[agent-drift]] — TACT (D132) corrects overthinking/overacting drift on SWE-bench Verified via activation steering
- [[openjiuwen]] — SOTA result: 82.6% on SWE-bench Verified (+3.4pp); arXiv:2608.27969v2; D127 in [[agentic-evaluation]]
- [[repository-level-code-generation]] — SWE-Bench is the standard evaluation surface for this concept; paper #106 in JARVIS multi-agent cluster
- [[anchored-supervised-fine-tuning]] — SWE-Prime's results set the data-quality bar for SFT on SWE-Bench trajectories; segment-level loss masking as the mechanism
- [[auctus-systems-and-ops]] — benchmark surface relevant to Auctus coding agent deliverables and custom fine-tuning practice
- [[jarvis]] — benchmark surface for JARVIS coding agents (Stark, Ultron)
