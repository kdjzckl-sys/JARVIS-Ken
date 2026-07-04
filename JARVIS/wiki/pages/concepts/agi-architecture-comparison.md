---
title: AGI Architecture Comparison
type: concept
created: 2026-07-03
last_updated: 2026-07-03
sources: [2026-07-03-working-paper-towards-a-category-theoretic-comparative-frame]
tags: [agi, architecture, category-theory, formal-methods]
status: stub
---

# AGI Architecture Comparison

The problem of formally comparing candidate AGI architectures (RL, Universal AI, Active Inference, Causal RL, Schema-Based Learning) in a unified framework that exposes commonalities, differences, and research gaps.

Founding source: arXiv:2603.28906 ([[2026-07-03-working-paper-towards-a-category-theoretic-comparative-frame]]) — proposes category theory ("Machines in a Category") as the formal language for this comparison. Position paper only; no empirical results.

## The gap the paper identifies

No single formal definition of AGI currently exists; only empirical benchmarking frameworks exist. Category theory is offered as the remedy — a language in which architectural properties (syntactic, informational, semantic) can be stated precisely and compared across paradigms.

## Why this matters for the wiki

Prior arXiv cluster papers address runtime properties: safety ([[containment-verification]]), evaluation quality ([[agentic-evaluation]]), execution reliability ([[dual-helix-governance]]), capability ceilings ([[human-task-horizon]], [[prescience]]). Architecture comparison is a different layer — it asks not "how does this architecture behave?" but "how does its structure relate to alternative designs?" A formal taxonomy here would inform both JARVIS dispatch design and Auctus multi-agent architecture scoping.

## TODO: source needed

This stub is based on an abstract-only clip. A full-paper read would expose the categorical machinery and any worked examples on RL, CRL, and SBL. No actionable design insight is derivable from the abstract alone.

## Connections

- [[jarvis]] — multi-agent fleet; formal architecture taxonomy informs fleet design choices
- [[auctus-systems-and-ops]] — multi-agent client deliverables; architecture comparison as background scoping context
