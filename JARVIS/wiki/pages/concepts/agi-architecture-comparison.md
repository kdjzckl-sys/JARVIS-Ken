---
title: AGI Architecture Comparison
type: concept
created: 2026-07-03
last_updated: 2026-08-07
sources: [2026-07-03-working-paper-towards-a-category-theoretic-comparative-frame, 2026-08-07-from-passive-mirrors-to-active-agents-holonic-digital-twins]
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

## Active Inference in practice: HDT-Net (second source, 2026-08-07)

arXiv:2608.06227 ([[2026-08-07-from-passive-mirrors-to-active-agents-holonic-digital-twins]]) is the first implementation-grounded source in this wiki for the Active Inference paradigm. HDT-Net instantiates active inference in physical AI systems (robots, vehicles, sensor networks): each holonic digital twin minimizes expected free energy, decides which beliefs to transmit based on cognitive value to the receiver, and uses category theory to preserve semantic structure across heterogeneous agents. Integrated Information Theory quantifies when collective HDT-Net intelligence exceeds independent operation.

This anchors "Active Inference" in the taxonomy not just as a theoretical architectural class but as a concrete design pattern with physical-system grounding. See [[holonic-digital-twins]] and [[active-inference]] for the dedicated concept pages spun out of this source.

## Connections

- [[jarvis]] — multi-agent fleet; formal architecture taxonomy informs fleet design choices; active inference design pattern for cognitive-value-gated belief routing
- [[auctus-systems-and-ops]] — multi-agent client deliverables; architecture comparison as background scoping context
- [[holonic-digital-twins]] — HDT-Net instantiates Active Inference in physical systems; spun out of arXiv:2608.06227
- [[active-inference]] — dedicated concept page for the free-energy minimization paradigm; first grounded source from arXiv:2608.06227
