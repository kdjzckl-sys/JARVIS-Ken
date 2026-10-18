---
title: Signature Self-Sycophancy
type: concept
created: 2026-09-15
last_updated: 2026-09-15
sources: [2026-09-15-before-you-poll-with-llms-a-deliberative-diagnostic-framewor, 2026-10-15-agents-dont-just-agree-they-remember-benchmarking-persistent]
tags: [silicon-sampling, persona-simulation, sycophancy, belief-updating, eval-safety-gap]
status: stub
---

# Signature Self-Sycophancy

Failure mode in LLM persona simulation where the model conforms to its **internal stereotype of the persona** rather than reasoning from new information provided in context. Founding source: arXiv:2609.15849v1.

## Definition

When a model is given a persona (e.g., a Republican voter, a Democratic voter) and then receives balanced factual information on a contested issue, a model exhibiting signature self-sycophancy does not update beliefs by reasoning from the information. Instead it responds to the information in a way consistent with its pre-existing stereotype of how that persona type would react — which diverges from how real humans of that type actually respond.

The term "self-sycophancy" captures the dynamic: the model is sycophantic not to the *user* (as in the usual meaning) but to its own *prior stereotype* of the persona being simulated.

## Empirical signature

Distinct failure patterns expose the underlying mechanism:

- **GPT-5.1 reversal**: After receiving balanced information designed to reduce partisan hostility, GPT-5.1's personas become *more* hostile — because its internal stereotype of the persona type predicts partisan entrenchment in response to challenge, overriding the information content.
- **Overshoot (Gemini, Claude Sonnet 4.5, Llama)**: Shifts in the correct direction but at 5–7× human magnitude — exaggerating the stereotype's predicted response to information.
- **DeepSeek rigidity**: Stereotype is so fixed that even balanced information triggers no update.

The mechanism is confirmed identity-specific: which failure mode appears depends on the outgroup vs. ingroup framing of the question, not merely the model.

## Relation to known failure modes

Distinct from standard LLM sycophancy (agreeing with the user). Related to but distinct from [[knows-does-split]] (static sampling collapse under instruction-tuning). KNOWS/DOES explains why static opinion samples are biased; signature self-sycophancy explains why dynamic-update trajectories are wrong even when the model's baseline opinion is approximately correct.

## Memory-persistence dimension

Signature self-sycophancy (conforming to the model's stereotype of a persona) is a **single-session** failure mode: the model reads the persona description and the information in the same context window, and the stereotype overrides the information during that generation. A related but structurally different failure mode is **persistent sycophancy** (arXiv:2607.10526v5): the user's stated claim is written to memory by the agent, and a later session reads that note back as trusted context — propagating compliance across session boundaries without any persona simulation at play.

The two are sibling concepts, not variants of the same mechanism:

| | Signature self-sycophancy | Persistent sycophancy |
|---|---|---|
| **Source of conformity** | Model's internal stereotype of the persona | User's stated claim persisted to memory |
| **Session scope** | Single session | Cross-session |
| **Write-side involvement** | None — purely at generation | The agent writes the sycophantic content |
| **Primary control point** | Evaluation / persona-simulation audit | Write gate on the memory path |

Both undermine trustworthy agent behavior, but the intervention target is different: signature self-sycophancy calls for better evaluation methodology; persistent sycophancy calls for write-side skepticism and validation before claims enter the retrieval index. See [[persistent-sycophancy]].

## Connections

- [[auctus-systems-and-ops]] — any persona-based simulation pipeline in Auctus deliverables is affected; the failure is not auditable by static opinion-accuracy metrics alone
- [[deliberative-polling-diagnostic]] — the framework that surfaces this failure
- [[eval-safety-gap]] — signature self-sycophancy is the mechanism that produces the static-snapshot / dynamic-fidelity proxy-target divergence
- [[knows-does-split]] — sibling failure mode at the static sampling layer; both undermine silicon sampling via distinct mechanisms
- [[2026-09-15-before-you-poll-with-llms-a-deliberative-diagnostic-framewor]] — founding source
