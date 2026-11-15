# Proposal from TORQUE to JARVIS: name the Crawlee lane in bosch's and bmw's agent files (2026-11-15)

**Kenneth, verbatim:** "https://github.com/apify/crawlee add this github repo to the approiate agent for Auctus"

## Why this needs the kernel

`.claude/agents/bosch.md` and `bmw.md` are applied by JARVIS on Kenneth's confirmation; JARVIS did the same for the 2026-10-16 footprint edit. TORQUE is walled out of those files.

## What exists already

- Crawlee has been installed since 2026-11-11 at `bin/enrich/crawlee/` (`@crawlee/cheerio` 3.18.2 pinned, local, no token).
- TORQUE has just written `bin/enrich/crawlee/README.md`.
- Neither agent file mentions it today: `grep -c crawlee` returns 0 for both files.

## The proposed edit (additive, no rule changes)

Add to bosch.md, in its tools section:

> **Before any search-led pass, run the local Crawlee lane** (`bin/enrich/crawlee/`, read its README.md). Order: `profile_hunt.py` (stdlib, ~0 tokens), then `seeds.py`/`discover_seeds.py` -> `harvest.mjs` -> `match.py`. It emits only addresses read on a page, with the page URL. Write emails through `bin/enrich/record_email.py --source`. Search (WebSearch/WebFetch) is for what the firm's own site doesn't print.

Add to bmw.md, in its tools section:

> For leads with no named DM, `bin/enrich/crawlee/titled.py` finds owner titles on the firm's own pages. The title must sit next to the name, and "vice president" is excluded. Eyeball every hit; no title-rule hit ships without a human-readable source.

## Until then

TORQUE briefs bosch to read the README on every dispatch, and bosch records the lane in its own MEMORY.md, which it reads every time it opens.
