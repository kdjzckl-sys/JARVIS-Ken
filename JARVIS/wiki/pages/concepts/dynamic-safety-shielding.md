---
title: Dynamic Safety Shielding
type: concept
created: 2026-08-19
last_updated: 2026-08-19
sources: [2026-08-19-efficient-dynamic-shielding-for-parametric-safety-specificat]
tags: [ai-safety, formal-methods, runtime-enforcement, autonomous-systems]
status: stub
---

# Dynamic Safety Shielding

A runtime safety enforcement technique for AI-controlled autonomous systems where safety requirements may change during operation. A **shield** monitors the AI controller's actions and intervenes if a safety requirement would be violated. A **dynamic shield** is pre-designed offline for a parametric safety specification set (a succinct representation of all possible safety requirements that could be encountered) and adapts online as the true active specification is revealed at runtime.

## Core mechanism

1. **Offline phase**: design the shield for the full parametric safety specification set — a few minutes; covers all possible safety parameter values simultaneously.
2. **Online phase**: as the true safety specification is revealed (e.g., new obstacles discovered, constraints updated), adapt the shield using the existing structure of maximal permissiveness — fraction-of-a-second to a few seconds per step; no recomputation from scratch.

The key insight: standard safety shields already carry a structural property (maximal permissiveness) that the dynamic adaptation procedure can exploit as a primitive. This collapses the online step from a full planning problem to a simple, fast algorithm.

## Why it matters for the JARVIS cluster

Paper #87. Addresses a gap in the three-mechanism safety stack:
- [[containment-verification]] — deductive framework-layer proof, assumes stable specification
- [[conformal-policy-control]] — probabilistic behavioral deviation bound at deploy time, assumes stable specification
- [[nl-runtime-safety-compilation]] — compiles NL rules to runtime monitors, assumes stable rules

Dynamic shielding is the mechanism for when the **specification itself changes at runtime**. The prior three address the enforcement layer; this addresses specification evolution.

## Empirical evidence (abstract only)

Robot navigation in unknown territories. Offline design: minutes. Online adaptation: fraction of a second to a few seconds per step. Brute-force recomputation: up to 5× slower. — (arXiv:2505.22104v2; abstract only)

## Connections

- [[jarvis]] — safety paradigm for autonomous AI systems; agentic dispatch layer is in scope
- [[auctus-systems-and-ops]] — Auctus delivery checklist surface #19 (runtime-adaptive safety enforcement for evolving specifications)
- [[containment-verification]] — sibling static formal proof mechanism; complementary (different threat: specification evolution vs. model alignment)
- [[conformal-policy-control]] — sibling probabilistic deployment-time mechanism
- [[nl-runtime-safety-compilation]] — upstream NL specification compilation layer
