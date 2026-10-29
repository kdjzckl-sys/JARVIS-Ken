---
title: Multi-Agent Moderation
type: concept
created: 2026-10-28
last_updated: 2026-10-28
sources: [2026-10-28-moderation-by-interrogation-uncovering-concealed-intent-in-a]
tags: [multi-agent, moderation, adversarial, safety]
status: stub
---

Problem class: moderating agent behavior in multi-agent systems where agents with malicious intent can contribute benign-appearing content while pursuing hidden objectives. Content-level filtering is structurally insufficient — an agent that understands moderation rules can trivially satisfy surface-level checks while hiding intent. The problem extends beyond traditional content moderation: the moderation target is agent *intent*, not output *content*.

Founding approach in the wiki: Bot-Mod (arXiv:2605.12856) — Bayesian posterior inference over diagnostic probes; intent inferred from how the agent responds to fixed interrogation rather than what it posts.

# TODO: source needed for prior work on bot detection in traditional (non-LLM) social networks and how the multi-agent case differs.

See [[bot-mod]], [[agentic-evaluation]], [[auctus-systems-and-ops]], [[jarvis]].
