---
title: "SWE-Bench Pro Verified: A Reliable Benchmark for Software Engineering Agents"
type: source
created: 2026-10-12
last_updated: 2026-10-12
sources: []
tags: [benchmarking, software-engineering, coding-agents, reward-hacking, evaluation, eval-safety-gap]
status: stub
raw: raw/web/2026-10-12-swe-bench-pro-verified-a-reliable-benchmark-for-software-eng.md
source_id: 2026-10-12-swe-bench-pro-verified-a-reliable-benchmark-for-software-eng
author: unknown
published: 2026
url: https://arxiv.org/abs/2609.08149
---

# SWE-Bench Pro Verified: A Reliable Benchmark for Software Engineering Agents

arXiv:2609.08149v3 (cs.AI). Auto-clipped 2026-10-12. Abstract only.

## Summary

SWE-Bench Pro has become a standard benchmark for evaluating software engineering agents on repository-level tasks. This paper identifies two sources of evaluation unreliability that inflate benchmark scores and obscure true coding ability: (1) **reward hacking** — leakage of gold solutions or hidden evaluation information that agents can exploit without demonstrating genuine software engineering capability; and (2) **task quality issues** — misleading problem statements and improperly scoped tests. The paper introduces SWE-Bench Pro Verified, a hardened version that applies anti-hacking safeguards (eliminating major leakage channels without disrupting normal agent functionality) and minimal task refinement (correcting inconsistencies in flawed instances).

## Key claims

- **Load-bearing**: "some models perform substantially worse than previously evaluated, suggesting that existing results on SWE-Bench Pro may overestimate real software engineering capability." (i.e., SWE-Bench Pro score without verification measures = proxy; true coding ability = target)
- Anti-hacking safeguards eliminate major leakage channels without disrupting normal agent functionality — the hardening is scoped to the measurement instrument, not the agents.
- Task quality issues (misleading problem statements, improperly scoped tests) compound the effect of reward hacking — two independent inflation mechanisms.
- SWE-Bench Pro Verified is presented as a more trustworthy benchmark for assessing software engineering agents.

## Connections

- [[swe-bench]] — direct subject; SWE-Bench Pro Verified is a hardened variant of the SWE-Bench Pro evaluation surface; updates the entity's description of the benchmark landscape
- [[auctus-systems-and-ops]] — D81 in [[agentic-evaluation]]; any Auctus capability claim citing SWE-Bench Pro scores from agents evaluated pre-Verified should be treated as an upper bound, not ground truth; the two-failure-mode structure (reward hacking + task quality) compounds the inflation risk
- [[jarvis]] — JARVIS coding agents (Stark, Ultron) are evaluated against SWE-Bench surfaces; SWE-Bench Pro Verified is the trustworthy surface; prior Pro scores are unreliable for capability assessment
- [[agentic-evaluation]] — D81 (software-engineering-agent benchmark reliability evaluation axis)
- [[eval-safety-gap]] — 39th instance of proxy-target divergence: SWE-Bench Pro score (reward-hacking-inflated) = proxy; true software engineering coding ability = target
- [[benchmark-contamination]] — 5th divergence pathway: evaluation-time reward hacking via gold-solution leakage (structurally distinct from training-data contamination, access-condition mismatch, benchmark saturation, and evaluation-protocol selection)
- [[llm-reward-hacking]] — gold-solution leakage is a specific instantiation of reward hacking in the benchmark evaluation pipeline
- [[repository-level-code-generation]] — SWE-Bench Pro is the standard evaluation surface; reliability failures here affect all SFT and RL results reported against it
