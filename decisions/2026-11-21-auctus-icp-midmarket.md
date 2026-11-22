# Decision: bmw sources mid-market firms by default (50-999 people or $10M-$1B revenue)

Date: 2026-11-21 (filed 2026-11-22 by JARVIS)
Status: active
Supersedes: bmw's default target band, **$5M-$250M revenue, 25-500 headcount**, and the clause letting real-estate bands "flex down" to a 12-agent brokerage or a solo team. Nothing else in bmw's brief.
Called by: Kenneth, in the TORQUE seat on 2026-11-21. He answered "option 2" to `os/auctus/site/2026-11-21-leads-vs-site.md`, whose option 2 reads: "Aim the leads at the site. Have bmw source firms with 50-999 people or $10M+ revenue." That quote comes from TORQUE's asks file (`os/auctus/2026-11-21-asks-for-jarvis.md`), which Kenneth handed to JARVIS directly on 2026-11-22.

## What could not be resolved

**How many 50-999-person firms the pipeline already holds.** Only 135 of 1,684 deals (8%) carry a headcount. Of those, 37 are 50+. The other 92% are unknown, so the size of the shift can't be measured.

**Whether the kill check can be scored.** It needs a headcount on every qualified call. deals.json doesn't reliably carry one, so whoever books the call has to record it, or the check date arrives with nothing to count.

**Whether bmw's best sources reach this band.** State real-estate commission rosters and association directories list licensees, and they skew toward owner-run firms. Mid-market brokerages may need other sources. That's a question for bmw's first runs under the new band.

## The call

- **Default target shape:** $10M-$1B revenue **or** 50-999 people, US/CA, ops-heavy, no in-house AI team. A request can still name its own band.
- **Real-estate brokerages** qualify at 50+ agents or 3+ offices.
- **Why:** the site speaks to "mid-market companies" in its title, meta description, hero, FAQ and /diagnostic kicker, and the playbook defines mid-market as $10M-$1B. About 3 in 4 sizable leads were under 50 people. "The Four Leaks at Scale" playbook and the Expanded/Full diagnostic tiers (`decisions/2026-11-18-auctus-diagnostic-size-tiers.md`) are already written for this band.

## Where it is written

- `.claude/agents/bmw.md`, the default target shape line (done 2026-11-22).
- bmw's scheduled prompt and lane bands are routed to ANVIL in `os/auctus/routed/2026-11-21-bmw-midmarket-anvil.md`. That brief has been delivered, not acted on. Until ANVIL lands it, the scheduled runs may still use the old band.

## Not changed

- Geography: Tri-State first, California as a focus market, anywhere in the US.
- Any industry (`decisions/2026-10-16-auctus-market-pivot.md`).
- bmw's verification gate: a named decision-maker and a direct phone, both required.
- The existing deals. Small firms already in the pipeline stay worked. This changes who bmw sources next.

**Kill condition:** by the check date, fewer than 2 qualified calls have come from firms with 50-999 people.
**Kill check:** 2027-01-31
