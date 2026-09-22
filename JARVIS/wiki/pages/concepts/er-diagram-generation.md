---
title: ER Diagram Generation
type: concept
created: 2026-09-21
last_updated: 2026-09-21
sources: [2026-09-21-on-the-limitations-of-large-language-models-for-conceptual-d]
tags: [database-modeling, llm-evaluation, prompt-engineering, software-engineering]
status: stub
---

# ER Diagram Generation

Automated generation of Entity-Relationship (ER) diagrams from natural language requirements using LLMs, as a subclass of structured-output generation from unstructured text. Relevant to any workflow that converts business requirements to a data model or API schema.

## LLM capability profile (abstract-only, arXiv:2605.11986)

Three LLMs evaluated with Zero-Shot, Chain of Thought, and CoT+Verifier prompting across progressively complex requirements scenarios.

- Low complexity: reasonable performance across all prompting techniques.
- High complexity: systematic degradation — inconsistencies, ambiguities, and constraint-representation failures increase.
- **CoT+Verifier** is the highest-performing technique but does not close the complexity gap.
- Validation cost at high complexity may offset apparent productivity gains.

# TODO: source needed — full paper details (LLM identities, quantitative metrics, complexity-level definitions)

## Connections

- [[auctus-systems-and-ops]] — direct delivery relevance: Auctus NL-to-schema tasks face the same reliability-complexity degradation; human-in-the-loop validation required at high complexity
- [[eval-safety-gap]] — simple-scenario performance is a structurally insufficient proxy for complex-scenario fidelity; founding case in the software-engineering domain
- [[agentic-evaluation]] — D68; founding dimension for NL-to-structured-output evaluation in the JARVIS cluster
