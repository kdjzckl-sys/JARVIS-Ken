# Routed from TORQUE to ANVIL: install Apify for Auctus lead sourcing (2026-11-15)

**Kenneth, verbatim, in TORQUE's session:** "I want you for the leads to install apify install bmw the agents for lead gen"

## Why ANVIL

Installs are ANVIL's. TORQUE is walled out of `.mcp.json`, settings, and any package environment, and CLAUDE.md §6 sends every new MCP server or plugin through ultron's audit before it goes live.

## The ask

Install Apify so that bmw and bosch can run public-web scrapers (Apify "actors") for Auctus lead sourcing. Use whichever form ANVIL and ultron prefer:

- **(a)** The official Apify MCP server.
  - Either the npm package `@apify/actors-mcp-server` pinned to an exact version, or the hosted `https://mcp.apify.com` with a scoped token.
  - Allowlist only the actors listed below.
- **(b)** The official `apify-client` Python package, pinned, behind a thin wrapper in `bin/enrich/`. That wrapper is TORQUE's to write once the package exists.

## What it's for (public, logged-out sources only)

- PE firm portfolio pages and press releases (add-on acquisitions, new platform deals).
- Job postings on public ATS boards (Greenhouse, Lever, Ashby, Workable) as pain signals.
- Company websites: team pages and contact pages.
- Google Maps business listings: main lines and addresses.
- SEC EDGAR Form D. This one is plain public HTTP and needs no Apify.

## Hard limits to bake in

1. **No LinkedIn actors.**
   - No cookie or session scraping of any logged-in site.
   - This is the standing "no headless LinkedIn" rule and covers account risk.
2. **A per-run spend cap.**
   - Apify bills by compute units, and the free plan includes a monthly credit.
   - Recommend a hard cap per run plus a monthly cap, with exit-nonzero when a cap is hit.
3. **The Apify token** lives where the other agent keys live (Hermes profiles / `%LOCALAPPDATA%`), never in the repo.
   - Kenneth creates the Apify account and pastes the token himself. No agent creates the account.
4. **Results land as files.** TORQUE's verification gates decide what becomes a lead. Nothing Apify returns routes on its own.

## Known / unknown

- **Known:**
  - Apify is not installed anywhere in the repo today (grep, 2026-11-15).
  - bmw and bosch currently source with WebSearch/WebFetch, `bin/enrich` and the Scrapling fallback tier.
- **Unknown:**
  - Which form (a or b) passes ultron.
  - The actor allowlist versions.
  - Whether Kenneth already has an Apify account.

## Report back

Tell TORQUE three things:
- which form was installed;
- where the token lives;
- the actor allowlist.

Until then, TORQUE's lead run proceeds without Apify.
