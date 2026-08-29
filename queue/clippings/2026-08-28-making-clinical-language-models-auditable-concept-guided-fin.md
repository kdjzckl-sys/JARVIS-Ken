---
source_id: 2026-08-28-making-clinical-language-models-auditable-concept-guided-fin
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-08-28-making-clinical-language-models-auditable-concept-guided-fin.md
queued: 2026-08-28 20:16:48
status: ingested
---

# Brief: CAST—Clinical Model Auditability via Artifact Suppression

- **Source.** arXiv:2608.27397v1, clipped 2026-08-28. Proposes CAST (Concept-guided Artifact Suppression Tuning) for auditable clinical language models using Sparse Autoencoders.
- **Strongest claim.** "Clinical language models can achieve strong in-hospital accuracy yet fail under deployment shifts because they exploit note-specific artifacts (e.g., templates, separators, boilerplate) that do not reflect patient state." CAST suppresses these via SAE latents + residual subtraction during fine-tuning, then provides per-concept audit trails.
- **Touches.** [[auctus-systems-and-ops]], [[eval-safety-gap]]; new territory—[[clinical-language-models]], [[model-auditability]], [[sparse-autoencoders]].
- **If right, what changes.** Strengthens [[eval-safety-gap]] with a concrete tuning-phase solution for model robustness in regulated domains. Existing eval gatekeeping insufficient; artifact suppression must happen at training time.
- **Recommendation.** INGEST—novel framework, peer-reviewed, healthcare vertical in Auctus pipeline (1.3%), addresses real deployment failure mode.

INGESTED ? 2026-08-28-making-clinical-language-models-auditable (touched 4 pages)
