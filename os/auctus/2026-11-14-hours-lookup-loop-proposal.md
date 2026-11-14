# Proposal: a daily agent pass that finds business hours for pipeline leads

**RATIFIED by Kenneth on 2026-11-14, in TORQUE's session:** "yes to the hours lookup loop".

- **Ready on TORQUE's side:**
  - `bin/enrich/hours_queue.py`: today's 60 leads.
  - `os/auctus/loops/auctus-hours-lookup.prompt.md`: the loop prompt, with the rules verbatim.
  - `bin/enrich/record_hours.py`: the fail-closed write path.
  - `areas/auctus/enrich/hours-lookups.jsonl`: the lookup log.
- **Still to do outside TORQUE's walls:**
  - JARVIS adds the `auctus-hours-lookup` workload to `routing/policy.json`.
  - ANVIL installs the loop config and the schedule.

**Kenneth, 11-14:** "keep this as a loop for the agents to do everyday".

**Why an agent pass is needed.** The deterministic website pass (`bin/enrich/hours.py`) only finds hours a lead publishes on its own site. In the first test, 1 of 12 NYC brokerage sites did. The hours most businesses show the public are on their Google Business, Yelp or BBB listings, and reading those well takes an agent with web search.

**Why it needs ratification.** It's a new LLM loop. `routing/policy.json` is the kernel, so TORQUE stages this and Kenneth ratifies. Nothing runs before then.

## Proposed workload

| Field | Value |
|---|---|
| Workload id | `auctus-hours-lookup` |
| Owner / operator | auctus / **bosch** (the enrichment lane; `bin/enrich/` is TORQUE's) |
| Class | A by default. The input is company names and public URLs, with no person's data, but per REVOLVER.md all Auctus-adjacent work stays on Claude. |
| Route | Haiku-class at low effort. It's a mechanical lookup and transcription, per routing law. |
| Cadence | Daily at 07:15 ET, after the 07:00 deterministic pass |
| Cap | 60 leads per run: contacted before sourced, then the board order. 40 turns, plus the usual $ cap and 2-strike rule. |
| Input | Leads in `areas/auctus/enrich/hours.json` with status `no-hours`, `no-site` or `blocked`, or no entry at all |
| Output | One `py -3.14 bin/enrich/record_hours.py --id … --hours … --source <url> --method listing` per lead whose hours a public page states, and a run log. Nothing else is written. |
| Then | Re-run `py -3.14 bin/auctus/open_today.py` |

## Rules for the agent (go into the loop prompt verbatim)

- Use only hours a public page states: the business's own site, or its Google Business, Yelp or BBB listing, read logged out. A 403, 429, login wall or CAPTCHA means skip it, never route around it.
- Pass the exact URL that states the hours as `--source`. No source means no record.
- Leave out any day the source doesn't state. Never infer hours from the industry (`open_today.py` already has a separate, labelled "likely-open" tier for that), and never from another branch of the same brand.
- Never call or email a lead to ask. Nothing outward-facing.
- If a listing says "temporarily closed" or "permanently closed", don't record hours. Note it in the run log for lambo.

## Kill condition

**Kill condition:** if after 10 runs (600 lookups) under 25% of looked-up leads get a sourced record, or Kenneth's connect rate on "open-now" leads is no better than on "unknown" leads in `bin/dial/learn.py`'s next readout, stop the loop. Keep the deterministic pass and the industry-norm tier.

**Kill check:** 2026-11-28

## To ratify

Kenneth says yes. JARVIS or the council adds `auctus-hours-lookup` to `routing/policy.json`, and ANVIL installs the loop config. TORQUE writes nothing in the kernel.
