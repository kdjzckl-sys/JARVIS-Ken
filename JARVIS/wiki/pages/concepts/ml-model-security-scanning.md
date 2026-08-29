---
title: ML Model Security Scanning
type: concept
created: 2026-08-28
last_updated: 2026-08-28
sources: [2026-08-28-beyond-f1-evaluating-coverage-and-failure-recovery-in-ai-mod]
tags: [ml-security, model-scanning, supply-chain, pickle, pytorch, evaluation]
status: stub
---

# ML Model Security Scanning

Static analysis of serialized ML artifacts (Pickle, PyTorch `.pt`/`.bin`, ONNX, SafeTensors) to detect executable or otherwise unsafe content before a model is loaded into a runtime. The canonical threat: a malicious actor embeds arbitrary code execution inside a Pickle-serialized model file; loading the file with standard PyTorch triggers the payload.

## Key tools (as of 2026-08-28)

- **ModelAudit** — 100% coverage on the 135-family controlled benchmark; 100% conditional F1. Best unconditional detection rate. **`load-bearing`**
- **Fickling** — 81.5% coverage; no unique true-positive families beyond ModelAudit + ModelScan combined. Zero incremental value when used alongside ModelAudit.
- **ModelScan** — 49.6% coverage; 100% conditional precision/recall/F1. Technically perfect on cases it decides; misses half the specimen families entirely.

## The coverage vs. accuracy distinction

The founding source (arXiv:2608.27424) establishes that conventional F1 reporting collapses two orthogonal dimensions:

1. **Coverage / judgment availability** — does the scanner produce a definitive verdict at all? A scanner that returns "unsupported" or fails to complete analysis on half the corpus can still achieve 100% F1 on the half it does assess.
2. **Conditional accuracy** — given a verdict, is it correct?

**Unconditional detection rate = coverage × conditional recall.** ModelScan: 49.6% × 100% = 49.6% effective recall. ModelAudit: 100% × (stated as complete for all families). The gap is not noise.

This is the [[eval-safety-gap]] pattern instantiated in supply-chain security: F1 is the proxy, unconditional detection is the target.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery checklist surface #32; scanner selection is a deliverable-quality gate for any Auctus client build that loads serialized models
- [[jarvis]] — JARVIS supply-chain surface; applies if any JARVIS agent or MCP tool loads PyTorch/Pickle artifacts
- [[eval-safety-gap]] — proxy-target divergence in security evaluation; founding case where a "100% F1" claim coexists with 49.6% real-world coverage
- [[2026-08-28-beyond-f1-evaluating-coverage-and-failure-recovery-in-ai-mod]] — founding source
