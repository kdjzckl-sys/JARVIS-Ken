---
title: Repository-Level Code Generation
type: concept
created: 2026-07-10
last_updated: 2026-07-10
sources: [2026-07-10-projagent-procedural-similarity-retrieval-for-repository-lev]
tags: [ai-coding-agents, retrieval, repository, code-generation]
status: stub
---

# Repository-Level Code Generation

Code generation at the repository scale: implementing target functions while correctly accounting for cross-file dependencies, existing utilities, and project-specific conventions. Harder than isolated snippet generation because the model must navigate and reuse a large existing codebase rather than write from scratch.

## ProjAgent: procedural similarity as a new retrieval dimension (arXiv:2607.08691)

Founding source for this concept page. Prior retrieval approaches use lexical, structural, or semantic similarity to identify relevant repository context — all of which miss functions that implement the same procedure under different identifiers or in a different domain.

ProjAgent's contribution: decompose the target function into **intermediate reasoning steps**, then run an agentic workflow that retrieves repository functions exhibiting **procedurally similar behavior at each step**. Combined with conventional semantic retrieval, this richer context improves code generation.

**load-bearing**: 41.14% Pass@1 on REPOCOD, outperforming existing retrieval-based baselines. Abstract only — magnitude of improvement over prior best not reported in clipping; treat as preliminary.

**Conservative static-analysis feedback loop**: after initial generation, compiler and static-analysis feedback drives iterative repair — conservative framing means the loop avoids destructive over-correction.

## Relevance to JARVIS

JARVIS coding agents (Stark, Ultron, the Claude Code layer) all operate against existing repositories. Procedural similarity retrieval is a design pattern for improving context assembly when the relevant prior art in the codebase is procedurally analogous but lexically distant — exactly the situation when implementing a new feature that mirrors an existing pattern in a different module. Static-analysis feedback loops are a repair pattern applicable to any agent writing code in an existing repo.

# TODO: source needed
Full paper (arXiv:2607.08691) — abstract only ingested; quantitative results vs. baselines, ablations, REPOCOD dataset details need full-text read.

## Connections

- [[jarvis]] — primary deployment environment for coding agents this pattern applies to
- [[auctus-systems-and-ops]] — Stark/Ultron coding agents build repository-scale deliverables for clients
- [[2026-07-10-projagent-procedural-similarity-retrieval-for-repository-lev]] — founding source
