---
title: "ContractRL: Shielded Group-Relative Policy Optimization for Auditable Tool-Call Repair"
type: source
created: 2026-10-19
last_updated: 2026-10-19
sources: []
raw: raw/web/2026-10-19-contractrl-shielded-group-relative-policy-optimization-for-a.md
source_id: 2026-10-19-contractrl-shielded-group-relative-policy-optimization-for-a
author: unknown
published: 2026-10-19
url: https://arxiv.org/abs/2610.00328
tags: [ai-research, reinforcement-learning, tool-calling, json-repair, grpo, agentic-rl]
status: stub
---

# ContractRL: Shielded Group-Relative Policy Optimization for Auditable Tool-Call Repair

arXiv:2610.00328 (cs.AI). Abstract only — treat all quantitative claims as preliminary.

## Summary

ContractRL is a contract-constrained sequential repair protocol for structured tool-call / JSON failures. Rather than regenerating the full object on each validation failure, it models the repair as a bounded sequential decision process: at each step the policy observes the candidate object, typed verifier feedback, a JSON Pointer to the violating field, an immutable repair history, and the remaining budget. A **contract-derived action mask** filters out malformed or prohibited RFC-6902 operations (add/remove/replace/move/copy/test) before a deterministic validator executes the state transition. Three decision types are policy-optimized under a contract-constrained group-relative objective: patch, retry, and abstain.

The key architectural move is keeping canonical targets and semantic labels outside the online state until trace freeze — this prevents the policy from shortcutting to the answer rather than learning the repair trajectory.

## Key claims

- **load-bearing**: ContractRL 0.9362 semantic success at 34.4 generated tokens vs. Patch-SFT 0.9076/44.9 tokens and full regeneration 0.9148/137.2 tokens (192 cases/seed × 5 seeds).
- Policy optimization lift: supervised ContractRL 0.9186 → optimized 0.9375 (+0.0189).
- Paired evaluation vs. Patch-SFT: +0.0396 semantic difference (95% CI [+0.0137, +0.0662], p=0.0039).
- Token efficiency: ContractRL uses 75% fewer tokens than full regeneration (34.4 vs 137.2) with higher accuracy.
- Adversarial and multi-turn evaluations characterize remaining failure modes (details not in abstract).
- Feedback, action-mask, budget, and schema-shift ablations confirm gains are attributable to localized correction, not other factors.

## Connections

- [[auctus-systems-and-ops]] — JARVIS agent fleet makes structured tool calls on every dispatch; localized patch repair is directly applicable to reducing token cost on schema-validation failures in Auctus deliverables
- [[jarvis]] — the repair protocol directly applies to JARVIS's tool-call infrastructure; a 4× token reduction on the most common repair case (single malformed field → targeted RFC-6902 patch vs. full regeneration)
- [[agentic-rl-training]] — 13th axis: contract-constrained patch repair as action-space formalization for structured output correction; complements verifier-guided RLVR (axis 9)
- [[verifier-guided-rlvr]] — closest prior axis; axis 9 uses verifier feedback as reward signal; ContractRL uses verifier feedback to derive an action mask (constrains legal operations before sampling); the two compose
- [[contractrl]] — entity stub for the system introduced in this paper
- [[paired-output-contract-evaluation]] — sibling concept; PECA requires both execution variants to succeed on the same record; ContractRL's contract-derived action mask is the training-time analog of PECA's evaluation-time contract check
