---
title: Agentic RL Training
type: concept
created: 2026-07-01
last_updated: 2026-08-03
sources: [2026-07-01-literesearcher-a-scalable-agentic-rl-training-framework-for, 2026-08-03-role-agent-bootstrapping-llm-agents-via-dual-role-evolution]
tags: [reinforcement-learning, llm-agents, deep-research, training-paradigm]
status: stub
---

# Agentic RL Training

Applying reinforcement learning to train LLM-based agents for complex multi-step tasks — especially deep research — rather than relying on supervised fine-tuning or hand-crafted synthetic data.

## Core failure modes (per LiteResearcher)

Two coupled challenges constrain agentic RL scaling for research:
1. Hand-crafted synthetic data cannot elicit genuine real-world search behavior — agents learn to match training distribution, not to actually search.
2. Real-world search dependency during RL training creates instability (noisy rewards, variable retrieval) and prohibitive cost at scale.

## LiteResearcher's approach (founding source)

Construct a "lite virtual world" that mirrors real-world search dynamics: stable enough for RL training (reproducible, controllable environments), realistic enough to elicit genuine search strategies. Enables a continuously improving training recipe without real-world dependency. Result: LiteResearcher-4B (4B parameters) achieves GAIA 71.3% and Xbench 78.0% — open-source SOTA, reportedly beating Claude-4.5 Sonnet and Tongyi DeepResearch.

## Relevance to JARVIS / Auctus

Model scale is less determinative than training regime quality for research-agent capability. Relevant to model selection on research-heavy Auctus deliverables and to understanding the capability trajectory of models JARVIS dispatches. Abstract only — preliminary.

## Role-Agent: dual-role bootstrapping (2026-08-03)

A complementary self-improvement mechanism: a single LLM plays both agent and environment roles simultaneously, generating its own training signal via two loops:

- **WIA** (World-In-Agent): predicts future states after each action; alignment between prediction and reality is a process reward → encourages environment-aware reasoning without a separate world model.
- **AIW** (Agent-In-World): analyzes failure modes from failed trajectories, retrieves tasks with similar failure patterns, reshapes training data distribution for targeted curriculum practice.

Average gain: >4% over strong baselines across multiple benchmarks (arXiv:2606.10917, abstract only).

Positioning: where LiteResearcher addresses the *environment stability* bottleneck (simulated virtual world avoids noisy real-world retrieval), Role-Agent addresses the *signal quality* bottleneck (self-generated process rewards from world-model prediction alignment, plus failure-driven curriculum). The two are complementary rather than competing. See also [[llm-agent-skill-revision]] (SkillRevise) — AIW's failure-retrieval curriculum is the training-time analog of SkillRevise's trace-grounded per-skill revision.

## Sources

- [[2026-07-01-literesearcher-a-scalable-agentic-rl-training-framework-for]] — founding source; abstract only
- [[2026-08-03-role-agent-bootstrapping-llm-agents-via-dual-role-evolution]] — Role-Agent dual-role bootstrapping; abstract only

## Related

- [[jarvis]] — runs Claude-based research agents; Claude-4.5 Sonnet is a comparison baseline in the LiteResearcher paper
- [[auctus-systems-and-ops]] — deployed research agents in this capability space
- [[dual-role-agent-bootstrapping]] — concept stub for the Role-Agent mechanism
- [[llm-agent-skill-revision]] — sibling technique (per-skill revision from execution traces)
