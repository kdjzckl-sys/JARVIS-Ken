---
title: "HOLogicBench: Evaluating Higher-Order Logical Reasoning in LLMs"
type: source
created: 2026-10-28
last_updated: 2026-10-28
raw: raw/web/2026-10-28-hologicbench-evaluating-higher-order-logical-reasoning-in-ll.md
source_id: 2026-10-28-hologicbench-evaluating-higher-order-logical-reasoning-in-ll
author: unknown
published: unknown
url: https://arxiv.org/abs/2606.23238
tags: [ai-evaluation, benchmarking, logical-reasoning, higher-order-logic, formal-verification]
status: draft
---

# HOLogicBench: Evaluating Higher-Order Logical Reasoning in LLMs

Abstract-only ingest. arXiv:2606.23238v3 (cs.AI).

## Summary

HOLogicBench is a 1,379-instance benchmark targeting five representative **higher-order reasoning operations** — reasoning over rules and policies themselves, not just object-level inference under fixed predicates. Each instance is formalized in Isabelle/HOL with proof-verified answers. Unlike prior logical-reasoning benchmarks that only score answer accuracy, HOLogicBench provides solver-verified reference reasoning paths per instance, enabling fine-grained evaluation of whether model-generated derivations actually align with valid inference steps.

Across 16 model configurations, average accuracy is 53.86%, with the best configuration reaching 65.99%. Three failure signatures: limited alignment with valid derivations, vulnerability to minimal counterfactual perturbations, and distinct failure patterns across the five reasoning operation types.

## Key claims

- **load-bearing**: "LLMs exhibit limited alignment with valid derivations" — passing accuracy does not imply derivation-correct reasoning; answer accuracy and derivation alignment are empirically dissociated.
- **load-bearing**: LLMs "remain vulnerable to minimal counterfactual perturbations" — small rule/policy changes that preserve instance structure cause disproportionate accuracy drops.
- Average accuracy 53.86%, best 65.99% across 16 model configs — significant performance gap below ceiling on higher-order logical reasoning.
- Distinct failure patterns manifest across the five reasoning operation types — failures are not uniform; each operation has its own signature.
- Isabelle/HOL formalization + proof-verified answers enables the derivation-alignment analysis axis, absent from prior benchmarks.

## Quotes

"LLMs exhibit limited alignment with valid derivations, remain vulnerable to minimal counterfactual perturbations, and display distinct failure patterns across higher-order reasoning types." (abstract)

## Connections

- [[auctus-systems-and-ops]] — higher-order logical reasoning capability gap is a direct delivery-surface constraint: any Auctus agent pipeline reasoning over rules, policies, or contracts operates in this regime; derivation-alignment failures are relevant to quality gates on client AI deliverables; Auctus delivery surface #119
- [[jarvis]] — JARVIS dispatch agents invoke multi-step rule-following and policy-conditioned behavior; derivation-alignment failures and counterfactual brittleness are relevant failure modes for agent correctness audits
- [[agentic-evaluation]] — D110; 1,379-instance benchmark for 5 higher-order reasoning operations; derivation-alignment as a new evaluation axis orthogonal to answer accuracy
- [[eval-safety-gap]] — 51st instance; proxy: standard answer accuracy on logical reasoning tasks; target: alignment with valid derivation paths + counterfactual robustness to minimal rule/policy perturbations
- [[hologicbench]] — entity stub for the benchmark itself (founding source)
- [[higher-order-logical-reasoning]] — concept stub for the reasoning paradigm being evaluated (founding source)
