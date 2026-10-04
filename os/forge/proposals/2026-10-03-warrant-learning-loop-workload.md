# Proposal (staged, NOT ratified): permanent WARRANT learning-loop workload

**Problem:** the WARRANT learning layer ran on a session-only CronCreate. That cron died when the 10-02 session closed, so no automated pass has run since T00. A permanent fleet loop needs a ratified entry in `routing/policy.json`, which is kernel territory: ANVIL proposes and Kenneth ratifies.

**Proposed workload:** `forge-warrant-learning`
- **Operator:** vision. **Owner OS:** forge.
- **Cadence:** twice a week (Tue/Fri 06:30 ET) until the 2026-12-01 kill check, then stop.
- **Model:** pinned full Sonnet id, effort medium. Opus-high only for the monthly synthesis.
- **Class:** B-eligible on input, since the prompts are public-web research only, with no names, pipeline data or repo source. **Run it as Class A anyway** (default, Anthropic-only), because the output lands next to Auctus pipeline context.
- **Steps:**
  1. Vision writes `learning/inbox-<pass>.jsonl` (never evidence.jsonl).
  2. A Class C merge step dedupes and appends to evidence.jsonl.
  3. `score.py` rebuilds LEDGER.md.
  4. A one-line delta goes into the forge state.
- **Caps:** 1 run/day max, $3/run, 25 turns.
- **Gate:** any row that flips a kill-relevant hypothesis (H1/H2) is held for ANVIL spot-check before merge.

**Kill condition:** three consecutive passes add zero verified rows → pause the loop.
**Kill check:** 2026-11-01
