---
description: Author a new skill or slash command. Walks Kenneth through the shape, then writes it.
---

# /new-skill [name]

Add a new slash command at `.claude/commands/<name>.md` following the existing JARVIS style.

## Ask (in order)

1. **Purpose** — one sentence. What does this command do that nothing else does?
2. **Trigger** — when would Kenneth type this? Daily? Mid-block? In response to drift?
3. **Read** — which files does it need to read first? (compass.md, area state, today's daily note, etc.)
4. **Steps** — numbered list. Concrete. No filler.
5. **Output** — what file gets written or appended? Or is this query-only?
6. **Tone** — is this terse-debrief style (like /block-end), structured-output (like /deep), or coaching (like /coach)?
7. **Edge cases** — what counts as "no" / "skip"? When should the command refuse?

## Write

Render to `.claude/commands/<name>.md`:

```markdown
---
description: <one line, present tense, action-oriented>
---

# /<name>

<one-paragraph intent>

## Read
<file list>

## Steps
<numbered>

## Rules
<bullets — what NOT to do, edge cases, drift triggers>
```

## Rules

- New commands must respect CLAUDE.md operating rules — especially: compass is sacred, no fabrication, JARVIS is not a task manager, no coursework.
- If the new command duplicates an existing one (capture/decide/coach/deep), surface the overlap and propose an edit instead of a new file.
- Default voice: Kenneth's. Direct, founder-tone. No "great question." No bullets when prose works.
- If the request contradicts a principle in a ratified constitution (`board/BOARD.md`, `routing/COUNCIL.md`, `os/README.md`, `decisions/`), don't refuse and don't quietly comply. Name the failure that principle prevents, carry the same protection into the new design in a different form, and say so once in the new file and once to Kenneth.
