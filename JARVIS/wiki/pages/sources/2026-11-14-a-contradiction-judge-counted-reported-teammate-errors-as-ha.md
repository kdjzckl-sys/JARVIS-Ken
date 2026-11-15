---
title: "A Contradiction Judge Counted Reported Teammate Errors as Hallucinations: An Assertion-Aware Re-Score of One Multi-Agent LLM Harness"
type: source
created: 2026-11-14
last_updated: 2026-11-14
sources: []
raw: raw/web/2026-11-14-a-contradiction-judge-counted-reported-teammate-errors-as-ha.md
source_id: 2026-11-14-a-contradiction-judge-counted-reported-teammate-errors-as-ha
author: unknown
published: 2026-11-14
url: https://arxiv.org/abs/2606.21666
tags: [multi-agent, hallucination, llm-judge, agentic-evaluation, eval-safety-gap]
status: draft
---

# A Contradiction Judge Counted Reported Teammate Errors as Hallucinations

arXiv:2606.21666v2 (cs.AI). Version 2 replaces and withdraws the contamination claim from preprint v1. Abstract only.

## Summary

Standard LLM judges that score hallucination flag any output statement contradicting a reference fact. In multi-agent systems, agents quote and dispute each other's claims — so such a judge can count a *correct report of a teammate's error* as a hallucination. This paper re-scores an earlier multi-agent harness under an assertion-aware analysis plan: each of six facts in 1,832 outputs is labeled as asserted-wrong, attributed-to-another-source, asserted-correct, or absent; only *asserted-wrong* counts as hallucination.

v1 preprint result (withdrawn): broadcasting raised hallucination rate 0.492 → 0.658 (+34%, labeled "contamination"). Those runs cannot be re-scored.

v2 assertion-aware result: broadcast effect on the corrected harness was **-0.0208 (95% CI [-0.0458, +0.0041])** across 10 Full-Broadcast trials — not distinguishable from zero. Reports of a teammate's wrong value accounted for nearly all of the apparent Haiku travel effect under mention-based scoring (+0.1996 mention-scored vs. −0.0208 assertion-scored).

Additional findings:
- With Llama agents, only 2 of 40 teammate outputs asserted the wrong destination.
- One of twelve Claude judge-prompt combinations gave an asserted increase: Sonnet 4.6, one paraphrase: +0.0246 (95% CI [+0.0055, +0.0436]).
- In 40 new trials per arm judged by Claude models, the asserted difference was −0.0505 when both judges agreed and +0.0161 (95% CI [+0.0024, +0.0299]) when either did.
- Equivalence to zero holds only within a post hoc margin of ±0.0663 under the analysis plan's prompt.

Main limit: judge labels have no human validation; 120-output human-label validation pending. Results come from one harness with 13 hand-written scenarios — effect-size shares do not transfer to other systems.

## Key claims

- **load-bearing**: Under assertion-aware scoring in a multi-agent LLM harness, the broadcast effect on own-asserted hallucination was −0.0208 (95% CI [−0.0458, +0.0041]) — not distinguishable from zero across 10 Full-Broadcast trials.
- Mention-based scoring reproduced the apparent broadcast effect (+0.1996); assertion-aware scoring did not. The difference is entirely explained by agents correctly reporting a teammate's wrong value.
- The original v1 contamination claim (+34%) has been formally withdrawn; those runs cannot be retroactively scored.
- One of twelve Claude judge-prompt combinations (Sonnet 4.6, one paraphrase) gave a positive asserted increase (+0.0246, narrowly above zero) — judge-prompt choice is itself a variable.

## Connections

[[auctus-systems-and-ops]] — entity hub (Auctus delivery surface #152)
[[agentic-evaluation]] — D138 in the multi-agent evaluation cluster
[[eval-safety-gap]] — 58th instance: proxy = mention-scored hallucination rate; target = own-assertion hallucination rate; judge scoring mode drives the gap
[[harness-induced-belief-divergence]] — judge-scoring-mode axis: judge prompt, not agent behavior, determined the apparent broadcast effect
[[assertion-aware-hallucination-scoring]] — founding source for this concept
[[jarvis]] — JARVIS fleet implication below

## JARVIS fleet implication

Multi-agent harnesses in JARVIS where agents inspect and quote each other's outputs (any verification loop where one agent reports another agent's error) will appear to have elevated hallucination rates under a standard contradiction judge. Before interpreting any judge-scored hallucination rate from a JARVIS multi-agent run:
1. Check whether the judge's scoring mode is mention-based or assertion-based.
2. A mention-based judge counts a correct report of a peer agent's wrong output as a hallucination — inflating the apparent rate.
3. Use assertion-aware prompting (label whether the agent *claims* the fact is true vs. *attributes* it to a source) before concluding contamination.
D138 in [[agentic-evaluation]]. Paper #227 in JARVIS cluster.
