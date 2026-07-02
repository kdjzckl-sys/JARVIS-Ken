---
title: Agentic RL Training
type: concept
created: 2026-07-01
last_updated: 2026-07-01
sources: [2026-07-01-literesearcher-a-scalable-agentic-rl-training-framework-for]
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

## Sources

- [[2026-07-01-literesearcher-a-scalable-agentic-rl-training-framework-for]] — founding source; abstract only

## Related

- [[jarvis]] — runs Claude-based research agents; Claude-4.5 Sonnet is a comparison baseline in the paper
- [[auctus-systems-and-ops]] — deployed research agents in this capability space
