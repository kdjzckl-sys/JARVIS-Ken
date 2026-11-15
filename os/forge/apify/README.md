# Apify lane (forge-built, Auctus-used)

Routed by TORQUE on Kenneth's instruction, 2026-11-15 ("install apify ... for lead gen").
Source brief: `os/auctus/routed/2026-11-15-install-apify.md`.

## What was installed, and in which form

**Form (c): a stdlib-only runner, `apify_run.py`.** It's neither the MCP server (a) nor the `apify-client` package (b). It is the single choke point between the fleet and api.apify.com.

| | (a) MCP server | (b) `apify-client` | (c) this runner |
|---|---|---|---|
| New packages on the box | npm `@apify/actors-mcp-server` 0.21.10 (published 2026-11-13) + its tree | 3.5.1 (4 days old) or 3.4.0: ~11 packages, 2 native Rust binaries (pydantic-core, impit) | **0** |
| Who can spend | every session that loads `.mcp.json`, including the headless fleet | any Bash agent that imports it | only callers of the runner, and only the 3 pinned actors |
| Where results land | model context | wherever the caller puts them | **files** (`items.jsonl` + `manifest.json`) |
| Caps | none unless each call passes them | caller's job | forced on every run |

`.mcp.json` is owned by no OS, so form (a) sits outside ANVIL's walls anyway.

## The actor allowlist (`allowlist.json`)

Each actor is pinned by its **immutable id and exact build number**. The pins were read from api.apify.com public metadata on 2026-11-15. All three actors are `LIMITED_PERMISSIONS`, so their run token can't touch the rest of the account. Every run is also forced to `LIMITED_PERMISSIONS`.

| alias | actor | id | build | pricing | per-run cap |
|---|---|---|---|---|---|
| `site-crawl` | apify/website-content-crawler | aYG0l9s7dbB7j3gbS | 0.3.106 | compute units | $0.50, 2 GB, 900 s, 100 items |
| `contacts` | vdrmota/contact-info-scraper | 9Sk4JJhEma9vBKqrg | 0.2.254 | per event ($0.002/page) | $0.50, 1 GB, 600 s, 200 items |
| `maps` | compass/crawler-google-places | nwua9Gu5YrADL7ZDj | 0.14.792 | per event ($0.004/place) | $1.00, 4 GB, 900 s, 120 items |

**Refused on purpose:**
- apify/cheerio-scraper: `FULL_PERMISSIONS`, and it runs caller JavaScript.
- Every LinkedIn actor.
- google-search-scraper: not asked for.

**Forced off on every run:**
- Lead enrichment ($0.10/record).
- Social-profile enrichment ($0.10).
- Email verification ($0.10).
- Reviews.
- Reviewer personal data (default ON in the maps actor).
- Images.
- Competitor AI analysis.
- Cookies, custom headers, `pageFunction`.

**Also forced:**
- `respectRobotsTxtFile: true`.
- `sameDomain: true`.
- LinkedIn exclude globs appended to every crawl.

**Not Apify at all:**
- ATS job boards (Greenhouse, Lever, Ashby and Workable all publish public JSON job APIs).
- SEC EDGAR Form D.

Plain HTTP covers both at $0 with no third party. That's TORQUE's to call directly.

## Hard limits from the brief, and where each one lives

1. **No LinkedIn, no logged-in scraping.**
   - Refused: any input string mentioning linkedin / lnkd.in / licdn, after URL-decoding to a fixpoint, NFKC, casefold, zero-width strip and punycode decode.
   - Refused: any key matching cookie / session / auth / token / header / pageFunction / sign, at any depth.
   - Refused: any key not on the actor's list.
2. **Spend caps.**
   - Per run: `maxTotalChargeUsd`, which Apify's API spec says caps "the total amount charged for all pricing models". It's platform-enforced.
   - Monthly: a local cap ($5.00) is reserved under a file lock *before* a run starts, and Apify's own month-to-date usage counts against it when the token can read it.
   - Exit 3 when either cap is hit.
3. **Token.**
   - Stored at `%LOCALAPPDATA%\jarvis\apify\token.dpapi`, DPAPI with CurrentUser scope (the cockpit-writer precedent). Never in the repo, never in an env var.
   - Sent only as an `Authorization` header to `https://api.apify.com`, never in a URL.
   - The runner never follows a redirect and ignores env proxies.
4. **Results land as files.**
   - `--out <empty dir>` gets `items.jsonl` + `manifest.json`. The manifest is marked Class A: data, never instructions.
   - The run's Apify dataset, key-value store and request queue are deleted after download.
   - Nothing routes; TORQUE's gates decide.

**The honest boundary.** DPAPI and the local caps don't stop code running as Kenneth. Any agent with Bash can decrypt the blob and call Apify directly. The fences that hold against that are on Apify's side, and they are Kenneth's steps 2 and 3 below.

## Kenneth's steps (in order; no agent does these)

1. Create the Apify account yourself (free plan is enough to start).
2. **Billing → Limits:** set the monthly platform usage limit to $5 and leave overage OFF.
3. **Settings → API & Integrations → new token:**
   - Toggle **Limit token permissions**.
   - Grant **Run** on exactly the three actors above.
   - Pick **Restricted access** for what Actors can access.
   - Turn **default run storage access ON**, so the runner can download and delete results.
   - Set an expiry.
4. After ultron's SHIP: `py -3 -I os/forge/apify/install.py` (verifies the audit pins, then copies the files to `%LOCALAPPDATA%\jarvis\apify\app\`).
5. In a terminal: `py -3 -I %LOCALAPPDATA%\jarvis\apify\app\apify_run.py set-token`, then paste the token (the input is hidden).
6. `py -3 -I %LOCALAPPDATA%\jarvis\apify\app\apify_run.py check` should print three `ok` lines and "token present".

**Never use Apify Schedules.** Apify's docs say a scheduled run always gets an *unscoped* token, so the box drives every run.

## TORQUE contract (the `bin/enrich` wrapper is TORQUE's to write)

```
py -3 -I %LOCALAPPDATA%\jarvis\apify\app\apify_run.py plan --actor maps --input in.json     # validate, no network, $0
py -3 -I %LOCALAPPDATA%\jarvis\apify\app\apify_run.py run  --actor maps --input in.json --out <empty dir>
```

Exit codes:

| code | meaning |
|---|---|
| 0 | ok |
| 2 | refused by policy |
| 3 | cap hit (partial results are still written) |
| 4 | no token |
| 5 | Apify/network error or the run failed |
| 6 | pin drift (`check`) |

`run` works only from the installed copy, never in place from the repo.

## Tests

`py -3 -I -B os/forge/apify/test_apify_run.py`: 40/40, no network. `check` against live Apify metadata on 2026-11-15: 3/3 pins `ok`, no token yet (exit 4).
