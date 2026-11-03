---
title: "Verification and Self-Improvement in Agentic AI: Foundations and Limits"
type: source
created: 2026-11-03
last_updated: 2026-11-03
raw: raw/web/2026-11-03-verification-and-self-improvement-in-agentic-ai-foundations.md
source_id: 2026-11-03-verification-and-self-improvement-in-agentic-ai-foundations
author: unknown
published: 2026-10
url: https://arxiv.org/abs/2610.10611
sources: []
tags: [ai-safety, formal-verification, agentic-frameworks, self-improvement, verification-theory]
status: stub
---

# Verification and Self-Improvement in Agentic AI: Foundations and Limits

arXiv:2610.10611v2, cs.AI. Abstract only.

## Summary

Establishes a formal measurement framework for distinguishing two kinds of "improvement" in a self-improving agent: (1) **search gain** — finding accepted solutions more efficiently within the same verification interface (same accepted-task coverage, fewer verifier calls), and (2) **capability expansion** — the verification interface accepting tasks it could not accept before (wider coverage, new target admitted). The distinction matters because an agent reporting "improvement" can be doing either, and the two have very different safety implications.

The paper extends task-relative verification with explicit **support** and **transcript** interfaces to formalize the boundary. Key formal constructs:

- **Native reach**: tasks accepted with default support — what the stage can accept under baseline conditions.
- **Closure frontier**: tasks accepted with any support the declared interface permits — the theoretical maximum the interface allows.
- **Semantic containment criterion**: the authority or exposure condition that *every* verified escape must violate to count as genuine capability expansion.
- **Guard-transfer invariance**: prevents a change of representation from being counted as capability expansion — blocks the class of false "improvement" claims where the agent just re-encoded the same task.

Exact and uniformly gapped randomized verification share this account. Independent majority amplification improves reliability while preserving the accepted language (does not expand coverage). Separate adaptive-selection contracts state what is additionally required to interpret a proposed successor's score as evidence of deployment improvement.

Classical hierarchy results and finite audits provide supporting boundaries.

## Key claims

- **load-bearing**: "counterexample feedback reduces verifier calls without changing coverage, whereas an enforced permission change admits a new target with a proof excluding every old-interface program." (36,864 paired runs on a Boolean-program repair agent; two effects are structurally distinguishable.)
- Search gains and capability expansion require different evidence standards — this is the paper's core contribution.
- Guard-transfer invariance is the mechanism that prevents representation laundering: a self-improving agent cannot claim wider capability merely by re-expressing existing tasks in a new form.
- Independent majority amplification improves reliability while preserving the accepted language — amplification is a search-gain mechanism, not a capability-expansion mechanism.

## Empirical grounding

Boolean-program repair agent, 36,864 paired runs:
- Counterexample feedback → reduced verifier calls, unchanged coverage (search gain only).
- Enforced permission change → new target admitted with proof excluding every old-interface program (genuine capability expansion, formally distinguishable from the above).

Small-N concrete instantiation; the theoretical claims are the primary contribution, the empirical runs provide existence-proof concreteness.

## JARVIS relevance

JARVIS runs multiple self-improving loops (curate.ps1 learning layer, agent loop system, eval-driven loops). When Kenneth evaluates whether an agent "got better," the search-vs-capability-expansion distinction is exactly the right framework:
- Did the agent find correct outputs more efficiently within the same task scope? → search gain, not a capability change.
- Did the agent start accepting tasks it previously could not handle? → genuine expansion, requires the semantic containment criterion to be formally violated.

The guard-transfer invariance mechanism directly applies to any JARVIS benchmark that allows the agent to rephrase or re-encode its task before evaluation — without it, format changes masquerade as capability gains.

Paper #197 in the JARVIS multi-agent cluster. Auctus delivery surface #124.

## Connections

- [[jarvis]] — self-improving agent loops (curate.ps1, eval-driven loops, agent learning layer); guard-transfer invariance applies to all JARVIS benchmark designs that allow re-encoding; adaptive-selection contracts define the evidence threshold for claiming deployment improvement on a successor model
- [[auctus-systems-and-ops]] — Auctus delivery surface #124: any Auctus multi-agent deliverable that claims self-improvement must distinguish search gain from capability expansion; the semantic containment criterion is the formal gate; guard-transfer invariance prevents representation changes from being reported as capability gains in client-facing improvement metrics
- [[task-relative-verification]] — the founding source for this concept page; native reach, closure frontier, semantic containment criterion, guard-transfer invariance
- [[containment-verification]] — sibling: containment verification proves the framework boundary holds for all model actions; this paper provides the formal measurement layer for when a self-improving agent has genuinely expanded what the interface accepts vs. merely improved search
