# 2026-10-16: Auctus is open to any industry, with the whole US as its market; Tri-State is primary

**Decided by:** Kenneth, in TORQUE's session on 2026-10-16 ("I approve of the pivot decision"), and confirmed to JARVIS in a separate session the same day before this was filed. Not convened at `/board`. TORQUE drafted the text (`os/auctus/2026-10-16-market-pivot.md`), and JARVIS filed it because TORQUE is walled out of `decisions/`.
**Supersedes:** the NJ/NY-only footprint rule Kenneth gave on 2026-07-10. That rule was never filed as a decision. It lived in code (`jarvis-ui/apps/web/lib/bmwIngest.ts` `FOOTPRINT`), in the bmw brief, and in the bosch brief. It also supersedes the real-estate-first positioning.

## The call

Auctus is **open to any industry**. Its market is the **whole US**. **Tri-State (NY, NJ, CT)** is the **primary** market and everywhere else is **secondary**. Kenneth is positioned as a **growth operator**: he installs AI workflows, automations and proprietary software that cut cost and time and grow the top line. The public contact address is **kenneth@auctussystemsops.com**, replacing auctussystemsandops@gmail.com.

Kenneth's words: *"We are making a pivot open to any industry and the whole US is our market but the Tristate is our primary market and everywhere else is secondary market."*

## What changes

- The footprint gate is **tiered, not a reject**. Primary = NJ/NY/CT, secondary = any other US state, and unknown = blank state. A blank state is never ranked as primary. The 2026-07-31 leak was a national directory batch with blank geo, 4 of 6 of them out of state.
- Every sourced row carries `hq_state`. Today deals.json carries no state field (0 of 1,371 deals).

## Downstream (owner, status at filing)

1. Site homepage repositioned and the email swapped. TORQUE built it on branch `feat/grey-blue-landing` in the site repo. **Not pushed**; Kenneth publishes it.
2. Footprint gate, three layers:
   - (a) The `bin/enrich` phone gate is tiered, with area codes local to the lead's state, CT added, and `market_tier` written to the sidecar. Done by TORQUE, tests green.
   - (b) The cockpit ingest gate `jarvis-ui/apps/web/lib/bmwIngest.ts` is assigned to forge and routed to ANVIL. Brief: `os/auctus/routed/2026-10-16-ingest-gate-tiered.md`.
   - (c) The NJ/NY hard rules in `.claude/agents/bmw.md` and `bosch.md` were replaced with the tiered text. JARVIS applied this on Kenneth's confirmation, 2026-10-16.
3. The newsletter keeps "The Bottleneck: Real Estate". A cross-industry edition is optional and not started.
4. `bin/auctus/qualify.py` vertical-fit scoring is still weighted to RE/title/mortgage. It needs to be industry-neutral. **Not changed yet.**

## Risk accepted

Sourcing effort spreads beyond the market where Kenneth can meet people in person. Cold-call days stay Fri+Sat. National leads compete for the same call slots, so primary ranks first all else being equal.

**Kill condition:** if by 2026-12-15 the secondary (non-Tri-State) market has produced 0 qualified calls while costing more than 25% of sourcing effort, collapse back to Tri-State-only sourcing and keep national for inbound only.
**Kill check:** 2026-12-15
