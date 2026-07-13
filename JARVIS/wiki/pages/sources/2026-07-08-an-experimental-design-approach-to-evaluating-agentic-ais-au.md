---
title: "An Experimental Design Approach to Evaluating Agentic AI's Autonomous Model Discovery"
type: source
created: 2026-07-08
last_updated: 2026-07-08
sources: []
tags: [ai-evaluation, agentic-evaluation, claude-code, reasoning-effort, stochastic-agents]
status: draft
raw: raw/web/2026-07-08-an-experimental-design-approach-to-evaluating-agentic-ais-au.md
source_id: 2026-07-08-an-experimental-design-approach-to-evaluating-agentic-ais-au
author: unknown
published: unknown
url: https://arxiv.org/abs/2607.06413
---

# An Experimental Design Approach to Evaluating Agentic AI's Autonomous Model Discovery

arXiv:2607.06413v1 — cs.AI cross-listing. Abstract only. Auto-clipped 2026-07-08.

## Summary

LLM coding agents increasingly perform open-ended data modeling and analysis autonomously. The problem is that these agents are **stochastic and adaptive** — a single benchmark run cannot adequately characterize their behavior. This paper proposes treating coding agents as **stochastic model-discovery operators**: functions that map (task-specific discovery data, optimization target) → fitted model. Under this framing, standard experimental design methods (factorial design, regression modeling, frequentist inference) can be applied to characterize the distribution of agent behavior across repeated runs — not just single-run point estimates.

The framework is demonstrated on Claude Code and Codex under controlled experimental factors, measuring multiple response variables per agent-task-metric combination. A utility-aligned canonical decomposition characterizes the dominant direction of the reasoning-effort effect and assesses whether it aligns with the performance-cost utility direction.

## Key claims

- **load-bearing**: LLM coding agents' autonomous model-discovery behavior "cannot be adequately characterized by a single benchmark run" — single-run evaluation is structurally insufficient for stochastic adaptive agents.
- The stochastic model-discovery operator framing formalizes what it means to evaluate a coding agent: it maps inputs (task data + optimization target) to outputs (fitted model) nondeterministically; the evaluation target is the operator's *distribution*, not a single realization.
- Experimental factors controlled: agent's reasoning effort, task, optimization metric, composition of training data.
- Response variables measured per agent-task-metric combination: output quality, dollar cost, wall-clock time, process complexity.
- Utility-aligned canonical decomposition: extracts the dominant direction of the reasoning-effort effect and tests whether that direction aligns with a user-declared performance-cost utility direction — i.e., whether higher reasoning effort actually delivers value proportional to cost.
- Demonstrated on Claude Code and Codex; testbed = networked word-forming games.

## Quotes

> "Large language model coding agents increasingly perform open-ended data modeling and analysis. These agents are stochastic and adaptive, and therefore their autonomous model discovery behavior cannot be adequately characterized by a single benchmark run."

## Connections

- [[jarvis]] — Claude Code is Kenneth's primary coding agent; this paper directly characterizes Claude Code's stochastic behavior under reasoning-effort variation, providing empirical backing for dispatch cost decisions
- [[auctus-systems-and-ops]] — any Auctus multi-agent coding deliverable deploying Claude Code or similar agents inherits this stochasticity; the experimental-design framework is the evaluation methodology for client-facing coding-agent builds
- [[agentic-evaluation]] — adds the eleventh dimension: experimental design for stochastic model-discovery evaluation (multi-run, multi-response, utility-aligned analysis)
