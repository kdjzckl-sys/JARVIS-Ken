---
title: "LLM-based Agentic Reasoning Frameworks: A Survey from Methods to Scenarios"
type: source
created: 2026-10-02
last_updated: 2026-10-02
sources: []
tags: [ai-research, multi-agent, agentic-frameworks, survey, reasoning]
status: stub
raw: raw/web/2026-10-02-llm-based-agentic-reasoning-frameworks-a-survey-from-methods.md
source_id: 2026-10-02-llm-based-agentic-reasoning-frameworks-a-survey-from-methods
author: unknown
published: unknown
url: https://arxiv.org/abs/2508.17692
---

# LLM-based Agentic Reasoning Frameworks: A Survey from Methods to Scenarios

arXiv:2508.17692v2 (cs.AI). Survey paper. Abstract only. Paper #156 in JARVIS multi-agent cluster. Auctus delivery surface #82.

## Summary

Introduces a unified formal language to systematically categorize LLM-based agentic reasoning frameworks at three compositional levels: single-agent, tool-based, and multi-agent methods. Reviews key application scenarios across scientific discovery, healthcare, software engineering, society, economics, and general-purpose tasks. Compares distinct features and evaluation strategies of each category.

## Key Claims

- **load-bearing**: A unified formal language can categorize agentic reasoning frameworks into three compositional levels — single-agent, tool-based, and multi-agent — capturing the full design space of current LLM agent architectures.
- The three-level taxonomy maps onto distinct application domains: scientific discovery (open-ended reasoning), healthcare (decision support), software engineering (code generation / verification), and general-purpose tasks.
- Each category has distinct evaluation strategies — a point directly relevant to [[eval-safety-gap]] since evaluation criteria appropriate for single-agent reasoning differ from those appropriate for multi-agent coordination.

## Quotes

> "This survey introduces a unified formal language to systematically categorize these frameworks at three compositional levels: single-agent, tool-based, and multi-agent methods." (abstract)

> "...reviewing the fast-paced development of complex agentic systems in the real world." (abstract)

## Connections

[[auctus-systems-and-ops]] — Auctus builds and delivers multi-agent AI systems; the three-level taxonomy (single-agent / tool-based / multi-agent) maps directly onto the architecture choices Auctus makes per client engagement.

[[jarvis]] — JARVIS fleet is itself a multi-agent reasoning system operating at all three compositional levels; the taxonomy provides a classification framework for the fleet's own architecture decisions.

[[llm-agentic-reasoning-taxonomy]] — founding source for this concept.

[[agentic-evaluation]] — the survey's evaluation-strategies comparison across categories is relevant to how [[agentic-evaluation]] is structured; tool-based and multi-agent categories require distinct evaluation criteria vs. single-agent baselines.

[[multi-agent-debate]] — one multi-agent reasoning pattern covered in the survey's multi-agent category.

[[graph-engineering]] — graph-structured multi-agent coordination is a framework category within the survey's scope.

[[healthcare-front-office]] — healthcare is an explicitly named application scenario in this survey.
