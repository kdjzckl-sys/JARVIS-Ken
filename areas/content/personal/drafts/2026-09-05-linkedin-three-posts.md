# LinkedIn drafts — 2026-09-05

Three personal-account posts. Draft only, nothing scheduled or sent.
Every number below is sourced from the repo (see `## Fact check` at the bottom).

---

## Post 1 — The summer internship (WOW Brand, BD Intern, Outbound)

I spent this summer learning that a lead list is not a pipeline.

I came into WOW Brand to help book New York small-business owners as podcast guests. The team was prospecting by hand off a pool of 61 names and a template that got personalized in the first line and nowhere else. The obvious read is that outreach was the problem. It wasn't. The problem was upstream: most rows on the list were a company name and a general phone number, which is not a person you can call.

So I rebuilt the front of it. A record does not enter the pool now unless it carries three things — a named owner, a direct line to that owner, and a specific sourced detail about their business worth opening a call with. Anything missing one of the three gets cut, not padded.

61 verified owners to 1,100+. Every one of them carrying an individually researched outreach packet — invite email plus call script, built off that owner's actual business, not a merge field.

The lesson I'll take into every sales seat after this one: personalization is a research cost, not a writing cost. You pay it before the message exists or you don't pay it at all, and the message is where everyone tries to fake it.

---

## Post 2 — JARVIS

I run two companies, a 3.9, an internship, and a training block. The expensive part was never switching between them. It was that the four I wasn't touching kept running as open tabs in my head.

So I spent the last eight months building the thing that closes the tabs.

JARVIS is my operating system. 1,345 commits. 34 agents. 15 autonomous loops. A voice orchestrator, a cockpit, and a second brain that everything reads from before it answers.

The part I did not expect: almost none of the hard work was intelligence. It was constraints.

Three of the worst bugs I shipped had nothing to do with a model being wrong:

A store that was supposed to collect the ground truth for a learning loop sat at zero bytes for months. Not a discipline problem. A wiring bug. Nothing was ever writing to it and nothing was checking.

An outreach lane produced 100 drafts and sent zero, across 145 contacts, for weeks. Every individual piece worked. The path from draft to send had never been closed.

A build gate reported green on code that didn't typecheck, because a stale cache file was answering for it.

Every one of those is a system confidently reporting success while doing nothing. That's the actual failure mode of automation, and it isn't solved by a better model. So most of what I've built since is boring on purpose: kill conditions with dates on every decision, an append-only log that supersedes instead of edits, and deterministic checks in every place where a model wasn't earning its cost.

Autonomy is easy to demo. It's expensive to trust.

---

## Post 3 — Trading Floor

You cannot learn adverse selection by reading about adverse selection. You learn it by getting picked off.

So I built the place to get picked off.

Trading Floor is a two-sided paper trading simulator. Two seats, one shared limit order book, real time.

On the sell side you're making markets: post a two-sided quote, compete for queue position, and manage inventory you did not choose. You're scored on spread capture, adverse selection, and inventory carry, and those three reconcile exactly to the total. Capture net of adverse selection is the job. Everything else is the market moving without you.

On the buy side you're working a parent order — take it now, TWAP it, or rest it — scored on implementation shortfall in basis points against the arrival mid.

They share one book on purpose. Orders the execution seat sends arrive as flow the market-making seat has to price.

The design decision I'd defend hardest is the data split. The tickers and the calibration are real: a year of daily bars per name, pulled and derived into annualized vol, Parkinson high-low vol, median volume, and a tick-scaled spread floor. Nothing hand-set. The book, the flow, and the headlines are synthetic, and no real event is ever claimed to have happened.

I could have wired a live feed. Free feeds give you top of book only — no depth, no queue position — and a market-making seat built on that quietly becomes a fill-probability guess, which is the exact thing the seat exists to teach.

Everything is seeded, so the same tape replays and you can find out whether you were right or lucky. Risk limits don't negotiate: breach the position limit and it flattens the excess for you.

One thing I got wrong and had to rip out: I annualized an intraday Sharpe from second-sampled data. That's a square root of roughly 2,400, and every path that wasn't flat pinned to the ceiling and looked brilliant. Replaced it with the session t-statistic. Suddenly the numbers were unflattering and useful.

---

## Fact check

| Claim | Source |
|---|---|
| WOW Brand: BD Intern — Outbound, NY, Jul 2026–present | `bin/resume/content.py` (WOW) |
| 61 → 1,100+ verified owners; named owner + direct phone + sourced hook | `bin/resume/content.py` (WOW_B), `areas/internships/wow-brand/state.md` |
| 1,100+ researched outreach packets (invite email + call script) | `bin/resume/content.py` (WOW_B) |
| JARVIS: 1,345 commits / 34 agents / 15 loops | `git rev-list --count HEAD`, `.claude/agents/`, `bin/loops/configs/` |
| Ground-truth store at 0 bytes | memory: `project_ground_truth_seam_never_fired` |
| 145 contacts / 100 drafts / 0 sends | memory: `project_network_crm_dashboard` |
| Stale `.tsbuildinfo` false-green gate | memory: `project_false_green_gate_tsbuildinfo` |
| Trading Floor mechanics, data split, seeding, risk limits | `projects/trading-floor.md` |
| Intraday Sharpe annualization error → session t-stat | `projects/trading-floor.md` |

## Not claimed (deliberately)

- No bookings, meetings, or revenue from the WOW pool — the repo shows sourcing and packaging, not outcomes.
- No Auctus client (none signed as of 2026-09-02).
- No user numbers for Trading Floor. It has run zero external sessions.

## Long-form companions (2026-09-05)

Each post now has a full article behind it in `areas/content/personal/blog/`. The LinkedIn post
is the teaser; the article carries the mechanism.

1. `2026-09-05-lead-list-is-not-a-pipeline.md` — adds the exclusion-list/replace-on-write bug that
   deleted the pool nightly for four weeks, the 251 orphaned packets, and the git-history recovery.
   Updates the pool number from "1,100+" to the exact 1,192.
2. `2026-09-05-confident-emptiness.md` — expands each of the three bugs into its actual mechanism,
   adds the `last_touch`-empty diagnostic and the three send-path board defects, and adds the
   column-zero gate marker as a fourth "check the instrument" case.
3. `2026-09-05-built-the-place-to-get-picked-off.md` — adds the validation suite (18/28 → 59/60),
   the LOBSTER tape and the five parameters it falsified, the superadditive-impact bug, the
   seeded counterfactual replay, and the kill condition.

Draft only. Nothing scheduled, nothing sent, nothing published.
