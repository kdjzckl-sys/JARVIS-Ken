# Routed to ANVIL: own-post reel scoring + reel→lead attribution (+ staged label cascade)

**From:** JARVIS, on Kenneth's instruction, 2026-10-19
**Build:** ANVIL (forge). **Owners of what ships:** TORQUE (`os/auctus/reels-lab/`) and PRISM (`os/altego/startup-reels-lab/`). Each lab stays in its own OS folder.

## What Kenneth said

> "can we use them to create things where they analyze reels for marketing/sales to see which did better etc"

"Them" = Jira and JEV. JARVIS's answer: Jira, no (ticket tracker). JEV (arXiv:2609.26550, `JARVIS/wiki/pages/sources/2026-10-12-jev-as-a-judge-accept-when-confident-escalate-when-unsure.md`) fits the *labelling* step, not the scoring step. The real gap is that our own posts aren't in either corpus and nothing ties a reel to a lead. Kenneth: "yes" to routing this order of work to ANVIL.

## What to build, in order

1. **Own-post ingestion + scoring (Class C).** Pull Kenneth's own reels (Auctus + Alt. Ego accounts) into the existing corpora with the same schema, scored against **our own** median using the same rules as the labs (breakout ≥ 2.0x, posts < 7 days old excluded, n < 5 isn't evidence). Use the `instagram` MCP (`instagram_list_media`, `instagram_media_insights`) for reach / saves / shares / plays. Add an `own: true` flag so FINDINGS can show us against the competitor base rates. Deterministic and idempotent, with no model, like `analyze.py`.
2. **Reel → lead attribution.** One unique comment/DM keyword per reel, recorded at post time (hook into `/posted`, the ground-truth register, rather than adding a new entry point). When a lead arrives on a keyword, the Auctus pipeline records `source_reel`. That lets FINDINGS report leads and booked calls per reel next to views. `build_corpus.py` already detects `comment_keyword` / `dm_keyword` CTAs (line ~32) but doesn't link them to leads. **Write to a sidecar, not `deals.json`** (same pattern as bosch/intent layer).
3. **Staged, not built yet: confidence-routed label cascade.** Haiku labels the easy-to-read fields (format, face_in_first_second, screen_recording, shows_product_ui) with a confidence score. Anything below the cutoff, and every `hook_type` call, goes to Opus. Set the cutoff in advance against the ~600 existing hand labels (379 Auctus + 222 Alt. Ego), following the paper's recipe for checking the cutoff on our own data. Both seats are Anthropic models: pin full model ids and route through the council. Build this only after (1) and (2) are live and own-post volume justifies it. A design note is enough for now.

## Known

- Both labs exist and work: `analyze.py`, `build_corpus.py`, `mklabel.py`, `FINDINGS.md`, `hypotheses.md`. Methods are in `os/auctus/reels-lab/notes.md`.
- Alt. Ego FINDINGS header: "our own scored posts: 0". Memory: 0 reels posted to date.
- Publishing stays manual. Nothing in this brief posts, sends or DMs anything.

## Unknown, verify first

- Whether the `instagram` MCP returns insights for Kenneth's account(s), and which account each lab maps to (memory: founder lane = personal IG). Test one `instagram_media_insights` call before designing around it.
- TikTok / YouTube Shorts own-post metrics: no connector confirmed. Public-listing scrape like `collect.py` may be the only path.
- Where inbound keyword replies land today (IG DM, comments, email) and whether lambo can capture them.

## Done means

FINDINGS in each lab renders an own-post section (empty is fine until the first post: show zeros, don't invent any), `/posted` captures a keyword per reel, and a test lead carrying a keyword shows up against its reel. Registry check passes (`python os/registry.py check --strict`).
