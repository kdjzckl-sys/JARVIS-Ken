---
description: Complete the cold channels on leads BMW already verified — bosch works the deterministic queue, finds decision-maker emails / social handles / referral paths, and writes them to a sidecar dyno reads. Never sends, never fabricates.
---

# /enrich [count | --phone-only | --gap email|social|referral]

Third move in the motion, sitting between `/target` (BMW sources the human) and `/sequence` (Dyno routes the cleared lead). BMW's gate requires a named DM and a direct **phone** — email is explicitly an inference, not a fact. That leaves most of the pipeline phone-only, and a phone-only lead routes nowhere, because `spark` is a follow-up channel and can never open a thread. This command closes that gap.

If the argument is empty, default to the top 25 by queue rank. Never ask Kenneth to pick leads — the queue already ranks them.

## Read

1. `compass.md`, then `memory.md`, then today's daily note.
2. `areas/auctus/state.md` — booking target and active cohort.
3. `areas/auctus/enrich/state.md` — the run log, so this pass is net-new and not a re-work of leads already attempted twice.
4. `areas/auctus/dyno/state.md` — the verification bar the findings have to clear downstream.

## Steps

1. **Read the pipeline first, before any model work.** This is Class C and free:

   ```
   python bin/enrich/queue.py --stats
   ```

   Report the reachability read as the opening line — how many leads are in the outbound window, how many are PHONE-ONLY and therefore route nowhere today. That number is the whole justification for the run; if it isn't moving across runs, say so plainly.

2. **Pull the ranked queue** at the requested size (`--limit N`, plus `--phone-only` or `--gap <channel>` if Kenneth narrowed it). Phone-only leads rank first by construction — they are the ones dyno currently blocks outright.

3. **Dispatch the `bosch` subagent** against that queue. State the bar up front in the dispatch: firm's own surfaces and public rosters only, no credentialed or logged-in scraping, a citable source URL for anything marked `verified`, and `(not found)` over a plausible guess. NJ/NY footprint still applies — a lead that turns out to be out-of-footprint gets flagged for removal, not enriched.

4. **Verify the sidecar before reporting.** `areas/auctus/enrich/channels.json` must parse, carry no BOM, and every `verified` entry must have a `sources` URL. Spot-check two or three findings against their cited source yourself — the confidence tier is the only thing standing between the pipeline and a bounce campaign, and it is worth checking by hand.

5. **Re-run `--stats`** and report the delta: how many leads moved out of phone-only, broken down by confidence tier. Completed-at-`verified` is the only number that counts as progress; `pattern-matched` findings are recorded intelligence and do not route.

6. **Log one line** to `areas/auctus/enrich/state.md`.

7. **Hand off, don't route.** Tell Kenneth the count now eligible for `/sequence`. Dyno decides what actually clears; bosch never routes and never contacts anyone.

## Rules

- **Never writes to `deals.json`.** Findings go to the sidecar and are joined at read time. Writing a derived contact back into the deal store freezes BMW's own enrichment on the next pass.
- **Only `verified` routes.** A `pattern-matched` address is not a cheap `verified`. Cruise owns deliverability for the whole sending domain; inferred addresses bounce and degrade it for every real lead behind them.
- **Nothing is sent.** This lane produces data, not outreach. Drafting and sending stay with cruise/apex/paddock/spark behind Kenneth's approval.
- **A lead worked twice with no result is finished.** Record it and move on — the queue de-ranks it automatically. Don't loop on unreachable leads to inflate a count.
