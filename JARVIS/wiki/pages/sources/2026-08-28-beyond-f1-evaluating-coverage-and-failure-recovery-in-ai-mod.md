---
title: "Beyond F1: Evaluating Coverage and Failure Recovery in AI Model Security Scanners"
type: source
created: 2026-08-28
last_updated: 2026-08-28
raw: raw/web/2026-08-28-beyond-f1-evaluating-coverage-and-failure-recovery-in-ai-mod.md
source_id: 2026-08-28-beyond-f1-evaluating-coverage-and-failure-recovery-in-ai-mod
author: unknown
published: 2026-08-28
url: https://arxiv.org/abs/2608.27424
sources: []
tags: [ml-security, model-scanning, evaluation, supply-chain, auctus, jarvis]
status: stub
---

# Beyond F1: Evaluating Coverage and Failure Recovery in AI Model Security Scanners

arXiv:2608.27424v1 (cross-listed cs.AI). Abstract only.

## Summary

Controlled evaluation of three static ML artifact security scanners — ModelScan, ModelAudit, and Fickling — on a synthetic corpus of 170 Pickle and PyTorch artifacts spanning 145 specimen families (135 with binary security ground truth, 10 intentionally malformed without labels). The paper introduces explicit distinctions among non-N/A coverage, analysis completion, definitive security decisions, non-security findings, and unsupported outcomes — categories conventional F1-only reporting collapses into a single number.

## Key claims

- **`load-bearing`** ModelAudit produced definitive security decisions for all 135 labeled families (100%); Fickling for 110 (81.5%); ModelScan for 67 (49.6%). Conditional on making a definitive judgment, ModelScan achieved 100% precision, recall, and F1 — a result that is technically correct and practically misleading.
- Fickling added no unique true-positive families beyond those already found by the combination of ModelAudit and ModelScan — zero incremental detection value despite 81.5% coverage.
- For the 48 malicious families where ModelScan failed to complete analysis, both ModelAudit and Fickling generated detections consistent with ground truth — ModelScan's coverage gap is real, not a false alarm.
- The authors explicitly separate "judgment accuracy" from "judgment availability" as orthogonal evaluation dimensions. Reporting only the former masks scanner reliability in the field.

## Quotes worth preserving

> "These findings underscore the need to separate judgment accuracy from judgment availability, as well as incremental detection coverage from tool-level redundancy."

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery checklist surface #32: any client deployment involving serialized ML models (PyTorch/Pickle) needs a scanner that achieves high unconditional coverage, not just high conditional F1; ModelAudit is the empirically dominant choice on this benchmark
- [[jarvis]] — JARVIS supply-chain security surface: if any agent or tool call loads or evaluates a serialized model, the scanner choice matters; ModelAudit outperforms ModelScan on coverage
- [[eval-safety-gap]] — direct security-domain instance: F1 conditional on coverage is the proxy; unconditional detection rate (coverage × conditional precision) is the true target; "100% F1 at 49.6% coverage" is the clearest example yet of Goodhart's law in evaluation reporting
- [[ml-model-security-scanning]] — founding source for this concept
