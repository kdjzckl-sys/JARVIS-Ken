---
title: "ProjAgent: Procedural Similarity Retrieval for Repository-Level Code Generation"
type: source
created: 2026-07-10
last_updated: 2026-07-10
sources: []
tags: [ai-coding-agents, repository-level-code-generation, retrieval, static-analysis, arxiv]
status: draft
raw: raw/web/2026-07-10-projagent-procedural-similarity-retrieval-for-repository-lev.md
source_id: 2026-07-10-projagent-procedural-similarity-retrieval-for-repository-lev
author: unknown
published: 2026-07-10
url: https://arxiv.org/abs/2607.08691
---

# ProjAgent: Procedural Similarity Retrieval for Repository-Level Code Generation

arXiv preprint (cs.AI, arXiv:2607.08691v1). Auto-clipped 2026-07-10. Abstract only — full paper not clipped; treat findings as preliminary.

Repository-level code generation requires implementing target functions while accounting for complex cross-file dependencies and project-specific conventions. Existing retrieval methods rely on lexical, structural, or semantic similarity — all of which miss functions that implement the same procedural logic under different identifiers or in a different application domain. ProjAgent introduces procedural similarity as an explicit retrieval signal: decompose the target function into intermediate reasoning steps, then use an agentic workflow to retrieve repository functions that exhibit similar procedural behavior at each step. The retrieved procedural context is integrated with conventional semantic retrieval to construct a richer repository context for generation. A conservative static-analysis feedback loop then iteratively repairs generated code using compiler and static-analysis feedback. On REPOCOD, ProjAgent achieves 41.14% Pass@1, outperforming existing retrieval-based baselines.

## Key claims

- **load-bearing**: "procedural similarity is an effective and previously unexplored retrieval dimension for repository-level code generation" — 41.14% Pass@1 on REPOCOD outperforms existing retrieval-based baselines. Abstract only — quantitative gap over prior best not in clipping.
- Intermediate reasoning-step decomposition of the target function enables fine-grained procedural retrieval; combining procedural + semantic context produces a richer repository context than semantic retrieval alone.
- Conservative static-analysis feedback loop (compiler + static-analysis feedback) iteratively repairs generated code — the "conservative" framing signals the loop avoids destructive over-correction.

Abstract only — no ablation results, no baseline breakdown visible in clipping.

## Connections

- [[jarvis]] — JARVIS uses Claude Code for coding tasks; procedural similarity retrieval and static-analysis feedback loops are directly applicable techniques for improving coding agent context assembly in the JARVIS build stack; paper #38 in the JARVIS multi-agent cluster
- [[auctus-systems-and-ops]] — Auctus coding agents (Stark/Ultron) build repository-scale client deliverables; procedural context assembly + static-analysis repair are design inputs for Auctus coding-agent pipeline quality
- [[repository-level-code-generation]] — concept hub for this domain
