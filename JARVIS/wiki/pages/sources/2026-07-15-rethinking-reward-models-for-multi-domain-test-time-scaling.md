---
title: "Rethinking Reward Models for Multi-Domain Test-Time Scaling"
type: source
created: 2026-07-15
last_updated: 2026-07-15
sources: []
tags: [reward-models, test-time-scaling, llm-verification, multi-domain, arXiv, cs-AI]
status: draft
raw: raw/web/2026-07-15-rethinking-reward-models-for-multi-domain-test-time-scaling.md
source_id: 2026-07-15-rethinking-reward-models-for-multi-domain-test-time-scaling
author: unknown (not named in abstract)
published: 2025-10-01
url: https://arxiv.org/abs/2510.00492
---

# Rethinking Reward Models for Multi-Domain Test-Time Scaling

arXiv:2510.00492v3 (cs.AI). Replace notice — originally submitted Oct 2025, revised to v3. Code publicly available at https://github.com/db-Lee/Multi-RM. Abstract only — full paper not clipped. Paper #43 in the JARVIS multi-agent cluster.

## Summary

Test-time scaling (inference-time compute via best-of-N sampling, MCTS, etc.) requires a verifier to distinguish correct reasoning from flawed logic. Two families of external verifiers exist: **Outcome Reward Models (ORMs)**, which score only the final answer, and **Process Reward Models (PRMs)**, which score intermediate reasoning steps. Within each family there is a discriminative variant (classifier head) and a generative variant (LLM-as-judge). This paper runs the first unified evaluation of all four variants — dORM, dPRM, gORM, gPRM — across 14 diverse domains, finding results contrary to conventional wisdom.

## Key claims

- **load-bearing**: **gORM is the most robust, yielding significant and consistent gains across every tested domain** — outcome-level generative verification outperforms all three alternatives. The conventional wisdom that PRMs outperform ORMs (due to finer-grained step-level supervision) does not hold outside math-adjacent settings.
- dORM performs on par with dPRM — the added complexity of process-level labeling in the discriminative setting provides no benefit.
- gPRM is not competitive. The authors attribute its underperformance to the stepwise scoring process, which inherits **label noise from LLM-based automatic labeling** → difficulties evaluating long reasoning trajectories (including self-correcting reasoning).
- Both theoretical analysis and empirical observations confirm: **stepwise aggregation compounds errors as reasoning length increases** — a structural failure mode specific to gPRM, not a training artifact.
- The paper challenges "the common assumption that fine-grained supervision is always better" and supports generative outcome verification for multi-domain deployment.

## Quotes

> "Contrary to conventional wisdom, we find that (i) dORM performs on par with dPRM, (ii) gPRM is not competitive, and (iii) overall, gORM is the most robust, yielding significant and consistent gains across every tested domain."

> "We attribute the worse performance of gPRM to the stepwise scoring process, which inherits label noise from LLM-based automatic labeling, leading to difficulties in evaluating long reasoning trajectories, including those involving self-correcting reasoning."

> "Both our theoretical analysis and empirical observations indicate that stepwise aggregation compounds errors as reasoning length increases."

## Connections

- [[jarvis]] — JARVIS dispatches LLM agents whose outputs require verification; gORM (generative outcome reward model) is the most robust cross-domain verifier — relevant to any JARVIS quality-gate on subagent output that needs to generalize across domains rather than only math
- [[auctus-systems-and-ops]] — any Auctus multi-domain LLM client deliverable that includes an LLM-as-judge verification layer should prefer generative outcome verification over process-level scoring; gPRM's label-noise failure mode is a real risk when the labeling pipeline is itself an LLM
- [[reward-model-variants]] — founding source for this concept stub (dORM / dPRM / gORM / gPRM taxonomy and cross-domain performance ordering)
- [[llm-reward-hacking]] — adjacent concept: reward hacking (DPO conservatism amplifying Goodhart gap) addresses the training-time failure mode of learned reward models; this paper addresses the inference-time failure mode of reward model architecture choices; the two together define the reward model failure landscape
