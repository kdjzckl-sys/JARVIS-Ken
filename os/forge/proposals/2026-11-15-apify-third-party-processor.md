# Draft for /decide: Apify as a third-party fetcher for Auctus prospect sourcing

**Drafted by:** ANVIL, 2026-11-15. This is a draft only. `decisions/` is the kernel's. Kenneth decides, and JARVIS writes the decision.

**Raised by:** ultron gate 1, question 6 (`os/forge/audits/2026-11-15-apify-runner.md`). It "needs a kernel decision, probably /decide (cheap to reverse)". Ultron's position is that the first live run waits for this decision.

## The call

May bmw and bosch send Auctus prospect targeting to Apify's cloud? That targeting is:
- firm names and URLs;
- Maps search terms plus a city.

Apify would run the actors and briefly hold the results until the runner downloads and deletes them. The results are public business listings and the contact details published on firm websites.

## What's true today

- **Apify runs no LLM on it.** It's a fetch and scrape service. The lane's one model call is `extract`, on Anthropic, so Class A stays on Anthropic. The Class A rule ("never leaves Anthropic") is written for model egress, but CLAUDE.md defines Class A by content, and prospect targeting is Class A content.
- **The only precedent is in docs, not `decisions/`.**
  - Jina Reader (Agent-Reach): a third-party fetcher for public pages. Its `lane: leads` path already sends prospect URLs to a third party.
  - Exa: keyless. Its own audit note calls an Auctus prospect query "Class A territory".
- **How Apify differs from both:**
  - results are created and held on Apify storage until the runner deletes them;
  - two of the three actors (contacts, maps) are community code from independent developers. They run on Apify's cloud, not on the box, and with limited permissions.

## Options

| Option | Effect |
|---|---|
| A. Allow, public-data lane | Apify, Jina and Exa are approved third-party fetchers for public business data. Inputs are limited to firm names, firm URLs and place searches. Nothing about Kenneth, and no client data, may be sent. Remote copies are deleted after download (the runner already does this). |
| B. Allow Apify-maintained actors only | Same as A, but `contacts` and `maps` come out. That leaves only `site-crawl`, which loses Maps listings, the main new reach. |
| C. Decline | The runner stays uninstalled, and bmw/bosch keep WebSearch/WebFetch, Scrapling and Jina. |

**ANVIL's read:** A. The inputs are public firm identifiers, and the outputs are public listings.
- **Remote deletion:** enforced in code on every path where Apify returned a run id. `reconcile` covers a hard kill. If a start request's response is lost after Apify created the run, that run is bounded by its own timeout and charge cap, and its storage by Apify's retention.
- **Page text:** reaches bmw only as verbatim facts, through a no-tools extractor.
- **Reversible in a day:** uninstall, then revoke the token.

It is still Kenneth's call. Ultron explicitly did not decide it.

**Kill condition:** any Apify run whose input carried a person's name, Kenneth's data or client data, or any result row reaching an outbound channel without bmw's gate.

**Kill check:** 2026-12-15.

The same decision should cover the Jina `lane: leads` path, which already does the same thing without a decision.
