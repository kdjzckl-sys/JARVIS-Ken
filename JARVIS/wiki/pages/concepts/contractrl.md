---
title: ContractRL
type: concept
created: 2026-10-19
last_updated: 2026-10-19
sources: [2026-10-19-contractrl-shielded-group-relative-policy-optimization-for-a]
tags: [reinforcement-learning, tool-calling, json-repair, grpo, action-masking]
status: stub
---

# ContractRL

Contract-constrained sequential repair protocol for structured tool-call / JSON schema failures. Introduced in arXiv:2610.00328.

**Core mechanism**: models JSON repair as a bounded sequential decision process. A contract-derived action mask (drawn from the JSON Schema / execution contract) filters RFC-6902 operations before sampling; a deterministic validator handles the state transition. Three action types: patch, retry, abstain.

**Key result**: 0.9362 semantic success at 34.4 tokens vs. full regeneration (0.9148, 137.2 tokens) and Patch-SFT (0.9076, 44.9 tokens). Paired semantic difference vs. Patch-SFT: +0.0396 (p=0.0039). Abstract only.

**Distinction from verifier-guided RLVR**: [[verifier-guided-rlvr]] uses verifier feedback as the reward signal. ContractRL uses verifier feedback to constrain the legal action set *before* sampling — the two approaches compose.

## TODO: source needed

One source only (abstract). Promote to draft once full-paper details are available.

## Related

- [[agentic-rl-training]] — 13th axis; contract-constrained action-space formalization
- [[verifier-guided-rlvr]] — sibling; verifier-as-reward vs. verifier-as-action-mask
- [[jarvis]] — operational context; repair applies to JARVIS tool-call fleet
- [[auctus-systems-and-ops]] — delivery surface; schema-validation repair in Auctus client workflows
