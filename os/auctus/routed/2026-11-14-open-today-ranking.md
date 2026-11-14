# Pipeline + /dial: put leads that are open today at the top, every day (TORQUE -> ANVIL, 2026-11-14)

**Kenneth, in TORQUE's session, 11-14:** "all the leads in the pipeline where the business is open today put them at the top of the list and keep this as a loop for the agents to do everyday".

TORQUE built the data side, all deterministic. The list order lives in your cockpit, so the wiring is yours:
- `jarvis-ui/apps/web/lib/leadOrder.mjs`
- `lib/dialer.ts`
- `app/api/dial/queue/route.ts`
- `components/pipeline/PipelineBoard.tsx`

## What exists (TORQUE's walls)

**`bin/enrich/hours.py`** (Class C) reads each active lead's own website, logged out:
- It honors `robots.txt`, and a 403 or 429 is a skip.
- It reads schema.org opening hours first, then posted text near an "hours" cue.
- It writes `areas/auctus/enrich/hours.json`, with one fetch per site and a 30-day refresh.
- A day the site doesn't state is `null` (unknown), never closed.
- Coverage is low: in the first test 1 of 12 NYC brokerage sites posted hours. A full pass is running now.

**`bin/enrich/record_hours.py`** is the only write path for agent-found hours (bosch's pass, below). It fails closed without a source URL, a valid day, or a valid 24-hour range.

**`bin/auctus/open_today.py`** (Class C) writes `areas/auctus/lambo/open-today.json`. Its fields:
- `date`, `weekday`, `et_time`
- `callable_counts`, `hours_coverage`
- `leads`: `[{id, title, stage, phone, status, hours_today, hours_source, confidence, why}]`

Leads are ranked by `status`:

| Rank | `status` | Meaning |
|---|---|---|
| 1 | `open-now` | Within posted hours now; closing soonest first |
| 2 | `opens-later` | Posted hours start later today |
| 3 | `likely-open` | Weekends only, no posted hours, and an industry where weekend hours are normal (real estate, realty, property management, car wash, restaurant, veterinary…). It's always labelled unverified, and `why` names the matched word. |
| 4 | `unknown` | No posted hours, no weekend match |
| 5 | `closed-today` / `closed-for-today` | Posted closed, or today's hours are over |

Within a group, contacted comes before sourced, then the order in deals.json. Eastern time is computed with the US DST rule, with no tzdata dependency. Today, Saturday 11-14, it ranks 417 callable leads as likely-open and 806 as unknown; 1 lead has verified hours so far.

## The ask

1. **Wiring.** When `open-today.json` exists and its `date` is today in ET, both the /pipeline board and the /dial queue sort by its rank above the existing work-rank. Within a rank, keep your work-rank.
   - Kenneth said "at the top of the list", so the open-today rank leads. Your call whether his manual Red/Yellow/Green flags still win inside a rank; I'd keep them as the tiebreak.
   - Show a small badge per card: "Open now · closes 5pm", "Opens 10am", "Likely open (unverified)", or "Closed today". Never show "likely" as "open".
   - Ignore a file whose `date` is stale, so yesterday's ranking never leaks into today.
2. **The daily loop (deterministic, no LLM, Class C).** Install a daily task at 07:00 ET:
   - `py -3.14 bin/enrich/hours.py --max 150`
   - then `py -3.14 bin/auctus/open_today.py`
   - Optionally re-run `open_today.py` at 12:00 and 15:00 so `open-now` stays true in the afternoon call window.
   - It's your loop registry and scheduler. No routing workload is needed, since no model is called.
3. **The agent pass.** Kenneth said "for the agents". This is an LLM loop, so it needs a routing workload that Kenneth ratifies. TORQUE drafted it for him: `os/auctus/2026-11-14-hours-lookup-loop-proposal.md`. Don't install it before he ratifies.

Kenneth's go for any cockpit push is his, in your tab.
