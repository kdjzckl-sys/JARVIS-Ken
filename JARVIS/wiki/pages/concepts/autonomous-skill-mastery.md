---
title: Autonomous Skill Mastery
type: concept
created: 2026-10-01
last_updated: 2026-10-01
sources: [2026-10-01-skillmaster-toward-autonomous-skill-mastery-in-llm-agents]
tags: [skill-management, llm-agents, self-improvement, training-paradigm]
status: stub
---

# Autonomous Skill Mastery

Training LLM agents to autonomously create, refine, and select skills during task solving — rather than treating skills as external resources managed by hand-designed rules, teachers, or auxiliary modules.

**Founding source**: SkillMaster (arXiv:2605.08693, 2026-10-01-skillmaster-toward-autonomous-skill-mastery-in-llm-agents). Abstract only. Paper #152 in JARVIS multi-agent cluster.

## The gap it fills

Prior skill-augmented agent frameworks externalize skill management: skills are proposed, updated, or selected by modules separate from the agent itself. The agent uses skills but does not develop them. SkillMaster internalizes skill management by training the agent end-to-end on both task solving and skill editing — the agent becomes a skill manager, not just a skill user.

## SkillMaster mechanisms

1. **Trajectory-informed review**: after each episode, the agent proposes/updates/retains skills from trajectory evidence. No external teacher.
2. **Counterfactual utility**: each candidate skill edit is evaluated on probe tasks before being committed, providing a direct learning signal rather than relying on overall task success as a proxy.
3. **DualAdv-GRPO**: separate advantage estimation for task-solving actions vs. skill-editing decisions stabilizes joint training across two coupled objectives.

Results: +8.8% ALFWorld / +9.3% WebShop vs. SOTA baselines; best among all compared methods.

## Relationship to the full skill lifecycle

Three complementary layers compose the complete skill lifecycle for a JARVIS-class agent fleet:

| Layer | Mechanism | Timing |
|---|---|---|
| **Create/Refine/Select** | Autonomous Skill Mastery (SkillMaster) | Training-time internalization |
| **Revise artifacts** | [[llm-agent-skill-revision]] (SkillRevise) | Post-hoc, from execution traces |
| **Route at inference** | [[frozen-llm-skill-routing]] (Gavel) | Inference-time, activation probing |
| **Fleet governance** | [[library-drift-governance]] | Ongoing, retirement + cap |

SkillMaster and SkillRevise are not substitutes: SkillRevise improves a skill *artifact* (e.g. a `.md` definition file) using trace diagnosis + repair; SkillMaster trains the *agent* to propose skill changes autonomously during task solving. The training-time and artifact-editing levels are complementary.

## Related

- [[agentic-rl-training]] — 10th axis; DualAdv-GRPO is the training mechanism
- [[llm-agent-skill-revision]] — artifact-level complement
- [[frozen-llm-skill-routing]] — routing-level complement
- [[library-drift-governance]] — fleet governance complement
- [[auctus-systems-and-ops]] — entity; deployed skill-augmented multi-agent builds
- [[jarvis]] — entity; skill system application domain
