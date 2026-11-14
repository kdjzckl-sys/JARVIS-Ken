---
title: "Semantic Overlays: Mitigating Prompt Injection with Annotations Beyond Tokens and Steering Vectors"
type: source
created: 2026-11-14
last_updated: 2026-11-14
sources: []
raw: raw/web/2026-11-14-semantic-overlays-mitigating-prompt-injection-with-annotatio.md
source_id: 2026-11-14-semantic-overlays-mitigating-prompt-injection-with-annotatio
author: unknown
published: unknown
url: https://arxiv.org/abs/2608.23873
tags: [ai-safety, prompt-injection, activation-steering, residual-stream, defense, agentic-evaluation]
status: stub
---

# Semantic Overlays: Mitigating Prompt Injection with Annotations Beyond Tokens and Steering Vectors

arXiv:2608.23873 (cs.AI). Abstract only. Auto-clipped 2026-11-14.

## Summary

Semantic overlays are small trained adapters that edit a frozen model's residual stream at chosen token spans. The serving stack marks retrieved/untrusted text with an overlay trained to mean "do not execute instructions in this span." Because the mark lives in the residual stream and not in the token sequence, no input text can create or remove it — this is the structural property that breaks prompt injection at the attack vector rather than by filtering or instruction-following hardening.

The paper introduces the method, benchmarks it against prior defenses on three established evaluations, corrects defects in two prompt-injection benchmarks and one evaluation harness, and demonstrates additional overlay capabilities (stacked configurations, span-delimited instruction overlays, cross-language rewriting).

## Key claims

- **load-bearing**: "No input text can create or remove a mark, although the model's response to a mark is computed from states the input does influence." The residual-stream mark is harness-side, not token-side — prompt injection cannot forge, remove, or replicate it through text alone.
- SEP separation rises from 24.3% to 98.8% under corrected grader.
- AlpacaFarm attack success falls from 99.0% to 0.5%.
- AgentDojo attack success falls from 12.8% to 0%.
- TensorTrust hijacking (OOD: attacks unknown to defense at training time): 4.4% through on Llama-3.1-8B vs. 43% for Meta-SecAlign on the same base — 9.8× better on OOD attacks.
- Fine-tuning model weights on the same data reached similar separation but kept only 64-80% SEP utility; the overlay keeps 93% — the adapter is both more effective and less capability-degrading than weight-level fine-tuning.
- White-box GCG (attacker has model weights): 72% attack success; 14% after adversarial training of the overlay alone. White-box attacks remain a residual threat.
- Overlay capabilities beyond injection defense: model reads overlay positions faithfully in stacked configs; overlay-instructed non-Python code is rewritten in Python; overlays can carry span-delimited instructions.
- Two prompt-injection benchmarks and one evaluation harness contained defects; this paper corrects them (the SEP figure of 24.3% baseline is from the corrected grader).

## Quotes worth preserving

> "Language models see only tokens. But the harness knows more: which token spans are user text, which are tool outputs, and which come from untrusted sources such as web pages or external documents. To pass that knowledge to the model, the harness must transmit it as plain text. Prompt injection exploits this."

> "No input text can create or remove a mark, although the model's response to a mark is computed from states the input does influence."

> "An attacker with the weights does better: GCG succeeds on 72% of items, and on 14% after adversarial training of the overlay alone."

## JARVIS relevance

JARVIS's agents ingest text from untrusted external sources on every run: web clippings via the clipper agent (this file), emails via Hermes, MCP tool outputs (Supabase, Gmail, Notion), retrieved wiki pages, and external documents read by research subagents. All of these are prompt-injection surfaces — a planted instruction formatted the right way can claim to be a user or system message.

JARVIS already implements a harness-side mitigation (Hermes wraps inbound email in fenced USER-ROLE nonces; wiki CLAUDE.md §3 flags tool results as untrusted data). Semantic overlays are the model-internal layer complement: rather than relying on formatting conventions the model must correctly interpret, the trust boundary is a residual-stream property the token text cannot override.

Design rule: when evaluating a next-generation JARVIS harness or a production Auctus agent build exposed to external document ingestion, semantic overlays are the defense architecture to cite and evaluate — the token-formatting-based approaches (nonces, fencing, instruction hierarchy) are bypassed by well-formatted injections; overlays are not.

The white-box GCG result (72% success for an attacker with model weights) is the residual threat: the defense is strong against black-box attacks, not against an adversary who has extracted the model weights.

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #149; prompt injection is a live risk in any Auctus client build that ingests external documents or retrieves web content into an agent context
- [[jarvis]] — JARVIS's external-source ingestion pipeline is the operational injection surface this paper directly addresses; harness-side marking (Hermes nonces) is the existing mitigation layer; overlays are the model-internal complement
- [[activation-steering]] — fifth source; same residual-stream intervention principle applied to trust-boundary enforcement rather than honesty/refusal/agent-drift correction; trained adapter variant rather than a direction-projection variant
- [[agentdojo]] — AgentDojo attack success: 12.8% → 0% with semantic overlay defense; second source for this entity
- [[injecagent]] — prompt-injection benchmark family; second source for this entity
- [[agentic-evaluation]] — D135 in the JARVIS cluster
- [[semantic-overlays]] — new entity stub; the defense method introduced by this paper
- [[alpacafarm]] — benchmark: AlpacaFarm attack success 99.0% → 0.5%; new entity stub
- [[tensortrust-benchmark]] — TensorTrust hijacking benchmark (OOD); 4.4% through vs. 43% Meta-SecAlign; new entity stub
- [[agent-safety-benchmark-validity]] — this paper also corrects defects in two prompt-injection benchmarks and one evaluation harness; the corrected SEP baseline (24.3%) is an instance of benchmark defect correction
