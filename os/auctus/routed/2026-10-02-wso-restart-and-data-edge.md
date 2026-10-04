# Routed: restart Wall Street OS + data-edge learning pass

**From:** TORQUE (auctus) -> **To:** ANVIL (forge; owns `wall-street-os` per os/forge/os.json `products_incubating`)
**Date:** 2026-10-02

## Kenneth's words
"Start the wall street os project up again, I want to actually work on M&A deals, run a data learning
layer to see if there are any more data points or something we can use to get an edge."

## What the seat should do
1. **Bring it back up, safely.** Repo `C:\Users\lionelke\Downloads\wall-street-os` (outside JARVIS).
   As of 2026-10-02 NOTHING is listening on 3002/3030-3032/3120. Start dev on **:3002**
   (`next dev -H 127.0.0.1 -p 3002`; 3000 is squatted). Never `rm -rf .next` under a live server.
   Then `npm run doctor` and `npm run readout`. Report the live numbers, not the August ones.
2. **Uncommitted WIP is sitting in the tree. Triage it before building anything new:** untracked
   `lib/connectors/gleif-core.ts`, `components/CrossLayerPanel.tsx`, `components/SignalFeed.tsx`
   + 12 modified files (registry-core, localStore/pgStore/store, types, doctor, wso-check,
   terminal). Decide: finish + verify + commit, or stash with a note. Don't silently lose it.
3. **Data-edge learning pass. Kenneth's actual ask.** Find data points not yet in the book that
   would discriminate deals in the chosen band (sub-$2M EBITDA, searchers/independent sponsors).
   Rank candidates by: free/keyless?, joins to the SBA spine by name+state or NAICS?, which
   Origination Rank term or DPI term does it light?, measured hit-rate on the current book.
   Known open levers from the August record (start here, measure before building):
   - Distress for PRIVATE cos (30% DPI term, sec-only today): WARN notices (keyless) and
     CourtListener (needs free COURTLISTENER_API_TOKEN, Kenneth's hands).
   - Registry lookup coverage: REGISTRY_LOOKUP_STATES = CO/PA/CT/NY only; uncovered spine states
     IL 5, MI 3, CA 3, TX 3, OH 3.
   - GLEIF (WIP already started; LEI parent/child = ownership signal?).
   - Others worth testing: UCC filings (lender/debt maturity signal), state license renewals,
     owner-age proxies, domain discovery (0/100 companies carry a domain = weakest dedupe key),
     SBA 504, PPP loan data as a size/headcount corroborator.
   Each candidate gets a measured hit-rate on the live book BEFORE it's built in. Report killed
   hypotheses as clearly as winners.
4. **Make it workable for real deals.** Output a short list of the top ~10 names by Origination
   Rank with their score/ceiling, what's unknown, and the first-call questions. That's what
   Kenneth works from.

## Known / don't-retry (from project memory)
- Serial acquirers are NOT in SBA data (franchise brands). No free source gives contactable
  people at scale. Don't re-weight DPI to compensate for missing inputs.
- Rank is NOT calibrated (0 outcomes). Don't call it predictive.
- `docs/research/deal-classification.md` is third-party internal material: never in outreach or
  anything client-facing.

## Unknown
- Whether "work on M&A deals" means WSO-as-product or live deals for the Acquisition Network
  internship. If the latter, the internship desk as design partner #1 is the bridge. Ask Kenneth.
- What the uncommitted WIP was meant to finish.

## Walls
Draft-only on anything outward. Nothing sends. stark builds, ultron verifies (per the loop config).

## Answered by Kenneth (2026-10-02, same session)
"As a product." WSO is a product, not internship deal work. His plan after it: close ONE deal through
WSO, then partner with a broker-dealer investment bank so he can hire interns under Auctus and build
the name. So the goal is a real closed transaction: put "deal-closable" first (named human, financeable
band, buyer match) ahead of building more data legs. Rank the data-edge candidates by how much closer
each one gets a top-10 name to a first call, not by how much DPI it adds.
Regulatory/partnership gating is TORQUE's: see os/auctus/2026-10-02-wso-first-deal-bd-partnership.md.

## Sharpened by Kenneth (2026-10-02, later in session) -- THIS SUPERSEDES THE GOAL ABOVE
Goal = ONE genuinely good lead to put in front of a banker Kenneth knows, who then closes it; Kenneth
earns a commission personally. Not a book, not a platform milestone.
Kenneth has LEFT Acquisition Network. No internship conflict, but do NOT use any list, contact or
data that came from there.
So the data-edge pass ranks every candidate source on one question: does it help pick and prove the
single best name? The deliverable is a one-page lead dossier on the top 1-3 names: who owns it, size
range (low end), why now (signals with receipts), who the likely buyers are, what's unknown, and the
first-call questions. Wait for the banker's buy-box (size, sector, geo, sell- vs buy-side) before
the final pick; TORQUE will pass it on.
