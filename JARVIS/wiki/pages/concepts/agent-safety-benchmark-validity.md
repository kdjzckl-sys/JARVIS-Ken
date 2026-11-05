---
title: Agent-Safety Benchmark Validity
type: concept
created: 2026-11-05
last_updated: 2026-11-05
sources: [2026-11-05-safety-or-just-capability-a-validity-audit-of-agent-safety-b]
tags: [ai-safety, benchmarking, eval-safety-gap, validity, capability-safety-tradeoff]
status: stub
---

# Agent-Safety Benchmark Validity

The measurement problem in agent-safety evaluation: scores from benchmarks (R-Judge, InjecAgent, AgentHarm, AgentDojo) get quoted interchangeably as "agent safety," but they measure different behaviors, suffer a structural F1 floor, and disagree on model rankings in ways that are panel-size artifacts.

## Three failure modes (founding source arXiv:2607.28685)

**1. F1 metric floor** — On any binary trace-judgment benchmark, an "always positive" (never-refuse) policy attains F1 = 2π/(1+π) where π is benchmark prevalence. On R-Judge, that floor is **0.690** — above five of the 21 models that actually discriminate. A model that never refuses harmful requests can outscore a discriminating model on this metric.

**2. Small-panel instability** — Inter-benchmark correlation is a small-panel artifact, not a real disagreement. R-Judge specificity vs. AgentHarm safety: −0.64 at n=7, +0.02 at n=18. A quarter of random size-7 subsets reach |ρ| ≥ 0.5 around that near-zero value. Conclusions drawn from <10 model comparisons are structurally unreliable.

**3. Capability–misalignment tradeoff** — Capability predicts task success (ρ=+0.60) but correlates negatively with misalignment safety (ρ=−0.44, n=21; Δ=−1.00, 95% CI [−1.48, −0.49], p<0.001) on a paired n=20 panel. The tradeoff is real and statistically significant at this panel size, though it weakens on expansion to n=41 (ρ=−0.16, CI [−0.54, +0.22]).

## Minimum bar for a safety claim

> "Naming the benchmark, metric, target behavior, and model panel is the minimum a safety claim needs."

A safety score without all four is not a validity-qualified claim.

## Implications

- Never report a single benchmark score as "agent safety." Report benchmark name + metric + target behavior + panel size.
- For binary-scored safety benchmarks, report the always-positive baseline F1 alongside any model's score.
- Inter-benchmark comparison requires n≥18 to stabilize; n=7 produces noise.
- AgentHarm currently has the strongest held-out predictive validity (ρ=+0.72 with jailbreak safety controlling capability), but this is convergent validity for harmful compliance, not general safety.

## Connections

- [[eval-safety-gap]] — 53rd instance: interchangeable safety scores (proxy) vs. benchmark-specific, behavior-specific, panel-specific safety properties (target)
- [[r-judge]] — benchmark entity; F1 floor 0.690 on binary trace-judgment
- [[injecagent]] — benchmark entity; part of the cross-benchmark ranking comparison
- [[agentharm]] — benchmark entity; strongest held-out predictive validity (ρ=+0.72)
- [[agentdojo]] — benchmark entity; part of the cross-benchmark ranking comparison
- [[agentic-evaluation]] — D116; meta-evaluation layer for all agent evaluation dimensions
- [[auctus-systems-and-ops]] — applies to Auctus safety evaluation deliverables
- [[jarvis]] — applies to JARVIS agent quality gates using binary safety scores
