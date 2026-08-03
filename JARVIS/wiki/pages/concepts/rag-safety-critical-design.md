---
title: RAG Safety-Critical Design
type: concept
created: 2026-07-30
last_updated: 2026-07-30
sources: [2026-07-30-retrieval-augmented-generation-in-llms-for-mental-health-qua]
tags: [rag, safety-critical, classification, sensitivity, dmhi]
status: stub
---

# RAG Safety-Critical Design

Design principle for deploying RAG in safety-critical classification or triage tasks where a false negative (missed detection) is more costly than a false positive (false alarm).

## Core principle

**Sensitivity over specificity, with human-review routing for alarms.**

In safety-critical domains (mental health crisis detection, compliance triage, medical escalation, regulatory review), the correct design response to RAG-induced false alarms is not to suppress them — it is to route all flagged cases to a human reviewer rather than acting on the flag directly. A false alarm costs a human review step; a false negative costs a safety failure.

This makes the false-alarm trade-off acceptable as long as:
1. The downstream action on a flag is a human review (not an automated consequence).
2. The volume of false alarms doesn't overwhelm the review capacity.
3. Recall (sensitivity) on the true positive class increases — which RAG achieves in the founding study.

## Founding source

arXiv:2607.24817 ([[2026-07-30-retrieval-augmented-generation-in-llms-for-mental-health-qua]]): RAG tested in [[wysa]] DMHI chatbot across 6 LLMs on clinician-annotated crisis-intent data (self-harm, abuse, panic). RAG raised false alarms but improved classification recall, precision, accuracy, and F1. Authors characterize the trade-off as "consistent with safety-critical design principles that prioritize sensitivity." Abstract only.

## Relationship to existing RAG sources in the wiki

All prior RAG sources address retrieval-quality axes:
- [[conversational-memory]] — verbatim chunks vs. extracted artifacts, E-mem, GraphRAG, semantic enrichment, multimodal ingestion
- [[hybrid-retrieval]] — HNSW + GIN + RRF + Cross Encoder (retrieval precision)
- [[graphrag]] — entity-linked knowledge graph retrieval (multi-hop coverage)
- [[privacy-preserving-rag]] — retrieval-time PII sanitization

This concept addresses a different axis entirely: **the appropriate design response to RAG's sensitivity/specificity trade-off in high-stakes classification tasks.** It is orthogonal to all retrieval-quality interventions — the trade-off exists regardless of retrieval architecture.

## Application to Auctus client builds

Any Auctus multi-agent deliverable in a high-stakes domain (healthcare admin triage, compliance review, escalation routing) that uses a RAG-based classifier should apply this principle:
- If the classification triggers a human review, high recall + acceptable false alarms is the correct target metric.
- If the classification triggers an automated downstream action with no human gate, false alarms are directly costly — sensitivity-over-specificity no longer applies unconditionally.

The distinction between "flag → human review" and "flag → automated action" is a design decision, not a retrieval decision. It should be explicit in the system spec before tuning recall/precision.

## Application to JARVIS

JARVIS dispatch does not run safety-critical classification currently. Relevant if JARVIS ever includes a sentinel layer that flags agent outputs for human review (e.g., a compliance gate on Auctus client-facing outputs). In that context, high-recall RAG flagging with human-gated escalation would be the correct design.

## Related

- [[jarvis]] — entity; RAG system context
- [[auctus-systems-and-ops]] — entity; high-stakes client deliverable context
- [[wysa]] — entity; the DMHI product where this principle was empirically grounded
- [[conversational-memory]] — concept hub for RAG architecture
- [[ai-chatbot-regulation]] — regulatory context for mental-health AI deployments
