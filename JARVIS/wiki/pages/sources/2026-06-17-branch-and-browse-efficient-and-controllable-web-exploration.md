---
title: "Branch-and-Browse: Efficient and Controllable Web Exploration with Tree-Structured Reasoning and Action Memory"
type: source
created: 2026-06-17
last_updated: 2026-06-17
tags: [ai-agents, web-agent, llm, jarvis, arxiv]
status: draft
raw: raw/web/2026-06-17-branch-and-browse-efficient-and-controllable-web-exploration.md
source_id: 2026-06-17-branch-and-browse-efficient-and-controllable-web-exploration
author: unknown
published: 2025-10
url: https://arxiv.org/abs/2510.19838
---

# Branch-and-Browse: Efficient and Controllable Web Exploration with Tree-Structured Reasoning and Action Memory

arXiv cs.AI preprint, 2510.19838v2. Abstract only — full paper not clipped. Presents a web agent framework that unifies tree-structured reasoning, contextual memory, and execution efficiency for goal-oriented LLM-powered web tasks (information retrieval, report generation, online transactions).

## Key claims

- **load-bearing**: Branch-and-Browse achieves **35.8% task success rate on WebArena** and reduces execution time by up to **40.4% relative to state-of-the-art** methods.
- Framework addresses two failure modes in prior web agents: (1) linear methods fail at multi-step reasoning and cannot backtrack; (2) coarser search strategies are computationally costly and imprecise.
- Three core mechanisms: (i) explicit subtask management with tree-structured exploration for multi-branch controllable reasoning; (ii) web state replay with background reasoning for efficient bootstrapping; (iii) page action memory for sharing explored actions within and across sessions.

Abstract only — no implementation details available in this clipping. Treat benchmarks as preliminary until the full paper is read. One source only.

## Connections

- [[jarvis]] — tree-structured exploration + page action memory directly applicable to JARVIS web agent dispatch; background reasoning with web state replay parallels the episodic memory architecture in [[2026-06-16-e-mem-multi-agent-based-episodic-context-reconstruction-for]]
- [[llm-web-agents]] — concept hub for LLM-powered autonomous web agent frameworks; this source is the founding paper for that stub
- [[runtime-agent-adaptation]] — sister axis: Branch-and-Browse's per-run subtask management is a form of mid-run exploration adaptation; complements ToolSelf's runtime reconfiguration approach ([[2026-06-16-toolself-unifying-task-execution-and-self-reconfiguration-vi]])
