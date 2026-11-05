---
title: "OTAP: Structure-Aware Optimal Transport for Evaluating Planning and Execution in Agent Trajectories"
type: source
created: 2026-11-05
last_updated: 2026-11-05
raw: raw/web/2026-11-05-otap-structure-aware-optimal-transport-for-evaluating-planni.md
source_id: 2026-11-05-otap-structure-aware-optimal-transport-for-evaluating-planni
author: unknown
published: 2026-07
url: https://arxiv.org/abs/2607.17082
sources: []
tags: [agentic-evaluation, trajectory-evaluation, optimal-transport, graph-distance, planning, benchmarking]
status: stub
---

# OTAP: Structure-Aware Optimal Transport for Evaluating Planning and Execution in Agent Trajectories

arXiv:2607.17082v3 (cs.AI). Abstract only. Paper #200 in JARVIS multi-agent cluster. Auctus delivery surface #126. D115 in [[agentic-evaluation]]. 52nd instance of [[eval-safety-gap]].

## Summary

OTAP (Optimal Transport for Agentic Planning) addresses three structural failures in current agent trajectory evaluation: (1) binary success flags cannot distinguish sound solutions from lucky ones or explain failures; (2) exact matching penalizes valid plans that are reordered or decomposed differently; (3) LLM judges produce variable outcomes. OTAP reframes trajectory evaluation as a distance between the agent's execution graph and a set of valid solution graphs, instantiated via an unbalanced fused Gromov-Wasserstein transport problem over attributed dependency graphs. The score is normalized; unbalanced marginals handle missing or hallucinated steps without forcing a full match.

Evaluated on controlled perturbations and three public benchmarks: OTAP separates valid from invalid trajectories in a regime where semantics-only metrics score below chance. Blinded study of 236 trajectories finds the strongest agreement with OTAP among six compared metrics. Known limitation: sensitivity to dependency extraction quality; granularity invariance is an open problem mitigated only in part by soft coupling. Scope: open-ended domains without a formal verifier — where a verifier exists, strict surface metrics predict validity better.

## Key claims

- **load-bearing**: "OTAP separates valid from invalid trajectories in a regime where semantics-only metrics score below chance" — graph-structural evaluation detects validity differences that semantics-only metrics cannot.
- Unbalanced marginals handle missing or hallucinated steps without forcing a full match (structural robustness over exact matching).
- Strongest agreement with OTAP among six compared metrics in a blinded 236-trajectory study.
- Structure-aware baselines achieve higher clean-graph AUROC; OTAP has the smallest absolute AUROC decline under tested edge noise (robustness advantage under noise).
- Known gap: dependency extraction quality is a sensitivity bottleneck; granularity invariance remains an open problem.
- Scope limit: where a formal verifier exists, strict surface metrics predict validity better — OTAP is for open-ended domains without a verifier.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #126: for any Auctus client evaluation pipeline measuring multi-step AI agent workflows (compliance automation, research pipelines, ops assistants), OTAP defines the benchmark design standard for open-ended trajectory evaluation when no formal verifier is available; binary success flags and exact matching — the two regimes OTAP supersedes — are what most client QA deployments run today; design rule: implement graph-structural evaluation (dependency graph extraction → Gromov-Wasserstein transport) for client deliverable QA when the task allows multiple valid solution orderings; abstract only.
- [[jarvis]] — JARVIS trajectory evaluation: OTAP is applicable to evaluating JARVIS overnight loop outputs and multi-agent dispatch chains where the same goal can be achieved by several valid step sequences; the unbalanced-marginal design (handles hallucinated/missing steps) matches the JARVIS failure surface; deployment gate is dependency extraction sensitivity — JARVIS would need a dependency extractor calibrated to its agent tool-call graph structure; abstract only.
- [[agentic-evaluation]] — D115 in [[agentic-evaluation]] (structural graph-distance evaluation axis; first source in this wiki to treat trajectory evaluation as an optimal transport problem).
- [[eval-safety-gap]] — 52nd instance: binary success flag + exact matching = proxy; structural graph distance via optimal transport = target.
- [[trajectory-graph-evaluation]] — new concept stub; OTAP is the founding source.
- [[otap]] — new entity stub for the specific system.
