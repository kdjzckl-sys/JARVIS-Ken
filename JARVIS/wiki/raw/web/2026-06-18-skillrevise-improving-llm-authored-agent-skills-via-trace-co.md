---
title: "SkillRevise: Improving LLM-Authored Agent Skills via Trace-Conditioned Skill Revision"
source: "https://arxiv.org/abs/2606.01139"
author:
published:
created: 2026-06-18
description:
tags:
  - "clippings"
  - "auto-feed"
---

## SkillRevise: Improving LLM-Authored Agent Skills via Trace-Conditioned Skill Revision

_Auto-clipped from arXiv cs.AI (ai-research). Source: https://arxiv.org/abs/2606.01139_

arXiv:2606.01139v3 Announce Type: replace 
Abstract: Agent skills are procedural artifacts that enable LLM agents to execute workflows, verify constraints, and recover from failures. Existing self-evolving methods refine skills using accumulated trajectories. However, they struggle in cold-start settings, where only an initial, imperfect skill is available. Consequently, skill construction defaults to expert authoring or one-shot LLM generation. Expert-authored skills are costly and may not align with how LLM agents actually execute tasks, while one-shot generated skills can be syntactically well formed yet behaviorally weak. To bridge this gap, we propose SkillRevise, an execution-grounded framework designed to iteratively refine these initial skills. SkillRevise diagnoses skill defects from execution evidence, retrieves relevant repair principles from a general memory, and applies execution-anchored edits. By re-executing candidates, it retains the first verifier-passing skill within the revision budget and falls back to empirical utility only when no candidate succeeds. Evaluated across three benchmarks and five LLMs, SkillRevise substantially outperforms one-shot baselines, improving the base agent's success rate on SkillsBench from 36.05% to 61.63%. Furthermore, the revised skills transfer across both executors and task environments, suggesting that SkillRevise captures reusable procedural knowledge beyond any single executor.
