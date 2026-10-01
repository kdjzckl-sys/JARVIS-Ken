---
title: Scaffold Architecture Evaluation
type: concept
created: 2026-10-01
last_updated: 2026-10-01
sources: [2026-10-01-safety-under-scaffolding-how-evaluation-conditions-shape-mea]
tags: [scaffolding, agentic-evaluation, eval-safety-gap, measurement]
status: stub
---

# Scaffold Architecture Evaluation

The question of whether deployment scaffold type (direct API, ReAct, multi-agent, map-reduce) systematically affects measured performance or safety, vs. evaluation-instrument choice (benchmark selection, measurement format).

## Core finding

arXiv:2603.10044v4: across 60,112 evaluations (6 models × 4 benchmarks × 4 scaffolds), **benchmark choice explains 15.1% of outcome variance; scaffold architecture explains 0.5%** — a 33× gap. The primary driver of measured-safety variation is the measurement instrument, not the deployment architecture.

## Map-reduce as the exception

Map-reduce is the one scaffold that produces a systematic degradation: **7.3pp reduction in measured safety** via structure-destroying delegation. The mechanism is specific to measurement format — map-reduce strips answer options from multiple-choice benchmarks, degrading what the instrument can measure, not the model's latent safety. Under measurement formats that don't rely on option preservation (open-ended evaluation), this effect disappears.

## Measurement format confound

Multiple-choice vs. open-ended scoring produces 5-20pp variation in measured safety. The variation traces to scoring methodology differences (answer extraction vs. LLM judge), not differences in latent safety. MC and open-ended evaluations are not interchangeable for safety measurement; format choice is a study design decision with direct impact on reported scores.

## Composite reliability

G = 0.251 (95% CI [0.000, 0.879]) for composite safety measures — confidence interval too wide to support single-composite go/no-go deployment decisions. Multi-benchmark, multi-format evaluation required for defensible safety gates.

## JARVIS / Auctus application

- Any Auctus multi-agent client build using map-reduce must account for 7.3pp systematic measurement bias when using MC benchmarks; use open-ended evaluation or scaffold-adjusted benchmarks.
- Fleet safety gates (JARVIS dispatch) should not rely on single-composite scores; G CI [0.000, 0.879] makes composite scores unreliable for binary go/no-go decisions.
- Benchmark selection is the dominant cost-lever for safety evaluation quality: 33× more influential than scaffold choice.

## Related

- [[eval-safety-gap]] — scaffold-architecture-evaluation is a sub-domain of the proxy-target divergence framework; measured safety (proxy) vs. latent safety under deployment (target)
- [[agentic-evaluation]] — D73 in the agentic evaluation dimensions catalog
- [[auctus-systems-and-ops]] — delivery surface #77; map-reduce correction required on MC safety benchmarks
- [[jarvis]] — fleet safety gate; composite G CI too wide for binary decisions
- [[modality-conditioned-evaluation]] — adjacent concept; measurement format confound
- [[2026-10-01-safety-under-scaffolding-how-evaluation-conditions-shape-mea]] — founding source
