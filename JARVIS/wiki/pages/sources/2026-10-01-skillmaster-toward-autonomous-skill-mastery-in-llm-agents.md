---
title: "SkillMaster: Toward Autonomous Skill Mastery in LLM Agents"
type: source
created: 2026-10-01
last_updated: 2026-10-01
sources: []
raw: raw/web/2026-10-01-skillmaster-toward-autonomous-skill-mastery-in-llm-agents.md
source_id: 2026-10-01-skillmaster-toward-autonomous-skill-mastery-in-llm-agents
author: unknown
published: unknown
url: https://arxiv.org/abs/2605.08693
tags: [llm-agents, skill-management, rl-training, grpo, autonomous-learning]
status: stub
---

# SkillMaster: Toward Autonomous Skill Mastery in LLM Agents

arXiv:2605.08693v3 (cs.AI). Training framework for autonomous skill mastery in LLM agents. Abstract only. Paper #152 in JARVIS multi-agent cluster. Auctus delivery surface #78.

## Summary

SkillMaster is a training framework that teaches LLM agents to autonomously create new skills, refine existing skills, and select accumulated skills during task solving — moving agents from passive skill *users* to active skill *managers*. Prior frameworks treat skills as external resources governed by teachers, hand-designed rules, or auxiliary modules. SkillMaster internalizes skill management through training.

Three key design choices:

1. **Trajectory-informed skill review**: agents are trained to propose, update, or retain skills based on evidence from completed episodes — self-correcting without an external teacher.
2. **Counterfactual utility evaluation**: each candidate skill edit is evaluated on related probe tasks, providing a direct learning signal for skill-editing decisions.
3. **DualAdv-GRPO**: a modified GRPO that separately estimates advantages for (a) task-solving actions and (b) skill-editing decisions — stabilizing joint training across two coupled objectives.

**Results**: ALFWorld +8.8% and WebShop +9.3% success rate over SOTA baselines, best among all compared methods.

Post-training analysis shows SkillMaster agents identify skill failures, refine procedural knowledge from trajectory evidence, and transfer improvements to future tasks with limited skill-bank edits — a smaller but higher-quality skill repertoire rather than unconstrained accumulation.

## Key claims

- **load-bearing**: "SkillMaster moves LLM agents beyond mere skill use toward self-improving agents capable of developing, adapting, and applying their own skill repertoires."
- Trajectory evidence is sufficient to train skill-editing decisions without external teachers or hand-designed rules.
- Counterfactual utility on probe tasks is the direct, grounded learning signal — not overall task success as a proxy.
- DualAdv-GRPO joint advantage separation is necessary for stable training across the coupled task-solving and skill-editing objectives.
- +8.8% ALFWorld / +9.3% WebShop vs. SOTA; best among all compared methods.

## JARVIS relevance

JARVIS `.claude/skills/` files are cold-start skill artifacts authored manually and revised by humans. SkillMaster is the training-time design pattern for internalizing that lifecycle: a JARVIS-class agent trained with SkillMaster would propose skill revisions after each failed episode from trajectory evidence alone.

Pairs with [[frozen-llm-skill-routing]] (route among skills at inference time) and [[llm-agent-skill-revision]] (revise skill artifacts post-hoc from execution traces). SkillMaster is the upstream training layer: train the agent to do autonomously what SkillRevise does post-hoc.

## Connections

- [[auctus-systems-and-ops]] — entity; Auctus multi-agent builds carry skill libraries; SkillMaster training paradigm is design input for any persistent-skill-bank agent deployment
- [[jarvis]] — entity; `.claude/skills/` files are the artifact class; SkillMaster framing applies to the agent-training lifecycle
- [[agentic-rl-training]] — 10th axis (autonomous skill mastery via DualAdv-GRPO)
- [[llm-agent-skill-revision]] — complementary: SkillRevise revises skill artifacts post-hoc from execution traces; SkillMaster trains agents to do this intrinsically during task solving
- [[frozen-llm-skill-routing]] — complementary: Gavel routes among skills at inference time; SkillMaster creates and refines the skills being routed
- [[autonomous-skill-mastery]] — concept hub for this training paradigm
