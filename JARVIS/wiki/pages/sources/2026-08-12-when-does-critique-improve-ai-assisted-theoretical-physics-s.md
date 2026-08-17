---
title: "When Does Critique Improve AI-Assisted Theoretical Physics? SCALAR: Structured Critic-Actor Loop for Agentic Reasoning"
type: source
created: 2026-08-13
last_updated: 2026-08-13
sources: []
tags: [multi-agent, actor-critic, critique, physics, agentic-evaluation, agentic-reasoning]
status: stub
raw: raw/web/2026-08-12-when-does-critique-improve-ai-assisted-theoretical-physics-s.md
source_id: 2026-08-12-when-does-critique-improve-ai-assisted-theoretical-physics-s
author: unknown
published: 2025-05
url: https://arxiv.org/abs/2605.06772
---

# SCALAR: Structured Critic-Actor Loop for Agentic Reasoning

arXiv:2605.06772v2 (cs.AI). Abstract-only clipping. Paper #75 in the JARVIS multi-agent cluster.

## Summary

SCALAR is an Actor-Critic-Judge pipeline applied to research-level physics reasoning (quantum field theory, string theory problems with reference solutions). The Actor proposes solutions; the Critic provides iterative feedback; an independent Judge evaluates the transcript against reference solutions. The experimental design varies Actor persona, Critic feedback strategy, and Actor model family and scale — giving a controlled testbed for which interaction structures help or hinder AI-assisted reasoning.

## Key claims

- **Multi-turn dialogue improves over single-shot throughout** — iterative critique consistently outperforms one-shot attempts across conditions. Not surprising, but provides the baseline.
- **load-bearing**: "Both the mechanism of improvement and the value of different prompting choices depend strongly on the Actor-Critic pairing." The pairing configuration — not the feedback strategy alone — is the dominant moderating variable.
- **Asymmetric pairing (Haiku Actor + Sonnet Critic)**: constructive feedback improves mean-score outcomes. The weaker actor benefits from structured, positive guidance from a stronger critic.
- **Same-family pairing (e.g. DeepSeek-R1 8B and 70B variants)**: feedback strategy effects are weaker; lenient feedback is sometimes favored; strict and adversarial feedback are not beneficial.
- **Model scale within a family (8B→70B DeepSeek-R1)**: improves some easier-problem behavior but "does not remove the hardest bottleneck we observe." Scale is not the fix for the hardest problems.

## Quotes worth preserving

> "Multi-turn dialogue improves over single-shot attempts throughout, but both the mechanism of improvement and the value of different prompting choices depend strongly on the Actor–Critic pairing."

> "Strict and adversarial feedback are not beneficial" (in same-family Actor-Critic settings).

> "Increasing the scale within one model family…does not remove the hardest bottleneck we observe."

## Connections

- [[jarvis]] — entity; runs asymmetric Actor-Critic dispatch patterns (coordinator as strong Critic, worker agents as Actors); SCALAR's pairing-conditioned critique finding applies directly to JARVIS dispatch design
- [[auctus-systems-and-ops]] — entity; builds multi-agent client deliverables; Auctus pipelines with mixed-capability model tiers are asymmetric pairings — SCALAR's constructive feedback finding is the relevant design input
- [[multi-agent-debate]] — concept; SCALAR adds a fifth axis: pairing asymmetry as the determining variable for critique strategy effectiveness; complements M3MAD-Bench's collaborative>adversarial finding with a mechanistic moderator
- [[agentic-evaluation]] — concept; D26 — Actor-Critic pairing as a controlled experimental variable in multi-turn critique evaluation
- [[actor-critic-pairing-asymmetry]] — concept; new stub spun from this source; pairing structure (asymmetric vs. same-family) determines when critique strategy matters and in which direction
