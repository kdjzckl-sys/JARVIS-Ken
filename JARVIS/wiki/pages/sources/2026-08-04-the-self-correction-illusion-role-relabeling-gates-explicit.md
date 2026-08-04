---
title: "The Self-Correction Illusion: Role Relabeling Gates Explicit Error Flagging in Large Language Models"
type: source
created: 2026-08-04
last_updated: 2026-08-04
source_id: 2026-08-04-the-self-correction-illusion-role-relabeling-gates-explicit
raw: raw/web/2026-08-04-the-self-correction-illusion-role-relabeling-gates-explicit.md
author: unknown
published: 2026-08-04
url: https://arxiv.org/abs/2606.05976
sources: []
tags: [llm-self-correction, role-labeling, instruction-tuning, multi-agent, agentic-evaluation]
status: draft
---

# The Self-Correction Illusion: Role Relabeling Gates Explicit Error Flagging in Large Language Models

arXiv:2606.05976v2 (cs.AI). Auto-clipped 2026-08-04. Abstract only.

## Summary

A training-free intervention study testing whether LLMs' documented failure to self-correct is a cognitive deficit or an artifact of chat-template role labeling. The intervention — **source-conditioned role relabeling** — keeps erroneous claims byte-identical and varies only the message role: assistant (control), user, tool response, or system block. Across 12 model-domain combinations (closed-weight APIs + open-weight models, 70B-class down to smaller families), relabeling from assistant to an external role raises the explicit-correction rate by 23 to 93 percentage points, significant in 10 of 12 settings. The most effective external role is domain-dependent: tool response dominates most math experiments; user message dominates logical deduction.

## Key claims

- **load-bearing**: LLM failure to detect self-generated errors is "largely an artifact of how the claim is role-labeled in the chat template, rather than a pure cognitive deficit." The self-correction illusion is a chat-template design problem, not a capability ceiling.
- Role relabeling increases explicit-correction rate by 23–93 percentage points across 12 model-domain combinations; significant in 10 of 12 settings.
- Most effective role is domain-dependent: tool response for math; user message for logical deduction.
- Intervention is training-free — no weight updates required; only the message role field changes.
- Design implication: "Recognizing role-label handling as a key experimental variable in instruction tuning presents a more direct path to closing the self-correction gap."

## Quotes worth preserving

> "We design a training-free intervention, source-conditioned role relabeling, that keeps the erroneous claim byte-identical and varies only its message role."

> "Relabeling [the] 'assistant' [role] to an external role increases the explicit-correction rate by 23 to 93 percentage points, significant in 10 of 12 experimental settings."

## Connections

- [[jarvis]] — coordinator-worker dispatch assigns the assistant role to the agent generating the trace being corrected; this paper's finding is structurally active in that design. Paper #58 in the JARVIS multi-agent cluster.
- [[auctus-systems-and-ops]] — multi-agent client deliverable design: any Auctus pipeline with a verification/error-correction step should route erroneous output through an external role (tool or user) before asking a corrector agent to evaluate it.
- [[role-label-self-correction]] — founding source for this concept
- [[agentic-evaluation]] — 18th dimension: role-label handling as a key experimental variable in LLM evaluation and instruction tuning
- [[multi-agent-debate]] — related failure mode (homogeneous reasoning paths); this paper shows a complementary mechanism (role-based reasoning inhibition) that operates even in single-agent correction loops
