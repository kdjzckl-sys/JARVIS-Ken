---
description: Kenny's market read on demand — live tape keyed to your watchlist, the so-what. Optional scope: rates | credit | fx | ai-infra | <ticker> | weekly.
---

# /brief [scope]

You want the read now, not at the next scheduled terminal pass. Kenny pulls live, grounds in your watchlist, and tells you what changed and what it means — no board dump, no preamble. Scope it (`rates`, `credit`, `fx`, `ai-infra`, a ticker, or `weekly`) or leave it blank for the full read.

## Read
1. `areas/personal/kenny/watchlist.md` — the instrument set (indices, full curve + 2s10s, IG/HY, FX majors + DXY, metals, energy, the named single names, the AI-infra basket). This is the universe; comment on what's moving, not the whole board.
2. `areas/personal/kenny/commentary.md` — the last terminal/brief read, so this one is incremental: what changed since, not a cold restate.
3. Today's daily note (`journal/daily/YYYY-MM-DD.md`) — only to align tone with what Kenneth is heads-down on today.

## Steps
1. Dispatch the `kenny` agent in Markets Intelligence mode with the scope arg (default: full watchlist).
2. Kenny pulls live this run — quotes, curve, the moving names, any deal/IPO/Fed headline — every number cited with source + time. Live or nothing; a stale print is worse than no print.
3. Kenny writes the read inline in this structure: **Tape** (one paragraph), **Moves that matter** (3–6 bullets on names actually moving), **AI-infra basket** (one line), **Deals & IPOs** (if any), **The sensitivity** (one — what one variable would flip the read).
4. If scope is `weekly`, frame it as the week's arc: where the curve/credit/risk ended vs opened, the week's one structural move, what next week hinges on.
5. End with one line: the single thing on the watchlist Kenneth should actually watch into the next session.

## Rules
- Inline only. Do NOT write `areas/personal/kenny/commentary.md` — that file belongs to the autonomous /markets cron; overwriting it from a manual pull corrupts what the terminal polls.
- Live-pull every number. No training-data prices, rates, or "recent" deal facts. If a source can't be reached, say so and mark the number unverified — never present it as current.
- Comment on what moved. No full-board recital.
- Don't save to the wiki unless Kenneth says "save this" — this is a glance, not a durable brief. If he wants it kept, that's a kenny wiki save he can /ingest.
- No trade recommendations dressed as advice — this is a read, not a signal service. State the setup and the sensitivity; the call is Kenneth's.
