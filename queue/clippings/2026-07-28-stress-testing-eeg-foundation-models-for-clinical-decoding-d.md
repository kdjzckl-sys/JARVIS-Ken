---
source_id: 2026-07-28-stress-testing-eeg-foundation-models-for-clinical-decoding-d
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-07-28-stress-testing-eeg-foundation-models-for-clinical-decoding-d.md
queued: 2026-07-29 00:20:29
status: ingested
---

# Brief: Stress-Testing EEG Foundation Models for Clinical Decoding

- **Source.** arXiv:2607.24519v1 (cs.AI, cross-announce). Benchmarks six pretrained EEG foundation models (REVE, LaBraM, EEGMamba, CBraMod, BENDR, BIOT) on five clinical tasks using proper controls: random initialization, label permutation, classical-feature comparison.

- **Strongest claim.** "Dataset identity is readily decoded from frozen embeddings (AUROC 1.000 at PCA-50), whereas the same PCA-50 pipeline decodes Korean diagnosis at 0.528." — suggesting dataset shift, not clinical signal, is what models capture. Randomly initialized encoders outperform pretrained REVE on diagnosis (0.659 vs 0.570).

- **Touches.** New territory — would create stubs for: [[foundation-model-evaluation]]. No connection to existing entities.

- **If right, what changes.** Additive to foundation model robustness literature, but Kenneth's wiki has no coverage of clinical AI, biomedical domains, or non-agent foundation model evaluation.

- **Recommendation.** FLAG — orphan source. Paper is technically solid but domain-specific (clinical EEG) with no clear entity link to Auctus (AI consulting), Alt. Ego (identity platform), or JARVIS (agents). Stubbing [[foundation-model-evaluation]] just to hold this one paper would create wiki rot.

---

**FLAGGED — guardrail #1 (orphan source, no clear entity to stub for Kenneth's work)**

I've appended the following to `inbox.md`:

```
[CLIP-REVIEW] Stress-Testing EEG Foundation Models for Clinical Decoding — orphan source, domain-specific clinical neuroscience with no link to ventures or core interests — 2026-07-28-stress-testing-eeg-foundation-models-for-clinical-decoding-d.md
```
