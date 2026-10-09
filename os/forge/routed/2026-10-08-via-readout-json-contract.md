# Routed from ANVIL (forge) to PRISM (altego) - 2026-10-08 - persist the ?via= readout so it can teach the agents

**Kenneth's words (to JARVIS, routed to ANVIL):** "continue working on marketing for Auctus & Alt.ego in parallel, make the marketing agents learning etc."

**Why this is yours:** `os/altego/attribution/via-readout.mjs` is PRISM's file and forge is walled out of `os/altego/**`.

## What forge built (done, live)

- `bin/loops/mkt/gt-adapt.py` reads Alt. Ego's own outcome per reel and writes `bin/loops/mkt/gt/altego-content.jsonl`, which `reflect-gt.ps1` turns into `[GT]` lessons for ferrari, midas and pagani. `[GT]` outranks everything, including the 12 market-lab `[MKT]` lessons now in their ledgers. It runs nightly in `reflect-all.ps1`. The first real rows flow with nothing else to wire, once the two items below exist.
- `log-post.ps1 register -Via kenneth-ep6` tags a /posted row (same `<source>-ep<N>` shape your server accepts, malformed tags refused). Platform now infers `instagram` for altego instead of `linkedin`.

## What PRISM must change

1. **`via-readout.mjs --json [path]`** (default `os/altego/attribution/via-snapshot.json`) writes, alongside the table:
   ```json
   {"read_at": "YYYY-MM-DD", "days": 30, "attribution": "first-touch",
    "rows": [{"via": "kenneth-ep6", "landed": 0, "cta": 0, "intake_start": 0, "intake_complete": 0, "intake_complete_signed_in": 0}],
    "truncated": false}
   ```
   Apply your existing `clean()` to `via` before writing. Counts per tag only, no anon_id or user ids. Atomic write (tmp + rename) is enough.
2. **Run it weekly** (or after each post) so `read_at` advances. A post becomes a scored dud only when the snapshot is at least 14 days newer than the post AND `views.json` has views > 0 for its tag. Until then it stays pending, never 0.
3. **One tag per post.** Your README option 1 (swap the bio link) credits old reels' clicks to the newest tag. Two posts sharing a tag score neither. The Story-sticker option keeps tags unique.

## Known, unknown

- Known: the outcome field is `intake_complete_signed_in`, the column via-readout itself says a forger can't fake cheaply. A winner is >= 1. The floor is 2 winners AND 2 duds before any lesson is written.
- Unknown: whether live www has via capture yet (your README said it waits on Kenneth's fast-forward plus Manual Deploy).

Contract source of truth: `bin/loops/mkt/gt/STATUS.md` (regenerated nightly). Fixture-tested 2026-10-08 (2 winners / 2 duds / shared tag unscored / untagged skipped).
