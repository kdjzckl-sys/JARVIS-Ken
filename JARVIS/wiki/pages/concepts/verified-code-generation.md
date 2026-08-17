---
title: Verified Code Generation
type: concept
created: 2026-08-14
last_updated: 2026-08-14
sources: [2026-08-14-vero-can-ai-agents-build-formally-verified-software-reposito]
tags: [formal-verification, code-generation, lean4, benchmarking, ai-coding-agents]
status: stub
---

# Verified Code Generation

Producing both a code implementation and a machine-checked formal proof of its specification, simultaneously, in a single agentic pass. Stronger correctness guarantee than unverified code generation: the proof is mechanically verified by a proof assistant (Lean 4, Dafny, Verus, Coq), not just tested or reviewed. An agent that generates verified code must satisfy the proof assistant — passing tests is a necessary but not sufficient condition.

## Vero benchmark (arXiv:2608.13522)

Founding source for this concept. Vero is the first benchmark to evaluate verified code generation at the repository level — 43 multi-module instances spanning Python, Dafny, Verus, and Coq, compiled into Lean 4, covering domains from cryptographic protocols to distributed systems. Each instance has predetermined API interfaces, manually curated formal specifications, and reference implementations.

**load-bearing**: the strongest frontier coding agent fully solves only 27 of 43 instances and closes no specifications on the hardest repositories. Repository-scale verified code generation is an open frontier capability gap as of 2026-08-14.

Distinction from function-level verified synthesis: Vero requires coherent implementation and proof choices across multi-module codebases with fixed API interfaces — not just individual functions in isolation. Prior benchmarks either isolated individual functions or evaluated proof generation with provided implementations (not joint synthesis).

# TODO: source needed
Full paper (arXiv:2608.13522) — abstract only ingested; model-specific results, ablations, per-domain breakdowns, and the audit mechanism's formal claims need full-text read.

## Connections

- [[jarvis]] — JARVIS coding agents (Stark, Ultron) operate against existing repositories; verified code generation is the hardest extension of that capability
- [[auctus-systems-and-ops]] — frontier capability ceiling relevant to any Auctus client build with machine-verification requirements
- [[repository-level-code-generation]] — parent concept; verified code generation is the harder problem: same multi-module repository scope, additionally requiring a machine-checked proof
- [[containment-verification]] — adjacent: formal verification of agentic frameworks; this concept is agents formally verifying code they generate (not frameworks verifying agents)
- [[2026-08-14-vero-can-ai-agents-build-formally-verified-software-reposito]] — founding source
