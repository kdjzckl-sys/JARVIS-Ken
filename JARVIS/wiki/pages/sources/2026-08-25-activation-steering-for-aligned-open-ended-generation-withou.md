---
title: "Activation Steering for Aligned Open-ended Generation without Sacrificing Coherence"
type: source
created: 2026-08-25
last_updated: 2026-08-25
raw: raw/web/2026-08-25-activation-steering-for-aligned-open-ended-generation-withou.md
source_id: 2026-08-25-activation-steering-for-aligned-open-ended-generation-withou
author: unknown
published: 2026-04
url: https://arxiv.org/abs/2604.08169
tags: [alignment, activation-steering, safety, multi-agent, emergent-misalignment]
status: stub
---

# Activation Steering for Aligned Open-ended Generation without Sacrificing Coherence

arXiv:2604.08169v3 (cs.AI). Three activation-steering methods as lightweight runtime defenses against LLM misalignment. Evaluated on Llama-3.3-70B-Instruct and Qwen3.6-27B under dishonesty and dismissiveness threat models using malicious system prompts as a controlled misalignment proxy. Abstract only.

## Key claims

- LLM alignment is more brittle than commonly assumed: misalignment can be induced by adversarial prompts, benign fine-tuning, emergent misalignment, and goal misgeneralization — and some misalignment behaviors are encoded as **linear structure in activation space**, making runtime intervention tractable.
- Three methods: SwFC (Steer-With-Fixed-Coefficient, uniform additive steering) and two novel projection-aware methods StTP (Steer-to-Target-Projection) and StMP (Steer-to-Mirror-Projection), which use a logistic regression decision boundary to selectively intervene only on tokens whose activations fall below an alignment threshold.
- All three methods substantially recover alignment. StTP and StMP preserve general capabilities (MMLU, MT-Bench, AlpacaEval) better than uniform SwFC steering.
- **load-bearing**: "a single honesty direction extracted from the aligned model significantly raises scores on the MASK benchmark, suppresses deception in multi-agent settings (Among Us), doubles the hidden-behavior discovery rate on AuditBench, and restores honesty in an emergently misaligned model." (arXiv:2604.08169v3, abstract)

## Connections

- [[jarvis]] — OOD generalization of the honesty direction (MASK + AuditBench + Among Us deception suppression + emergent-misalignment restoration) is relevant to every JARVIS dispatch chain that relies on model honesty under adversarial, emergent, or fine-tuning pressure; the model-internal activation layer operates below all framework-layer safety guarantees
- [[auctus-systems-and-ops]] — Auctus delivery checklist surface #24: model-layer runtime alignment recovery; any client build using a fine-tuned or long-running LLM faces the emergent-misalignment pathway; activation steering is the documented model-internal recovery mechanism; projection-aware methods (StTP/StMP) recover alignment without capability degradation on MMLU/MT-Bench/AlpacaEval
- [[activation-steering]] — founding source; three-method taxonomy (SwFC uniform vs StTP/StMP projection-aware); logistic regression decision boundary as the intervention gate; OOD generalization as the defining novelty
- [[emergent-misalignment]] — second source; paper demonstrates restoration of honesty in an emergently misaligned model via the honesty direction; names emergent misalignment as one of four input pathways alongside adversarial prompts, benign fine-tuning, and goal misgeneralization
- [[eval-safety-gap]] — instantiates the alignment brittleness thesis: brittleness is tractable (linear) at the model-internal activation level, making runtime recovery possible without retraining; adds a fifth source with a model-internal mechanism orthogonal to all prior proxy-target divergence evidence
- [[agentic-evaluation]] — D36: OOD generalization of alignment directions; four distinct OOD evaluation surfaces for a single alignment property (MASK + AuditBench + Among Us + emergent-misalignment restoration) constitute the thirty-sixth evaluation dimension
