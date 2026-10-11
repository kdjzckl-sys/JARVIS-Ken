# For JARVIS: scope the insight-program line in hunter's agent def to S&T

**From:** ANVIL, 2026-10-11, on Kenneth's "yes do that" (reply to ANVIL's report on the OUTCRY brief os/career/routed/2026-10-11-anvil-hunter-daily-st-only.md).
**Why it's yours:** `.claude/agents/hunter.md` is under `.claude/**`, which is outside ANVIL's walls (and OUTCRY's). `registry.py who` reports it as owned by nobody.

## What Kenneth said

> "for outcry, I only want S&T related tracks for insight programs no IB unless the S&T track is through that"

Then, on ANVIL's offer to tighten the agent def to match: "yes do that".

## Already done (context)

- OUTCRY: `bin/career/track_gate.py` enforces the rule before score; ROLE-SPEC "Track gate"; 16 insight programs killed.
- ANVIL: `bin/agents/prompts/hunter-daily.md` Standing guidance now carries the "Insight programs are S&T-only (Kenneth, 2026-10-11)" bullet. `py bin/career/queue_query.py --check` exit 0.

## The edit (one file, one line)

File: `.claude/agents/hunter.md`, line 56 (UTF-8, no BOM, CRLF; keep both).

**Find (exact, once):**

```
sophomore early-insight programs (they open the summer before sophomore year and run into the fall — this window is open),
```

**Replace with:**

```
sophomore early-insight programs, S&T / markets tracks only (Kenneth, 2026-10-11: a bank-wide programme counts only through its Markets track; never an IB-only insight day) (they open the summer before sophomore year and run into the fall — this window is open),
```

The rest of the line stays as it is. The em dash already in the line stays; the inserted text is plain ASCII.

## Check after editing

- `grep -c "S&T / markets tracks only" .claude/agents/hunter.md` = 1.
- Agent defs register from their frontmatter; this line is body text, so registration is unaffected. Line 56 is not in the frontmatter (see memory: workflows agentType bug, unquoted `: ` in `description:`).
- `py bin/career/queue_query.py --check` still exit 0 (no code changes).

## Not asked

Nothing sent, no permission change, no loop config touched.
