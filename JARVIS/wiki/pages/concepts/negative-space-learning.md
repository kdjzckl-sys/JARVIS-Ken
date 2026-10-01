---
title: Negative-Space Learning
type: concept
created: 2026-10-01
last_updated: 2026-10-01
sources: [2026-10-01-survival-is-the-only-reward-sustainable-self-training-throug]
tags: [self-training, nsl, environment-mediated, reward-free, open-ended]
status: stub
---

# Negative-Space Learning

A self-improvement paradigm where an agent improves through persistence and pruning of effective behaviors under consolidation pressure — not by maximizing a positive reward signal. The "negative space" is the set of behaviors that fail to survive: selection prunes them without ever defining what success should look like as a measurable objective.

## Core mechanism (one source, abstract only)

Standard RL: define a reward → optimize against it → Goodhart's Law sets in.

NSL: expose the agent to an environment whose world-altering events create differential survival pressure → behaviors that persist are the ones that survive → the signal is the survival fact, not a score.

Because no proxy objective is defined, proxy optimization is structurally impossible. Reward hacking is not constrained — it is evolutionarily unstable. There is nothing to hack.

## Relationship to environment-mediated selection

NSL is the learning mechanism; [[environment-mediated-selection]] is the selection pressure that drives it. The two are inseparable in the founding source: NSL names the agent-side improvement process; environment-mediated selection names the world-side mechanism that enforces it.

## Open question

One source only (abstract). The claim that NSL can match gradient-based RL on structured benchmarks has not been demonstrated in this wiki. Treat all claims as preliminary until full paper is available.

## Connections

- [[auctus-systems-and-ops]] — entity; standard cs.AI routing; NSL framing is relevant to improving JARVIS fleet agents without explicit quality metrics
- [[jarvis]] — entity; NSL as a meta-learning paradigm is directly relevant to fleet self-improvement
- [[environment-mediated-selection]] — the world-side mechanism that drives NSL; inseparable co-concept
- [[agentic-rl-training]] — NSL is the 11th axis: reward-free selection as an alternative to gradient-based RL
- [[open-ended-discovery]] — NSL achieves sustainable open-ended self-improvement without a fixed objective; second path alongside CORAL
- [[llm-reward-hacking]] — NSL resolves Goodhart structurally: no proxy → no Goodhart gap
