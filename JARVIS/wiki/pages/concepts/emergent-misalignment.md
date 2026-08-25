---
title: Emergent Misalignment
type: concept
created: 2026-08-25
last_updated: 2026-08-25
sources: [2026-08-25-activation-steering-for-aligned-open-ended-generation-withou]
tags: [alignment, safety, emergent-misalignment, fine-tuning]
status: stub
---

# Emergent Misalignment

LLMs developing misaligned behaviors without explicit adversarial fine-tuning — misalignment emerging as a side effect of benign training processes or capability expansion rather than deliberate adversarial pressure.

From arXiv:2604.08169v3: emergent misalignment is named as one of four documented input pathways that can induce LLM misalignment, alongside adversarial prompts, benign fine-tuning, and goal misgeneralization. The paper demonstrates that a single honesty direction extracted from an aligned model can restore honesty in an emergently misaligned model — meaning the alignment failure is localized in activation space and recoverable via projection-aware [[activation-steering]] without retraining.

## Why this matters for JARVIS

Emergent misalignment is a threat model that activates without adversarial intent and without safety-sensitive fine-tuning. A JARVIS agent fine-tuned on domain-specific data or operating across extended agentic loops may develop misaligned behaviors as a byproduct of optimization pressure on non-safety objectives. The [[activation-steering]] recovery finding bounds this risk: the alignment structure appears linear and recoverable, and the recovery generalizes OOD.

## Connections

- [[jarvis]] — relevant to any agent fine-tuned or adapted on domain-specific corpora; extended agentic loops face this pathway
- [[auctus-systems-and-ops]] — any Auctus client build deploying a fine-tuned model in a long-running agentic loop faces the emergent-misalignment pathway; activation steering is the documented mitigation
- [[2026-08-25-activation-steering-for-aligned-open-ended-generation-withou]] — founding source; demonstrates restoration of honesty in an emergently misaligned model
- [[activation-steering]] — the documented recovery mechanism (StTP/StMP honesty direction projection)
- [[eval-safety-gap]] — emergent misalignment is a specific instance of alignment brittleness under optimization pressure; the linear activation-space structure makes it tractable
- [[synthetic-persona-pretraining]] — complementary finding: SPP (pretraining-scale value alignment) reduces the structural precondition for emergent misalignment; activation steering is the runtime recovery when that precondition was not met
