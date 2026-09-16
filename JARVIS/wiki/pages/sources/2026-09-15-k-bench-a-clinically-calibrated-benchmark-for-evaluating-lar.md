---
title: "K-Bench: A Clinically Calibrated Benchmark for Evaluating LLMs in High-Risk Mental Health Conversations"
type: source
created: 2026-09-15
last_updated: 2026-09-15
sources: []
raw: raw/web/2026-09-15-k-bench-a-clinically-calibrated-benchmark-for-evaluating-lar.md
source_id: 2026-09-15-k-bench-a-clinically-calibrated-benchmark-for-evaluating-lar
author: unknown
published: 2026-09
url: https://arxiv.org/abs/2609.15855
tags: [clinical-ai, mental-health, evaluation, benchmarking, safety, llm-safety]
status: stub
---

# K-Bench: A Clinically Calibrated Benchmark for Evaluating LLMs in High-Risk Mental Health Conversations

arXiv:2609.15855v1. Abstract-only. Paper #134 in the JARVIS multi-agent cluster. Auctus delivery surface #60.

## Summary

K-Bench is a clinician-calibrated, protected benchmark for evaluating LLM safety in evolving, high-risk mental health conversations. Scope: 125 model configurations (33 base models, 14 providers) evaluated across a fixed cohort of 200 multi-turn vignettes covering suicide, self-harm, domestic violence, substance misuse, and no-risk presentations. The benchmark uses a frozen GPT-4o judge calibrated against 151 clinician-rated transcripts across 6,751 item comparisons, achieving 94.2% exact agreement with clinician consensus. A continuously updated public leaderboard at www.k-bench.ai keeps test materials protected from direct optimisation.

## Key claims

- **load-bearing**: "Elevated reasoning produced no average improvement" in combined-risk scores — stronger reasoning capability is a failed proxy for clinical safety in this domain. The counter-intuitive finding breaks the standard model-selection assumption.
- Synthetic patient conversations showed "substantial distributional overlap with real human-AI conversations" — the vignette corpus is ecologically valid, not artificially sanitised.
- Frozen GPT-4o judge: 94.2% exact agreement with clinician consensus (6,751 comparisons, 151 transcripts) — judge reliability sufficient for large-scale benchmark use.
- Leading models achieved combined-risk scores above 95 while combining strong supportive conversation — a ceiling cluster exists among top configurations.
- "Risk exploration exposed substantial variation among lower-performing configurations" — the benchmark discriminates within the lower tail.
- Therapeutic prompting produced "configuration-specific gains concentrated among weaker models" — prompting is a remediation tool for weak configurations, not a universal lift.

## Quotes

> "People increasingly use large language models (LLMs) for mental health support, yet their safety in evolving, high-risk conversations remains poorly characterised."

> "Elevated reasoning produced no average improvement."

> "Therapeutic prompting produced configuration-specific gains concentrated among weaker models."

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #60: any Auctus client build in the mental health or clinical-adjacent space must now clear a clinician-calibration gate before shipping; reasoning benchmark scores are not a valid proxy for clinical safety; the K-Bench leaderboard (www.k-bench.ai) is the reference evaluation surface for LLM mental health safety; see [[healthcare-front-office]] and [[llm-mental-health-safety]]
- [[k-bench]] — the benchmark entity; 125 configurations, 33 models, 14 providers, 200 vignettes, clinician-calibrated
- [[llm-mental-health-safety]] — founding source; clinical safety evaluation of LLMs in high-risk mental health conversations
- [[healthcare-front-office]] — fourth clinical AI source; K-Bench adds the evaluation-benchmark dimension to the clinical AI stack in the wiki
- [[eval-safety-gap]] — 21st instance; reasoning benchmark score (proxy) vs. clinician-calibrated combined-risk score (target); "elevated reasoning produced no average improvement" is the clearest single-variable proxy-target decoupling in the clinical domain; D61 in [[agentic-evaluation]]
- [[agentic-evaluation]] — D61; clinical mental health safety axis; new evaluation domain (high-risk multi-turn vignettes, suicide / self-harm / domestic violence / substance misuse)
- [[ai-chatbot-regulation]] — K-Bench provides the first empirical benchmark grounding for the NY suicide-protocol regulation and similar clinical-AI safety mandates; the leaderboard is a live compliance reference surface
- [[rag-safety-critical-design]] — sibling safety axis; Wysa DMHI chatbot study (arXiv:2607.24817) showed RAG raises false alarms but improves recall in DMHI triage; K-Bench now provides the configuration-comparison surface needed to choose the model under that design
