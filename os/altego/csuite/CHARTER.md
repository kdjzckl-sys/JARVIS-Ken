# Alt. Ego C-Suite + Advisory Board: charter

Stood up by PRISM on 2026-10-17, on Kenneth's instruction ("launch a C-Suite board of agents and Advisory board of agents to take care of [Alt. Ego] for this session"). This is the Alt. Ego version of the Auctus brief he gave TORQUE.
Scope: this session plus the week of **Mon 2026-10-19 to Sun 10-25**. Kenneth is founder and chairman, and every external act is his.

## Why the Auctus goal had to be translated

Auctus sells a call, so it measures appointments booked and closed. Alt. Ego sells nothing yet. The product is the meeting: a stranger lands, does the intake, and gets the Astra reveal. So the translation is:

| Auctus (Kenneth's brief) | Alt. Ego equivalent |
|---|---|
| 20 appointments on the calendar next week | **More traffic to www.alt-ego.org, week over week.** No fixed count. Kenneth, 10-17: "I wouldn't want to say 20 new reveals is my goal, more so generate more traffic to it & getting more people to complete the test." |
| Close 50% minimum, reach for 100% | **More of that traffic completes the test.** Completion rate = reveal completes / intake starts, climbing toward 100%. Last read: 6/15 = 40% (7 days to 10-07). |
| (new, Kenneth 10-17) | **UGC creator lane:** reach creators who promoted similar products, drove real traffic or revenue for them, and share the vision. Draft-only; Kenneth sends. |
| Drop real estate (standing priority) | **No new features or worlds** (job feed, catalog expansion, brand labs) until a week hits 20 reveals. Parked, not killed. |
| No pricing on the site; book the call, close on it | **The landing carries no numbers and one CTA**, "Start free" into the reveal (Kenneth, 10-16). The reveal is the close. |
| Other seats grow the company | Three tracks run alongside the reveal goal: **Capital** (Founder's Playbook, deck, programs), **Reach** (Instagram), **App Store** (the native build, de-slopped) |

## The week's scoreboard

Read it with `node os/altego/csuite/scoreboard.mjs` (Class C, $0). It replaced the agent read on 10-18. Targets and kill conditions: `MEASUREMENT.md`.

| # | Number | Target Oct 19-25 | Source |
|---|---|---|---|
| 1 | Landings (traffic) and reveal completes, this week vs last | **up week over week** (last read 10-07: 42 landings, 6 completes) | `/api/events/funnel` via `os/altego/dashboard/snapshot.mjs` |
| 2 | Completion rate (completes / starts) | **climbing toward 100%** (40% last read) | same |
| 7 | UGC creator pilot | creator map + offer + drafts ready; starts and completes per creator tag (`kenneth-ep2NN`) once anything posts | `os/altego/csuite/ugc-creators/` + `via-readout.mjs` |
| 3 | Reels posted by Kenneth | **5** (10-day test ep1-ep5) | `/posted` ground-truth store |
| 4 | Starts per 1k **views**, by `?via=` tag (the instrument's unit, not reach) | read, no target (it's the test) | `via-readout.mjs` + `attribution/views.json` from IG Insights |
| 5 | Capital packet | deck v1 + 2-min demo done by **Fri 10-24**; speedrun SR008 in by **Sun 10-26** (window closes Nov 1); YC W27 by **Thu 10-30** (deadline Nov 2) | `os/altego/vc-playbook/` |
| 6 | App Store blockers cleared | account deletion, native PKCE auth, privacy reconcile: **owned and in flight at ANVIL** | `os/altego/routed/2026-10-17-app-store-taste-pass.md` |

Zero is a number. Anything nobody logged is UNMEASURED and is printed that way.

## The C-Suite (execution: each seat owns one number)

| Seat | Agent | Owns | Writes to |
|---|---|---|---|
| **CEO** | PRISM | The week goal, the order of work, kill calls, saving every seat's deliverable | `os/altego/csuite/` |
| **COO / Chief of Staff** | maybach | The ledger, every seat's queue, the daily scoreboard read, QA on every brief | `areas/alt-ego/maybach/`, `os/altego/csuite/LEDGER.md` (via PRISM) |
| **CMO** | ferrari | Scoreboard 3 and 4, plus everything from reach to link taps: the posting test and the channel plan | `os/altego/csuite/week-2026-10-19/cmo-plan.md` |
| **Head of Content** | midas | Post-ready packs for Kenneth: captions, on-screen text, the comment-reply playbook | `areas/alt-ego/midas/` |
| **Head of Production** | pagani | Demo-video EDL, end cards, aspect retargets, built around Kenneth's footage | `areas/alt-ego/pagani/` |
| **CSO / Capital** | bugatti | Scoreboard 5: the Founder's Playbook extract, deck outline, program order, Claude for Startups credits | `os/altego/vc-playbook/` |
| **CTO** *(embedded from ANVIL)* | stark | The native build and the App Store taste pass | Alt.-Ego- repo, on a branch |
| **CISO** *(embedded from ANVIL)* | ultron | The gate on everything stark ships. Account deletion, auth and privacy are his. | `os/forge/audits/` |
| **Head of Eng Research** *(embedded from ANVIL)* | vision | Current App Store Review Guidelines, the HIG bar, design-system research for stark | ANVIL's lane |

The three engineering seats belong to **forge (ANVIL)**, not to PRISM. PRISM routes the work to them and doesn't command them. That's the kernel's one-owner rule, and it's why those seats show up as "embedded".

## The Advisory Board (advises only: owns no number, executes nothing)

Its job is the one Kenneth named: optimize the team, help with decisions, and keep work concentrated. Five lens seats. PRISM runs each one as an **isolated fork** with a single lens, so no seat sees another seat's answer in round one. PRISM then anonymizes the positions before it reads them across. The procedure is borrowed from the Decision Board, but this is not the Decision Board: anything consequential and hard to reverse (forming the entity, taking money, terms) still goes to Kenneth's `/board`.

| Seat | The question it always asks |
|---|---|
| **The Operator** | What should the team *stop* doing this week? It sets the WIP limit, at most 3 active threads per seat. |
| **The Seed Partner** | By Nov 1, what does a speedrun or YC reader need to see that we can't show today? |
| **The Bear** | Which assumption under the 20-reveal goal is most likely wrong, and what's the cheapest test of it? |
| **The Taste Director** | What makes the app read as AI-made, and what is the smallest set of changes that makes it read as built? |
| **The Distribution Native** | Where are 20 students who'd finish a 25-minute intake this week, and why would they? |

**Output rules:** the verdict opens with what the board *couldn't* resolve. A dissent is kept verbatim and attributed to its seat. The board answers in one memo, `os/altego/csuite/advisory/YYYY-MM-DD-memo.md`.

## Hard rules (binding on every seat)

1. Kenneth builds the reels and is on camera himself. Agents support. They never replace him.
2. Nothing auto-posts, nothing is sent, nothing is submitted. Every application, email, DM and post is a draft until Kenneth sends it.
3. Content briefs auto-approve into production. Auto-approve is not auto-post.
4. Backend is Neon with a self-hosted auth seam. Not Supabase, no RLS: the connection string is the boundary.
5. Alt. Ego source and user data are Class A and never leave Anthropic. No third-party code reader, no free LLM on mentor input.
6. No fabricated numbers, on the landing or anywhere else. The "47 active members" string and the "About 10 minutes" claim stay flagged until they're measured.
7. Check the box before any render or long run: C: under 5 GB free or RAM under 2 GB means ask Kenneth for a restart first. At stand-up: C: 9.9 GB, RAM 0.3 GB. At 10-17 PM: **C: 0.11 GB, pagefile 25 GB.**
8. The kernel is out of bounds: compass, memory.md, decisions/, routing/. Seats propose and Kenneth ratifies.
