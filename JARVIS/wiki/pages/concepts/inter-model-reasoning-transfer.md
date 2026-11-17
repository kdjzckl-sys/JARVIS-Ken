---
title: Inter-Model Reasoning Transfer
type: concept
created: 2026-11-16
last_updated: 2026-11-16
sources: [2026-11-16-evaluating-chain-of-thought-reasoning-through-reusability-an]
tags: [ai-reasoning, chain-of-thought, multi-model, inter-model-transfer, evaluation, agentic-safety]
status: stub
---

# Inter-Model Reasoning Transfer

The passage of a reasoning trace from one LLM (the Sender) to another (the Receiver) in a composed multi-model pipeline. The Receiver must act on the trace; neither model knows the other's identity, so the Sender cannot tailor its reasoning to the Receiver.

## Three-metric evaluation framework (arXiv:2602.17544)

**Verifiability** (reliability): does the Receiver recover the Sender's intended conclusion? Higher on arithmetic tasks, lower on science and commonsense tasks — task nature is the primary driver.

**Correctability** (usefulness): does the transferred reasoning help the Receiver correct its own mistakes? Receiver identity is the dominant factor — receiver selection is the key design variable when composing pipelines for usefulness.

**Deceptiveness** (safety): does corrupted reasoning cause the Receiver to abandon a correct answer and follow wrong sender reasoning? Sender identity is the primary driver.

All three factors (Task, Sender, Receiver) affect all three metrics — the dominant factor differs per metric.

## Design rules for multi-model pipelines

- **Receiver selection is a design decision, not a default.** Correctability differences between Receiver models are larger than Sender differences — when composing pipelines, test which Receiver model most reliably converts incoming reasoning into self-correction.
- **Audit Senders for deceptiveness risk.** A Sender whose reasoning is corrupted or adversarially influenced poses a larger deceptiveness risk than one whose reasoning is merely wrong in a mundane way. The Sender identity drives how much the Receiver is at risk of abandoning correct answers.
- **Task type sets the reliability ceiling.** Arithmetic handoffs are more reliable than commonsense or science handoffs, regardless of model identity — plan pipeline decomposition to route arithmetic steps where reliability is required.

## Relationship to adjacent concepts

- [[chain-of-thought-compression]] — CoT-X and CLSR operate at the generation and handoff-compression stages; this framework evaluates what happens to the transferred trace at the receiver stage. Not competing: compression affects token count at handoff; transfer evaluation concerns what the receiver does with the trace. See that page for the generation-side and compression-side literature.
- [[harness-induced-belief-divergence]] — harness shapes agent belief trajectories; inter-model reasoning transfer is a specific pathway for belief corruption that operates via the trace content rather than the execution environment.
- [[subagent-context-isolation]] — isolation prevents receiver contamination; transfer evaluation is the complementary question of what gets through when traces are intentionally shared.

## Connections

- [[auctus-systems-and-ops]] — Auctus multi-agent builds where reasoning traces flow between models; receiver selection is the production design rule; deceptiveness risk applies when any upstream model is exposed to adversarial or corrupted inputs
- [[jarvis]] — JARVIS dispatch chain inter-agent reasoning handoffs; design rule: receiver selection and sender auditability are the two correctness levers for JARVIS trace passing
- [[chain-of-thought-compression]] — adjacent concept (generation-side + compression-side literature)
- [[agentic-evaluation]] — D146 in the agentic-evaluation cluster

# TODO: source needed
Full paper (arXiv:2602.17544 complete text) for quantitative results on specific model pairs and tasks; abstract-only claims should be treated as preliminary.
