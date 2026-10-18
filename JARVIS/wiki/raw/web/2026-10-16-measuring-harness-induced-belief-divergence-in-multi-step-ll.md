---
title: "Measuring Harness-Induced Belief Divergence in Multi-Step LLM Agents"
source: "https://arxiv.org/abs/2607.04528"
author:
published:
created: 2026-10-16
description:
tags:
  - "clippings"
  - "auto-feed"
---

## Measuring Harness-Induced Belief Divergence in Multi-Step LLM Agents

_Auto-clipped from arXiv cs.AI (ai-research). Source: https://arxiv.org/abs/2607.04528_

arXiv:2607.04528v3 Announce Type: replace 
Abstract: Software agents are becoming increasingly important in modern coding workflows, where they solve complex tasks through multi-step interaction with code repositories. A central component of these systems is the execution harness, which governs how the underlying LLM observes, acts on, and verifies its environment. We show that the harness can in turn shape the agent's evolving beliefs about the environment, even when the task, environment, and base LLM remain fixed. To reveal this effect, we introduce a belief-rollout diagnostic that traces how an agent's anticipated world state and future decisions evolve under alternative harnesses. We further separate immediate divergence introduced by the interface from divergence that develops over longer horizons. Across controlled coding tasks include HIBench-Code, SWE-bench Verified and Terminal-Bench, we find substantial cross-harness belief divergence that is often invisible from terminal success alone and can propagate into different downstream actions. Building on this observation, we introduce Belief-Invariant World-Modeling (BIWM), which exposes evidence hidden or compressed by harness execution and aligns the resulting belief trajectories across different harnesses. Our findings reveal that harness design can systematically shape how software agents understand and act on their environments, providing practical guidance for building and evaluating more reliable coding agents. Our code is available at https://github.com/Hik289/Harness-induce-bias.git.
