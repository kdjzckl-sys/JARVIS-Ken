# Routed by TORQUE: move the Auctus ingest gate from NJ/NY-only to tiered US (2026-10-16)

## What Kenneth said

He said: "yes i would loosen the lead fitler and I approve of the pivot decision". The pivot: "open to any industry and the whole US is our market but the Tristate is our primary market and everywhere else is secondary market". Decision text, ratified: `os/auctus/2026-10-16-market-pivot.md`.

## What ANVIL should do (file is owned by nobody per `os/registry.py who`; TORQUE is walled out)

`jarvis-ui/apps/web/lib/bmwIngest.ts`:
1. `FOOTPRINT = new Set(["NJ","NY"])` and `inFootprint()` currently DROP any lead positively resolved to another state. Change it to: **keep every US state**, and tag each lead with `market_tier`. The tiers are `primary` (NJ, NY, CT), `secondary` (any other US state) and `unknown` (blank).
2. **Persist `hq_state` and `market_tier` into the deal written by `addSourcedDeals`.** Today deals.json carries NO state field at all (0 of 1,371 deals). That is why TORQUE's phone gate has to fall back to parsing "City, ST" out of `subtitle`. `bin/enrich/phones.py lead_state()` already reads `hq_state` first, so persisting it is all that's needed.
3. Keep the blank-state caution: `unknown` must not be ranked as primary. The 2026-07-31 leak was a national directory batch with blank geo, 4 of 6 out of state. Rank order should be primary > secondary > unknown, or an equivalent.
4. Any cold-call-queue or `/pipeline` ranking that assumes NJ/NY should treat `market_tier` as an input: primary first, all else equal.
5. A test proving: a TX lead is kept as secondary, a CT lead is kept as primary, and a blank-state lead is kept as unknown, not primary.

## Agent-file text (walled: `.claude/` — for Kenneth to paste or JARVIS to apply)

**`.claude/agents/bmw.md` line ~191.** Replace the "NJ/NY only — footprint is a hard gate" bullet with:

> - **Market: whole US, Tri-State primary (Kenneth, 2026-10-16, supersedes the 2026-07-10 NJ/NY-only rule).** Any industry, any US state. NJ, NY and CT are the **primary** market and are sourced first. Every other US state is **secondary**. Set `hq_state` (2-letter) on EVERY row. A row without it is ranked last, and its phone can only verify against Tri-State area codes. Never pass off a national directory scrape as local: if the source is a national roster, every row must carry its own state from the source.

**Line ~200.** Change "every NJ/NY metro and county — never out of state" to "every Tri-State metro and county first; secondary states only when the Tri-State list for that segment is exhausted or Kenneth names a state."

**`.claude/agents/bosch.md` line ~96.** Replace "NJ/NY footprint holds…" with:

> - **Market gate:** enrich any US lead. A phone must carry an area code local to the lead's state; `bin/enrich/record.py --state XX` declares it when deals.json doesn't. A lead with an unknown state takes Tri-State codes only. Flag a lead for removal only if it's outside the US.

## Known

TORQUE's layer (`bin/enrich`) is done and green. Data comes from `bin/enrich/us_area_codes.json`, 377 codes covering 50 states + DC.

## Unknown

Whether any `/dial` or valueModel code in `jarvis-ui/apps/web/lib/` also hard-codes NJ/NY. `dialer.ts`, `deals.ts` and `valueModel.ts` all match "NJ" on grep, and TORQUE didn't audit them.
