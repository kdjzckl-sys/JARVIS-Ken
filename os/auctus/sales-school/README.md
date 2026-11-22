# Auctus sales school

Kenneth, 2026-11-21:
- "I want the agents to learn sales so create a browser automation self healing loop to understand sales in 24 hrs so we can close deals and get cash flow in."
- "This is for cold emails and their system so we don't sound salesy and are able to close deals."

**LIVE since 2026-11-21 22:04.** Kenneth said "approve" on the $35 per-run cap, and the installer registered `JARVIS-WF-torque-sales-school` (first fire 23:00, hourly to 07:00, each fire waits under 1.5 GB free RAM). Still owed: adding that task name to `os/auctus/os.json` `scheduled_tasks`. The manifest is walled to TORQUE, so JARVIS adds it.

## What it does

One loop (`torque-sales-school`, run by ANVIL's wfloop supervisor) builds a library of researched sales cards from `CURRICULUM.json`. Email comes first:

| Priority | Topics | Built |
|---|---|---|
| 1. Cold email and its system | first touch, what reads as salesy, subject lines, the personal line, the follow-up sequence, replies, the "email us" email, selling with no clients, deliverability | run 1 |
| 2. Closing | the free call, asking for the meeting, objections, price, closing the diagnostic, proposal to build, qualification, referrals, selling AI to skeptics, pipeline math | run 1 |
| 3. Phone prospecting | gatekeeper, the first 30 seconds, voicemail, show rate, call metrics | run 2 |

Each card goes through four stages:

1. **Research** (sonnet). At least 5 sources it actually read, at least 2 of them data. Pages are read with WebFetch, or with `fetch.py`, the headless-browser reader for pages that need JavaScript.
2. **Write** to `RUBRIC.md`'s shape. Email cards also write `cards/<id>.emails.json` with every example email, and each one must pass `bin/outbound/human_voice.py`, the same gate cruise's drafts pass.
3. **Check** (opus). Every cited claim is re-read against its source, the voice gate is re-run, and any Auctus claim must match `OFFER.md` and its hard lines. An email with a link, a price or a meeting ask in a first touch, flattery or "we help companies like yours" scores 4 at most for talk tracks.
4. **Heal.** One fix pass with an immediate re-check. A card that still fails is rebuilt on the next run with the checker's note. A card that fails 3 runs is held for Kenneth. A passed card is refreshed after 30 days.

## What it feeds

| Output | What it is | Who uses it |
|---|---|---|
| `EMAIL-SYSTEM.md` | the rules every Auctus email follows (first touch, subject, personal line, voice thresholds, the 7 follow-up jobs, replies, the "email us" email, the call recap, deliverability), each linked to its card | cruise and apex before drafting; lambo on replies; TORQUE when it changes the sequence |
| `os/auctus/outreach/sequence.proposed.json` | a proposed rewrite of follow-ups 2-7, only where a card's evidence says the live text reads as a pitch. Must print `followup tests: ok` under `SEQUENCE=... test_followup.py` | **never written over `sequence.json`.** Kenneth or the TORQUE seat reviews it and promotes it by hand |
| `PLAYBOOK.md` | the 10 lines to have in front of you, then the motion in call order | lambo before a call |
| `areas/sales-trainer/library/drills/sales-school.json` | a drill for `/reps drill` | maverick |
| `runs/<date>.md` | what passed, failed, healed or is held | rolls, Kenneth |

The pointers that send maverick, lambo, cruise and apex here belong in their agent files (`.claude/agents/`, kernel). They're requested in `os/auctus/2026-11-21-asks-for-jarvis.md`. Their MEMORY.md files are written by each agent only, so TORQUE doesn't put them there.

## The browser reader is polite on purpose

`fetch.py` sends an honest user agent and obeys robots.txt. It uses headless Chromium only for pages that are open but render their text with JavaScript. A 401, 403 or 429, a bot or login wall, or a robots.txt disallow means "unreadable, pick another source"; nothing tries to get past a block. LinkedIn is refused outright (CLAUDE.md section 6). The headless fleet's deny list still applies, and nothing in this loop sends, posts or contacts anyone.

## Cost and timing

| | Estimate |
|---|---|
| First run | the 19 priority 1-2 cards: about 50-65 agents. At the measured ~$0.27 per agent that is **$14-18**, up to ~2x for research-heavy agents. About 1.5-2.5 h wall clock. |
| Run 2 | the 5 phone cards plus heals: about $3-6 |
| Daily after | only failed, unchecked or stale cards: a few dollars, near $0 when nothing is owed |
| Budget | shares wfloop's $300/week; the per-run cap stops a runaway, and a capped run resumes from cache on the next fire |

**Timing.** The loop fires hourly from 21:00 for 10 hours, starting once free RAM is at least 1.5 GB and the laptop is plugged in or above 40% battery.

**Verified at $0 on 2026-11-21:**
- The mock ran with every agent stubbed: the plan path, checks passing, checks needing fixes, and the email-system path (including the guard that rejects a sequence proposal that didn't pass its test). No runtime error, prompt smell or interpolation warning.
- `test_followup.py` takes `SEQUENCE=<path>` and still passes on the live sequence.
- `fetch.py` refuses LinkedIn and local addresses, reads Gong Labs over HTTP, and reports a missing page as missing.

## To turn it on (Kenneth)

1. **Approve with a per-run cap.** Tell TORQUE or JARVIS "approve the sales school, $35 cap", which runs:
   `py -3 -I os/forge/wfloop/wfloop.py approve torque-sales-school --run-usd torque-sales-school=35`
2. **Install** (an agent session can't register scheduled tasks):
   `powershell -NoProfile -ExecutionPolicy Bypass -File os\forge\wfloop\install-wfloop-cron.ps1`
3. **After install**, TORQUE adds `JARVIS-WF-torque-sales-school` to `os/auctus/os.json` `scheduled_tasks` so `registry.py check --strict` stays clean.

Watch it with `py -3 -I os/forge/wfloop/wfloop.py status`. To release a held loop: `wfloop.py release torque-sales-school`.

## Files

`CURRICULUM.json`, `OFFER.md`, `RUBRIC.md`, `fetch.py`, `cards/` (built), `EMAIL-SYSTEM.md` and `PLAYBOOK.md` (built), `INDEX.json` (state), `runs/` (reports). The workflow is `os/auctus/workflows/sales-school.js`; the loop config is `os/auctus/loops/sales-school.wfloop.json`.

## What this cannot do

It can make the emails read like a person and give the agents evidence-backed rules. Cold email reaches nobody while the KILLSWITCH is down (71% bounce since 10-27) and 115 leads wait on a mailbox verifier, so the deliverability card's findings and the verifier decision are what unblock the channel. Deals still close on calls held.
