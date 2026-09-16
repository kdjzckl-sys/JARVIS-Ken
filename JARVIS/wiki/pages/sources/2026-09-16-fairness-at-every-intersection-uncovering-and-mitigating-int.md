---
title: "Fairness at Every Intersection: Uncovering and Mitigating Intersectional Biases in Multimodal Clinical Predictions"
type: source
created: 2026-09-16
last_updated: 2026-09-16
source_id: 2026-09-16-fairness-at-every-intersection-uncovering-and-mitigating-int
raw: raw/web/2026-09-16-fairness-at-every-intersection-uncovering-and-mitigating-int.md
author: unknown
published: 2024-12-01
url: https://arxiv.org/abs/2412.00606
sources: []
tags: [clinical-ai, fairness, bias, ehr, multimodal, healthcare]
status: draft
---

# Fairness at Every Intersection: Uncovering and Mitigating Intersectional Biases in Multimodal Clinical Predictions

arXiv:2412.00606v2 (cs.AI). Auto-clipped 2026-09-16. Auctus delivery surface #64. Paper #138 in JARVIS multi-agent cluster.

## Summary

Intersectional biases in automated clinical decision-making using Electronic Health Records (EHR) impose significant disparities in patient care and treatment outcomes. Conventional fairness approaches target single demographic attributes (race, gender, ethnicity) separately; this paper argues that approach fails for intersectional subgroups — groups formed at the intersection of multiple demographics — because bias patterns and data distributions differ at each intersection point, making single-attribute statistics statistically irrelevant when applied to subgroup cells.

The paper benchmarks intersectional subgroup-specific bias mitigation on two multimodal EHR datasets: MIMIC-Eye1 and MIMIC-IV ED. Multimodal EHR data (text + time series + tabular + events + images) adds a second layer of complexity: the influence on minority groups fluctuates across modalities, requiring per-modality analysis before claiming intersectional fairness. The approach learns a unified text representation from multimodal sources using pre-trained clinical language models: MedBERT, Clinical BERT, and Clinical BioBERT.

## Key claims

- **load-bearing**: "Rendering single-attribute mitigation strategies to intersectional subgroups becomes statistically irrelevant due to the varying distribution and bias patterns across these subgroups." — this invalidates most standard fairness evaluation pipelines for clinical AI.
- Sub-group-specific bias mitigation is robust across datasets, subgroups, and embeddings (MIMIC-Eye1 and MIMIC-IV ED cross-validated).
- Multimodal EHR inputs require per-modality fairness analysis: minority-group influence fluctuates across modalities.
- Clinical language models (MedBERT / Clinical BERT / Clinical BioBERT) provide the unified embedding backbone.
- Abstract only — specific quantitative results (subgroup-level F1, bias deltas, model comparisons) require the full paper.

## Connections

- [[auctus-systems-and-ops]] — entity; Auctus delivery surface #64 — any Auctus healthcare client build deploying clinical AI prediction (intake screening, risk stratification, triage routing) must implement intersectional subgroup fairness evaluation, not just per-attribute fairness; single-attribute mitigation is statistically invalid at intersectional subgroup cells; multimodal EHR inputs require per-modality fairness analysis before shipping; paper #138 in JARVIS cluster.
- [[healthcare-front-office]] — Auctus sub-vertical this directly addresses; intersectional bias in EHR-based predictions is a compliance and fairness risk for any independent practice or FQHC deploying AI-assisted clinical workflows.
- [[intersectional-bias]] — founding source for this concept; subgroup-level fairness as the correct granularity vs. single-attribute fairness.
- [[llm-implicit-bias]] — sibling concept; PRIME (arXiv:2511.06160) covers stereotype-congruent reasoning bias in deductive tasks; this paper covers demographic disparity in clinical EHR prediction — same problem space (social bias in AI), distinct axis (intersectional prediction vs. deductive reasoning).
- [[jarvis]] — entity; JARVIS agents dispatched on Auctus healthcare tasks are in scope for intersectional fairness requirements on any clinical AI component.
