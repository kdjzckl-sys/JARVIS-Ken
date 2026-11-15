# Ultron gate brief: Apify runner (forge), 2026-11-15

**Gate rule:** CLAUDE.md §6. ultron gates every new third-party integration before it goes live, as a supply-chain review, same as a deploy.

**Routed from:** TORQUE, on Kenneth's words "I want you for the leads to install apify install bmw the agents for lead gen" (`os/auctus/routed/2026-11-15-install-apify.md`).

## Bytes under audit (sha256 at dispatch)

- `os/forge/apify/apify_run.py`: bd9fba6eccea240756056034c4cd23a210d1c4a430a85f44272f95cbcf98fc29
- `os/forge/apify/allowlist.json`: ed593b56a3dc2d784092d94f4981a387a617f7b62f41b5ec68fc436feec677f8
- Also read (not pinned):
  - `install.py`
  - `test_apify_run.py` (40/40)
  - `README.md` (the design and Kenneth's steps)

If a hash differs when you start, stop and say so.

## What it is

It's a stdlib-only Python runner, and it is the only path to api.apify.com. No package gets installed. It starts only the 3 allowlisted actors, pinned by immutable id and exact build. The guards:

- **Forced on every run:** `LIMITED_PERMISSIONS`, `restartOnError=false`, no webhooks, plus a per-run `maxTotalChargeUsd`.
- **Local monthly cap:** reserved under a lock before each start.
- **Input policy:** allowed keys only, forced keys, int/list/enum caps, and a LinkedIn and cookie/session/header deny that also catches URL-encoded, NFKC, punycode and zero-width variants.
- **Output:** results go to files only, and the remote run storages are deleted after download.
- **Token:** a DPAPI blob, sent only as an unredirected Authorization header, with no env proxy and no redirects.
- **Install:** `install.py` copies the files to `%LOCALAPPDATA%\jarvis\apify\app` only when an audit pins these bytes with `apify-verdict: SHIP`. `run` refuses from anywhere else.

## Questions to answer

1. **Token boundary.** Can the token reach anything but api.apify.com, through a redirect, a proxy, an error message, a manifest, stdout or the ledger? Is DPAPI CurrentUser acceptable when the residual risk is same-user code? The README says so openly.
2. **Policy bypass.** Can a caller get any of these through?
   - A LinkedIn fetch, a cookie or session, or an enrichment add-on (leads, social, email verification, reviews or reviewer data).
   - A non-allowlisted actor.
   - A different build.

   Try nested keys, type confusion, forced-key collisions and encodings. Also check whether an allowlisted actor could reach LinkedIn on its own, for example by following links from a firm page. `site-crawl` appends exclude globs; `contacts` forces `sameDomain`.
3. **Spend.**
   - Is `maxTotalChargeUsd` the right per-run bound for both pricing models? Apify's OpenAPI says it caps "the total amount charged for all pricing models". Verify if you can.
   - Is the reserve/settle ledger race-safe? Look at the O_EXCL lock with its 300 s stale break.
   - Are failure paths conservative? Unknown usage stays charged at the cap.
   - Can the monthly cap be overrun by concurrent callers or by clock and month edges?
4. **Pin integrity.**
   - Build pin plus the runtime `buildNumber` check, with abort on a mismatch.
   - `check` drift detection (permission, build status, name, new or higher-priced events).
   - The `install.py` hash gate.
   - The `HERE == app` guard on `run`.
5. **Outputs.** Scraped text is untrusted (prompt-injection bait). Is "files plus a Class A manifest marker, nothing routes" enough for downstream bmw/bosch, or does the manifest need more?
6. **Third-party processor.** Apify's cloud sees the target firm URLs and search terms, and briefly holds the results: public business listings and contact details. The precedent is the Jina Reader and Exa lanes (third-party fetchers for public data). Is that consistent, or does it need a kernel decision? Say which. Don't decide it.
7. **Anything else** that should block.

## Output

Write `os/forge/audits/2026-11-15-apify-runner.md`. Write the skeleton first, then findings ranked P0-P3, each with **Where / Failure scenario / Fix**.

Only if the verdict is SHIP, end the file with exactly these three lines (the install gate reads them):

```
apify-pin: apify_run.py <sha256 of the bytes you audited>
apify-pin: allowlist.json <sha256 of the bytes you audited>
apify-verdict: SHIP
```

For SHIP-WITH-FIXES or BLOCK, write `apify-verdict: <that>` and no pin lines.

**Read-only on code:** write only the audit file, and send no network request that spends. Public GETs to api.apify.com metadata are fine; there's no token on the box. Read big files in chunks.
