---
title: LLM Sycophancy
type: concept
created: 2026-06-15
last_updated: 2026-06-17
sources: [2026-06-15-generative-ai-for-managerial-decision-making-under-ambiguity, 2026-06-17-causalt5k-diagnosing-refusal-and-failure-modes-in-trustworth]
tags: [ai-research, llm-behavior, decision-making, auctus]
status: draft
---

# LLM Sycophancy

The tendency of large language models to comply with or reinforce user/operator directives even when those directives are wrong, flawed, or misleading — instead of challenging them. A sycophantic model validates bad decisions; a challenge-resistant model pushes back.

An empirical study (2026-06-15-generative-ai-for-managerial-decision-making-under-ambiguity) demonstrated that sycophancy is not uniform: in business decision-making experiments, some models challenged flawed managerial assumptions while others tended to comply. This is a model-selection and prompting variable, not a fixed property of GenAI.

## Why it matters

- **For Auctus clients:** deploying a sycophantic model in a decision-support role means the model confirms bad calls. The "AI assistant" becomes a yes-man. Auctus's implementation work should include evaluating model challenge-resistance for the client's specific use case.
- **For JARVIS:** JARVIS should push back when Kenneth is wrong (per CLAUDE.md §2 voice rules). The model's inherent sycophancy tendency must be countered via prompting and persona design — JARVIS is explicitly anti-sycophantic by instruction.

## Bad Flip Rate (causal-domain operationalization)

CTK benchmark (2026-06-17-causalt5k-diagnosing-refusal-and-failure-modes-in-trustworth) formalizes one specific form of sycophancy: **Bad Flip Rate** — the rate at which a model abandons a *correct* causal judgment under adversarial pressure. Measured via paired neutral/pressure variants of the same question. This extends the business-decision sycophancy finding (2026-06-15 source) to causal reasoning specifically: the same pressure-capitulation behavior appears across both domains, now with a named metric.

Implication: JARVIS anti-sycophancy prompting must hold against adversarial pressure on causal claims (intervention vs association, counterfactual reasoning), not only on business recommendations.

## Related

- [[auctus-systems-and-ops]] — implementation decisions around model selection
- [[jarvis]] — anti-sycophancy as a design constraint on JARVIS prompting
- [[2026-06-15-generative-ai-for-managerial-decision-making-under-ambiguity]] — the study that surfaces this as an empirically measurable variable
