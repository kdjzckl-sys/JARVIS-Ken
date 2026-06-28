---
title: Spec-code drift
type: concept
created: 2026-06-27
last_updated: 2026-06-27
sources: [2026-06-27-the-spec-growth-engine-spec-anchored-code-coupled-drift-enfo]
tags: [software-engineering, ai-coding-agents, spec-driven-development]
status: stub
---

# Spec-code drift

The divergence between a software specification and the codebase that was originally built against it. When code evolves faster than the spec — common under AI-assisted development where implementation velocity is high — the drift becomes "silent": invisible until it is costly to repair.

Named and formalized as a structural failure mode in the Spec Growth Engine paper (arXiv:2606.27045). The proposed fix is a **drift gate**: treating spec-code divergence as a blocking merge condition rather than a deferred documentation task. The drift gate is enforced via a machine-readable spec graph whose nodes carry explicit contract/design separation.

Pairs with the **context explosion** failure mode from the same source: context explosion degrades agent output quality as a repo grows (scoped by the Spine context assembler); spec-code drift degrades specification integrity as code evolves (stopped by the drift gate). The Spec Growth Engine addresses both.

The enforcement model is intentionally analogous to CI/CD gate discipline — red-build blocks merge; spec-code divergence blocks merge. No advisory-only mode.

## Why this matters for Kenneth's stack

- JARVIS dev uses Claude Code (AI coding agent) at high velocity. Specs written early against core flows (wiki ingest schema, agent dispatch contracts, skill files) are candidates for silent drift every time a feature ships without a matching spec update.
- Auctus client builds ship code alongside design docs. Without a drift gate, the spec handed off at project close may not reflect what was actually built.
- Pairs with [[agent-config-governance]] to complete a two-surface governance layer for AI-assisted builds: (1) config supply chain + permissions (Rel(AI)Build); (2) spec-code coupling (Spec Growth Engine).

## Connections

- [[jarvis]] — Claude Code builds on JARVIS are the primary exposure surface (entity, one hop)
- [[auctus-systems-and-ops]] — Auctus client builds ship specs; drift gate is an addable CI check (entity, one hop)
- [[agent-config-governance]] — sibling concept; Rel(AI)Build governs config supply chain where spec-code drift governs spec-code coupling
