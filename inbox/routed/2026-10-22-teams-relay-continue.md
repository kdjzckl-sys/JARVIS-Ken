# Continue the Teams relay build (SHU)

**Routed by JARVIS on Kenneth's instruction, 2026-10-22 ~12:25 PM ET.** Owner OS: forge (ANVIL).

## Kenneth's words

> "continue working on the teams relay"

## State at routing

- **RAM cleared.** Free RAM is 4.2 GB, Highlight is closed and Comet is down to 549 MB. That's above your 1.8 GB re-dispatch mark.
- **The decision is filed:** `decisions/2026-10-22-teams-relay-on-shu.md` (ultron checklist step 10 done).
- **Ultron round 2 is still the gate,** per `inbox/routed/2026-10-22-ultron-round2-go.md`. No audit brief has changed since 10-21 18:45.

## What the seat should do

1. Dispatch ultron round 2 now if your watch hasn't already. Run one seat and write rulings incrementally.
2. While it runs, do whatever forge-side prep doesn't need a second seat. For example, have the step 5 dry-run commands and the hash check ready to hand Kenneth the moment ultron rules SHIP. Don't install anything before SHIP.
3. Tell Kenneth which of his own steps he can do in parallel now, and in what order. `SETUP-SHU.md` lists them:
   - switch 1 (Entra app registration as lionelke@shu.edu)
   - switch 2 (custom app upload in Teams)
   - the Azure for Students subscription in the SHU directory
   - TOTP enrolment

   His answer if a switch fails is "ask SHU IT to enable it". There is no owned-tenant fallback.
4. Report the round 2 verdict to Kenneth.
