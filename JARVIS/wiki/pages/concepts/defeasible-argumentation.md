---
title: Defeasible Argumentation
type: concept
created: 2026-10-27
last_updated: 2026-10-27
sources: [2026-10-27-multi-agent-debate-for-belief-optimization-in-defeasible-dom]
tags: [reasoning, argumentation, multi-agent, belief-revision, llm]
status: stub
---

# Defeasible Argumentation

A domain of reasoning where every position can in principle be defeated by a sufficiently strong counter-argument or new evidence. Distinct from ground-truth tasks (which have a single correct answer verifiable against a fixed knowledge base). In a defeasible domain, "winning" means holding the best-justified position given current evidence — not finding the provably correct answer.

The distinction matters for multi-agent debate design: [[multi-agent-debate]] failure modes (martingale convergence, majority-vote dominance, confidence escalation) are specifically artifacts of applying debate to ground-truth tasks. On defeasible problems — normative reasoning, policy analysis, philosophical claims, ethical adjudication — debate's adversarial structure has genuine epistemic purchase.

## CHAL and belief optimization

CHAL (arXiv:2605.12718) is the first framework to operationalize defeasible argumentation as structured belief optimization in multi-agent systems. Each agent maintains a CHAL Belief Schema (CBS): a graph-structured belief representation with a Bayesian-inspired architecture enabling gradient-informed belief revision. Adjudicator value systems (epistemology/logic/ethics) are configurable hyperparameters.

Source: (2026-10-27-multi-agent-debate-for-belief-optimization-in-defeasible-dom). Abstract only.

## Design implication for JARVIS and Auctus

The JARVIS Decision Board ([[jarvis]]) is a defeasible deliberation system — its isolation protocol and protected dissent mechanism align with defeasible argumentation principles. Auctus client builds deploying deliberative AI for normative or strategy questions (not factual retrieval) are in defeasible territory and benefit from CHAL-style adjudicator value configuration.

# TODO: source needed
Full CHAL paper for CBS graph structure specification, ablation results tables, and benchmark suite design.

## Connections

- [[auctus-systems-and-ops]] — entity; normative/strategy deliberation surfaces in Auctus client builds are defeasible domains
- [[jarvis]] — entity; Decision Board operates as a defeasible deliberation system
- [[multi-agent-debate]] — parent concept; defeasible argumentation is the correct target domain for structured MAD
- [[2026-10-27-multi-agent-debate-for-belief-optimization-in-defeasible-dom]] — founding source
