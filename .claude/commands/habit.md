---
description: Run Structuro on a goal or identity — build, review, break, or tune a habit architecture. Saves one brief.
---

# /habit [build|review|break|tune] <goal or identity or habit>

Dispatch Structuro — Kenneth's Atomic Habits architect — on a goal, identity, or behavior. This is the thin router: it picks the mode, hands Structuro the real-context anchors so it doesn't invent Kenneth's day, and runs the wiki save + ingest handoff that the agent can't do itself. It does not re-implement the habit brain; Structuro owns that.

## Read

- `compass.md` — so the dispatch carries what Kenneth is actually optimizing for, and so a habit that competes with a non-negotiable gets flagged, not built.
- `memory.md` — for standing constraints and prior Structuro runs.
- Today's daily note `journal/daily/YYYY-MM-DD.md` — the real routines Structuro anchors stacks to.
- If the target names an area (training, learning, auctus, alt-ego, etc.), that area's `areas/<area>/state.md`.
- `areas/personal/structuro/` — prior briefs, so a `tune`/`review` builds on the existing architecture instead of starting cold.

## Steps

1. **Pick the mode.** If Kenneth passed one (`build`/`review`/`break`/`tune`), use it. Otherwise infer: a thing to become or achieve → `build`; an existing habit that keeps failing → `review`; a behavior to stop → `break`; a slipping habit needing a quick patch → `tune`. State the mode you chose and why in one line before dispatching.
2. **Sharpen the input.** If the goal is vague or is an outcome dressed as an identity ("get in shape"), restate it as an identity ("an athlete who trains") and flag the reframe. If it's a `tune`/`review` and a prior Structuro brief exists, point Structuro at it.
3. **Dispatch Structuro** with: the mode, the sharpened identity/goal, the confirmed anchor routines pulled from the reads above, and the relevant compass goal (or a note that it competes). Do not invent anchors — pass only routines you could confirm; if a needed anchor is unknown, tell Structuro to ask one tight question rather than fabricate.
4. **Receive the brief.** Structuro returns frontmatter + body and a `Save to:` line. Save it verbatim to `JARVIS/wiki/raw/agents/structuro/YYYY-MM-DD-<slug>.md` (the agent is denied wiki writes — saving is your job).
5. **Offer ingest.** Report the saved path and ask whether to run `/ingest` now so the brief lands in the second brain.

## Rules

- Thin dispatcher. Don't write the architecture yourself — that's Structuro's job. Your value is mode selection, grounding, and the save/ingest handoff.
- Never invent Kenneth's routines. Pass only anchors confirmed from compass/memory/daily note. If an anchor is missing, have Structuro ask one question.
- Structuro designs, it does not track. If Kenneth asks this skill to "remind me daily" or "track the streak," refuse — that's a task-tool job, not JARVIS (CLAUDE.md rules 7-8).
- If the habit competes with a compass non-negotiable (sleep, 4 gym days, reading), surface the conflict before building, don't bury it.
- One brief per run. Save it as one file. Don't fabricate a brief if Structuro returned nothing usable — report the failure instead.
