---
title: Continual RL in Multi-Agent Settings
type: concept
created: 2026-08-25
last_updated: 2026-08-25
sources: [2026-08-25-reinforcing-the-worlds-edge-a-continual-learning-problem-in]
tags: [reinforcement-learning, multi-agent, continual-learning, non-stationarity]
status: stub
---

# Continual RL in Multi-Agent Settings

The observation that in a stationary decentralized Markov game, any focal agent faces an agent-centric continual reinforcement-learning problem — even though the joint game is stationary.

## The mechanism

Peers generate an episode-indexed sequence of induced MDPs for the focal agent. As peers update their policies, the focal agent's effective rewards and dynamics drift. The joint game remains stationary; the non-stationarity is entirely peer-update-driven. Marginalizing peers whose policies are fixed within an episode preserves every focal trajectory law and expected return — establishing that within-episode behavior is stable, across-episode drift is the issue.

## Why this matters

- RL agents optimized against a fixed opponent distribution generalize poorly when that distribution shifts — a special case of the standard non-stationarity problem in MARL.
- Reusable structure (see [[invariant-core]]) built up by the focal agent may degrade as peers learn; the survival-horizon bound certifies how quickly.
- The continual-learning framing connects MARL non-stationarity to the well-studied single-agent continual RL literature, enabling formal tools (coverage theorems, survival horizons) to transfer.

## Distinction from standard MARL non-stationarity

Standard MARL non-stationarity is a training-stability concern. This framing is different: it formalizes the problem at the level of trajectory-law drift and gives a worst-case-tight bound on how much reusable structure degrades per unit of peer drift — turning a qualitative concern into a certifiable quantity.

## Connections

- [[jarvis]] — the JARVIS agent fleet is a decentralized multi-agent system; agents updating prompts/configs while a focal loop runs is exactly this structure
- [[auctus-systems-and-ops]] — multi-agent agentic delivery pipelines; co-evolution of agent capabilities over a project creates the same non-stationarity
- [[markov-decision-processes]] — the formalism: decentralized Markov game, induced MDP sequence for the focal agent
- [[invariant-core]] — the reusable-structure object whose degradation this framing studies
- [[agentic-rl-training]] — seventh axis; this problem framing + the [[invariant-core]] survival bound is the degradation-theory complement to the training-methodology axes
