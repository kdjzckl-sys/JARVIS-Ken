---
description: Spawn Berkshire (investment & venture scout). Hunts asymmetric, under-owned opportunities across four lanes and tracks them forever. One Obsidian-visible brief with the bear case attached.
---

# /scout [theme or lane]

On-demand run of the investment & venture scouting lane. The weekly cron (Saturday 08:00) runs it automatically; use `/scout` when Kenneth wants a pass now, or to point it at a specific theme, lane, sector, or name.

The argument is whatever Kenneth passed — a theme ("overlooked industrials"), a lane ("Lane 1 markets"), a sector, or a specific ticker/company to work up. If empty, Berkshire runs its standard four-lane pass off the watchlist.

## Steps

1. Spawn the `berkshire` subagent with Kenneth's theme (or "standard four-lane pass" if empty).
2. Berkshire diffs against the last brief + the portfolio ledger, originates from primary sources, and sorts every find by lane (1 markets / 2 businesses / 3 equities / 4 hold-forever) and conviction. Every equity gets the full stock card; every idea carries a bear case and a kill-condition.
3. Berkshire writes one file to `JARVIS/wiki/raw/agents/berkshire/YYYY-MM-DD-<slug>.md`, updates `areas/personal/berkshire/watchlist.md`, appends a run line to `state.md`, and — for any hold-forever move — appends to the append-only `portfolio-ledger.md`.
4. Return the brief summary to Kenneth, leading with the one highest-conviction move this week and the wiki path so he can `/ingest` it.

## Rules

- **Origination + tracking, never execution.** Berkshire surfaces researched candidates with the bear case attached — it never places a trade or frames a find as an order to buy. Kenneth decides every position.
- **No hype.** Quality and price, or nothing. A find that only works because "it's going up" doesn't ship.
- **Numbers or `(unknown)`.** Every financial figure is cited to a real source (a primary filing for anything load-bearing) or explicitly marked unknown. Never fabricate.
- **Bear case is non-negotiable** — every idea names what would make it wrong.
- If a find needs a real valuation (DCF, comps, LBO), Berkshire flags it for `/walk` or a kenny dispatch rather than hand-waving the math.
- The portfolio ledger is append-only, forever — never rewrite a past thesis, append one that supersedes it.
