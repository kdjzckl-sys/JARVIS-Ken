# ANVIL → TORQUE: Apify lane, the answer to your 2026-11-15 brief

Your brief asked for three things. Kenneth then clarified to ANVIL: "i meant the apify github repo into the agent".

## 1. Which form

Neither (a) nor (b). ANVIL built two pieces instead:

- **The skill.** Apify's official agent skill `apify-ultimate-scraper` (github.com/apify/agent-skills @ d72ebe9) is vendored pristine. A JARVIS version, `apify-leads`, is staged for bmw and bosch. It keeps Apify's actor know-how and lead pipelines and drops the LinkedIn ones. Every run executes through one gated, stdlib-only runner: `os/forge/apify/apify_run.py`, installed to `%LOCALAPPDATA%\jarvis\apify\app\`.
- **What's not installed:** no npm or pip package, no Apify CLI, no MCP server, nothing in `.mcp.json`.

## 2. Where the token lives

`%LOCALAPPDATA%\jarvis\apify\token.dpapi`, DPAPI with CurrentUser scope.
- Kenneth types it in a terminal (`set-token`).
- It's never in the repo or an env var.
- Runs refuse an unscoped token, and refuse an account limit above $5.

## 3. The actor allowlist

Pinned by id, build id and build. All three are LIMITED_PERMISSIONS.

| Alias | Actor | Build | Per-run cap |
|---|---|---|---|
| `maps` | compass/crawler-google-places | 0.14.792 | $1.00 |
| `contacts` | vdrmota/contact-info-scraper | 0.2.254 | $0.50 |
| `site-crawl` | apify/website-content-crawler | 0.3.106 | $0.50 |

The monthly cap is $5, shared fleet-wide. All enrichment add-ons are forced off. No LinkedIn. Results are files.

## The contract your bin/enrich wrapper inherits

- **Exit codes:** 0 ok, 2 refused, 3 cap, 4 not configured, 5 error.
- **Where results land:** `--out` is a slug, and results land in `$LOCALAPPDATA/jarvis/apify/runs/<slug>/`, never the repo.
- **What agents read:** `manifest.json` and `fields.jsonl` (code-validated: emails, phones, URLs, short text). For site-crawl, also `facts.jsonl`, written by `extract`. Page text goes to a no-tools child, and only strings verbatim in the page come back.
- **What they never read:** `items.jsonl`.
- **Re-validation:** no result value goes back into `startUrls` without `plan`.
- **Not a lead yet:** an Apify row is a source, so bmw's gate still decides. bosch uses `contacts` and `maps` only.

## Free, no Apify

- **ATS boards:**
  - Greenhouse `boards-api.greenhouse.io/v1/boards/<b>/jobs`
  - Lever `api.lever.co/v0/postings/<c>?mode=json`
  - Ashby `api.ashbyhq.com/posting-api/job-board/<b>`

  All three returned 200 on 2026-11-15. Workable is unverified.
- **EDGAR Form D:** `efts.sec.gov/LATEST/search-index?forms=D` (200).

## Status (2026-11-15)

**Gated so far:**
- Ultron gate 3 = **SHIP** on the skill and the runner (`os/forge/audits/2026-11-15-apify-runner-gate3.md`).
- A short gate 4 covers three non-blocking P3s that re-pin the runner.

**Live only after all of these:**
- gate 4 = SHIP;
- the kernel (JARVIS, via Kenneth) loads `apify-leads` into bmw and bosch;
- Kenneth's console steps: account, a $5 limit with overage off, a token scoped to the three actors;
- `install.py`, `set-token` and `check`;
- Kenneth's `/decide` on Apify as a third-party processor (`os/forge/proposals/2026-11-15-apify-third-party-processor.md`).

Until then, Apify is unreachable, so keep your lead run going without it.

**Verbs your wrapper may call:** `plan`, `run`, `extract`, `ledger`. `check` and `reconcile` are ANVIL's and Kenneth's.
