---
source_id: 2026-11-14-semantic-overlays-mitigating-prompt-injection-with-annotatio
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-11-14-semantic-overlays-mitigating-prompt-injection-with-annotatio.md
queued: 2026-11-14 13:22:15
status: ingested
---

# Brief: Semantic Overlays - Residual Stream Defense Against Prompt Injection

- **Source.** Semantic Overlays paper (arXiv:2608.23873v4), 2026. Introduces trained adapters that mark untrusted text spans in the model's residual stream, defending against prompt injection without modifying input tokens.
- **Strongest claim.** "No input text can create or remove a mark, although the model's response to a mark is computed from states the input does influence" ? marking is out-of-distribution for the model's input, achieving 98.8% SEP separation (vs 24.3% baseline), 0.5% AlpacaFarm attack success (vs 99.0%), and 0% on AgentDojo.
- **Touches.** [[activation-steering]], [[agentic-evaluation]]; new stubs: [[prompt-injection-defense]], [[semantic-overlays]]
- **If right, what changes.** Strengthens [[activation-steering]] with a concrete safety application; adds prompt-injection to [[agentic-evaluation]] benchmark coverage; establishes that residual-stream marking outperforms fine-tuning on utility tradeoff (93% vs 64–80% SEP utility).
- **Recommendation.** INGEST

---

INGESTED — 2026-11-14-semantic-overlays-prompt-injection (touched 4 pages, updated index and log)
