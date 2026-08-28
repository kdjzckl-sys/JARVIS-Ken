---
title: Repository-Level Code Generation
type: concept
created: 2026-07-10
last_updated: 2026-08-14
sources: [2026-07-10-projagent-procedural-similarity-retrieval-for-repository-lev, 2026-08-14-vero-can-ai-agents-build-formally-verified-software-reposito, 2026-08-28-swe-prime-fewer-trajectories-better-performance]
tags: [ai-coding-agents, retrieval, repository, code-generation, sft, swe-bench]
status: stub
last_updated: 2026-08-28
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

## Vero: repository-level verified code generation (arXiv:2608.13522)

Extends repository-level code generation to the harder setting of **joint implementation and proof synthesis** — the agent must produce both a working implementation and a machine-checked formal proof of its specification in a single pass. Vero is the first benchmark to evaluate this at the multi-module repository level.

43 multi-module Lean 4 instances sourced from real-world repositories (Python, Dafny, Verus, Coq); domains from cryptographic protocols to distributed systems; each instance has predetermined API interfaces, manually curated formal specifications, and reference implementations. Two evaluation modes: proof-only and code-and-proof.

**load-bearing**: the strongest frontier coding agent fully solves only 27 of 43 instances and closes no specifications on the hardest repositories. Abstract only — model-specific results and per-domain breakdowns not in clipping. Paper #78 in the JARVIS multi-agent cluster.

**Distinction from ProjAgent (paper #38)**: ProjAgent addresses the retrieval bottleneck in unverified code generation. Vero moves to the strictly harder domain: even with perfect context assembly, the agent must generate a machine-checked proof. Together they set the current capability envelope — retrieval-aware generation is necessary but not sufficient for verified synthesis.

# TODO: source needed
Full paper (arXiv:2607.08691) — abstract only ingested; quantitative results vs. baselines, ablations, REPOCOD dataset details need full-text read. Also: full paper (arXiv:2608.13522) for Vero — model-specific results, per-domain breakdowns, and audit mechanism details need full-text read.

## SWE-Prime: SFT training-data quality for SWE-Bench (arXiv:2608.27449)

Third source for this concept; orthogonal axis — SFT training data quality rather than retrieval or verification.

[[swe-bench]] (SWE-Bench Pro and SWE-Bench Verified) is the primary evaluation surface for repository-level coding agent research. SWE-Prime's finding that a 10% quality-filtered trajectory subset outperforms the full resolved dataset (+12.2% Pro / +24.2% Verified) establishes a new lever: **training data quality filtering is a higher-leverage investment than dataset size** for SWE-Bench performance. This is complementary to ProjAgent's retrieval-side improvement and Vero's verification-side extension — together they bound the current capability envelope:

1. **Retrieval side** (ProjAgent): better context assembly improves generation quality
2. **Verification side** (Vero): even with good context, joint implementation+proof synthesis is hard (27/43 instances solved)
3. **Training-data side** (SWE-Prime): better SFT supervision via segment-level filtering raises the SWE-Bench ceiling

Abstract only — base model, architecture, per-segment ablations not reported in clipping.

## Connections

- [[jarvis]] — primary deployment environment for coding agents this pattern applies to
- [[auctus-systems-and-ops]] — Stark/Ultron coding agents build repository-scale deliverables for clients; SWE-Prime informs fine-tuning practice (Auctus delivery surface #31)
- [[swe-bench]] — the canonical evaluation surface for this concept; new entity stub spun from 2026-08-28 ingest
- [[anchored-supervised-fine-tuning]] — parent concept for the data-minimal SFT direction; SWE-Prime is a second data point
- [[verified-code-generation]] — child concept; Vero extends this page's scope from unverified to verified code generation
- [[2026-07-10-projagent-procedural-similarity-retrieval-for-repository-lev]] — founding source
- [[2026-08-14-vero-can-ai-agents-build-formally-verified-software-reposito]] — second source; first benchmark for repository-level verified code generation
- [[2026-08-28-swe-prime-fewer-trajectories-better-performance]] — third source; SFT training-data quality lever for SWE-Bench
