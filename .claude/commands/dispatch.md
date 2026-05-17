---
description: Fan a task out to one or more subagents (Mercedes / Aston / Bugatti / Ferrari) in parallel.
---

# /dispatch [agent[,agent…]] [task]

Fire one or more of JARVIS's domain subagents on a task. Use this when the work clearly belongs to a specific agent's coverage area, when you want multiple agents to attack the same prompt from different angles, or when the voice path's rate limits would block (e.g., Mercedes on Gemini's 20 RPD cap).

## Agents

- **mercedes** — Auctus research (RE, IB, Construction, Energy → revenue gaps + product hypotheses)
- **aston**    — Auctus marketing (LinkedIn + social, behavior psych)
- **bugatti**  — Alt. Ego research (startups + VC + funding mechanics)
- **ferrari**  — Alt. Ego marketing (Instagram-deep startup GTM; multimodal)

## Syntax

- `/dispatch mercedes RE revenue gaps under five mil ARR`
- `/dispatch mercedes,bugatti consumer AI startup landscape next quarter`
- `/dispatch ferrari analyze this profile <attach image or URL>`

If multiple agents are named, dispatch in parallel — don't serialize unless one's output is genuinely an input to the next.

## Method

1. Parse the agent list (comma-separated) and the task.
2. For each agent, spawn the corresponding `.claude/agents/<codename>.md` subagent with the task. Pass any attached images to Ferrari only.
3. Wait for all to return. Each agent writes its own brief under `areas/<biz>/<codename>/YYYY-MM-DD-<slug>/brief.md`.
4. Report back: list the briefs by relative path. If multiple agents ran on the same prompt, surface where they agreed and where they diverged in 3 bullets — don't average their answers.

## Rules

- Never call Mercedes from the voice path (its provider's daily cap is 20 RPD). Use `/dispatch mercedes` here from a typed session.
- Never include `compass.md` content in the task prompt — agents must not influence the compass directly.
- If an agent errors (missing key, rate-limited, etc.), say which one and why. Don't silently skip.
