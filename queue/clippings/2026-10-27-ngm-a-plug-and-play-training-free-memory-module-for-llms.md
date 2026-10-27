---
source_id: 2026-10-27-ngm-a-plug-and-play-training-free-memory-module-for-llms
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-10-27-ngm-a-plug-and-play-training-free-memory-module-for-llms.md
queued: 2026-10-27 04:38:51
status: ingested
---

# Brief: NGM — Training-Free Memory Augmentation via Pretrained Embeddings

- **Source.** arXiv:2605.16893v2, "NGM: A Plug-and-Play Training-Free Memory Module for LLMs", auto-clipped 2026-10-27. Proposes repurposing a backbone LLM's pretrained token embeddings as memory via two lightweight inference-time components (N-gram encoder + cosine-gated injector).

- **Strongest claim.** Improves HumanEval by 4.26pp, HumanEval+ by 2.41pp, GPQA-Diamond by 6.56pp without retraining or additional embedding training; consistent gains across Qwen3 (0.6B–8B) and Llama-3.2-Instruct (1B–3B); extends to vision-language models without architectural changes.

- **Touches.** [[agentic-evaluation]], [[auctus-systems-and-ops]], [[jarvis]]; new territory — would create stub for [[ngm]].

- **If right, what changes.** Strengthens the case for training-free capability improvements: memory augmentation doesn't require expensive retraining, only inference-time composition — worth tracking for Auctus's AI capability assessments and Kenneth's LLM architecture knowledge.

- **Recommendation.** INGEST — specific, reproducible benchmark gains on standard evals; training-free approach (architectural, not compute-bound); tested across model families and scales (both language and vision-language).

INGESTED — 2026-10-27-ngm-training-free-memory-llms (touched 3 pages, created 1 stub)
