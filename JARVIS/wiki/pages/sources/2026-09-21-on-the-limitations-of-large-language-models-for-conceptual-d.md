---
title: "On the Limitations of Large Language Models for Conceptual Database Modeling"
type: source
created: 2026-09-21
last_updated: 2026-09-21
sources: []
raw: raw/web/2026-09-21-on-the-limitations-of-large-language-models-for-conceptual-d.md
source_id: 2026-09-21-on-the-limitations-of-large-language-models-for-conceptual-d
author: unknown
published: 2026-05 (v2 replace announcement)
url: https://arxiv.org/abs/2605.11986
tags: [llm-evaluation, database-modeling, prompt-engineering, eval-safety-gap, agentic-evaluation]
status: draft
---

# On the Limitations of Large Language Models for Conceptual Database Modeling

arXiv:2605.11986v2 (cs.AI). Auto-clipped 2026-09-21. Abstract only.

## Summary

Evaluates three LLMs on Entity-Relationship (ER) diagram generation from natural language requirements using three prompting techniques: Zero-Shot, Chain of Thought (CoT), and CoT+Verifier. Requirements scenarios are applied at progressively increasing complexity levels. Qualitative analysis compares generated diagrams against structural and semantic adherence criteria. Consistent finding: LLM reliability degrades as requirement complexity increases, with rising inconsistencies, ambiguities, and constraint-representation failures. CoT+Verifier improves on Zero-Shot but does not close the complexity gap. D68 in [[agentic-evaluation]]. 27th instance of [[eval-safety-gap]]. Auctus delivery surface #72. Paper #146 in JARVIS multi-agent cluster.

## Key claims

- LLMs show "reasonable performance in less complex scenarios" but reliability decreases as requirements complexity increases.
- Failure modes at high complexity: inconsistencies, ambiguities, and failures to represent constraints — systematic degradation, not random noise.
- **load-bearing**: "the cost of validation may offset the apparent productivity gains" — the overhead of reviewing and correcting LLM-generated ER diagrams at high complexity erodes the efficiency case for the automation.
- Three prompting techniques tested across three LLMs with the same requirements scenario at progressively increasing complexity. Abstract only — specific LLM identities, quantitative accuracy metrics, and complexity-level definitions not available here.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #72: any Auctus client build using LLMs to translate natural language requirements into structured data models, API schemas, or workflow specifications must account for the reliability-complexity degradation curve; low-complexity scenarios admit LLM automation; high-complexity specifications require human-in-the-loop validation whose cost may offset the automation benefit; CoT+Verifier is the highest-performing available technique but does not close the gap at high complexity; paper #146 in JARVIS cluster
- [[jarvis]] — the JARVIS agent pipeline ingests natural language tasks and produces structured plans; reliability-complexity degradation is relevant to prompt design for high-complexity dispatch tasks
- [[agentic-evaluation]] — D68; first evaluation dimension in the wiki cluster for software-engineering structured-output generation (ER diagrams from NL requirements); proxy = performance in simple-scenario NL-to-ER generation; target = fidelity to constraints and structural consistency in complex scenarios
- [[eval-safety-gap]] — 27th instance; simple-scenario LLM performance (proxy) vs. complex-scenario constraint fidelity (target); the degradation is systematic and complexity-correlated
- [[er-diagram-generation]] — founding source; LLM-generated ER diagrams from NL requirements; Zero-Shot / CoT / CoT+Verifier prompting; three-LLM comparison; qualitative evaluation; abstract only
