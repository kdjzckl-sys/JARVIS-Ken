---
title: Environment-Mediated Selection
type: concept
created: 2026-10-01
last_updated: 2026-10-01
sources: [2026-10-01-survival-is-the-only-reward-sustainable-self-training-throug]
tags: [self-training, selection, reward-free, environment, open-ended]
status: stub
---

# Environment-Mediated Selection

A selection mechanism where improvement pressure operates through differential survival as world-altering events, rather than through a reward function or explicit objective. The environment selects by eliminating behaviors that fail to persist — not by scoring behaviors against a target.

## Core claim (one source, abstract only)

In standard self-training, the environment provides a reward or evaluation signal. The agent optimizes against it. Goodhart's Law operates: the optimized proxy diverges from the true objective.

Under environment-mediated selection, the environment provides no score — only survival or elimination. Behaviors that alter the world in ways that produce continued survival persist; behaviors that do not are pruned. The selection pressure is real (behaviors change), the proxy is absent (no score to game).

**Implication**: reward hacking is evolutionarily unstable. The mechanism that makes Goodhart's Law dangerous — the existence of a measurable proxy separate from the true objective — is absent.

## Relationship to NSL

Environment-mediated selection is the world-side mechanism; [[negative-space-learning]] is the agent-side process it drives. The two are co-defined in the founding source.

## Connections

- [[auctus-systems-and-ops]] — entity; standard cs.AI routing; selection without reward applies to JARVIS fleet agent improvement trajectories
- [[jarvis]] — entity; the fleet is subject to selection pressure from Kenneth's usage and feedback; this concept frames that process formally
- [[negative-space-learning]] — the agent-side improvement process driven by environment-mediated selection
- [[agentic-rl-training]] — 11th axis: environment-mediated selection as a gradient-free alternative to reward-based RL
- [[llm-reward-hacking]] — environment-mediated selection is the structural resolution: no proxy → no Goodhart gap; complements the runtime-monitoring and calibrated-β approaches documented there
