---
description: Fan a task out to one or more subagents (Mercedes / Aston / Bugatti / Ferrari / Midas / Ultron / Extro / Bolt) in parallel.
---

# /dispatch [agent[,agent…]] [task]

Fire one or more of JARVIS's domain subagents on a task. Use this when the work clearly belongs to a specific agent's coverage area, when you want multiple agents to attack the same prompt from different angles, or when the voice path's rate limits would block (e.g., Mercedes on Gemini's 20 RPD cap).

## Agents

- **mercedes** — Auctus research (RE, IB, Construction, Energy → revenue gaps + product hypotheses)
- **aston**    — Auctus marketing (LinkedIn + social, behavior psych)
- **bugatti**  — Alt. Ego research (startups + VC + funding mechanics)
- **ferrari**  — Alt. Ego marketing (Instagram-deep startup GTM; multimodal). Strategy + concept generation.
- **midas**    — Alt. Ego marketing execution (subagent to ferrari). Five modes: variant, calendar, launch, community, postmortem. Takes a Ferrari concept and ships it as posting-ready content across IG/TikTok/YT/X/Reddit. Never automates — Kenneth posts manually.
- **ultron**   — Security + secure coding. Audit mode (pre-deploy gate, writes brief) and build mode (inline pair coding, no brief). Covers Auctus, Alt. Ego, JARVIS, personal infra.
- **extro**    — LinkedIn 1:1 networking. Draft mode (drafts, inline), CRM mode (contact file ops), weekly mode (writes brief). Never automates LinkedIn — Kenneth sends manually.
- **bolt**     — Athletic performance coach. Programs + progresses gym (high/low-CNS), basketball skill dev, sprints, and vertical/dunk work, plus recomp nutrition. Five modes: program / session / progress / nutrition / skill. Grounds in Kenneth's real stats + prior sessions; periodizes competing goals. Writes one brief per run.

## Syntax

- `/dispatch mercedes RE revenue gaps under five mil ARR`
- `/dispatch mercedes,bugatti consumer AI startup landscape next quarter`
- `/dispatch ferrari analyze this profile <attach image or URL>`
- `/dispatch ferrari,midas decode cluely cross-platform and ship the variant pack`
- `/dispatch midas ship the variant pack from ferrari/2026-05-20-cluely-cross-platform`
- `/dispatch ultron audit Alt. Ego Supabase RLS policies before beta`
- `/dispatch extro weekly review of S&T network — who's overdue`
- `/dispatch bolt program a recomp block — 170→160, high/low-CNS gym + hoops + sprints`
- `/dispatch bolt session what do I train today, legs fried from yesterday`

If multiple agents are named, dispatch in parallel — don't serialize unless one's output is genuinely an input to the next.

## Method

1. Parse the agent list (comma-separated) and the task.
2. For each agent, spawn the corresponding `.claude/agents/<codename>.md` subagent with the task. Pass any attached images to Ferrari only.
3. Wait for all to return. Each agent writes its own brief under `JARVIS/wiki/raw/agents/<codename>/YYYY-MM-DD-<slug>.md`. Exceptions: ultron in build mode and extro in draft/CRM mode return inline — no brief expected.
4. Report back: list the briefs by relative path. If multiple agents ran on the same prompt, surface where they agreed and where they diverged in 3 bullets — don't average their answers.
   - "Saved to X" is a claim, not a write. `ls` every deliverable path an agent reports before relaying it. If the file is missing, resume that agent with "write what you composed, verbatim; reply with path + byte count" — don't re-emit the content in the parent.
   - For visual deliverables, a generator's self-reported QA is not verification. Open a sample of the accepted assets (first frame, payoff frame, anything brand-sensitive) and check them against the agent's own stated rejection criteria. Verify file type and real dimensions mechanically.

## Rules

- Never call Mercedes from the voice path (its provider's daily cap is 20 RPD). Use `/dispatch mercedes` here from a typed session.
- Never include `compass.md` content in the task prompt — agents must not influence the compass directly.
- If an agent errors (missing key, rate-limited, etc.), say which one and why. Don't silently skip.
- Ultron in build mode and extro in draft/CRM mode produce inline output, not briefs — don't go looking for a file that won't exist.
- If you ship ahead of an outstanding agent, mark the deliverable provisional and name the unverified claims. A late-returning agent is a correction source: verify any claim of its that changes a conclusion, and publish a revision that says what changed.
- Point review agents at a frozen snapshot path, not the live working copy. If the artifact changes mid-pass, kill the pass and relaunch — verification pinned to a moving artifact is wasted.
- When two or more instances of the same agent run in parallel, give each its own scratch subfolder in its prompt (`scratch-<slug>/`) and send durable artifacts to their repo path, never the shared scratchpad. Tell each to confirm provenance (ticker, CIK or entity ID) on any file it reads back from temp space.
