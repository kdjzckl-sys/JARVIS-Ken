---
source_id: 2026-09-15-before-you-poll-with-llms-a-deliberative-diagnostic-framewor
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-09-15-before-you-poll-with-llms-a-deliberative-diagnostic-framewor.md
queued: 2026-09-15 20:14:39
status: ingested
---

# Brief: Deliberative Polling Diagnostic — LLM Belief Updating Failures

- **Source.** arXiv:2609.15849v1, cross-disciplinary study comparing human and LLM belief shifts after identical informational interventions, evaluating whether models reason through new information (like humans) or retrieve cached opinions.

- **Strongest claim.** Every frontier model tested (GPT-5.1, Gemini 2.0 Flash, Claude Sonnet 4.5, Llama 3.3 70B, DeepSeek V3) fails to match human belief-updating dynamics: GPT-5.1 reverses (becomes more partisan after balanced info when humans become less); Claude/Gemini/Llama overshoot by 5–7x human magnitude; DeepSeek shows rigidity with near-zero change. Mechanism identified as "self-sycophancy"—conformity to the model's internal stereotype of the persona rather than reasoning from information.

- **Touches.** new territory — would create stubs for: [[llm-belief-updating]], [[llm-personas]], [[llm-reasoning-failures]], [[silicon-sampling]]

- **If right, what changes.** additive — no existing claim affected, but surfaces a concrete failure mode (identity-locked belief dynamics, 5–7x overshoot on Claude) relevant to persona consistency and reasoning tasks.

- **Recommendation.** INGEST — Claude Sonnet 4.5 is Kenneth's primary model; the 5–7x overshoot failure is directly actionable for agent design and prompt evaluation.

---

INGESTED — 2026-09-15-deliberative-polling-diagnostic (created 1 source + 4 stubs, updated index.md and log.md)
