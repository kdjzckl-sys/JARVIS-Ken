---
title: Task-Relative Verification
type: concept
created: 2026-11-03
last_updated: 2026-11-03
sources: [2026-11-03-verification-and-self-improvement-in-agentic-ai-foundations]
tags: [ai-safety, formal-verification, self-improvement, agentic-frameworks]
status: stub
---

# Task-Relative Verification

Formal framework for distinguishing **search gains** (a self-improving agent finds accepted solutions more efficiently within the same verification interface) from **capability expansion** (the verification interface accepts tasks it could not accept before). Founding source: arXiv:2610.10611 — abstract only; treat empirical claims as preliminary pending full paper.

## Core constructs

- **Native reach**: tasks accepted with default support — what a stage can accept under baseline conditions. The baseline capability floor.
- **Closure frontier**: tasks accepted with any support the declared interface permits. The theoretical maximum; defines the ceiling of what search improvements can reach without crossing into capability expansion.
- **Semantic containment criterion**: the authority or exposure condition that every verified escape must violate. A claimed improvement that does not violate this criterion is provably a search gain, not a capability expansion.
- **Guard-transfer invariance**: prevents a change of representation from being counted as capability expansion. Without this invariant, an agent can claim wider capability by re-encoding existing tasks in a new form — representation laundering.

## Why the distinction matters

An agent that solves accepted tasks with fewer verifier calls has improved search. An agent that now accepts tasks it previously could not has genuinely expanded. These require different evidence standards and have different safety implications:

- Search gains are safe within the existing boundary; they do not change what the framework has verified.
- Capability expansion changes the boundary; it requires the semantic containment criterion to be formally violated and must be evaluated against the full closure frontier.

Independent majority amplification (reliability improvement via voting) is a search-gain mechanism — it does not expand the accepted language. Adaptive-selection contracts provide the additional evidence standard required to claim deployment improvement when selecting among candidate successors.

## Empirical grounding

Boolean-program repair agent, 36,864 paired runs (arXiv:2610.10611):
- Counterexample feedback → fewer verifier calls, unchanged coverage → confirmed search gain.
- Enforced permission change → new target admitted with proof excluding every old-interface program → confirmed capability expansion, formally distinguishable.

## Relationship to containment verification

[[containment-verification]] proves that the agentic framework boundary holds for all model actions, under fixed capability scope. Task-relative verification adds the measurement layer: when a self-improving agent claims to have improved, formal evidence now exists to determine whether the framework boundary itself changed or whether the agent merely improved search within it.

The two are complementary layers:
- Containment verification: the boundary holds for current capability scope.
- Task-relative verification: whether the capability scope has actually changed.

## Connections

- [[jarvis]] — applies to JARVIS's self-improving loops (curate.ps1, eval-driven loops, agent learning layer); guard-transfer invariance is the design constraint for any JARVIS benchmark that allows re-encoding; adaptive-selection contracts are the evidence standard for claiming deployment improvement on a successor model
- [[auctus-systems-and-ops]] — Auctus delivery surface #124: any self-improving multi-agent Auctus deliverable must use the search-gain / capability-expansion distinction in client-facing improvement reports; guard-transfer invariance prevents format changes from being reported as capability gains
- [[containment-verification]] — the enforcement layer this paper's measurement framework evaluates; the two are complementary: containment verification enforces the boundary, task-relative verification measures whether the boundary changed
