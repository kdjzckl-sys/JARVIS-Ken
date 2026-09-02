---
title: "MESSIER: A High-Resolution Corpus for Cross-Benchmark Agent Evaluation"
type: source
created: 2026-09-01
last_updated: 2026-09-01
source_id: 2026-09-01-messier-a-high-resolution-corpus-for-cross-benchmark-agent-e
raw: raw/web/2026-09-01-messier-a-high-resolution-corpus-for-cross-benchmark-agent-e.md
author: unknown
published: 2026-09-01
url: https://arxiv.org/abs/2607.25891
sources: []
tags: [agentic-evaluation, benchmarking, enterprise-ai, eval-safety-gap, cross-benchmark]
status: stub
---

# MESSIER: A High-Resolution Corpus for Cross-Benchmark Agent Evaluation

arXiv:2607.25891v2 (cs.AI). MESSIER is a unified corpus of 957,611 evaluation records spanning 30 benchmarks, 745 agents, 11,891 tasks, and 74,263 verifiers. It combines public evaluation results with new runs on six underrepresented professional and scientific benchmarks, standardizing heterogeneous components (tasks, scaffolds, verifiers, scoring rules) into a common schema. This resolves a structural fragmentation problem: prior unification efforts were limited in scale and domain, making costly reruns necessary and leaving available data incomparable. D53 in [[agentic-evaluation]]. Paper #118 in the JARVIS multi-agent cluster. Abstract only.

## Key claims

- **load-bearing**: Enterprise workflows remain most challenging across 30 benchmarks; function-calling evaluations are largely saturated; programming is improving fastest. The frontier's progress is uneven by domain — not uniform.
- **load-bearing**: Strict all-pass scoring in multi-verifier tasks can alter agent rankings. Counterfactual rescoring (relaxing the all-pass constraint) produces ranking reversals. The strict all-pass proxy diverges from a softer capability target.
- Capability scores derived from the corpus correlate with Epoch's Evaluation Capability Index rankings at Spearman ρ = 0.84 — cross-corpus external validation of the derived scores.
- Scores can be estimated for subsets defined by domain, occupation, action space, or verifier type — enabling fine-grained capability diagnosis rather than a single aggregate score.
- Scale: 957,611 records across 30 benchmarks and 745 agents is 1–2 orders of magnitude larger than prior unified corpora; enables reuse and cross-benchmark comparisons without costly reruns.

## Quotes worth preserving

> "Comprehensively evaluating AI agents across interactive environments is difficult due to fragmented tasks, scaffolds, verifiers, and scoring rules."

> "Frontier progress is uneven across benchmark groups, with function-calling evaluations largely saturated, programming improving fastest, and enterprise workflows remaining most challenging."

> "Counterfactual rescoring further shows that strict all-pass scoring in multi-verifier tasks can alter agent rankings."

> "MESSIER is a reusable resource for studying agent performance at scale, and a basis for designing better evaluations."

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery checklist surface #44: enterprise workflows are empirically the hardest benchmark category; any Auctus client deliverable in enterprise process automation sits in the hardest frontier tier; multi-verifier task scoring must be calibrated (all-pass is not the only valid metric); D53 in agentic-evaluation; paper #118 in JARVIS cluster
- [[agentic-evaluation]] — D53: unified cross-benchmark corpus; enterprise-difficulty calibration; counterfactual rescoring as methodology; proxy-target divergence in multi-verifier scoring
- [[eval-safety-gap]] — seventeenth instance of proxy-target divergence: strict all-pass scoring in multi-verifier tasks (proxy) vs. actual agent capability under relaxed scoring (target); counterfactual rescoring is the concrete mechanism
- [[messier-corpus]] — entity stub for the MESSIER dataset itself; 957,611 records, 30 benchmarks, 745 agents, 11,891 tasks, 74,263 verifiers; reusable cross-benchmark evaluation resource
- [[jarvis]] — JARVIS multi-agent dispatch evaluation; the enterprise-difficulty finding calibrates expectations for JARVIS subagent task success rates on complex enterprise workflows
