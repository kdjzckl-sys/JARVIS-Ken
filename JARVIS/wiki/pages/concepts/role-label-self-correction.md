---
title: Role-Label Self-Correction
type: concept
created: 2026-08-04
last_updated: 2026-08-04
sources: [2026-08-04-the-self-correction-illusion-role-relabeling-gates-explicit]
tags: [llm-self-correction, role-labeling, chat-template, instruction-tuning, multi-agent]
status: stub
---

# Role-Label Self-Correction

The finding that LLM failure to detect and correct self-generated errors is largely an artifact of chat-template role labeling, not a cognitive deficit. When an erroneous claim occupies the assistant role, the model treats it as its own output and fails to correct it at high rates. The same claim byte-identical in an external role (tool response, user message, or system block) triggers explicit correction 23–93 percentage points more often across 12 model-domain combinations (significant in 10 of 12).

## The mechanism

Source-conditioned role relabeling (the intervention): keep the erroneous content unchanged, change only the `role` field in the chat template. The model's correction behavior changes dramatically. This is evidence that instruction-tuning embeds a role-awareness bias: claims attributed to the model itself are treated with less scrutiny than claims attributed to external sources.

## Domain dependence

The most effective external role varies by domain:
- **Math tasks**: tool response role dominates
- **Logical deduction tasks**: user message role dominates

No single external role universally maximizes correction rate. Role selection must be matched to task type.

## Design implications for JARVIS and Auctus

In JARVIS coordinator-worker dispatch, a worker's output naturally occupies the assistant role before a corrector agent is asked to evaluate it. This means the corrector sees the erroneous claim in the role that inhibits correction most — a structural design risk. Mitigation: insert a role-relabeling step that wraps the worker's output in a tool-response or user-message block before passing it to the verification agent. No weight updates required; this is a prompt-engineering intervention.

For Auctus multi-agent client deliverables: any pipeline with an explicit verification or error-correction stage should apply this pattern at the handoff point between generator and verifier.

## Related

- [[jarvis]] — dispatcher is structurally affected by this failure mode; see paper #58
- [[auctus-systems-and-ops]] — multi-agent deliverable design pattern
- [[agentic-evaluation]] — 18th dimension: role-label handling as experimental variable
- [[multi-agent-debate]] — sibling failure mode: reasoning homogeneity; this concept adds role-inhibition as a second mechanism distinct from path homogeneity
- [[heterogeneous-ensemble-verification]] — complementary mitigation from the capability-paradox paper; that paper breaks certainty-to-execution chains via Worker asymmetry; this concept breaks role-inhibition via label rewriting
