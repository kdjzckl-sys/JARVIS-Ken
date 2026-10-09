You are running in autonomous mode (scoped one-off: enrich an existing queue, do NOT run a new sweep).

## Context

The 2026-07-31 run already built the universe. It filtered 6,932 NY DOS Socrata
license records down to **383 net-new in-band independent brokerages** (8–60
licensees, franchises stripped, prior-run firms removed) across six NY outer-ring
counties, every row carrying a named broker of record.

That file is `areas/auctus/bmw/2026-07-31-ny-outer-ring-registry-queue.csv`.

It is **not ingestable**, for two reasons, and fixing both is this run's entire job:

1. It has no `phone` column. The Auctus pipeline requires a named decision-maker
   AND a direct phone — a row without one is an unqualified lead, and ingesting
   383 of them would inflate `sourced` by 59% with companies nobody can call.
2. Its columns don't match the ingest schema, and it sits in `areas/auctus/bmw/`
   rather than `JARVIS/wiki/raw/agents/bmw/`, which is the only directory
   `lib/bmwIngest.ts` reads.

## Your job this run

1. Read the queue CSV. Rank by the `licensees` column, descending (more
   licensees = larger independent = more revenue, and the band is already capped
   at 60). Take the **top 40 rows only**. Do not process all 383 — a small
   callable batch beats a large uncallable one, and Kenneth calls top-down.

2. Act as the `bmw` subagent (see `.claude/agents/bmw.md`): read that file and follow it in this session, and enrich exactly those 40:
   for each, find the **direct dial** and the broker of record's **title**.
   `principal_broker_registry` already gives you the name — carry it through as
   `decision_maker_name`, cleaned to readable case ("STEMPEL MARK D" → "Mark D
   Stempel"). Registry name order is `LAST FIRST MIDDLE`; do not emit it raw.

3. **Verification gate — the whole point of this run.** A row ships ONLY if it
   has a named decision-maker AND a phone you actually confirmed against a
   primary source (the brokerage's own site, its Google Business listing, the NY
   DOS record). A main line for a 12-licensee independent office is acceptable
   and normal; a guessed, pattern-generated, or unverified number is not. Set
   `phone_confidence` honestly: `verified` (you saw it on a primary source) or
   `likely` (a single secondary source). Never invent a number to fill a cell.
   **Shipping 22 verified rows is a success. Shipping 40 rows where 18 are
   guesses is a failure**, and it is worse than shipping nothing, because the
   guesses are indistinguishable from the real ones once they're in the pipeline.

4. Write the enriched CSV to
   `JARVIS/wiki/raw/agents/bmw/2026-07-31-ny-outer-ring-enriched.csv`
   — that exact directory, or the ingest cannot see it. Header, exactly:

   `company,industry,hq_city,hq_state,decision_maker_name,title,phone,phone_confidence,signal,signal_source,fit,signal_score,reachability,notes`

   - `hq_state` is `NY` for every row (all six counties are New York).
   - `industry` is `Real Estate Brokerage`.
   - `fit`, `signal_score`, `reachability` are 1–5 integers. Score them
     honestly against the Auctus offer; do not default everything to 5.
   - `notes` carries the real intel: licensee count, branch offices, license
     type, expiry, and anything you learned that changes how Kenneth opens the
     call. This is the field that ends up in front of him.
   - Leave a cell empty rather than filling it with a guess.

5. Append a one-line entry to `areas/auctus/bmw/state.md`.

6. Write the brief to `JARVIS/wiki/raw/agents/bmw/2026-07-31-ny-outer-ring-enrichment.md`.
   Report the honest numbers: how many of the 40 you attempted, how many shipped
   verified, how many you dropped and why. Name the counties and the largest
   firms in the batch. If a source blocked you (Imperva, a login wall, a 403),
   say so by name — the 07-31 run's finding that NJ REC/DOBI is Imperva-walled
   and confirmation-only is exactly the kind of durable method note that is worth
   more than a lead.

## Constraints

- **Do not end your turn while the enrichment is still in flight.** The 2026-07-31
  run ended on "BMW resumed in the background to write the deliverables. Waiting
  on it." No such process survived, no brief was ever written, and the run still
  recorded `status=ok` after spending $37.38. Finish the enrichment yourself,
  then confirm with Read/Glob that both the CSV and the brief exist on disk and
  are non-empty. Only then write your final message. A run that files no brief
  is now recorded as a hard failure (`status=error reason=no_brief`).
- Do NOT run a new sweep, a new county, or a new registry. The universe is built.
  Enrichment only.
- Don't touch `compass.md`, `memory.md`, `decisions/`.
- Do not write to `areas/auctus/lambo/deals.json`. Ingestion is a separate,
  explicitly-triggered step — this run's output is a CSV, nothing more.
- Token budget: max 500K input, 20 turns.

End your final message with:
`Enriched <n>/40 verified — CSV at <csv-path> — brief at <brief-path>.`
