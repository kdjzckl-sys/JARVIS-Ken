---
title: Harness-Induced Belief Divergence
type: concept
created: 2026-10-16
last_updated: 2026-10-16
sources: [2026-11-14-multi-task-self-evolving-harnesses-with-the-agent-as-its-own, 2026-11-14-a-contradiction-judge-counted-reported-teammate-errors-as-ha, 2026-10-23-interface-induced-trajectory-censoring, 2026-10-16-measuring-harness-induced-belief-divergence-in-multi-step-ll]
tags: [agent-harnesses, belief-state, agentic-evaluation, multi-step-agents]
status: stub
last_updated: 2026-11-14
---
<!-- Fourth source: 2026-11-14-multi-task-self-evolving-harnesses-with-the-agent-as-its-own (arXiv:2609.38372v2): harness self-evolution from a 49-line seed reaches Claude Code/Codex parity — confirming that harness topology shapes performance as much as model capability. The same frozen model acting as its own proposer discovers output truncation, history compaction, completion checks, independent review, and visual inspection. This is harness-induced divergence seen from the optimization direction: if harness edits can close a 5pp performance gap to frontier systems, then the harness is a primary performance variable, not scaffolding. Founding source for [[self-evolving-harnesses]]. -->

# Harness-Induced Belief Divergence

The phenomenon where the execution harness — the component governing how a base LLM observes, acts on, and verifies its environment — shapes the agent's *evolving beliefs* about world state and future decisions, independent of the task, environment, and base model. Named and measured in arXiv:2607.04528 ([[2026-10-16-measuring-harness-induced-belief-divergence-in-multi-step-ll]]).

Two forms:
- **Immediate divergence** — introduced at the interface level; visible after a single harness interaction.
- **Long-horizon divergence** — accumulates over multi-step trajectories; the agent's anticipated world state diverges progressively.

Both forms are structurally hidden from terminal success metrics — an agent can complete a task while holding significantly different intermediate beliefs depending on which harness it ran under.

## Diagnostic: belief-rollout

The belief-rollout diagnostic traces how an agent's anticipated world state and future decisions evolve under alternative harnesses. Provides the measurement instrument for harness-induced belief divergence that terminal-success benchmarks cannot provide.

## Mitigation: BIWM (Belief-Invariant World-Modeling)

Belief-Invariant World-Modeling exposes evidence hidden or compressed by harness execution and aligns belief trajectories across different harnesses. Code: https://github.com/Hik289/Harness-induce-bias.git.

## Distinction from execution-alignment failure

[[execution-alignment-failure]] (from Harness-Bench / arXiv:2605.27922v2) describes reasoning decoupled from tool feedback and workspace state — a failure in what the agent *does*. Harness-induced belief divergence describes divergence in what the agent *anticipates* — its internal world model. Both are harness-layer failures invisible to terminal-success metrics; they are complementary diagnostic axes.

## Connections

- [[jarvis]] — JARVIS is a multi-agent harness. Overnight loops and multi-agent chains create conditions where harness-induced belief divergence can accumulate across steps.
- [[agentic-evaluation]] — belief-rollout diagnostic extends the harness evaluation cluster (alongside Life-Harness D88 and Harness-Bench D89).
- [[eval-safety-gap]] — terminal-success invisibility is one mechanism of proxy-target divergence.
- [[execution-alignment-failure]] — sibling harness-layer failure mode (what the agent *does* vs. tool feedback).
- [[interface-induced-trajectory-censoring]] — sibling harness-layer failure mode (what the *evaluation stack registers* vs. model emissions). The three form a diagnostic trio: execution-alignment (reasoning layer), belief-divergence (anticipation layer), censoring (registration layer).

## Judge-scoring-mode axis (third source: arXiv:2606.21666v2)

In multi-agent evaluation, the judge's scoring mode — mention-based vs. assertion-aware — is a harness-layer parameter that determines what gets registered as hallucination. Under a mention-based judge, an agent's correct report of a teammate's wrong value scores as a hallucination; under an assertion-aware judge, it does not. The same agent outputs, same harness, different judge prompt → broadcast effect +0.1996 (mention) vs. −0.0208 (assertion-aware, not distinguishable from zero). The divergence is not in what agents did but in what the evaluation stack registered — the structural definition of harness-induced divergence, applied to the judge layer rather than the execution layer. Source: [[2026-11-14-a-contradiction-judge-counted-reported-teammate-errors-as-ha]].

# TODO: source needed
Full-text of arXiv:2607.04528 for experimental results detail (HIBench-Code, SWE-bench Verified, Terminal-Bench performance numbers under BIWM).
