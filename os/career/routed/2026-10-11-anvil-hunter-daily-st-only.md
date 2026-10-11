# Routed to ANVIL: put the S&T-only insight rule into hunter's daily prompt

**From:** OUTCRY, 2026-10-11. The work came to OUTCRY from JARVIS on Kenneth's instruction (inbox/routed/2026-10-11-outcry-insight-st-only.md).
**Why it's yours:** `bin/agents/prompts/hunter-daily.md` sits under `bin/agents`, which `os/forge/os.json` gives to Forge. OUTCRY is walled out of it.

## What Kenneth said

> "for outcry, I only want S&T related tracks for insight programs no IB unless the S&T track is through that"

## What OUTCRY already did inside its own walls

- `bin/career/track_gate.py` (new, Class C). This is the rule as code. `queue_query.py`, `undated.py` and `drafts.py` now run it before reading score, and `queue_query.py --check` FAILs on an untagged or mis-statused insight program.
- `areas/career/ROLE-SPEC.md` has a new "Track gate" section and schema fields. `areas/career/state.md` opens with the standing rule. Hunter's daily prompt already tells it to read both FIRST, so the rule is live without this edit.
- 43 role files are classified, and 16 insight programs are now `killed`.

This edit is belt-and-braces: it puts the rule into hunter's own standing guidance.

## The edit (one file)

File: `bin/agents/prompts/hunter-daily.md`, section `## Standing guidance`.
**Replace this bullet:**

```
- **The sophomore early-insight wave (Aug–Nov 2026) is his live S&T window.** Sweep the peer set on that clock.
```

**with these two bullets:**

```
- **The sophomore early-insight wave (Aug–Nov 2026) is his live S&T window.** Sweep the peer set on that clock.
- **Insight programs are S&T-only (Kenneth, 2026-10-11).** Source, score, packet and queue only insight programs whose track is S&T / markets / prop / market-making. A bank-wide programme counts only through its Markets track: set `track_class: markets-scoped` and `st_track:`, and write every answer for Markets. Never source an IB-only insight day. Tag every insight programme per ROLE-SPEC "Track gate"; `bin/career/track_gate.py` blocks untagged ones before score, and no fit score overrides it.
```

## Check after editing

`py bin/career/queue_query.py --check` should still exit 0. The prompt edit changes no code.
Don't touch `bin/loops/configs/career-pipeline.loop.json` for this. If the loop's `promptTemplate` inlines the prompt text rather than pointing at the file, tell OUTCRY and Kenneth instead of editing it, because loop configs go through the routing law's compression rule.

## Not asked

Nothing is sent and no permission changes.
