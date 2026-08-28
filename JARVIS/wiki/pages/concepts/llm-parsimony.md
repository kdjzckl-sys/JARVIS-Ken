---
title: LLM Parsimony (Occam's Razor in Non-Deductive Reasoning)
type: concept
created: 2026-08-28
last_updated: 2026-08-28
sources: [2026-08-28-do-language-models-follow-occams-razor-an-evaluation-of-pars]
tags: [llm, reasoning, parsimony, occams-razor, evaluation]
status: stub
---

# LLM Parsimony (Occam's Razor in Non-Deductive Reasoning)

Whether LLMs prefer the simplest valid hypothesis among many valid ones when performing non-deductive (inductive + abductive) reasoning. Occam's Razor states that, all else equal, the simplest explanation is best. Founding source: arXiv:2509.03345 (paper #104 in JARVIS cluster, D42 in [[agentic-evaluation]]).

## The gap

Non-deductive reasoning — inductive (generalizing from observations to rules) and abductive (generating explanations for observations) — admits many valid hypotheses. Prior LLM evaluation only asks whether the hypothesis is correct. Parsimony asks whether it is *correct and simplest*. The two criteria are orthogonal: a model can produce a correct but unnecessarily complex hypothesis and pass all existing evaluation gates.

## Findings (abstract only — treat as preliminary)

- LLMs perform adequately on simple inductive + abductive reasoning tasks
- Performance degrades on complex world models
- **Neither in-context learning (ICL) nor RLVR closes the parsimony gap** — the simplicity dimension is resistant to the two dominant reasoning-enhancement techniques
- A new automated metric (arXiv:2509.03345) quantifies parsimony directly: quality = correct ∧ simplest

## Relationship to [[llm-reasoning-quality]]

The six-dimension behavioral framework (Correctness / Consistency / Robustness / Logical Coherence / Efficiency / Stability) measures *how* a model reasons. Parsimony measures *what the model selects* when multiple correct reasoning outcomes are available. These are orthogonal axes: a model can score well on all six dimensions (produce coherent, efficient, stable reasoning) while consistently selecting over-complex hypotheses. Parsimony is a seventh dimension specific to non-deductive multi-hypothesis tasks.

## Applied implications

- **Auctus client deliverables**: for diagnostic or classification pipelines where LLM output is a hypothesis or explanation, correctness alone is insufficient as the delivery quality gate. The simplest correct explanation is easier to audit, explain to clients, and act on. A parsimony check belongs on the delivery checklist for non-deductive tasks.
- **JARVIS research/planning agents**: when a JARVIS agent produces an explanation or plan in response to an ambiguous prompt, the agent may return a valid but maximally complex response. The parsimony gap means this isn't caught by any existing quality gate.

## Related

- [[llm-reasoning-quality]] — six-dimension behavioral framework; parsimony is the orthogonal seventh axis for non-deductive multi-hypothesis tasks
- [[agentic-evaluation]] — D42; parsimony gap in non-deductive reasoning
- [[auctus-systems-and-ops]] — entity; delivery checklist implication
- [[jarvis]] — entity; research/planning dispatch quality gate
- [[eval-safety-gap]] — parsimony gap is an instance of proxy-target divergence: correctness is the proxy, correct+simple is the target; optimization for correctness alone Goodharts the parsimony criterion
- [[2026-08-28-do-language-models-follow-occams-razor-an-evaluation-of-pars]] — founding source
