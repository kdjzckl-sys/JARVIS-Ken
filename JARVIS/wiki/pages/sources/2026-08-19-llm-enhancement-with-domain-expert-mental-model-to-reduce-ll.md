---
title: "LLM Enhancement with Domain Expert Mental Model to Reduce LLM Hallucination with Causal Prompt Engineering"
type: source
created: 2026-08-19
last_updated: 2026-08-19
source_id: 2026-08-19-llm-enhancement-with-domain-expert-mental-model-to-reduce-ll
raw: raw/web/2026-08-19-llm-enhancement-with-domain-expert-mental-model-to-reduce-ll.md
author: unknown
published: unknown
url: https://arxiv.org/abs/2509.10818
sources: []
tags: [llm-hallucination, prompt-engineering, expert-knowledge, tacit-knowledge, causal-reasoning]
status: stub
---

# LLM Enhancement with Domain Expert Mental Model to Reduce LLM Hallucination with Causal Prompt Engineering

arXiv:2509.10818v2 (cs.AI). Abstract only. Paper #86 in the JARVIS multi-agent cluster. 18th Auctus delivery checklist surface (tacit expert knowledge encoding / EMM gate).

## Summary

When consequential decisions depend on knowledge that exists nowhere in writing, LLMs hallucinate not from retrieval failure but from *model absence* — the expert's decision logic was never recorded and therefore cannot be retrieved. RAG and knowledge-graph methods share a structural ceiling: they cannot supply what has never been recorded. The paper reconceptualizes this as a *model discovery problem* and proposes the **Causal Prompt Engineering (CPE)** framework.

CPE discovers and encodes a domain expert's decision logic as an **Expert Mental Model (EMM)** — a formal representation grounded in monotone Boolean and k-valued functions — and provides it as principled input to LLM reasoning. The EMM construction algorithm is four steps; three previously undeveloped prerequisite processes (factor formulation, factor monotonization, monotonicity-preserving hierarchical structuring) make elicitation tractable, reducing it from millions of combinations to a formally bounded set manageable by humans. Validated on: grant proposal evaluation, cybersecurity design, clinical diagnosis.

## Key claims

- **load-bearing**: RAG and KG have a structural ceiling — they cannot supply what was never recorded. Tacit expert knowledge requires a model discovery approach, not a retrieval approach.
- **load-bearing**: "Conditional error rates on true positives can approach 100% for plausible LLM-expert mismatches invisible to prior evaluation methods." The tacit-knowledge failure mode is invisible to prior evaluation and can be total.
- EMM construction is made tractable via three formalization steps (factor formulation / monotonization / hierarchical structuring) — reduces elicitation from millions of combinations to a bounded human-manageable set.
- Enables, for the first time, formal measurement of LLM hallucination when expert knowledge is entirely tacit. This is a new evaluation axis: D31 in [[agentic-evaluation]].

## Connections

- [[jarvis]] — JARVIS dispatches agents against domain-specific expert knowledge; tacit-knowledge hallucination is a live failure mode when no documents exist. CPE/EMM is a framework-level mitigation.
- [[auctus-systems-and-ops]] — Auctus client deliverables frequently encounter tacit expert knowledge (undocumented SOPs, institutional judgment calls). EMM encoding is a billable framework surface: elicit → encode → inject. 18th Auctus delivery checklist surface.
- [[causal-prompt-engineering]] — the framework introduced in this paper; prompt engineering grounded in monotone Boolean and k-valued functions for expert decision logic discovery.
- [[expert-mental-model]] — the EMM artifact: a formal, bounded representation of a domain expert's decision logic, constructed via the CPE framework.
- [[llm-knowledge-boundary]] — second source. The Gricean Retreat paper (paper #77) shows the boundary signal is latent; this paper addresses the harder case where the boundary is absolute — knowledge was never written and cannot be retrieved.
- [[agentic-evaluation]] — D31: formal hallucination measurement in the tacit-knowledge regime. The EMM paper establishes that this regime is both invisible to prior evaluation methods and can exhibit 100% conditional error rates.
- [[complementary-learning-systems]] — the CLS paper (arXiv:2604.27707) diagnosed the retrieval memory generalization ceiling; the EMM paper diagnoses a distinct, prior structural ceiling: knowledge absence before retrieval. Complementary angles on RAG's limits.
- [[conversational-memory]] — the RAG structural-ceiling claim here is additive to the existing 13-axis architecture in this concept hub.
