# Decision: The Auctus diagnostic is priced by size and scope, in three tiers

Date: 2026-11-18
Status: active
Supersedes: the single-price diagnostic ($2,499 in the 11-17 playbook draft; $2,500 in the `os/auctus/rates/README.md` ladder) **for the diagnostic rung only**. Build ("from $6,000") and Managed ("from $2,500/mo") are unchanged.
Called by: Kenneth, directly, in session: *"Price it on size and scope to it"*, then *"approve the tiers and use $2,500"*.

## What could not be resolved

**Whether $15,000 is right for a $250M-$1B buyer.** It came from scaling the published $2,500 rung by days of work. It doesn't come from a market benchmark, because no source for one was verified. Nobody has bought any tier yet, so every price here is untested.

**Whether the site should show prices.** auctussystemsops.com currently shows no diagnostic price: the fee is "quoted on the free call". This decision governs the playbook and the call. It does not publish prices on the site.

## The call

| Tier | Fits (whichever is larger, size or scope) | Price | Time | Covers |
|---|---|---|---|---|
| Focused | under $75M revenue, or up to 10 locations / one region / one business line | **$2,500** | 1 week | up to 10 locations of reviews, 2 internal data sources, 3 leadership interviews |
| Expanded | $75M-$250M, or 11-40 locations / 2-3 regions | **$7,500** | 2 weeks | up to 40 locations, 4 data sources, 6 interviews, per-location scorecard, pilot-and-control design |
| Full | $250M-$1B, or 40+ locations / multiple regions or business lines | **$15,000** | 3-4 weeks | all locations in scope, 6 data sources, 10+ interviews, scorecards by location, region and business line, owner-by-leak map, phased plan |

- The full diagnostic fee is credited to the build.
- No tier promises an outcome.
- The base price is **$2,500**, not $2,499, everywhere it is quoted.
- Where it is written: section 10 of `os/auctus/playbook/2026-11-17-playbook.md`, which every edition rendered by `os/auctus/playbook/render.py` carries.

## Not changed

- Build and Managed rungs.
- The positioning line: "We are listening to their problems and proposing a custom solution, not selling a one size fits all." The tier sets the scope of the diagnostic, not the solution.
- The free 20-minute call stays free.

**Kill condition:** by the check date, five or more qualified buyers in the Expanded or Full band have been quoted on a call, and none has bought. Or the tier price comes up as the stated reason in two or more of those losses.
**Kill check:** 2027-02-18
