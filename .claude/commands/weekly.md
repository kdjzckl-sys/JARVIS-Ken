---
description: Sunday weekly review. Score areas, surface drift, propose next week's themes.
---

# /weekly

Sunday only. If today is not Sunday, say so and ask whether to proceed anyway. Default to refusing — the ritual loses meaning if it floats.

## Read

- `compass.md`.
- Every daily note in `journal/daily/` from the last 7 days.
- Every `areas/*/state.md`.
- The most recent weekly note in `journal/weekly/` (for continuity).

## Score each area three ways

For each area where there's activity in the last 7 days:

- **Output (1–5):** did stuff actually get done?
- **Compass-serve:** `hold` / `drift` / `advance`. Did the work move the bet forward?
- **Intent hit-rate:** of the blocks targeting this area, what fraction hit the stated outcome? `X/Y`.

Print as a table or compact list — Kenneth reads numbers fast.

## Drift watch — surface as one line each, no editorializing

1. Days this week where the top 3 didn't include compass work.
2. Blocks this week where intent and output diverged.
3. Non-negotiables (from compass) that were violated this week.

## Decision ledger

Run `powershell -NoProfile -ExecutionPolicy Bypass -File board/ledger.ps1`. Deterministic — no model needed, and no judgement to make about what it returns.

Report the `OVERDUE` and `DUE SOON` lines verbatim, then stop. These are decisions whose kill condition has come due and never got scored.

An overdue kill condition is the loudest signal in the whole review: it means a bet was placed, the date to check it passed, and nobody looked. Surface it above the area scores. `UNSCORED` is softer — mention the count, don't list them unless Kenneth asks.

Do not run the retros here. Print the `/decision-retro <slug>` lines and let Kenneth choose. A weekly review that silently absorbs three retros stops being a weekly review.

## Hosted-MCP surface check

Run `powershell -NoProfile -ExecutionPolicy Bypass -File bin/enrich/exa-probe.ps1`. Deterministic, no key, no cost.

The Exa MCP entry is a hosted endpoint and therefore **cannot be version-pinned** (`docs/EXA-MCP-AUDIT-REQUEST.md` accepted that on exactly this condition). Exa can widen its tool surface with no notice and no version we control. This probe is the only thing that would notice.

Exit 0 means the audited two read-only tools are still all that's exposed — say nothing. **Any non-zero exit is a kill condition, not a warning:** report it above the area scores and pull the `exa` block from `.mcp.json` the same day with `bin/enrich/stage-exa-mcp.ps1 -Revert -Apply`. A hosted server that grew a write verb or a research agent overnight is exactly the risk the audit accepted this check in exchange for.

## Next week's themes

Propose 2–3 themes for next week. Each grounded in something specific from this week or the compass. No vague aspirations.

## Write

Save the full review to `journal/weekly/YYYY-Www.md` (ISO week number). Include scores, drift signals, themes, and one paragraph of plain commentary on what shifted.
