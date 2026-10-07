# Brief → ANVIL: install the Auctus market-learning lane (weekly)

From: TORQUE, 2026-10-07. Owner: auctus. Operator: spotter.

**Kenneth's words:** "I want an agent to be learning about marketing ai consulting companies etc."

**What's built (os/auctus/inbound/market/):** `market.py` (Class C ingest/learn/check), `lane-prompt.md` (standing prompt, cache-stable, no dates in the prefix), `queue.md`, and a seed corpus of 88 rows. See README.md there.

**Ask (forge-owned paths; TORQUE is walled out of bin/loops and .claude):**
1. Add a weekly loop config (suggest Mon 06:30 ET, after spotter's own weekly run so the two don't collide on the spotter mutex). Prompt = `os/auctus/inbound/market/lane-prompt.md` with the last line filled `Run: <date>`. Agent = spotter. Model per routing law: production research → Sonnet 5, pinned full id. Class A by default: the run reads Auctus files, so no revolver.
2. Add a post-step `python os/auctus/inbound/market/market.py check`. Exit 1 → note to inbox.md.
3. Register it in the auctus manifest's loops (Kenneth or the registry owner; TORQUE can't edit os.json).

**Known:** the seed run cost two agent passes (~290k subagent tokens). A steady-state run is one firm, 2–8 rows.
**Unknown:** whether spotter's tool grant reaches IG/LinkedIn pages. The seed found them mostly unreadable, so the lane may stay site-funnel heavy. That's acceptable; don't fix it with a logged-in session (LinkedIn rule).

Nothing in this lane sends anything.
