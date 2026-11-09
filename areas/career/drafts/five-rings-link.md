---
employer: "Five Rings LLC"
role: "LINK 2027: Software Development Intensive Program"
lane: s-and-t
role_status: open
eligible: yes
score: 83
closes: ""
days_left: none stated
apply_url: https://job-boards.greenhouse.io/fiveringsllc/jobs/5394515008
cv_variant: "S&T"
cv_file: "C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf"
source_role_file: areas/career/roles/five-rings-link.md
generated: 2026-11-09
review: pending
reviewed_on: ""
submitted: ""
submitted_on: ""
---

# Five Rings LLC - LINK 2027: Software Development Intensive Program

**Review status: `pending`.** Set `review:` to `approved` / `changes` and `submitted:` to `yes` with the date once you have clicked submit yourself. Text edits belong in the role file (`areas/career/roles/five-rings-link.md`) - this draft is regenerated from it.

## Kenneth's review notes

_(write here - this section is yours and survives every regeneration)_

## Attach this resume

- **S&T** - `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf`
- Routed by `bin/career/cv_route.py` from `areas/career/profile.yml`; exists on disk.

## Form answers (from profile.yml)

| Field | Answer |
|---|---|
| Name | Kenneth Lionel |
| Email | lionelke@shu.edu |
| Phone | 917-703-1115 |
| Location | Hoboken, NJ |
| LinkedIn | https://linkedin.com/in/kenneth-lionel73 |
| Website | ASK_KENNETH |
| School / degree | Seton Hall University - Bachelor of Science, Mathematical Finance (GPA 3.9/4.0, expected May 2029) |
| Authorized to work in the US | Yes |
| Requires sponsorship (now / future) | No / No |
| Hours available per week | 10-15 |
| Transcript | ASK_KENNETH |

`ASK_KENNETH` / `kenneth_only` = only you answer it. Never guessed onto a form.

## Packet (verbatim from the role file)

## Packet

### Availability line (Kenneth 2026-10-20 rule: every in-person packet states it)
Paste as the last line of the cover letter or the "anything else" box. Summer seat: *"The summer is full time and in person; during the academic semester I can work hybrid or remote only."* In-semester seat: *"During the academic semester I can work hybrid or remote only."* Insight day or one-week program: skip it unless the form asks about availability.

**Five Rings - LINK 2027 · closes: none stated (offers go out before the Jan 4 session) · ~12 minutes, mostly
downloading the transcript.**

**Apply here:** https://job-boards.greenhouse.io/fiveringsllc/jobs/5394515008 (Greenhouse, no account).

**CV to attach:** `Lionel, Kenneth Resume - S&T.pdf` from `C:\Users\lionelke\Downloads\resume-2026-08\` (the `cv_route`
pick). ATS 2026-10-09: hard checks PASS (5,692 chars; name, email, phone, LinkedIn parse; sections intact).
Keyword coverage is 26.7%. The misses are "Five Rings / LINK / sophomores / January" and **C++**. He has no C++, so it stays off.
There is no essay here, so the resume is the whole screen, and the S&T page opens with deal sourcing, not engineering.
The builder page is the `AI FOUNDER` variant. Switching is a `cv_route` decision for you, never a hand edit.

### Form answers (17 fields, read from the boards API)

| Field | Answer |
|---|---|
| First / Last / Email / Phone | Kenneth / Lionel / lionelke@shu.edu / 917-703-1115 |
| Resume/CV | S&T PDF above |
| **Transcript (required)** | ⚠ **YOURS:** unofficial transcript PDF from the Seton Hall portal |
| Grading scale | **4.0 Scale** |
| Overall GPA | **3.5 - 3.9** |
| Further education right after current program? | **No** (unless you've decided otherwise) |
| Department most interested in | **Quantitative Trading**: this is the true answer. ⚠ Picking "Software Development" to look like a better fit for a developer program would misstate your interest. Keep QT and be ready for the "why a dev program" question below. |
| LINK sessions available | **Tick every session you can genuinely attend: LINK[0] Jan 4-8, LINK[1] Jan 11-15, LINK[2] Aug 9-13.** More boxes = more placement room (*"session placement is determined during the offer process"*). The Bracebridge clash on LINK[0] no longer applies: you killed Bracebridge on 10-12. Check the January dates against the SHU spring 2027 start before ticking. |
| Most recent employer / title | **Auctus Systems & Ops / Founder** (current; Acquisition Network ended Mar 2026) |
| Holding outstanding offers? | **No** ⚠ confirm on the day |
| How did you first hear about Five Rings? | **Other** (the Five Rings careers board) unless one of the listed channels is true for you |
| Legally eligible to work in the US? | **Yes** (`areas/career/profile.yml`, confirmed 2026-08-28) |
| Sponsorship now or future? | **No** (profile.yml) |
| Privacy | I consent |

### Short-answer bank (first-round call)

**Why LINK?**
> The posting says the week covers "the fundamentals of automated trading system programming". I built the toy version of that and found out how much I don't know. My limit order book simulator runs a market-making seat and an execution seat on one price-time book. The hardest bugs weren't about markets. They were things like a quoting rule that had to move out of the UI into the engine loop, because re-quoting on every tick tripped React's update guard. I want to see how people who do that for a living build it.

**Walk me through the simulator, as an engineer.**
> It's TypeScript on Next.js. The matching engine runs in its own loop, separate from rendering, and per-tick quoting logic lives in that loop. Self-trade prevention keys on the order's owner, so an auto-quote can't trade against itself, while the two player desks can still trade with each other. Market impact is computed once on decayed net flow rather than per trade. I made that change after finding that per-trade square-root impact made 100 child orders cost ten times one block, which inverts the square-root law. Only after fixing it did I score the execution seat against Almgren-Chriss implementation shortfall. For testing, a realism harness scores the simulated tape against stylized facts from 1.2 million real NASDAQ messages. It falsified five parameters and one missing mechanism; the corrected model passes 59 of 60 checks across six names.
>
> ⚠ **Before the call:** know how the ITCH messages were parsed and loaded, and what data structure holds each price level. A developer will ask both. Answer from the repo.

**Why a developer program, if you want to trade?**
> Because at a firm like Five Rings the trader and the system aren't separable, and the system is the half I've only built as a toy. My production work is on Node and Postgres. I've shipped eight working systems through my consultancy, so I'm comfortable building things other people run. I've never worked in C++, on Linux internals or with network protocols, and that's exactly what this week teaches.

**Do you know C++?** ⚠ **Answer honestly.**
> No. My working languages are Python and TypeScript, and that's why I'm applying to a program that teaches C++23 rather than a seat that assumes it. (If you've started learning C++ since, say exactly what you've done.)

### What's missing — you must supply

1. **Unofficial transcript PDF** (required upload).
2. **Session boxes**: tick all three you can attend, checked against the SHU spring 2027 start date (Bracebridge is dead, so no clash).
3. **The two repo facts** (ITCH ingestion, price-level data structure) before any call.
4. **The "how did you hear" and "outstanding offers" answers**, truthfully on the day.
