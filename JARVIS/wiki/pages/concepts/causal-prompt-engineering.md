---
title: Causal Prompt Engineering (CPE)
type: concept
created: 2026-08-19
last_updated: 2026-08-19
sources: [2026-08-19-llm-enhancement-with-domain-expert-mental-model-to-reduce-ll]
tags: [prompt-engineering, tacit-knowledge, llm-hallucination, expert-knowledge, causal-reasoning]
status: stub
---

# Causal Prompt Engineering (CPE)

A prompt engineering framework for discovering and encoding a domain expert's decision logic as an [[expert-mental-model]] (EMM) and providing it as principled input to LLM reasoning. Founding source: arXiv:2509.10818 (paper #86 in the JARVIS multi-agent cluster).

Grounded in the theory of monotone Boolean and k-valued functions. Addresses the tacit-knowledge hallucination failure mode: when consequential decisions depend on knowledge that exists nowhere in writing, RAG and KG methods share a structural ceiling — they cannot supply what was never recorded. CPE reconceptualizes this as a model discovery problem.

Key technical contributions:
- Formalizes three prerequisite processes previously undeveloped for novel domains: factor formulation, factor monotonization, monotonicity-preserving hierarchical structuring.
- Four-step EMM construction algorithm that reduces elicitation from millions of combinations to a tractable, formally bounded set manageable by humans.
- Enables formal measurement of LLM hallucination when expert knowledge is entirely tacit — a new evaluation capability (D31 in [[agentic-evaluation]]).

## Distinction from standard prompt engineering

Standard prompt engineering works with knowledge that exists in text. CPE works upstream: it discovers the expert's mental model first, then encodes it, then uses it to prompt. The distinction matters because without the EMM step, an LLM filling a gap in a tacit-knowledge domain will hallucinate a plausible-but-wrong expert decision — and that failure is invisible to prior evaluation methods.

## Related

- [[expert-mental-model]] — the artifact CPE produces
- [[llm-knowledge-boundary]] — prior work on knowledge boundary detection; CPE handles the absolute-boundary case
- [[agentic-evaluation]] — D31: formal tacit-knowledge hallucination measurement
- [[auctus-systems-and-ops]] — 18th delivery checklist surface; EMM elicitation before LLM integration in tacit-knowledge client workflows
- [[jarvis]] — dispatch design: distinguish corpus-covered from corpus-absent domain expert judgment before choosing retrieval vs. EMM paths
