---
title: Nested Contextual Causal Bandits
type: concept
created: 2026-11-16
last_updated: 2026-11-16
sources: [2026-11-16-certified-policy-optimisation-for-nested-causal-bandits-via]
tags: [bandits, causal-inference, hierarchical-rl, multi-timescale, scm]
status: stub
---

# Nested Contextual Causal Bandits

Nested Contextual Causal Bandits (NCCBs) formalize multi-timescale sequential decision problems as a hierarchical structural causal model (SCM): at each level, the agent's action sets the next level's context distribution. This captures the causal coupling between strategic and tactical decision timescales that standard bandit and RL theory treats as independent.

Standard bandit theory is a special case (flat hierarchy, one timescale). The NCCB structure is the generalization to arbitrary nesting depth.

**Founding source**: [[2026-11-16-certified-policy-optimisation-for-nested-causal-bandits-via]], paired with Nested Causal Thompson Sampling (NCTS) as the solution mechanism and [[pac-bayes-policy-certification]] as the deployment certification method.

## Why this matters

Multi-timescale causal coupling is ubiquitous in applied AI deployments: a strategic decision about which market segment to enter causally shapes the distribution of tactical pricing decisions available; an orchestrator's routing choice causally shapes the execution context for downstream subagents. Standard bandit/RL theory optimizes each timescale independently, missing the cross-timescale causal coupling. NCCBs make this coupling explicit and tractable.

## Connections

- [[auctus-systems-and-ops]] — multi-stage AI consultancy workflows have the same hierarchical causal structure; NCCB is the formal model of this coupling
- [[jarvis]] — JARVIS overnight loops and dispatch chains exhibit nested timescale coupling (loop strategy → dispatch routing → agent execution)
- [[agentic-rl-training]] — 21st axis in the RL training cluster (causal hierarchical bandit variant)
- [[pac-bayes-policy-certification]] — sibling concept; the certification method for deploying NCTS on NCCBs
