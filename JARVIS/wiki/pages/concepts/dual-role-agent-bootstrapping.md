---
title: Dual-Role Agent Bootstrapping
type: concept
created: 2026-08-03
last_updated: 2026-08-03
sources: [2026-08-03-role-agent-bootstrapping-llm-agents-via-dual-role-evolution]
tags: [agentic-training, self-play, reinforcement-learning, bootstrapping, process-rewards]
status: stub
---

# Dual-Role Agent Bootstrapping

A training paradigm where a single LLM simultaneously plays the role of both the agent and the environment, enabling bootstrapped co-evolution without requiring a separate world model. Founding source: Role-Agent (arXiv:2606.10917).

## Mechanism

**World-In-Agent (WIA)**: The LLM acts as the agent, predicts future states after each action, and uses alignment between predicted and actual states as a process reward — the model's own world-model quality becomes the training signal. Encourages environment-aware reasoning rather than reactive next-token prediction.

**Agent-In-World (AIW)**: The LLM analyzes failure modes from failed trajectories and retrieves past tasks with similar failure patterns, dynamically reshaping the training data distribution toward targeted practice. An online curriculum driven by the agent's own failure history.

## Result

Average gain of over 4% over strong baselines across multiple benchmarks (abstract only — quantitative breakdown not in clip).

## Positioning relative to sibling techniques

| Technique | Mechanism | Source |
|---|---|---|
| Dual-role bootstrapping (this) | Single LLM as agent + environment; process reward from state-prediction alignment | Role-Agent (arXiv:2606.10917) |
| Lite virtual world | Separate simulated world for stable RL; avoids real-world retrieval dependency | LiteResearcher ([[agentic-rl-training]]) |
| Trace-grounded revision | Revise a skill artifact from execution traces (iterative, not training-time) | SkillRevise ([[llm-agent-skill-revision]]) |

## Relevance to JARVIS / Auctus

WIA's process-reward mechanism is a self-supervised training signal that avoids human annotation and doesn't require a separate environment. AIW is the training-time analog of SkillRevise — but at the level of training data selection, not skill-artifact editing. Together they define a minimally-resourced self-improvement loop. For JARVIS agent builds and Auctus client deployments, this is a design pattern worth tracking as it matures past abstract-only status.

## Related

- [[agentic-rl-training]] — sibling technique (lite virtual world approach)
- [[llm-agent-skill-revision]] — sibling technique (trace-grounded per-skill revision)
- [[jarvis]] — entity; JARVIS agent training design input
- [[auctus-systems-and-ops]] — entity; shapes capability ceiling of agents in client builds
