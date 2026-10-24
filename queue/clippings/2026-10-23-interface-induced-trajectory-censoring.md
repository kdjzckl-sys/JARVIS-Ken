---
source_id: 2026-10-23-interface-induced-trajectory-censoring
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-10-23-interface-induced-trajectory-censoring.md
queued: 2026-10-23 20:08:59
status: ingested
---

# Brief: Interface-Induced Trajectory Censoring

- **Source.** arXiv:2609.03966v3. Empirical study of tool-use evaluation failures: serving-stack interface mismatches cause zero-call reports despite models emitting call-shaped payloads.
- **Strongest claim.** Interface repair decouples from task success: parser fix increases tool executions from 10 to 16,844, yet "neither a shared programmatic-feedback evaluation nor a post-hoc common native function-calling evaluation detects a held-out success gain from repair." Measurement delta is real; outcome delta is zero.
- **Touches.** [[agentic-evaluation]], [[measurement-execution-gap]] (new stub).
- **If right, what changes.** Strengthens doubt about tool-use benchmark reliability; tool-use scores may measure interface conformance rather than reasoning. Adds evidence for layer-wise observability before attributing eval gaps to model weights.
- **Recommendation.** INGEST—empirically solid contribution to agent evaluation methodology. Actionable: conformance audits should precede tool-use benchmark interpretation.
