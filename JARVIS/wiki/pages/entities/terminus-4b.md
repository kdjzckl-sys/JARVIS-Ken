---
title: Terminus-4B
type: entity
created: 2026-10-27
last_updated: 2026-10-27
sources: [2026-10-27-terminus-4b-can-a-smaller-model-replace-frontier-llms-at-age]
tags: [small-language-model, agentic-rl-training, terminal-execution, coding-agents]
status: stub
---

# Terminus-4B

Post-trained Qwen3-4B model for agentic terminal execution subagents. Trained via SFT followed by RL with rubric-based LLM-as-judge reward, specifically targeting the narrow task class of terminal execution (running builds, tests, shell commands) inside a coding agent pipeline.

Key result: matches or exceeds Claude Sonnet / Opus / GPT-5.3-Codex on terminal execution while reducing main agent token usage by up to ~30% vs. no-subagent baseline, with zero performance impact on SWE-Bench Pro and internal SWE-Bench C#.

## Connections

- [[auctus-systems-and-ops]] — reference model for SLM-as-subagent design pattern in Auctus coding agent deliverables
- [[jarvis]] — empirical grounding for the JARVIS routing law routing terminal execution to smaller, specialized models
- [[swe-bench]] — evaluated on SWE-Bench Pro and internal SWE-Bench C#
- [[agentic-rl-training]] — 18th axis: SFT+RL paradigm for specialized subagent post-training
- [[subagent-context-isolation]] — architectural pattern this model is designed for
