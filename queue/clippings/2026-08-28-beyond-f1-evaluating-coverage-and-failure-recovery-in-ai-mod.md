---
source_id: 2026-08-28-beyond-f1-evaluating-coverage-and-failure-recovery-in-ai-mod
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-08-28-beyond-f1-evaluating-coverage-and-failure-recovery-in-ai-mod.md
queued: 2026-08-28 20:06:44
status: ingested
---

# Brief: Static Security Scanners for ML Artifacts: Coverage Trumps Accuracy

- **Source.** arXiv:2608.27424v1 (cs.AI); evaluates ModelScan, ModelAudit, and Fickling on 170 synthetic ML artifacts (Pickle, PyTorch); 135 labeled, 10 malformed; published 2026-08-28.

- **Strongest claim.** "The need to separate judgment accuracy from judgment availability": ModelScan achieved 100% F1 conditional on completing analysis (49.6% coverage), but ModelAudit's 100% decision rate matters more for security tooling. This distinction—definitive-decision rate vs. conditional precision/recall—is the paper's core methodological contribution.

- **Touches.** New territory ? would create stubs for [[ml-artifact-security]], [[security-tool-evaluation]].

- **If right, what changes.** Additive ? establishes coverage-vs-accuracy framework for security tool evaluation; no existing wiki claim contradicted.

- **Recommendation.** INGEST. Clear methodological value (coverage ≠ accuracy for security) + empirical benchmark on three production tools. Relevant to Kenneth's security-eval stack (Ultron domain) and JARVIS's broader eval layer.

INGESTED ? 2026-08-28-ml-artifact-security-scanner-eval (touched 2 pages + created 2 new stubs)
