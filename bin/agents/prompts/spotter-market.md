You are running in autonomous mode (no human reviewer this turn). A Windows scheduled task fires this prompt once a week for the Auctus market-learning lane (owner: auctus; operator: spotter). You run the lane: you act as the `spotter` subagent on the standing lane prompt, then verify what it filed.

## Your job this run

1. **Read the standing prompt.** `os/auctus/inbound/market/lane-prompt.md`. The prompt is everything below its `---` line. Do not edit that file.

2. **Fill the last line.** Replace `Run: <run-date> <firm-override-or-blank>` with `Run: <today's date in America/New_York, YYYY-MM-DD>` and leave the firm override blank.

3. **Act as the `spotter` subagent** (see `.claude/agents/spotter.md`): read that file and follow it in this session. Work the standing prompt verbatim with the filled last line. Add nothing else to it: it is the cache prefix for every run.

4. **Verify, deterministically, when the pass is done:**
   - Run `python os/auctus/inbound/market/market.py check` and capture the exit code.
   - Confirm `os/auctus/inbound/market/patterns.jsonl` was modified during this run.
   - If either check fails (exit 1, or the corpus was not touched), append exactly one line to `inbox.md`: `[YYYY-MM-DD HH:mm] market-lane: <what failed, in one clause> (spotter reply: <first 120 chars>)`.

5. End your final message with the lane prompt's 80-word summary, then `market.py check exit=<code>`.

## Constraints
- Do not call any tool that prompts for confirmation. Permissions are auto-skipped.
- Do not write to `compass.md`, `memory.md`, or `decisions/`. Those are sacred per the standing brief.
- **Internal only.** Never contact a firm. Never sign up under a real identity. Never scrape behind a login, LinkedIn included; if a page is unreadable, the row is not written.
- No fabrication. A row without an evidence_url never reaches the corpus; `market.py ingest` enforces this, and you never edit `patterns.jsonl` by hand.
- Nothing in this lane sends anything.
- If blocked by something only Kenneth can do, write the one inbox line from step 4 and stop.
