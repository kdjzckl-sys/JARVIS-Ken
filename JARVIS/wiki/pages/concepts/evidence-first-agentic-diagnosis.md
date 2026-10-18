---
title: Evidence-First Agentic Diagnosis
type: concept
created: 2026-10-16
last_updated: 2026-10-16
sources: [2026-10-16-llm-as-an-investigator-evidence-first-agentic-reasoning-for]
tags: [agentic-ai, diagnostic-reasoning, hypothesis-tracking, counterfactual-reasoning, interactive-diagnosis]
status: stub
---

# Evidence-First Agentic Diagnosis

Architecture pattern for interactive LLM diagnostic agents operating under incomplete symptom descriptions with multiple competing hypotheses. The core problem: symptoms alone do not uniquely identify a cause, and single-hypothesis reasoning produces premature commitment before discriminative evidence is gathered.

## Core structure (SIA, arXiv:2606.13220)

Three complementary reasoning behaviors coordinated through a **shared investigation state** — persistent record of all acquired evidence and live hypothesis registry:

1. **Diagnostic Reasoner** — decides what to elicit next; reassesses the interview as evidence accumulates
2. **Hypothesis Investigator** — maintains all competing hypotheses; updates relative plausibility with each new piece of evidence; never collapses to a single hypothesis prematurely
3. **Counterfactual Investigator** — generates questions whose answers would discriminate between competing hypotheses; the mechanism for avoiding premature commitment

**Final selection** requires cited evidence from the diagnostic dialogue plus a separate verification step. Unresolved alternatives are preserved as a first-class output — traceable record over black-box conclusion.

## Failure mode it addresses

**Premature commitment**: an agent converges on a plausible hypothesis before acquiring evidence that could rule out alternatives. Frequent when: symptoms are under-specified at first contact, multiple root causes produce identical presentation, or users provide plausible-but-misleading information.

## Relationship to other JARVIS cluster patterns

- **[[tree-of-thoughts]]** (D49/D50): ToT searches over solution paths; evidence-first diagnosis searches over hypothesis space. ToT asks "what's the best next reasoning step?"; counterfactual investigation asks "what question most reduces hypothesis uncertainty?". Complementary, not overlapping.
- **Programmatic memory** (D86 / [[programmatic-memory-agents]]): both maintain structured state across turns. PRO-LONG maintains a log of completed steps; SIA's investigation state maintains what is known and what remains competing.
- **JADE evidence-dependency gating** (D1 / [[agentic-evaluation]]): JADE validates that output conclusions don't rest on refuted premises; evidence-first diagnosis is the upstream architecture that prevents refuted premises from being adopted as hypotheses in the first place.

# TODO: source needed

Full paper text for:
- Specific accuracy/coverage numbers (abstract only ingested)
- Which of the three components contributes most (ablation results)
- Whether hypothesis coverage or oracle potential is the better proxy for JARVIS diagnostic agent quality

## Connections

- [[jarvis]] — incomplete-problem-description dispatch is the primary JARVIS application; counterfactual investigator is the missing component in current JARVIS agent dispatch
- [[auctus-systems-and-ops]] — diagnostic AI client builds (IT triage, workflow failure diagnosis); evidence-citation gate maps to Auctus objective-coherence requirement
- [[tree-of-thoughts]] — complementary: ToT for solution search, evidence-first for hypothesis discrimination
- [[agentic-evaluation]] — D90 in JARVIS cluster; SIA evaluated on 303-thread corpus with ReAct and ToT as baselines
