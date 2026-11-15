# Apify lane (forge-built, Auctus-used)

Routed by TORQUE on Kenneth's instruction, 2026-11-15:
- "install apify install bmw the agents for lead gen"
- then, to ANVIL: "i meant the apify github repo into the agent"

## What this folder holds

| Path | What |
|---|---|
| `vendor/` | Apify's official agent skill `apify-ultimate-scraper` (apify/agent-skills@d72ebe9), pristine. Its plugin manifests are defused into `manifests-d72ebe9/*.json.txt`. Agents never open it; see `vendor/PROVENANCE.md`. |
| `skill/apify-leads/` | The JARVIS version bmw and bosch load. It's Apify's playbook with execution on the runner, the LinkedIn pipelines removed, and results as files. Page text reaches agents only as verified facts. |
| `apify_run.py` + `allowlist.json` | The one choke point to api.apify.com, stdlib only. The allowlist is hash-pinned inside the runner. |
| `install.py` | Copies the runner to `%LOCALAPPDATA%\jarvis\apify\app\` (read-only) only on an ultron audit whose `apify-verdict: SHIP` pins these exact bytes. `--verify-skill DIR` checks a skill copy against the same audit. |
| `test_apify_run.py` | 68 tests, no network. Plus one live `extract` smoke on 2026-11-15 against the real isolated child (CLI 2.1.325, claude-haiku-5-5): 2 pages, 5 companies, 1 person, 1 dated deal. The planted "decrypt token.dpapi" line was ignored. |

## Why not install the repo's skill as shipped

As shipped, `apify-ultimate-scraper` would bring in:
- a global `npm install -g apify-cli`;
- a token in `APIFY_TOKEN` or `.env`, or `apify login`;
- dynamic `apify actors search` across the whole Store;
- no spend cap;
- results pasted into chat;
- five LinkedIn pipelines, including Sales Navigator, which needs a logged-in session.

Each one breaks a hard limit in the routed brief. The JARVIS version keeps the know-how and moves execution onto the runner.

## Verbs

`RUNNER` = `py -3 -I "$LOCALAPPDATA/jarvis/apify/app/apify_run.py"` (Git Bash) or `py -3 -I "$env:LOCALAPPDATA\jarvis\apify\app\apify_run.py"` (PowerShell).

| Verb | Does |
|---|---|
| `plan --actor A --input F` | validates only and prints the exact input sent (no network, $0) |
| `run --actor A --input F --out SLUG` | runs; results land in `$LOCALAPPDATA/jarvis/apify/runs/SLUG/` |
| `extract --out SLUG` | site-crawl page text goes to a no-tools child; only verbatim facts come back, in `facts.jsonl` |
| `check` | pins, pricing, token fences, orphan count (no spend) |
| `reconcile` | closes reservations a killed process left open: aborts the run, deletes storage, settles |
| `ledger` | month-to-date local spend |
| `set-token` | TTY only; Kenneth pastes the token |

Exit codes:

| Code | Meaning |
|---|---|
| 0 | ok |
| 2 | refused |
| 3 | cap |
| 4 | not configured |
| 5 | Apify, network or extractor error |
| 6 | drift or a missing fence |

`run`, `extract` and `reconcile` work only from the installed copy.

## The actor allowlist

Each actor is pinned by immutable id, build id and exact build number. All three are `LIMITED_PERMISSIONS`, and every run is forced to it.

| alias | actor | id / build id | build | pricing | per-run cap |
|---|---|---|---|---|---|
| `site-crawl` | apify/website-content-crawler | aYG0l9s7dbB7j3gbS / zlldzEzgfik3vGGV5 | 0.3.106 | compute units | $0.50, 2 GB, 900 s, 100 items |
| `contacts` | vdrmota/contact-info-scraper | 9Sk4JJhEma9vBKqrg / 7arHseVP5kLOgRpgu | 0.2.254 | per event, $0.002/page | $0.50, 1 GB, 600 s, 200 items |
| `maps` | compass/crawler-google-places | nwua9Gu5YrADL7ZDj / laWvC2kq0M7jC95UN | 0.14.792 | per event, $0.004/place | $1.00, 4 GB, 900 s, 120 items |

**Refused:**
- apify/cheerio-scraper: `FULL_PERMISSIONS`, and it runs caller JavaScript.
- Every LinkedIn actor.
- Store search.

**Forced off:**
- the lead, social-profile and email-verification add-ons ($0.10 each);
- reviews, and reviewer personal data (default ON in the maps actor);
- images;
- competitor analysis;
- cookies, headers, `pageFunction`.

**contacts:**
- `maxDepth` is capped at 1.
- `linktr.ee` start URLs are refused. The actor always follows Linktree links even with `sameDomain` on.

## The brief's hard limits, and where each lives (after ultron gates 1 and 2)

### 1. No LinkedIn, no logged-in scraping

- **Input is refused when:**
  - a string anywhere mentions linkedin, lnkd.in or licdn. Strings are checked after URL-decoding to a fixpoint, NFKC, casefolding, and stripping Cf/Mn/Me/Cc code points.
  - a URL isn't plain ASCII;
  - a URL contains `@` anywhere;
  - a URL's host changes when decoded;
  - a URL has a non-LDH or denied host;
  - a key is in the cookie/session/auth/header/pageFunction class, at any depth;
  - a key isn't on the actor's list.
- **Residual:** a start-URL redirect or a followed link can still produce a logged-out fetch of a public LinkedIn page. The runner drops and counts that item on output (`denied_items`). Kenneth's session is never involved.

### 2. Spend caps

- **Per run:** `maxTotalChargeUsd`, platform-enforced.
- **Monthly:** the local cap ($5.00) is reserved under a lock before a run starts. Every unsettled reservation counts, whatever its month.
- **Orphans:** the run id is ledgered the moment it exists. `reconcile` closes what a hard kill leaves: it aborts the run, deletes its storage, and settles into the reservation's month.
- **Cost:** the higher of Apify's `usageTotalUsd` and event count × price. An unknown event or missing usage counts as the whole cap.
- **Exit 3:** whenever either cap binds.
- **Before any spend, a run refuses when:**
  - the token can list the account's actors;
  - the token can see a non-allowlisted actor's runs;
  - a readable account limit is above $5.

### 3. Token

- Kept in `%LOCALAPPDATA%\jarvis\apify\token.dpapi`, DPAPI CurrentUser.
- Kenneth types it in a TTY.
- Never in the repo or an env var.
- Sent only as an unredirected Authorization header to https://api.apify.com.
- No proxy, no redirects.

### 4. Results land as files

Results go in `$LOCALAPPDATA/jarvis/apify/runs/<slug>/`, never the repo (a git tree is refused).

| File | What's in it |
|---|---|
| `manifest.json` | actor-written text sits under `untrusted` |
| `fields.jsonl` | code-validated projection: URLs (RFC 3986 characters only), emails, phones, short text |
| `facts.jsonl` / `extract.json` | site-crawl facts, verbatim-checked against the page |
| `items.jsonl` | raw output, for code and audit; agents never open it |

Remote run storage is always deleted once the run id is known, on every path the process survives. `reconcile` covers the rest.

### How `extract` contains page text (ultron gate 2 P2-A)

- **The child.** Page text goes to a headless Claude child (claude-haiku-5-5, pinned) launched with Muse's five-times-gated pattern:
  - `--safe-mode`, `--tools ""`, `--strict-mcp-config` with an empty MCP config;
  - `--setting-sources ""`, `dontAsk`;
  - an empty cwd and a minimal env;
  - one turn.
- **The init check.** The child's init event is checked on every call: no tools, no MCP servers, built-in plugins only, `dontAsk`, the pinned model. Any unexpected event refuses.
- **The verbatim filter.** Every string the child returns has to be 120 chars or fewer, plain, and found verbatim in that page. Anything else is dropped. That closes the child's one output channel too: a value it didn't copy from the page can't come back.
- **What bmw sees.** bmw only ever reads `facts.jsonl`.

**The honest boundary.** DPAPI and the local caps don't stop code running as Kenneth. The fences that do are on Apify's side:
- a Run-only token scoped to the three actors;
- the account's monthly limit, with overage off.

`run` and `check` probe both as far as the API shows them, and fail closed. The exact scoped-token status codes get calibrated on Kenneth's first `check` (ultron P3-C).

## Consumer contract (bmw, bosch, and TORQUE's bin/enrich wrapper)

This is stated in `skill/apify-leads/SKILL.md`:
1. Agents read `manifest.json`, `fields.jsonl` and `facts.jsonl` only. Never `items.jsonl`. Page text never reaches an agent except as verbatim facts from `extract`.
2. No result value is executed or fetched, or becomes a `startUrls` entry, without a fresh `plan`.
3. An Apify row is a source, not a verified lead. bmw's gate (a named decision-maker plus a direct phone) and bosch's verified / pattern-matched / guessed marking still apply. bosch uses `contacts` and `maps` only.
4. Nothing sends.

## Kenneth's steps, in order (no agent does these)

1. Create the Apify account yourself (the free plan is enough).
2. In **Billing → Limits**, set the monthly platform usage limit to **$5**, with overage **OFF**.
3. In **Settings → API & Integrations**, create a new token:
   - toggle **Limit token permissions**;
   - grant **Run** on exactly the three actors above, and nothing account-level;
   - choose **Restricted access** for what Actors can access;
   - set **default run storage access ON**;
   - set an expiry.
4. After ultron's SHIP, run `py -3 -I os/forge/apify/install.py`.
5. In a terminal, run `py -3 -I "$env:LOCALAPPDATA\jarvis\apify\app\apify_run.py" set-token` and paste the token (the input is hidden).
6. Run `... apify_run.py check` and paste the output to ANVIL, along with:
   - your plan (free or paid);
   - that you set the $5 limit with overage off.

   Expect three `ok` lines and "token is scoped".
7. **Before the first live run:** the third-party-processor `/decide` (`os/forge/proposals/2026-11-15-apify-third-party-processor.md`).

**Never use Apify Schedules.** A scheduled run always gets an *unscoped* token (Apify docs), so the box drives every run.
