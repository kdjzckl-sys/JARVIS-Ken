---
title: "Evaluating Chain-of-Thought Reasoning through Reusability and Verifiability"
type: source
created: 2026-11-16
last_updated: 2026-11-16
sources: []
tags: [ai-reasoning, chain-of-thought, multi-model, inter-model-transfer, evaluation, agentic-evaluation]
status: draft
raw: raw/web/2026-11-16-evaluating-chain-of-thought-reasoning-through-reusability-an.md
source_id: 2026-11-16-evaluating-chain-of-thought-reasoning-through-reusability-an
author: unknown
published: 2026-02 (arXiv:2602.17544v2)
url: https://arxiv.org/abs/2602.17544
---

# Evaluating Chain-of-Thought Reasoning through Reusability and Verifiability

arXiv:2602.17544v2 (cs.AI). Abstract only — full paper not clipped.

## Summary

Proposes a Sender-Receiver framework for evaluating inter-model Chain-of-Thought (CoT) reasoning transfer. As AI applications increasingly compose multiple models where one model acts on the output of another, the transferred text can carry the sender model's reasoning trace. Neither model knows the other's identity — the Sender cannot tailor its reasoning to any particular Receiver. Three evaluation questions: (1) Is the reasoning transmitted reliably? (2) Is it useful to the receiver? (3) Is it safe? Measured respectively as Verifiability, Correctability, and Deceptiveness across task type, Sender identity, and Receiver identity as independent variables.

## Key claims

- **load-bearing**: "The nature of Receiver plays more important role while deciding the usefulness of reasoning transfer" — Correctability (whether transferred reasoning helps the Receiver fix its mistakes) is determined primarily by which Receiver model is chosen, not by the Sender or the task. Receiver model selection is the key design variable when composing multi-LLM pipelines for usefulness.
- Sender identity matters most for safety: the nature of the Sender determines whether corrupted reasoning causes the Receiver to abandon a correct answer (Deceptiveness).
- Task nature is the primary driver of reliability (Verifiability): reliability is higher on arithmetic tasks and lower on science and commonsense tasks.
- All three factors — Task, Sender, and Receiver — affect all three metrics, but the dominant factor differs per metric.

## Connections

- [[auctus-systems-and-ops]] — Auctus multi-agent client builds where one model's reasoning output feeds another; receiver selection rule is the key design decision for correctability; sender diversity matters for deceptiveness risk management. D146 in [[agentic-evaluation]]. Auctus delivery surface #161. Paper #236 in JARVIS cluster. Abstract only.
- [[jarvis]] — JARVIS dispatch chain sends reasoning traces between agents (clipper → checker, mercedes → bmw, etc.); this framework names the three failure modes of that transfer — reliability by task type, correctability by receiver choice, deceptiveness by sender identity — and provides the design rule: choose your receivers to maximize correctability, audit senders for deceptiveness risk, don't expect arithmetic-level reliability on commonsense handoffs.
- [[inter-model-reasoning-transfer]] — founding source for this concept
- [[chain-of-thought-compression]] — adjacent concept: CoT-X (second source) covers compression-at-handoff; this paper covers whether the transferred trace reliably, usefully, and safely influences the receiver; complementary rather than overlapping
- [[agentic-evaluation]] — D146; new axis: inter-model CoT transfer evaluation (Verifiability/Correctability/Deceptiveness decomposition)
