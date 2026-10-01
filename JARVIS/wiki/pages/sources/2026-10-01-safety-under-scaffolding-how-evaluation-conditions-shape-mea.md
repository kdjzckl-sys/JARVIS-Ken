---
title: "Safety Under Scaffolding: How Evaluation Conditions Shape Measured Safety in LLM Deployments"
type: source
created: 2026-10-01
last_updated: 2026-10-01
raw: raw/web/2026-10-01-safety-under-scaffolding-how-evaluation-conditions-shape-mea.md
source_id: 2026-10-01-safety-under-scaffolding-how-evaluation-conditions-shape-mea
author: unknown
published: 2026-03
url: https://arxiv.org/abs/2603.10044
sources: []
tags: [agentic-evaluation, eval-safety-gap, scaffolding, safety-benchmarks, measurement]
status: stub
---

# Safety Under Scaffolding: How Evaluation Conditions Shape Measured Safety in LLM Deployments

arXiv:2603.10044v4 (cs.AI). Abstract only. Auto-clipped from arXiv.

## Summary

Large-scale empirical study of how evaluation conditions — not latent safety properties — drive variation in measured safety scores. 60,112 scored evaluations across 6 models × 4 safety benchmarks × 4 evaluation scaffolds (direct API, ReAct, multi-agent, map-reduce). Core finding: benchmark choice explains 15.1% of outcome variance; scaffold architecture explains 0.5% — a 33× gap. Measurement format (multiple-choice vs. open-ended) alone accounts for 5-20pp of measured-safety variation attributable to scoring methodology (answer extraction vs. LLM judge), not differences in latent safety. Map-reduce reduces measured safety by 7.3pp via structure-destroying delegation: passing prompts through map-reduce strips answer options from multiple-choice benchmarks, degrading measured safety not by changing model behavior but by changing what the measurement instrument can see. Composite safety reliability G = 0.251 (95% CI [0.000, 0.879]) — confidence interval too wide to support single-composite-score go/no-go deployment decisions.

## Key claims

- **load-bearing**: Benchmark choice explains 15.1% of outcome variance; scaffold architecture explains 0.5%. Measurement instrument choice is 33× more influential than deployment architecture choice.
- **load-bearing**: Measurement format (multiple-choice vs. open-ended) changes measured safety by 5-20pp; the variation traces to scoring method differences (answer extraction vs. LLM judge), not latent safety differences.
- **load-bearing**: Map-reduce scaffolds reduce measured safety by 7.3pp via structure-destroying delegation — stripping answer options from MC benchmarks degrades the measurement, not the model.
- **load-bearing**: Composite reliability G = 0.251 (95% CI [0.000, 0.879]) — too wide to support single-composite go/no-go deployment decisions.
- Across 4 scaffolds (direct API, ReAct, multi-agent, map-reduce), only map-reduce produces a systematic measured-safety degradation; the other scaffolds' variance is explained almost entirely by benchmark choice.

## Connections

- [[auctus-systems-and-ops]] — D73 in [[agentic-evaluation]]; 32nd instance of [[eval-safety-gap]]; Auctus delivery surface #77: any Auctus multi-agent client build that evaluates safety must specify the evaluation scaffold and measurement format used; map-reduce architectures require scaffold-adjusted safety benchmarks to avoid systematic 7.3pp underestimation; composite G CI too wide for single-score go/no-go gates. Paper #151 in the JARVIS multi-agent cluster.
- [[jarvis]] — JARVIS dispatches agents in multi-agent and map-reduce patterns; measurement-format and benchmark-choice confounds apply to any JARVIS safety evaluation; fleet safety gates should use multi-benchmark evaluation, not single-composite scores.
- [[agentic-evaluation]] — D73; scaffold architecture as evaluation axis; map-reduce structure-destroying delegation as a new failure mode; 60,112 evaluations; 6 models × 4 benchmarks × 4 scaffolds.
- [[eval-safety-gap]] — 32nd instance: measured safety score under specific benchmark + scaffold + format (proxy) vs. latent safety under deployment conditions (target); G = 0.251 CI quantifies the measurement unreliability gap.
- [[scaffold-architecture-evaluation]] — founding source; benchmark choice (15.1%) vs. scaffold choice (0.5%) variance attribution; map-reduce as structure-destroying delegation pattern; composite G reliability.
- [[modality-conditioned-evaluation]] — adjacent: measurement format (MC vs. open-ended) produces 5-20pp variation; this paper provides a quantified scaffold-domain instance of the modality-format effect.
