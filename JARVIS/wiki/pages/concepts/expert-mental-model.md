---
title: Expert Mental Model (EMM)
type: concept
created: 2026-08-19
last_updated: 2026-08-19
sources: [2026-08-19-llm-enhancement-with-domain-expert-mental-model-to-reduce-ll]
tags: [tacit-knowledge, expert-knowledge, llm-hallucination, knowledge-elicitation]
status: stub
---

# Expert Mental Model (EMM)

A formal, bounded representation of a domain expert's decision logic, constructed via the [[causal-prompt-engineering]] (CPE) framework. Grounded in the theory of monotone Boolean and k-valued functions. Founding source: arXiv:2509.10818 (paper #86 in the JARVIS multi-agent cluster).

An EMM encodes what cannot be retrieved — expert judgment that was never written down. Once constructed, it is provided as principled input to LLM reasoning, supplying the decision logic that RAG and KG methods structurally cannot.

Construction algorithm: four steps, requiring three prerequisite processes previously undeveloped for novel domains — factor formulation, factor monotonization, monotonicity-preserving hierarchical structuring. These reduce elicitation from millions of combinations to a formally bounded, human-manageable set.

Validated on: grant proposal evaluation, cybersecurity design, clinical diagnosis.

## Design implications

For [[auctus-systems-and-ops]] client deliverables: when a client's critical workflow depends on undocumented institutional judgment, EMM construction is the billable step before any LLM integration. Skipping it produces the tacit-knowledge hallucination failure: up to 100% conditional error on true positives.

For [[jarvis]] dispatch: any agent task that requires domain-expert judgment on a topic with no written corpus is in the EMM-required zone. Detecting this requires scoping the corpus coverage before committing to a retrieval-based approach.

## Related

- [[causal-prompt-engineering]] — the framework that discovers and encodes an EMM
- [[llm-knowledge-boundary]] — the Gricean Retreat paper shows the latent boundary signal exists; EMM addresses the case where the boundary is absolute (knowledge never recorded)
- [[agentic-evaluation]] — D31: EMM paper enables formal measurement of hallucination in the tacit-knowledge regime
- [[complementary-learning-systems]] — prior structural ceiling (retrieval generalizes by lookup, not by rules); EMM addresses the upstream ceiling (knowledge never available to retrieve)
- [[auctus-systems-and-ops]] — 18th delivery checklist surface: tacit expert knowledge encoding gate
- [[jarvis]] — dispatch risk surface when no corpus exists for domain-expert judgment
