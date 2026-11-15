---
title: Higher-Order Logical Reasoning
type: concept
created: 2026-10-28
last_updated: 2026-11-14
sources: [2026-11-14-leap-supercharging-llms-for-formal-mathematics-with-agentic, 2026-10-28-hologicbench-evaluating-higher-order-logical-reasoning-in-ll]
tags: [logical-reasoning, formal-logic, higher-order-logic, benchmarking]
status: stub
---

# Higher-Order Logical Reasoning

Reasoning over rules and policies themselves — not just object-level inference under fixed predicates. Distinguished from standard (first-order) logical reasoning where predicates and rules are treated as fixed and the task is to derive conclusions about objects. Higher-order operations include reasoning about rule applicability, modifying rules, composing policies, and meta-reasoning over inference procedures.

Existing LLM logical-reasoning benchmarks overwhelmingly target object-level inference; [[hologicbench]] (arXiv:2606.23238) is the founding source for this concept in the wiki — first benchmark to systematically evaluate five higher-order operations with Isabelle/HOL formalization, proof-verified answers, and solver-verified derivation paths.

Key finding from founding source: LLMs exhibit limited derivation-alignment on higher-order operations even when they produce correct answers, and are vulnerable to minimal counterfactual perturbations (small rule/policy changes that preserve instance structure). See [[eval-safety-gap]] for the proxy-target divergence framing: answer accuracy (proxy) vs. derivation-alignment + counterfactual robustness (target).

## Connections

- [[hologicbench]] — founding benchmark; arXiv:2606.23238; D110 in [[agentic-evaluation]]
- [[agentic-evaluation]] — D110; higher-order reasoning evaluation axis
- [[eval-safety-gap]] — 51st instance; proxy-target divergence between answer accuracy and derivation alignment
- [[auctus-systems-and-ops]] — any Auctus agent pipeline reasoning over policies, contracts, or rules is in this regime; Auctus delivery surface #119
- [[jarvis]] — dispatch agent rule-following and policy-conditioned behavior failure modes
