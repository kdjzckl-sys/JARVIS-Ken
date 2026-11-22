# Auctus sales school

Kenneth, 2026-11-21: "I want the agents to learn sales so create a browser automation self healing loop to understand sales in 24 hrs so we can close deals and get cash flow in."

**STAGED. Nothing has run and nothing will run until Kenneth approves a budget and runs the installer (below).**

## What it does

One loop (`torque-sales-school`, run by ANVIL's wfloop supervisor) builds a library of sales cards. There is one card per skill in `CURRICULUM.json`, 18 in all, ordered by where Kenneth's real deals die today:

- **Priority 1:** gatekeeper, "email us", the first 30 seconds, asking for the meeting, the free call, objections, closing the diagnostic, selling with no clients yet, follow-up.
- **Priority 2:** voicemail, show rate, qualification, price, proposal to build, referrals, selling AI to skeptics.
- **Priority 3:** call metrics, pipeline math.

Each card goes through four stages:

1. **Research** (sonnet). At least 5 sources it actually read, at least 2 of them data. Pages are read with WebFetch, or with `fetch.py`, the headless-browser reader for pages that need JavaScript.
2. **Write** to `RUBRIC.md`'s shape: the answer, why it matters on the tape, the evidence, talk tracks in Kenneth's voice, traps, five drill variants for maverick, and what to log.
3. **Check** (opus). Every cited claim is re-read against its source; any Auctus claim must match `OFFER.md` and its hard lines; then it's graded on six dimensions.
4. **Heal.** One fix pass with an immediate re-check. A card that still fails is rebuilt on the next run with the checker's note. A card that fails 3 runs is held for Kenneth. A passed card is refreshed after 30 days.

Whenever a card passes, the run also recompiles two things from passed cards only:

- **`PLAYBOOK.md`:** the 10 lines to have in front of you while dialing, then the whole motion in call order.
- **`areas/sales-trainer/library/drills/sales-school.json`:** a drill for `/reps drill`.

## How the agents learn it

| Agent | Reads | When |
|---|---|---|
| maverick | the drill + the cards | `/reps drill areas/sales-trainer/library/drills/sales-school.json`, and as background for every rep |
| lambo | PLAYBOOK.md + the relevant card | before scripting a call |
| cruise, apex | follow-up, email-us, trust-without-proof | before drafting |
| rolls | `runs/<date>.md` | the weekly rollup |

Each of those agents has a pointer line in its own MEMORY.md (added 2026-11-21), so it reads the school when its seat opens.

## The browser reader is polite on purpose

`fetch.py` sends an honest user agent and obeys robots.txt. It uses headless Chromium only for pages that are open but render their text with JavaScript. A 401, 403 or 429, a bot or login wall, or a robots.txt disallow means "unreadable, pick another source"; nothing tries to get past a block. LinkedIn is refused outright (CLAUDE.md section 6). The headless fleet's deny list still applies (Chrome and LinkedIn tools are never loaded), and nothing in this loop sends, posts or contacts anyone.

## Cost and timing

| | Estimate |
|---|---|
| First run | all 18 cards: about 45-60 agents. At the measured ~$0.27 per agent that is **$12-16**, up to ~2x for research-heavy agents. About 1.5-2.5 h wall clock. |
| Daily runs after | only failed, unchecked or stale cards: a few dollars, near $0 when nothing is owed |
| Budget | shares wfloop's $300/week; the per-run cap stops a runaway, and a capped run resumes from cache on the next fire |

**Timing.** The loop fires hourly from 21:00 for 10 hours, starting once free RAM is at least 1.5 GB and the laptop is plugged in or above 40% battery. Approve and install tonight and the first run can finish overnight, which is inside the 24 hours.

**Verified at $0 on 2026-11-21:**
- Every agent stubbed, three paths: the plan path (2 agents), checks passing (7 agents), checks needing fixes (10 agents). No runtime error, prompt smell or interpolation warning.
- `fetch.py`: refuses LinkedIn and local addresses, reads Gong Labs over HTTP, and reports a missing page as missing.

## To turn it on (Kenneth)

1. **Approve with a per-run cap.** Tell TORQUE or JARVIS "approve the sales school, $30 cap", which runs:
   `py -3 -I os/forge/wfloop/wfloop.py approve torque-sales-school --run-usd torque-sales-school=30`
2. **Install** (an agent session can't register scheduled tasks):
   `powershell -NoProfile -ExecutionPolicy Bypass -File os\forge\wfloop\install-wfloop-cron.ps1`
3. **After install**, TORQUE adds `JARVIS-WF-torque-sales-school` to `os/auctus/os.json` `scheduled_tasks` so `registry.py check --strict` stays clean.

Watch it with `py -3 -I os/forge/wfloop/wfloop.py status`. Each run writes `runs/<date>.md`. To release a held loop: `wfloop.py release torque-sales-school`.

## Files

`CURRICULUM.json`, `OFFER.md`, `RUBRIC.md`, `fetch.py`, `cards/` (built), `PLAYBOOK.md` (built), `INDEX.json` (state), `runs/` (reports). The workflow is `os/auctus/workflows/sales-school.js`; the loop config is `os/auctus/loops/sales-school.wfloop.json`.

## What this cannot do

The cards teach what the evidence says and give Kenneth the words. Deals close on dials and on calls held. The trainer (`/reps`) is where the words become habit, and `desk.py score` is where it shows up as booked calls.
