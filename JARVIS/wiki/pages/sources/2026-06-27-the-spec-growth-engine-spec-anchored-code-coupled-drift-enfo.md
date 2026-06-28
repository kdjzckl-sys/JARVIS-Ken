---
title: "The Spec Growth Engine: Spec-Anchored, Code-Coupled, Drift-Enforced Architecture for AI-Assisted Software Development"
type: source
created: 2026-06-27
last_updated: 2026-06-27
sources: []
tags: [ai-coding-agents, software-engineering, spec-driven-development, jarvis, auctus]
status: draft
raw: raw/web/2026-06-27-the-spec-growth-engine-spec-anchored-code-coupled-drift-enfo.md
source_id: 2026-06-27-the-spec-growth-engine-spec-anchored-code-coupled-drift-enfo
author: unknown
published: 2026-06-27
url: https://arxiv.org/abs/2606.27045
---

# The Spec Growth Engine

arXiv preprint (cs.AI), v1. Abstract only — full paper not clipped. Source: arXiv:2606.27045.

Proposes the Spec Growth Engine — a lightweight framework addressing two structural failure modes in AI coding agents: (1) context explosion (agent must reason over an entire repo; output quality degrades as context fills); and (2) silent spec-code drift (code evolves, specification does not; divergence becomes invisible until costly to repair). The framework synthesizes well-established SE principles (Parnas information hiding, C4, ADRs, Walking Skeleton, Reflexion Models, Fitness Functions) into a lean, code-coupled, machine-enforced architecture without the overhead of RUP or MDA.

## Key claims

- **Context explosion** — AI coding agents reason over the whole repository at once; context-window saturation degrades output quality; existing spec-driven approaches don't fully solve this. (abstract only — preliminary)
- **Silent spec-code drift** — "code evolves, the specification does not, and the divergence becomes invisible until it is costly to repair." **load-bearing** (abstract only — preliminary)
- The **drift gate** is the operational fix: spec-code divergence is a blocking merge condition rather than a deferred documentation task. Same enforcement posture as a CI/CD red-build gate — hard blocker, not a soft advisory.
- The **Spine context assembler** scopes agent context to an ownership path, directly addressing context explosion without requiring the agent to reason over the full repository.
- The **vertical-slice growth protocol** enforces hardest-first ordering — prevents low-risk scaffolding from accumulating while hard constraints remain unresolved.
- Framework is a composition, not new theory: Parnas information hiding + C4 + ADRs + Walking Skeleton + Reflexion Models + Fitness Functions, machine-enforced together.

## Relevance to Kenneth's stack

Context explosion maps directly to Claude Code use on JARVIS and Auctus client builds — large repos degrade agent output. The drift gate is a natural complement to [[agent-config-governance]] (Rel(AI)Build, arXiv:2606.26924): Rel(AI)Build governs config supply chain and permission boundaries; Spec Growth Engine governs spec-code coupling and context scope. Together they form a two-surface governance picture for AI-assisted software development.

For Auctus client deliverables: any multi-agent build that ships a specification alongside code accumulates spec-code drift as the engagement evolves. A drift gate added as a merge-blocking CI check costs near-zero to instrument. Extends the Auctus delivery checklist (which already tracks AgentLeak / channel leakage, privacy-preserving RAG / retrieval-time PII, ShareLock / tool poisoning, Rel(AI)Build / config supply chain, Chai / cryptographic misuse) by a sixth surface: spec-code coupling governance.

## Connections

- [[jarvis]] — Kenneth builds JARVIS with Claude Code (AI coding agent); both failure modes (context explosion, spec-code drift) apply directly to the development workflow
- [[auctus-systems-and-ops]] — Auctus multi-agent client builds ship code against specifications; drift gate is an addable CI check that completes the delivery checklist
- [[spec-code-drift]] — concept stub created this ingest; the second and more insidious failure mode this paper addresses
- [[agent-config-governance]] — sibling concept from arXiv:2606.26924; Rel(AI)Build governs config supply chain where Spec Growth Engine governs spec-code coupling
