# [GT] wiring status - own outcomes outside areas/content/

Written by `bin/loops/mkt/gt-adapt.py` (Class C) when it changes; run nightly by reflect-all.ps1 before reflect-gt.
reflect-gt.ps1 emits nothing below 2 winners AND 2 duds per store. A null outcome is pending, never 0.

## auctus -> aston

- input `os/auctus/inbound/assets.jsonl`: 13
- input `os/auctus/inbound/inbound.jsonl`: MISSING
- input `areas/content/auctus/performance.jsonl`: 17
- capture: DARK - inbound.jsonl does not exist; every zero is UNMEASURED, so no asset can be a dud
- rows: 24
- measured: 0
- winners: 0
- duds: 0
- assets_without_text: 6
- out: bin/loops/mkt/gt/auctus-content.jsonl

## altego -> ferrari, midas, pagani

- input `os/altego/attribution/via-snapshot.json`: MISSING
- input `os/altego/attribution/views.json`: missing (optional until a dud is possible)
- input `areas/content/altego/performance.jsonl`: 0
- blocked: via-readout.mjs prints a terminal table only; no file to read. Contract below.
- rows: 0
- measured: 0
- winners: 0
- duds: 0
- out: bin/loops/mkt/gt/altego-content.jsonl

## What the owning OS must change (the contract)

### PRISM (altego) - `os/altego/attribution/via-readout.mjs`
1. Add `--json` (default path `os/altego/attribution/via-snapshot.json`) that writes, in addition to the table:
   `{"read_at": "YYYY-MM-DD", "days": <window>, "attribution": "first-touch",
     "rows": [{"via": "kenneth-ep6", "landed": n, "cta": n, "intake_start": n, "intake_complete": n, "intake_complete_signed_in": n}],
     "truncated": false}`
   Same `clean()` on `via` before writing (stored values are untrusted). No anon_id, no user ids: counts per tag only.
2. Every reel registered with /posted must carry its tag: `log-post.ps1 register -Via kenneth-ep6` (forge added `-Via`
   2026-10-08; it refuses anything that is not `<source>-ep<N>`). One tag per post: a tag shared by two posts (the bio-link
   swap) scores neither. `.claude/commands/posted.md` must pass `--via` through (JARVIS edits it; forge is walled out).
3. Run `via-readout.mjs --json` on a cadence (weekly is enough) so `read_at` advances; a stale snapshot means no dud can be scored.

### TORQUE (auctus) - nothing required; two optional improvements
1. `inbound.py asset --snapshot <path>` (or keep naming post files `os/auctus/inbound/posts/*<asset-id>*.md`) so the reflector
   contrasts the full post, not the 140-char hook. Assets with neither a hook nor a file are skipped (today: the 6 newsletter issues).
2. The capture layer must be live (`inbound.py log` for every inbound, asked "what made you reach out?"). Until inbound.jsonl
   exists, no asset can ever be a dud, so aston's [GT] stays below the 2-winner / 2-dud floor by design.

