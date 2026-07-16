---
title: "Discovering Ordinary Differential Equations with LLM-Based Qualitative and Quantitative Evaluation (DoLQ)"
type: source
created: 2026-07-16
last_updated: 2026-07-16
sources: []
raw: raw/web/2026-07-16-discovering-ordinary-differential-equations-with-llm-based-q.md
source_id: 2026-07-16-discovering-ordinary-differential-equations-with-llm-based-q
author: unknown (Bon-yun Jung et al., inferred from GitHub handle Bon99yun)
published: 2025-05 (arXiv ID 2605.07323 implies May 2025 submission)
url: https://arxiv.org/abs/2605.07323
tags: [ai-research, symbolic-regression, multi-agent, scientific-ml, agentic-evaluation]
status: draft
---

# Discovering Ordinary Differential Equations with LLM-Based Qualitative and Quantitative Evaluation (DoLQ)

Paper #45 in the JARVIS multi-agent cluster. arXiv:2605.07323v2 (cs.AI). Auto-clipped from arXiv cs.AI feed 2026-07-16. Abstract only — full paper not clipped. Code: https://github.com/Bon99yun/DoLQ.

## Summary

DoLQ addresses a fundamental challenge in scientific machine learning: recovering governing differential equations from observational data. Existing symbolic regression approaches rely primarily on quantitative fitness metrics and ignore domain knowledge and physical plausibility constraints. DoLQ's core insight is that an LLM acting as a Scientist Agent can provide both qualitative (physical plausibility, domain-knowledge consistency) and quantitative (numerical accuracy) evaluation and synthesize them to guide search.

**Three-agent architecture:**
1. **Sampler Agent** — proposes candidate dynamic system equations from the search space
2. **Parameter Optimizer** — refines parameter values in candidate equations to maximize quantitative fit accuracy
3. **Scientist Agent** (LLM) — evaluates candidates on both qualitative (domain knowledge, physical plausibility) and quantitative axes; synthesizes results to iteratively steer the Sampler's next proposal

Experiments on multi-dimensional ODE benchmarks demonstrate superior performance over existing symbolic regression methods on both success rate and symbolic-term accuracy.

## Key claims

- **load-bearing**: Real-world differential equation modeling requires domain knowledge (physical plausibility) that quantitative-only symbolic regression cannot incorporate — LLM-based qualitative evaluation fills this gap.
- "DoLQ achieves superior performance compared to existing methods, not only attaining higher success rates but also more accurately recovering the correct symbolic terms of ground truth equations." (Abstract — no numeric benchmarks clipped; treat as directional until full paper reviewed.)
- The Scientist Agent's synthesis of qualitative and quantitative evaluation is the novel mechanism — not a new model class or new architecture type.
- Multi-agent decomposition (propose → optimize → LLM-evaluate → loop) improves over quantitative-only symbolic regression methods.

## Design pattern relevance (JARVIS cluster)

The DoLQ architecture instantiates a multi-agent proposer+optimizer+LLM-evaluator loop where the LLM contributes *qualitative judgment* (domain knowledge, physical plausibility) that purely numerical methods cannot provide. This is an instance of the LLM-as-domain-expert evaluation pattern — combining qualitative domain-knowledge criteria with quantitative metrics into a unified iterative evaluation loop.

This maps to [[agentic-evaluation]]'s methodology space: specifically, combining a qualitative domain-expert judgment layer with quantitative output scoring, structurally related to JADE's evidence-dependency gating (output gated by premise validity) but oriented toward scientific-domain plausibility constraints rather than logical evidence chains. The pattern is also relevant to any Auctus multi-agent QA chain where a domain-expert evaluation layer gates proposal quality alongside a numerical fitness score.

## Connections

- [[jarvis]] — paper #45 in the JARVIS multi-agent cluster; LLM-as-Scientist hybrid evaluation pattern
- [[auctus-systems-and-ops]] — multi-agent proposer+optimizer+LLM-evaluator design pattern applicable to Auctus quality-gating pipelines
- [[agentic-evaluation]] — extends the evaluation methodology space with LLM-as-domain-expert qualitative+quantitative hybrid evaluation from scientific ML
