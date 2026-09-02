---
title: "From Confusion to Clarity: Confusion-Aware Retrieval and Knowledge Injection for Text Classification"
type: source
created: 2026-09-02
last_updated: 2026-09-02
sources: []
raw: raw/web/2026-09-02-from-confusion-to-clarity-confusion-aware-retrieval-and-know.md
source_id: 2026-09-02-from-confusion-to-clarity-confusion-aware-retrieval-and-know
author: unknown
published: unknown
url: https://arxiv.org/abs/2609.01564
tags: [text-classification, retrieval, knowledge-injection, icl, nlp, llm, label-disambiguation]
status: stub
---

# From Confusion to Clarity: Confusion-Aware Retrieval and Knowledge Injection for Text Classification

arXiv:2609.01564 (cs.AI). Auto-clipped 2026-09-02. Abstract only — treat all claims as preliminary until full paper reviewed.

## Summary

Addresses a structural failure in LLM text classification over large label spaces: top-K retrieval narrows candidates but does not help the model distinguish semantically similar labels. When two similar labels both appear in the candidate set, the model has no signal to choose correctly. The paper proposes a three-step framework:

1. **Confusion identification** — detect which label pairs the model consistently fails to distinguish.
2. **Candidate expansion** — expand the top-K candidate set to explicitly include confusable labels (so the discriminating context is available).
3. **Rule generation** — generate targeted natural language rules that differentiate between each confusable pair, injected as structured context into the LLM prompt.

No fine-tuning required. The generated rules transfer cross-model to smaller, cheaper models (2B–20B parameters).

## Key claims

- **load-bearing**: "top-$K$ retrieval reduces the number of candidates but does not help the model tell similar ones apart. When two similar labels both appear as candidates, the model lacks the signal to choose correctly between them." — this identifies the structural gap between retrieval and disambiguation.
- Macro F1 improvement: up to **10.0pp** over retrieval baselines across three benchmarks (WOS, Flipkart, LEDGAR).
- Cross-model transfer: smaller models (2B–20B) gain up to **11.5pp** Macro F1 via the transferred rules — the rules carry the discriminating knowledge, not the model size.
- Framework requires no fine-tuning — rules are generated once and injected as ICL context.

## Benchmarks

- **WOS** — Web of Science topic classification (multi-class, hierarchical).
- **Flipkart** — product category classification (many fine-grained similar categories).
- **LEDGAR** — legal contract provision classification (financial/legal domain; many semantically overlapping provision types).

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #46. Any Auctus client pipeline doing multi-class document classification (intake routing, provision tagging, product categorization, contract analysis) faces the same top-K confusability failure: top-K retrieval narrows the label space but does not differentiate similar candidates. Confusion-aware expansion + rule generation is a training-free intervention applicable to any Auctus deliverable using embedding-based label retrieval for classification. The cross-model transfer result means rules generated with a strong model can serve a cheaper inference model — relevant to Auctus's cost-optimization layer.
- [[jarvis]] — JARVIS intent classification and routing relies on embedding similarity to candidate intents; confusion-aware retrieval is a direct design input for any JARVIS pipeline hitting ambiguous-intent failure modes.
- [[supervised-financial-nlp]] — LEDGAR is a financial/legal contract classification benchmark. This paper adds a **fifth axis** to [[supervised-financial-nlp]]'s evaluation discipline: candidate-set disambiguation quality is orthogonal to metric identifiability, evaluation protocol, sample efficiency, and algorithmic determinism. Top-K precision is an insufficient measure — two similar candidates in the set is a different failure mode from a wrong candidate being at rank 1.
- [[explanation-augmented-prompting]] — the generated discriminating rules are LLM-produced structured explanations (NLEs) targeted at confusable label pairs, injected as ICL context. This is a second source for the concept: externally generated LLM rules improve classification accuracy, parallel to arXiv:2608.16627's finding that external-LLM-NLEs match human rationales on classification benchmarks.
- [[confusion-aware-retrieval]] — founding source.
