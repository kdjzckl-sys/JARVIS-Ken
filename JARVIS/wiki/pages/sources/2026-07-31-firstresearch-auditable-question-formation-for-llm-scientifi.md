---
title: "FirstResearch: Auditable Question Formation for LLM Scientific Discovery Agents"
type: source
created: 2026-07-31
last_updated: 2026-07-31
sources: []
source_id: 2026-07-31-firstresearch-auditable-question-formation-for-llm-scientifi
raw: raw/web/2026-07-31-firstresearch-auditable-question-formation-for-llm-scientifi.md
author: unknown
published: 2026-07-31
url: https://arxiv.org/abs/2607.05682
tags: [ai-research, scientific-discovery, research-agents, agentic-evaluation]
status: draft
---

# FirstResearch: Auditable Question Formation for LLM Scientific Discovery Agents

arXiv:2607.05682v2 (cs.AI). Auto-clipped from arXiv cs.AI feed 2026-07-31. Abstract only — full paper not clipped. Code at https://github.com/louiswang524/FirstResearch. Paper #51 in the JARVIS multi-agent cluster.

## Summary

LLM scientific discovery agents increasingly handle ideation, literature synthesis, experiment planning, and report generation — but their proposed research questions remain difficult to audit: plausible-sounding without exposing the mechanism, falsifier, or assumption a scientist should inspect before committing downstream compute. FirstResearch addresses this by making the question-formation step produce a structured **Research Question Certificate**: a record of primitive definitions, assumptions, mechanism model, tension or contradiction, falsifiable hypothesis, minimal decisive test, and failure update rule. The certificate makes the proposed question inspectable *before* downstream execution.

Evaluated on 10 LLM-agent research topics against baselines from AI co-scientist, Agent Laboratory, and AI Scientist-v2 using a DeepSeek-blind-judge protocol. An independent Gemini-2.5-Flash rescore preserves the system-level ranking (Pearson r = 0.865 on average score). One-repeat ablation isolates the certificate-centered core as the dominant component.

## Key claims

- **`load-bearing`**: Certificate-only scoring reaches 4.90/5 (DeepSeek) and 4.88/5 (Gemini); removing certificates drops below 1/5 under both judges. The certificate-centered core is the dominant component — without it the system collapses.
- FirstResearch scores 4.86/5 vs 4.38/5 for the strongest baseline (DeepSeek). Gemini confirms ranking; Pearson agreement 0.865 on average score.
- Authors' narrow claim: "explicit derivation constraints are a promising mechanism for making LLM-generated scientific questions more auditable." Not a general-superiority claim — targeted to question-formation.
- **Caveat**: LLM judges, not human domain experts. Preliminary. 10-topic evaluation; small sample.

## Quotes worth preserving

> "the first research question they propose can remain difficult to audit: it may sound plausible without exposing the mechanism, falsifier, or assumption that a scientist should inspect"

> "explicit derivation constraints are a promising mechanism for making LLM-generated scientific questions more auditable"

## Connections

[[jarvis]] — JARVIS research agents (ford, vision, berkshire, mercedes) generate research questions as implicit starting points, not structured artifacts. The Research Question Certificate (definitions → assumptions → mechanism → tension → falsifiable hypothesis → minimal decisive test → failure update rule) is directly applicable as a pre-dispatch quality gate on outbound research questions.

[[auctus-systems-and-ops]] — Auctus research-agent deliverables (mercedes gap briefs, bmw target analyses) are downstream of question formation. A falsifiable question with an explicit failure-update rule tightens the client deliverable quality floor — the question itself becomes auditable before any research compute is committed.

[[agentic-evaluation]] — 16th evaluation dimension: pre-execution question-formation auditability. Orthogonal to all 15 prior dimensions (which evaluate output evidence-grounding, reasoning process, retrieval capability, component-pairing, social bias, capability ceilings, calibration, and ethical impact after questions are already posed).

[[auditable-research-question-formation]] — founding source for this concept.

[[prescience]] — PreScience (arXiv:2602.20459, paper #31) finds AI-generated research systematically less diverse and less novel than human-authored research. FirstResearch targets the upstream condition: if the question is not mechanistically grounded and falsifiable, the downstream research is structurally constrained. Complementary axes — PreScience on output novelty deficit; FirstResearch on input question auditability deficit.
