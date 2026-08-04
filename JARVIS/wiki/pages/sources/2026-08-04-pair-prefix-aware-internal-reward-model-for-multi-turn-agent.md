---
title: "PAIR: Prefix-Aware Internal Reward Model for Multi-Turn Agent Optimization"
type: source
created: 2026-08-04
last_updated: 2026-08-04
raw: raw/web/2026-08-04-pair-prefix-aware-internal-reward-model-for-multi-turn-agent.md
source_id: 2026-08-04-pair-prefix-aware-internal-reward-model-for-multi-turn-agent
author: unknown
published: 2026
url: https://arxiv.org/abs/2605.17877
sources: []
tags: [reinforcement-learning, reward-models, multi-turn-agents, grpo, llm-training, hidden-states]
status: draft
---

# PAIR: Prefix-Aware Internal Reward Model for Multi-Turn Agent Optimization

arXiv:2605.17877v2 (cs.AI). Auto-clipped 2026-08-04. Abstract only — full paper not clipped.

## Summary

PAIR proposes using LLM internal representations (hidden states + attention patterns) as dense step-level reward signals for GRPO training of multi-turn agents, eliminating the need for external judges, full-trajectory rollouts, or ground-truth answers at intermediate steps. The key finding is that naïve hidden-state probing breaks down in multi-step settings due to prefix contamination — the probe tracks coherence with the (possibly corrupted) prior context rather than grounded correctness. Attention-based features are robust to contamination but underperform on clean prefixes. PAIR fuses the two into a two-stage model: a frozen hidden-state probe (belief-consistency signal) corrected by a lightweight attention-based head (grounded-correctness signal). Paper #60 in the JARVIS multi-agent cluster.

## Key claims

- GRPO's sparse outcome rewards severely limit credit assignment across intermediate steps in multi-turn tasks — the core motivation.
- **load-bearing**: "hidden-state probes degrade severely under prefix contamination tracking coherence with the (possibly corrupted) prefix rather than grounded correctness" — standard probing literature assumes clean inputs; this assumption breaks at every multi-step rollout step beyond the first.
- Attention-based features are robust to prefix contamination but underperform on clean prefixes — the two failure modes are complementary.
- **load-bearing**: PAIR (frozen hidden-state probe + lightweight attention-based correction head) achieves highest AUROC on contaminated trajectories at negligible inference cost; enables dense step-level reward signals for GRPO without external model calls, ground-truth dependencies, or full-trajectory rollouts.

## Connections

- [[jarvis]] (entity) — JARVIS dispatches multi-turn research and task agents trained with RL-based paradigms; PAIR is the step-level credit assignment mechanism that makes multi-turn agent RL viable without cost-prohibitive external judges
- [[auctus-systems-and-ops]] (entity) — training methodology for custom multi-agent client builds where step-level signal quality directly affects deliverable quality
- [[internal-reward-probing]] — concept this source founds
- [[agentic-rl-training]] — PAIR is the step-level credit assignment mechanism for GRPO; complements LiteResearcher (environment stability) and Role-Agent (dual-role bootstrapping) as the third documented training axis
- [[reward-model-variants]] — PAIR uses internal LLM signals (training time) vs ORM/PRM uses external verifiers (inference time); complementary, not competing; gORM is still the recommended inference-time default
- [[agentic-reward-hack-monitoring]] — deployment-time analog: activation-based monitoring at inference; PAIR is training-time; both exploit internal LLM representations but at different lifecycle stages
- [[llm-reward-hacking]] — prefix contamination is a form of reward-signal corruption at training time; PAIR's attention-based correction head is the mitigation
