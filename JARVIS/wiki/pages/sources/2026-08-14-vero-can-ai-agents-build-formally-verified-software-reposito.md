---
title: "Vero: Can AI Agents Build Formally Verified Software Repositories?"
type: source
created: 2026-08-14
last_updated: 2026-08-14
sources: []
raw: raw/web/2026-08-14-vero-can-ai-agents-build-formally-verified-software-reposito.md
source_id: 2026-08-14-vero-can-ai-agents-build-formally-verified-software-reposito
author: unknown
published: unknown
url: https://arxiv.org/abs/2608.13522
tags: [formal-verification, code-generation, agentic-evaluation, benchmarking, lean4]
status: stub
---

# Vero: Can AI Agents Build Formally Verified Software Repositories?

arXiv:2608.13522v1 (cs.AI), auto-clipped from arXiv 2026-08-14. Abstract only. URL: https://arxiv.org/abs/2608.13522.

Vero is the first benchmark to evaluate joint implementation and proof synthesis at the repository level. Prior benchmarks either focused on individual functions or evaluated proof generation with provided implementations — leaving open whether agents can make coherent implementation and proof choices across real multi-module codebases. Vero closes this gap with 43 multi-module instances sourced from real-world repositories spanning Python, Dafny, Verus, and Coq, covering domains from cryptographic protocols to distributed systems. Each instance is a multi-module Lean 4 repository with predetermined API interfaces, manually curated formal specifications, and reference implementations. The benchmark supports both proof-only and code-and-proof evaluation modes. An audit mechanism allows agents to formally prove spec unsatisfiability or reference code incorrectness, surfacing latent errors during curation. Benchmark, curation pipeline, and evaluation harness released at https://github.com/sunblaze-ucb/vero.

## Key claims

- **load-bearing**: "The strongest agent fully solves only 27 of 43 instances and closes no specifications on the hardest repositories." — Current frontier coding agents cannot achieve repository-scale joint implementation and proof synthesis; the benchmark establishes a concrete capability ceiling with a named number on the strongest available system.
- Vero is the first repository-level benchmark for verified code generation; all prior work was either function-level or proof-only (implementation provided).
- 43 instances span cryptographic protocols to distributed systems — diverse enough that task-specific overfitting is unlikely to produce misleadingly high scores.
- The audit mechanism (agents can prove spec unsatisfiability or reference code incorrectness) is a reliability innovation: it formally surfaces and corrects latent curation errors rather than treating them as noise.
- Two evaluation modes — proof-only and code-and-proof — allow the benchmark to measure both proof generation capability and full joint synthesis.

## Connections

- [[jarvis]] — JARVIS multi-agent cluster; Stark/Ultron write code in existing repositories; verified code generation is the hardest-known extension of this capability
- [[auctus-systems-and-ops]] — Auctus coding deliverables; same frontier capability ceiling applies to any client build requiring machine-verified correctness
- [[agentic-evaluation]] — D27 in the evaluation hierarchy: repository-scale verified software synthesis as a new capability ceiling dimension
- [[repository-level-code-generation]] — second source; Vero extends from unverified code generation (ProjAgent) to the harder joint implementation + proof synthesis problem
- [[verified-code-generation]] — founding source for this new concept stub
- [[containment-verification]] — adjacent: formal verification of agentic frameworks; Vero is about agents generating formal correctness proofs for code they write
