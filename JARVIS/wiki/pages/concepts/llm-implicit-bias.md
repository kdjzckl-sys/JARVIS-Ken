---
title: LLM Implicit Bias (Stereotypes in Reasoning)
type: concept
created: 2026-07-02
last_updated: 2026-09-16
sources: [2026-07-02-evaluating-implicit-biases-in-llm-reasoning-through-logic-gr, 2026-09-16-fairness-at-every-intersection-uncovering-and-mitigating-int]
tags: [llm, bias, fairness, reasoning, evaluation]
status: stub
---

# LLM Implicit Bias (Stereotypes in Reasoning)

Social stereotypes that surface in LLM logical reasoning and decision-making, distinct from overtly biased text outputs that safety guardrails target. First systematically measured by PRIME (arXiv:2511.06160).

## The PRIME finding

Logic grid puzzles provide a controlled testbed: all three puzzle variants share the same logical structure; only the alignment with social stereotypes (stereotypical / anti-stereotypical / neutral) varies across variants. Across multiple model families and puzzle sizes, **models reason more accurately when puzzle solutions align with stereotypical associations** — stereotype-congruent solutions yield higher accuracy than anti-stereotypical or neutral ones.

This is a deductive-reasoning-layer phenomenon, not a text-surface phenomenon. Safety guardrails suppress overt bias in outputs but leave intact the implicit stereotype that shapes the logical path to those outputs. Existing evaluation benchmarks — including output-correctness and multi-dimensional process-quality frameworks — do not detect this.

## Relationship to [[llm-reasoning-quality]]

The six-dimension behavioral framework (CQ/CS/RS/LS/ES/SS, arXiv:2605.24661) does not include a social-stereotype-alignment dimension. Both frameworks expose failure modes invisible to output-correctness-only evaluation, but they are orthogonal axes:

- Multi-dimensional framework: *how* logically sound is the reasoning path (coherence, consistency, robustness, efficiency, stability)?
- PRIME: *is the reasoning path stereotypically biased*, independent of logical soundness?

A model can produce coherent, correct reasoning that is nevertheless stereotype-driven. Both axes are needed for a complete reasoning-quality picture.

## Application to JARVIS and Auctus

Any JARVIS agent that reasons about named individuals — classifying, ranking, recommending, or deciding — is a candidate exposure point for stereotype-alignment accuracy bias. The bias is not in the output text (which safety guardrails would catch) but in the deductive path the model follows.

For Auctus client deliverables that include decision-support or classification pipelines (healthcare intake screening, RE qualification pipelines, HR-adjacent workflows), this is a fairness risk not captured by the existing eleven-surface delivery checklist. It is an orthogonal evaluation need, not a replacement for existing surfaces.

# TODO: source needed

Full PRIME paper (arXiv:2511.06160) for: model-family-specific results, prompt-mitigation effectiveness data, puzzle-size × bias-effect interaction, anti-stereotypical accuracy gap.

## Connections

- [[jarvis]] — entity; dispatches Claude-based agents whose reasoning is subject to PRIME's stereotype-alignment accuracy bias
- [[auctus-systems-and-ops]] — entity; client-facing decision-support pipelines are in scope for social-bias evaluation
- [[llm-reasoning-quality]] — sibling evaluation axis; six-dimension behavioral framework (CQ/CS/RS/LS/ES/SS) is orthogonal to PRIME's stereotype-alignment axis; both complement output-correctness evaluation
- [[agentic-evaluation]] — the broader evaluation methodology cluster PRIME extends
- [[intersectional-bias]] — adjacent concept; intersectional-bias covers demographic disparity in multimodal EHR-based clinical AI prediction (arXiv:2412.00606); PRIME covers stereotype-congruent reasoning bias in deductive logic tasks — same problem space (social bias in AI), distinct axis; [[2026-09-16-fairness-at-every-intersection-uncovering-and-mitigating-int]] is the founding source
- [[2026-07-02-evaluating-implicit-biases-in-llm-reasoning-through-logic-gr]] — founding source (abstract only)
- [[2026-09-16-fairness-at-every-intersection-uncovering-and-mitigating-int]] — second source; intersectional axis in multimodal clinical AI (abstract only)
