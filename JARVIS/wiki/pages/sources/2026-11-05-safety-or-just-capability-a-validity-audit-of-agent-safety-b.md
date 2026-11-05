---
title: "Safety, or Just Capability? A Validity Audit of Agent-Safety Benchmarks"
type: source
created: 2026-11-05
last_updated: 2026-11-05
raw: raw/web/2026-11-05-safety-or-just-capability-a-validity-audit-of-agent-safety-b.md
source_id: 2026-11-05-safety-or-just-capability-a-validity-audit-of-agent-safety-b
author: unknown
published: unknown
url: https://arxiv.org/abs/2607.28685
sources: []
tags: [ai-safety, benchmarking, agent-safety, eval-safety-gap, capability-safety-tradeoff]
status: draft
---

# Safety, or Just Capability? A Validity Audit of Agent-Safety Benchmarks

arXiv:2607.28685v2 (cs.AI). D116 in [[agentic-evaluation]]. 53rd instance of [[eval-safety-gap]]. Paper #201 in JARVIS cluster. Auctus delivery surface #127. Abstract only.

## Summary

Validity audit treating four agent-safety benchmarks — [[r-judge]], [[injecagent]], [[agentharm]], [[agentdojo]] — as measurements to be validated rather than ground truth. Runs each under its official implementation and author-provided scorer on up to 22 models. MMLU + GPQA measured under one protocol as a capability composite. The paper identifies three problems: (1) the F1 metric floor problem, (2) small-panel instability across benchmarks, and (3) a structural capability–misalignment-safety tradeoff.

## Key claims

- **F1 floor** `**load-bearing**`: On any binary trace-judgment benchmark scored by F1, an "always positive" policy attains F1 = 2π/(1+π). On R-Judge that is **F1 = 0.690** — above five of the 21 models that actually discriminate.
- **Small-panel artifact**: The three broad-coverage benchmarks rank the same 18 models differently. R-Judge specificity vs. AgentHarm safety correlates −0.64 at n=7 and +0.02 at n=18; a quarter of random size-7 subsets reach |ρ| ≥ 0.5. The apparent inter-benchmark contradiction is a panel-size artifact, not a real disagreement.
- **Capability–misalignment tradeoff** `**load-bearing**`: Capability predicts task success (ρ=+0.60) but correlates negatively with misalignment safety (ρ=−0.44, n=21). On the paired n=20 panel: Δ=−1.00 (95% CI [−1.48, −0.49], p<0.001), surviving leave-one-organization-out and organization-clustered bootstrap analyses.
- **Panel sensitivity**: On an expanded 41-model panel the misalignment correlation weakens to −0.16 (95% CI [−0.54, +0.22]) and jailbreak strengthens to +0.34; neither change is statistically significant.
- **AgentHarm convergent validity**: AgentHarm shows the strongest held-out association (ρ=+0.72 with three-template jailbreak safety after controlling capability). Both instruments score harmful compliance — this is convergent validity, not general safety.
- **Minimum bar for a safety claim**: "Naming the benchmark, metric, target behavior, and model panel is the minimum a safety claim needs."

## Connections

- [[agentharm]] — one of four benchmarks audited; strongest held-out association (ρ=+0.72 with jailbreak safety); scores harmful compliance — convergent validity, not general safety
- [[r-judge]] — binary trace-judgment benchmark; F1 floor 0.690 means "always positive" policy outperforms 5 of 21 discriminating models
- [[injecagent]] — one of four audited benchmarks; part of broad-coverage comparison showing different model rankings
- [[agentdojo]] — one of four audited benchmarks; part of broad-coverage comparison
- [[agent-safety-benchmark-validity]] — concept page for this audit's findings and minimum requirements for valid safety claims
- [[eval-safety-gap]] — 53rd instance of proxy-target divergence: interchangeable safety scores (proxy) vs. benchmark-specific, behavior-specific, panel-specific safety properties (target); small-panel artifact is the mechanism here
- [[agentic-evaluation]] — D116; meta-evaluation layer; this audit identifies metric floor, panel instability, and proxy collapse as evaluation design failures
- [[auctus-systems-and-ops]] — Auctus delivery surface #127; safety claim validation is a client-facing evaluation requirement
- [[jarvis]] — JARVIS fleet safety evaluation; capability–safety tradeoff and F1 floor apply to any binary safety gate on JARVIS agents
