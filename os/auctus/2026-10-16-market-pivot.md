# Decision text for JARVIS to file: Auctus market pivot (2026-10-16)

**STATUS: RATIFIED by Kenneth in chat, 2026-10-16** ("I approve of the pivot decision"). TORQUE wrote this text. JARVIS files it in `decisions/` as `decisions/2026-10-16-auctus-market-pivot.md`; TORQUE is walled out of that folder.

## Decision

Auctus is **open to any industry**. Its market is the **whole US**. The **Tri-State area (NY, NJ, CT)** is the **primary market** and everywhere else is **secondary**. Kenneth is positioned as a **growth operator**: he installs AI workflows, automations and proprietary software that cut cost and time and grow the top line. The public contact address is **kenneth@auctussystemsops.com**, which replaces auctussystemsandops@gmail.com.

Kenneth's words: "We are making a pivot open to any industry and the whole US is our market but the Tristate is our primary market and everywhere else is secondary market."

## What it supersedes

- The real-estate-first positioning. The site's Act I was RE deal intelligence; the pipeline is 61% RE brokerage.
- The hard NJ/NY footprint gate in bmw sourcing. Under this decision it becomes tiered: Tri-State = primary, rest of US = secondary. It is no longer a reject.

## Downstream changes (owner, status)

1. Site homepage repositioned, with the email swap. TORQUE built it on branch `feat/grey-blue-landing` in the site repo; it is **not pushed**, and Kenneth publishes it.
2. The footprint gate becomes tiered, not a reject. There are three layers:
   - (a) **DONE 2026-10-16 (TORQUE).** `bin/enrich` phone gate. A number must carry an area code local to the lead's state; a lead with an unknown state still takes Tri-State codes only, which keeps the July national-batch leak shut. CT was added. `market_tier` primary/secondary/unknown is written to the sidecar. Data: `bin/enrich/us_area_codes.json` (377 codes, two sources agree 298/298). Tests green.
   - (b) **ROUTED to ANVIL.** The cockpit ingest gate `jarvis-ui/apps/web/lib/bmwIngest.ts` (owned by nobody) still drops non-NJ/NY leads, and it doesn't persist `hq_state`. Brief: `os/auctus/routed/2026-10-16-ingest-gate-tiered.md`.
   - (c) **TEXT DRAFTED for Kenneth/JARVIS.** The "NJ/NY only" hard rules in `.claude/agents/bmw.md` and `bosch.md` are in the same brief; `.claude/` is walled for TORQUE.
3. Newsletter edition: "The Bottleneck: Real Estate" stays as an edition. A cross-industry edition is optional and **not started**.
4. Free-call qualifier `bin/auctus/qualify.py` scores vertical fit. Its RE/title/mortgage weighting needs to go industry-neutral. **Not changed yet.**

**Kill condition:** if by 2026-12-15 the secondary (non-Tri-State) market has produced 0 qualified calls while costing more than 25% of sourcing effort, collapse back to Tri-State-only sourcing and keep national for inbound only.
**Kill check:** 2026-12-15
