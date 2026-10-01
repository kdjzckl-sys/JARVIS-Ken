---
title: "Survival is the Only Reward: Sustainable Self-Training Through Environment-Mediated Selection"
type: source
created: 2026-10-01
last_updated: 2026-10-01
sources: []
raw: raw/web/2026-10-01-survival-is-the-only-reward-sustainable-self-training-throug.md
source_id: 2026-10-01-survival-is-the-only-reward-sustainable-self-training-throug
author: unknown
published: unknown
url: https://arxiv.org/abs/2601.12310
tags: [self-training, environment-mediated-selection, negative-space-learning, open-ended, reward-free]
status: stub
---

# Survival is the Only Reward: Sustainable Self-Training Through Environment-Mediated Selection

arXiv:2601.12310v2 (cs.AI). Self-training architecture driven entirely by environment-mediated selection — no reward function, no proxy optimization, no human-curated data. Abstract only. Paper #153 in JARVIS multi-agent cluster. Auctus delivery surface #79.

## Summary

The paper proposes a self-training paradigm where selection pressure operates through differential survival as world-altering events rather than through an explicit reward signal. The key mechanism is **negative-space learning (NSL)**: rather than optimizing toward a positive reward, agents improve by persisting through consolidation pressure that prunes ineffective behaviors. Because no proxy objective is ever defined, proxy optimization is structurally impossible — reward hacking is evolutionarily unstable, not just constrained.

The framework enables meta-learning strategies to emerge without explicit instruction, and the authors claim it offers a viable path toward sustainable open-ended self-improvement without human-curated data or complex reward shaping.

**Strongest claim (load-bearing):** "environment-grounded selection enables sustainable open-ended self-improvement, offering a viable path toward more robust and generalisable autonomous systems without reliance on human-curated data or complex reward shaping."

## Key claims

- **load-bearing**: Environment-mediated selection (differential survival as world-altering events) can replace reward-function-based RL for self-training.
- **load-bearing**: Negative-space learning (NSL) — improvement through persistence + pruning under consolidation pressure rather than reward maximization — is the core mechanism.
- Proxy optimization is structurally impossible in this framework; reward hacking is evolutionarily unstable (no proxy to hack).
- Meta-learning strategies emerge without explicit instruction under environment-mediated selection.
- The approach does not require human-curated data or complex reward shaping.
- Abstract only — all quantitative claims should be treated as preliminary.

## JARVIS relevance

NSL is architecturally distinct from every prior axis in [[agentic-rl-training]]: the other 10 axes all assume some form of reward signal or objective to optimize against (GRPO, curriculum signals, verifier feedback, counterfactual utility). This paper is the first in the wiki cluster to argue that removing the reward entirely is itself the fix — not a better reward, but no reward.

For [[open-ended-discovery]]: NSL + environment-mediated selection is a second existence proof (alongside CORAL's inference-time evolutionary search) that open-ended self-improvement does not require a fixed objective. The two mechanisms are complementary: CORAL competes via shared persistent memory; this paper's approach competes via selective survival pressure.

## Connections

- [[auctus-systems-and-ops]] — entity; standard cs.AI routing; self-training without reward shaping is directly relevant to JARVIS fleet agents that improve over time; NSL framing informs how to think about agent improvement without explicit quality signals
- [[jarvis]] — entity; chief-of-staff system running the paper cluster; NSL as a meta-learning paradigm is directly relevant to the fleet's self-improvement trajectory
- [[agentic-rl-training]] — 11th axis: environment-mediated selection as a gradient-free alternative to reward-based RL for sustainable self-training
- [[open-ended-discovery]] — second source; NSL + environment-mediated selection is a second path to sustainable open-ended self-improvement alongside CORAL's inference-time evolution
- [[negative-space-learning]] — concept hub for the NSL paradigm; this paper is the founding source
- [[environment-mediated-selection]] — concept hub for the selection mechanism; this paper is the founding source
- [[llm-reward-hacking]] — complementary: NSL makes proxy optimization structurally impossible (no proxy to hack), which is the ultimate resolution of the Goodhart problem — not better proxies but no proxies
