# bin/enrich/crawlee: decision-maker emails from the firm's own site

Built on Apify's open-source Crawlee (https://github.com/apify/crawlee), with `@crawlee/cheerio` 3.18.2 pinned in `package.json`. It was installed with `--ignore-scripts`.
- Runs locally.
- No Apify cloud, no token, no LLM (Class C).
- It can only emit an address it literally read on a page, with that page's URL.

Kenneth, 2026-11-11: "find the emails somehow use apify github repo". Kenneth, 2026-11-15: "https://github.com/apify/crawlee add this github repo to the approiate agent for Auctus".

**Agents:** bosch is the agent for this lane (channel enrichment), with bmw secondary (`titled.py` for owners on leads that have no DM).

## Order of use (cheapest first)

1. **`profile_hunt.py`**
   - Stdlib only, about 0 RAM and 0 tokens.
   - Finds the DM's own page through sitemaps and surname links, then reads mailto, Cloudflare, JSON and vCard addresses.
   - Best on firms with per-person pages: PE/IB team pages, RIA advisor bios, CPA partner bios.
   - `python bin/enrich/crawlee/profile_hunt.py QUEUE.json --out HITS.json [--threads 8]`
2. **`seeds.py` / `discover_seeds.py`, then `harvest.mjs`, then `match.py`.** This is the Crawlee crawl, up to 10 pages per firm (home, contact, team, about).
   - `python bin/enrich/crawlee/seeds.py OUT.json [--skip-drafted DRAFTS.json]`
   - `node bin/enrich/crawlee/harvest.mjs SEEDS.json OUT.jsonl [maxPagesPerLead=10]`
   - `python bin/enrich/crawlee/match.py SEEDS.json HARVEST.jsonl OUT.json [--write-sidecar]`
3. **`pass2_seeds.py` and `titled.py`.** This is a second pass and owner-title discovery. Measured yield on 11-11 was 0 new matches, so don't expect much.
4. **Only after that: bosch's search-led pass** (WebSearch/WebFetch, off-site first-party pages). It costs about 100k tokens per 85 leads.

## Rules the lane enforces

- `match.py` ties an address to the named DM only if the DM's own first name or initial appears with the surname. That rule exists because surname-only matching picked up relatives.
- Role inboxes never match.
- Nothing goes into the sidecar as `verified` without its source page.
- The write path for emails is `bin/enrich/record_email.py`. It refuses role inboxes, templates and unknown lead ids, and requires `--source`. For leads not yet in deals.json, key the sidecar entry by `dealIdFromTitle(company)` (the cockpit's id scheme).
- The bmw ingest copies the CSV `email` column into `channels.email` with no confidence check. So only a verified address may ever go in a bmw CSV.

## Measured (os/auctus/MEMORY.md, 2026-11-11 and 11-12)

| Run | Result |
|---|---|
| Crawlee crawl, 588 DM leads with a site | 45 DM addresses (8%); 300 sites showed only staff or role inboxes |
| profile_hunt, about 620 leads | 29 verified in about 10 min |
| profile_hunt on $10MM+ firms | 4 of 70 |

Firm sites run out fast: pass 2 found 0.

## Operating notes

- The harness reaps background shells under memory pressure. Run harvest in foreground chunks of about 100 leads with `timeout 560`, and two in parallel only when more than 1.5 GB is free.
- Git-bash `timeout` does not kill a Windows python process.
- `profile_hunt` streams to its output and resumes, with a 75 s cap per lead.
- Nothing here sends anything.
