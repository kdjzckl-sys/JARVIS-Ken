---
title: "A Multi-Agent System for Motor Design Optimization via an FEA-AI Hybrid Approach"
type: source
created: 2026-08-04
last_updated: 2026-08-04
sources: []
tags: [multi-agent, fea, ai-surrogate, uncertainty-quantification, motor-design, optimization]
status: draft
raw: raw/web/2026-08-04-a-multi-agent-system-for-motor-design-optimization-via-an-fe.md
source_id: 2026-08-04-a-multi-agent-system-for-motor-design-optimization-via-an-fe
author: unknown
published: 2026-06
url: https://arxiv.org/abs/2606.09037
---

# A Multi-Agent System for Motor Design Optimization via an FEA-AI Hybrid Approach

arXiv:2606.09037v2 (cs.AI, 2026-08-04). Abstract only — full paper not clipped. Auto-clipped from arXiv cs.AI feed. URL: https://arxiv.org/abs/2606.09037.

## Summary

Four-agent LLM-based framework for interior permanent magnet synchronous motor (IPMSM) design optimization. Three failure modes in conventional simulation-driven workflows motivate the design: expertise-dependent problem setup, prohibitive FEA computational cost, and unreliability of AI surrogates in unexplored design regions. Each failure mode gets its own agent. The Optimization agent's uncertainty-aware FEA-AI hybrid is the primary contribution: AI surrogate as the primary (cheap) evaluator, FEA (expensive oracle) invoked selectively where surrogate predictive uncertainty exceeds an adaptive threshold maintained by a Controller agent. The domain is motor engineering but the architecture is domain-general.

## Key claims

- **Design agent**: RAG raises answer accuracy on motor design problems from below 50% to 67–80%. (One source only; baseline is domain-specific.)
- **Training agent**: reasoning over solver failure history repairs improperly defined design spaces, raising geometry sampling success from 28% to 84%.
- **load-bearing**: Under the same FEA (oracle) budget, the hybrid model achieves up to 44% lower iron loss (single-objective) and 22.5% higher hypervolume (multi-objective) than conventional FEA-only search.
- **load-bearing**: Under the same total evaluation budget, the hybrid reduces computation time by 52–55% while retaining 90–92% of FEA-only hypervolume — the core cost-quality tradeoff result.
- AI-only search (no oracle): converges to false optima; half of its Pareto designs are infeasible. Surrogates alone are unreliable in unexplored design regions.
- **Controller agent**: adaptive uncertainty threshold updates each round, achieving 5.8% lower single-objective iron loss than a fixed threshold — the dynamic calibration gain from an agent managing the oracle invocation policy.

## Quotes worth preserving

> "the AI surrogate is the primary evaluator, and FEA is selectively invoked where predictive uncertainty is high"

> "AI-only search converges to false optima, leaving half its Pareto designs infeasible"

> "a controller agent adaptively updates the uncertainty threshold that triggers FEA each round, eliminating manual tuning"

## Connections

- [[jarvis]] — paper #55 in the JARVIS multi-agent cluster; the uncertainty-aware surrogate + selective oracle pattern is a cost-control design axis for any JARVIS dispatch pairing fast LLM evaluation with an expensive external tool
- [[auctus-systems-and-ops]] — the surrogate + selective oracle pattern applies to Auctus client builds pairing AI with expensive external resources (rate-limited APIs, human review steps, verified computation, regulatory compliance checks); the Controller agent (adaptive threshold) is a novel controller pattern for Auctus multi-agent delivery design
- [[uncertainty-aware-hybrid-evaluation]] — the concept this paper founds
