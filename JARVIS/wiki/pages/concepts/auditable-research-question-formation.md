---
title: Auditable Research Question Formation
type: concept
created: 2026-07-31
last_updated: 2026-07-31
sources: [2026-07-31-firstresearch-auditable-question-formation-for-llm-scientifi]
tags: [research-agents, scientific-discovery, ai-evaluation, question-formation]
status: stub
---

# Auditable Research Question Formation

The discipline of structuring LLM-generated research questions to expose their mechanism, falsifiability, and failure-update logic *before* downstream research execution. Contrasts with the default LLM behavior: generating plausible-sounding questions without auditable reasoning.

## The Research Question Certificate (FirstResearch)

Founding source: arXiv:2607.05682 (FirstResearch, paper #51 in the JARVIS multi-agent cluster).

A Research Question Certificate records seven elements:
1. **Primitive definitions** — what terms mean precisely in this context
2. **Assumptions** — what must be true for the question to be well-formed
3. **Mechanism model** — the causal story linking inputs to outputs
4. **Tension or contradiction** — the scientific gap that motivates the question
5. **Falsifiable hypothesis** — a claim that can, in principle, be shown wrong
6. **Minimal decisive test** — the least-cost experiment that settles the hypothesis
7. **Failure update rule** — what changes to the question if the test returns negative

The certificate makes the proposed question inspectable before any downstream compute (literature synthesis, experiment design, report generation) is committed.

## Performance evidence

Certificate-only scoring: 4.90/5 (DeepSeek), 4.88/5 (Gemini). Without certificates: <1/5 under both judges. Evaluated on 10 LLM-agent research topics vs baselines from AI co-scientist, Agent Laboratory, and AI Scientist-v2. Preliminary — LLM judges only; no human expert evaluation.

## Why it matters for JARVIS

JARVIS research agents (ford, vision, berkshire, mercedes) generate research questions as implicit starting points, not structured artifacts. Applying certificate-style prompting adds a pre-dispatch auditability gate that prevents plausible-but-uninspectable questions from consuming downstream execution budget without a defined failure-update path.

## Related

[[agentic-evaluation]] — 16th dimension: pre-execution question-formation auditability (orthogonal to all 15 prior dimensions)

[[prescience]] — AI-generated research less novel than human-authored; auditable question formation is an upstream fix for the question-quality deficit

[[jarvis]] — the operating environment where this applies (research agents ford, vision, berkshire, mercedes)

[[auctus-systems-and-ops]] — client research deliverables downstream of question formation; the certificate sharpens the quality floor
