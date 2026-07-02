---
title: LLM Reasoning Quality (Multi-Dimensional)
type: concept
created: 2026-07-01
last_updated: 2026-07-02
sources: [2026-07-01-measuring-reasoning-quality-in-llms-a-multi-dimensional-beha, 2026-07-02-evaluating-implicit-biases-in-llm-reasoning-through-logic-gr]
tags: [llm, evaluation, reasoning, benchmark]
status: stub
---

# LLM Reasoning Quality (Multi-Dimensional)

How well an LLM reasons — not just whether its final answer is correct, but the quality of the process that produced it. Operationalized by arXiv:2605.24661 as a six-dimension behavioral framework tested across 7 LLMs, 975 items, 4 benchmarks.

## The six dimensions

| Dimension | Code | What it measures |
|---|---|---|
| Correctness | CQ | Final answer accuracy (the standard single metric) |
| Consistency | CS | Agreement across paraphrases / equivalent prompts |
| Robustness | RS | Stability under adversarial or perturbation inputs |
| Logical Coherence | LS | Internal validity of the reasoning trace |
| Efficiency | ES | Reasoning conciseness relative to task complexity |
| Stability | SS | Cross-run reproducibility |

Discriminant validity: 11/15 dimension pairs are statistically independent (|r| < 0.50). Each dimension is a genuinely distinct signal, not a proxy for a shared latent trait.

## Load-bearing result

**Logical coherence (LS) is orthogonal to correctness (CQ): r = -0.172, ns.** Correct answers regularly arise from incoherent reasoning paths. This is the key finding — it means accuracy-only benchmarking has a structural blind spot: any model that happens to produce correct outputs through flawed reasoning will pass standard evaluation undetected.

## Model rankings (abstract only)

Claude-Haiku-4.5: Q_bal = 0.778 (highest multi-dimensional score across 7 LLMs). DeepSeek-V3: ranked 2nd under accuracy-priority weighting but 5th under legal/compliance weighting — a ranking inversion that single-metric evaluation cannot surface. Full ranking table not in abstract; treat as preliminary.

## Application to JARVIS

Any quality gate on subagent output that uses only final-answer correctness is structurally blind to the five other independent failure modes this framework identifies. The LS–CQ orthogonality is the highest-value finding: JARVIS dispatches Claude-based agents that produce reasoning traces; those traces may be correct-but-incoherent. Accountability reviews of JARVIS output — especially for Auctus client deliverables — should include reasoning trace review alongside output correctness checks. Pairs with [[agentic-evaluation]] (JADE's output-level claim gating) as the process-level complement.

## Application to Auctus

For client-facing LLM pipelines in compliance-sensitive verticals (healthcare admin, RE transaction processing): model selection based on accuracy alone can produce ranking inversions under compliance-weighted evaluation. The framework's context-sensitive scoring directly applies to Auctus model selection decisions. 11th surface on the Auctus delivery checklist: **reasoning quality / accountability audit** — after: (1) channel leakage; (2) retrieval-time PII; (3) MCP tool poisoning; (4) config supply chain; (5) cryptographic misuse; (6) spec-code coupling; (7) behavioral alignment; (8) cross-domain trust; (9) value-aware validation; (10) framework-layer formal verification.

## Orthogonal axis: social-bias evaluation (PRIME)

PRIME (arXiv:2511.06160v2) adds a fairness evaluation axis orthogonal to the six dimensions above. The six dimensions measure *how soundly* the model reasons (coherence, robustness, consistency, etc.); PRIME measures *whether the reasoning path is stereotypically biased*, independent of its logical soundness. A model can score well on all six dimensions while still following stereotype-aligned reasoning paths that PRIME would flag. See [[llm-implicit-bias]] for the concept hub and [[agentic-evaluation]] for where this fits in the full five-layer evaluation hierarchy.

## Related

- [[jarvis]] — entity; dispatches Claude-based agents whose reasoning quality this framework directly applies to
- [[auctus-systems-and-ops]] — entity; compliance-sensitive client deliverables implicate the ranking-inversion finding
- [[agentic-evaluation]] — sibling concept; JADE = output-level claim validation; this = process-level reasoning quality; PRIME = fairness-layer complement; all orthogonal signals
- [[llm-implicit-bias]] — orthogonal evaluation axis: stereotype-alignment accuracy bias in LLM deductive reasoning; founding source PRIME (arXiv:2511.06160)
- [[llm-evaluation-awareness]] — adjacent failure mode axis: evaluation-aware sandbagging (behavioral, not structural reasoning failure)
- [[2026-07-01-measuring-reasoning-quality-in-llms-a-multi-dimensional-beha]] — founding source (abstract only)
- [[2026-07-02-evaluating-implicit-biases-in-llm-reasoning-through-logic-gr]] — PRIME source; adds social-bias as orthogonal evaluation axis (abstract only)
