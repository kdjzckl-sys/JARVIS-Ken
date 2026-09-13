---
source_id: 2026-09-10-how-small-can-you-go-lora-fine-tuning-270m-8b-models-for-mer
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-09-10-how-small-can-you-go-lora-fine-tuning-270m-8b-models-for-mer.md
queued: 2026-09-10 16:40:03
status: ingested
---

# Brief: LoRA-Fine-Tuned Model Compression for Merchant Extraction

- **Source.** arXiv:2606.08051v4 (September 2026). Empirical study of LoRA-fine-tuned models for merchant information extraction from financial transactions: deployed 8B baseline reaches 96.95% F1; evaluated 23 fine-tuning runs across Gemma, Qwen, Aya, LLaMA spanning 270M–8B.

- **Strongest claim.** "Qwen 3.5 4B with JSON-Only prompting reaches 96.60% F1 and strict record-level exact match of 91.67%, with a $3.8× lower inverse-throughput time estimate than the rank-8 8B model"—compact models can preserve extraction accuracy while delivering massive throughput gains.

- **Touches.** New territory — would create stubs for: [[merchant-information-extraction]], [[lora-production-deployment]], [[model-efficiency-accuracy-tradeoff]], [[prompt-engineering-quantitative-impact]].

- **If right, what changes.** Additive — establishes production data on model compression for financial-operations tasks; shows how prompt choice and serving-stack behavior mediate the accuracy-throughput tradeoff. No existing claim affected.

- **Recommendation.** INGEST. Production deployment directly applicable to Auctus infrastructure; 3.8× throughput on 10× smaller model is material cost lever for transaction processing at scale.

---

INGESTED — `2026-09-10-lora-merchant-extraction` (4 pages touched)
