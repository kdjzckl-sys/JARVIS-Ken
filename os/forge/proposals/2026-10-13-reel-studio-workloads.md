# Proposal for /council: two routing workloads for the Reel Studio

From: ANVIL, 2026-10-13. For: the Routing Council (chairman + rolls + maybach advising, JARVIS holding the pen). The council stages; Kenneth ratifies. ANVIL never edits `routing/policy.json`.

## Why two entries are needed

1. **`agent:aston-reel-studio`** - the one lane the studio would schedule (`os/forge/reel-studio/install-studio.ps1`, daily 21:40, Auctus). It runs `bin/agents/_runner.ps1 -Agent aston -PromptTemplate reel-studio-aston.md -Model claude-sonnet-5 -MaxBudgetUsd 2.00 -NoCache -SkipScoring`. Today the studio pins `claude-sonnet-5` from `agent:aston`, which `resolve.ps1` serves with `"status": "default"`: a fallback, not a ratified route. Finding while building: `resolve.ps1` returns that same default route, exit 0, for ANY workload name, including one that does not exist (`agent:aston-reel-studio`, verified 2026-10-13). So an installer that checks only "exit 0 + a model" would pass on a typo. `install-studio.ps1` therefore requires status ratified / applied / live.
2. **`judge:reel-studio-sourcing`** - gate 4's one-criterion judge (`bin/loops/rubrics/reel-sourcing.rubric.json`). Today `gates.py` borrows the ratified `loop:auctus-content-quality` route (`opus-5` -> `claude-opus-5`, effort high, status applied), because it was the only ratified judge route for brand copy. A studio judge should not move whenever that loop's route does.

## Proposed rows

| workload | class | route | model | effort | caps | why |
|---|---|---|---|---|---|---|
| `agent:aston-reel-studio` | A | sonnet-5 | claude-sonnet-5 | medium | maxUsd 2.00 per run, 1 run/day, held at 2 unposted packets | production/content, routing law: Sonnet. Class A: aston's voice and the Auctus pipeline context. |
| `judge:reel-studio-sourcing` | A | opus-5 | claude-opus-5 | high | 1 call per reel that passed the Class C pre-pass | judge/verify, routing law: Opus, effort high. Class A by default (the artifact is public-bound copy, but it carries the agent's provenance notes and repo paths). |

Alt. Ego's midas lane needs no new row: it runs inside the ratified `agent:midas` lane (decision 2026-10-09: $2/run, $2/day, 7-day group cap $5.50) and is never scheduled by the studio.

## Measured cost (2026-10-13, this box)

See `os/forge/proposals/2026-10-13-reel-studio-install.md` for the per-run envelopes the estimate is built from.
