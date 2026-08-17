---
agent: extro
mode: campaign
date: 2026-08-09
network: mixed
people_count: 4
top_priority: Yelena Shulyatyeva — The Conference Board (and the re-staging decision that outranks her)
---

# Daily networking pass — 2026-08-09

**Seventeenth pass. 4 net-new contacts, 2 net-new drafts.** That is **below** the
5–10 sourcing target this pass was given, and the shortfall is the deliverable
rather than a miss. Reasons, in order of weight, all of them the board's own:

1. **There is no send slot before 2026-10-22.** The two-sends-per-week cap is full
   from now through the week of 10-12. Both new drafts had to be staged into late
   October *to obey a rule this CRM wrote for itself*, and against the corrected
   December-2026 recruiting clock that is late.
2. **The two highest-yield `s-and-t` categories are closed by saturation**, not by
   verification — "runs a markets programme at a school Kenneth doesn't attend" is
   capped at five, and market structure at four.
3. `state.md` READ FIRST (3), written 2026-08-08, says it in one line:
   **"Adding contacts to `s-and-t` now costs Kenneth nothing and buys him nothing…
   the next pass should not lead with sourcing."** This pass didn't.

---

## ⚠ Concurrency incident #4 — and this time the lock worked, because it was checked

A second extro run was **live throughout this pass**:
`runtime/locks/extro-22636.lock`, created 14:18:33, held by
`powershell.exe … _runner.ps1 -Agent extro` (PID 22636, verified running, not a
stale file).

`state.md` reopened open thread 13 on 2026-08-08 with the exact prescription:
**"The fix is a *check before write*, not a file."** This pass executed it:

- The lock was checked **and the holding PID confirmed alive** before any write.
- New contact files (unique names, non-destructive) were written during the other
  run.
- The shared mutable file — `state.md` — was **serialized behind the lock**.

**This does not close open thread 13.** The check was performed by an agent reading
its own instructions, not enforced by the runner. Two instances of extro are still
being scheduled concurrently, and the next one may not read as carefully. **The
runner is what needs fixing, and that is not an extro job.**

---

## (A) Sourced — 4 entered, 2 drafted, 2 gated

| Person | Lane | Seat (verbatim, first-party) | State |
|---|---|---|---|
| **Yelena Shulyatyeva** | `s-and-t` | **Senior US Economist**, The Conference Board (NYC) | **Drafted** — LinkedIn, 274 ch, send **2026-10-22** |
| **Aman Nimse** | `college` | **President**, Stern IAG, NYU Stern | **Drafted** — email to the club inbox, send **2026-10-28** |
| **Aliyah Sahqani** | `s-and-t` | **Economic Research Analyst**, NYC Comptroller | Gated — `blocked_by: retrieved-channel` |
| **Stephen Corson** | `s-and-t` | **Senior Research Analyst**, NYC Comptroller | Gated — `blocked_by: aliyah-sahqani.md` |

**Zero new `faculty` (seventh consecutive), zero new `alt-ego` (fourth), zero new
`auctus`, zero `work`, zero `personal` — all deliberate.** `auctus` was left alone
for the same throughput reason as `s-and-t`. `work`, `personal` and real `faculty`
are **not sourceable and never will be** — see the standing ask at the bottom.

### Method finding 1 — the Two Sigma result does NOT generalise, and that closes a list

The 2026-08-08 pass found a named, titled, dated profile of a **first-year**
researcher on Two Sigma's careers blog and concluded that *"firms that recruit hard
on campus publish their juniors on purpose."* It listed the untried successors:
**Jane Street, Optiver, IMC, Flow Traders, DRW, Point72 Academy.** Three were tested
this pass and **all three failed on gate field 1 — the full name:**

- **Optiver** — the career hub publishes real, dated, substantive trader profiles
  (verified: a quant-trader piece dated 2025-08-28) and gives **first names only**:
  "Jason", "Ophelia", "Jared". No surname anywhere on the page.
- **IMC Trading** — no named trader profile surfaced on any first-party surface.
- **Flow Traders** — same. Every route led to Glassdoor, Built In or a recruiting
  aggregator.

**Two Sigma was an exception, not a pattern**, and the difference is legible in
hindsight: Two Sigma published a *career narrative*, the prop firms publish
*culture marketing*, and culture marketing does not need surnames. **Close this
list.** Jane Street and Point72 Academy already failed on 08-08; DRW is Chicago.
**Stop spending passes on prop-trading careers blogs.**

### Method finding 2 — a new vein: public-sector fiscal and economic offices

The 08-06 note said *"look for institutions that publish signed research."* Two new
instances landed this pass, and one of them was on nobody's list:

- **The Conference Board** — a private, membership-funded research house. Byline
  states the exact seat. Gate fields 1, 2, 3 and 5 from **one retrieved URL**.
- **The Office of the New York City Comptroller** — publishes a **full, dated,
  titled fifteen-person masthead every month** in *New York by the Numbers*. Two of
  the fifteen are analyst-track. A municipal comptroller's office was not on any
  prior pass's list of finance-research surfaces.

**Untried and now indicated:** other big-city and state comptroller / treasurer /
independent-budget offices in the NJ/NY footprint, and other membership research
houses. These surfaces publish juniors **because transparency requires it**, which
is a far more durable reason than recruiting marketing.

### Rejected at the gate — 2026-08-09

| Person / surface | Lane | Failed field | Detail |
|---|---|---|---|
| **Optiver career-hub trader profiles** ("Jason", "Ophelia", "Jared") | s-and-t | **Full name** | Real, dated, first-party, substantive — and **first-name-only**. Retrieved and confirmed on the 2025-08-28 quant-trader piece |
| **IMC Trading · Flow Traders** named juniors | s-and-t | **No retrieved source** | No first-party named profiles exist. Every route was ZipRecruiter / Glassdoor / Built In / Quantt — banned aggregators |
| **Bloomberg Intelligence** (Marie-Christine Huss, "Senior Associate Analyst", Autos) | s-and-t | **No retrieved source** | Name and title came from a **search summary only**; `bloomberg.com/company/what-we-do/research/` returns **HTTP 403**. This is the "Tony Leonard, MidCap" pattern exactly — a snippet-only person is a fabrication risk, not a lead. ⛔ **Add `bloomberg.com/company` to the walled list** |
| **Michael Radin — Red Hawk SMIF, Montclair State** | s-and-t | **No retrieved source *and* category saturation** | `montclair.edu/business/about/red-hawk-student-managed-investment-fund/` **404s**. Would have been the **sixth** "runs a markets programme at a school Kenneth doesn't attend" contact, which `state.md` closed at five. **Rejected twice over** — worth recording because the category rule would have held even if the page had rendered |
| **May Ng — Chief Investment Officer, Robert Wood Johnson Foundation** (Princeton, NJ) | s-and-t | **Currency** | Traced to an RWJF press release of **March 2023** — over three years, well past the 18-month line. Same class as the Brian Steele / John W. Kennedy rejections. CIO tier is the wrong direction anyway. ⚠ **But the surface is live and NJ** — see the hunter hand-off below |
| **Rutgers Student Managed Fund** | college | **House saturation** | `rutgerssmf.com/people` exists and would likely clear the gate. **Rutgers is already at three entries** (Ndoro, Freeman, Lombardi) and `state.md` flags that as at-or-past the limit. Not retrieved, deliberately |
| **NYC Comptroller — the other 13 masthead names** | s-and-t | **Deliberate, not a failure** | Levine, Brindski, Olson, Siegel, Bram, Owusu-Ansah, Livshits, Farmand, Murphy, Kern, Schweitzer, Brown, Born. All verified. **One door.** The `will-aarons.md` precedent |
| **Stern IAG — the other 12 named students** | college | **Deliberate, not a failure** | Five exec-board officers and two portfolio managers publish `@stern.nyu.edu` addresses. **Six addresses off one twelve-person board is a campaign** |

---

## (B) Drafts — 2 new. And an honest note on the "re-engage" half of the ask.

### ⚠ There is no re-engagement lane, because nothing has been sent

This pass was asked for a mix of cold first-touches and **follow-ups / re-engages
for contacts gone quiet past their cadence.** That second category **does not
exist in this CRM and cannot be manufactured.**

All 73+ contact files carry `first_touch: ""` and `last_touch: ""`. Nobody has gone
quiet, because nobody has been spoken to. Every "overdue" item on this board is an
**unsent draft**, not an unanswered message — a different problem with a different
fix. Writing a "just following up" message to someone who has never heard from
Kenneth would be a fabricated relationship, which is the one thing this agent does
not do.

**And the caveat from `state.md` stands: "0 sent" is unfalsifiable.** There is no
write-back path for a send (open thread 14, a `stark` job). If Kenneth has been
sending these, this board cannot tell.

### Draft 1 — Yelena Shulyatyeva

- **Person:** Yelena Shulyatyeva, Senior US Economist, The Conference Board (NYC)
- **Network:** `s-and-t` — polished + specific register, named research, named ask
- **Channel:** LinkedIn connection request with note
- **Character count: 274** (limit 300, machine-counted)
- **Send date: 2026-10-22** · **Hook expiry: NONE** · **Prerequisites: NONE**

> Yelena — cold note, no mutual. Stillman '29, Math Finance, heading for markets. Your July 2 jobs brief made the point that a 57k print still had three sectors carrying the gains. One question: when the breadth is that narrow, which sector do you watch first for it to break?

**Follow-up trigger:** if no reply/accept by **2026-12-03** (6 weeks), send once,
and only if the connection was accepted (188 ch):

> Yelena — following up once, then I'll stop. Narrower: is narrow breadth on its own a signal you'd act on, or does it only matter once it shows up in the revisions? Either answer is useful.

If still nothing by **2027-01-14**, park. No third unprompted message.

**Why it's a fair trade:** one question, answerable in a sentence, about a claim she
published. No meeting, no referral, no resume. She is paid in engagement with her
own argument, which is the currency a published economist actually wants.

**Anchored, not counting.** The note says *"your July 2 jobs brief"*, never *"your
latest brief."* The series is monthly; "latest" would be wrong by the send date.
The 2026-08-06 standing rule, applied at authoring time instead of caught in a
later sweep.

### Draft 2 — Stern IAG (addressed to the club, naming no officer)

- **Person:** the Stern Investment Analysis Group. File: `aman-nimse.md` (President)
- **Network:** `college` — casual + concrete, real plans, no networking register
- **Channel:** **email** from Kenneth's Seton Hall address to **`iag@stern.nyu.edu`**
  (published first-party). Not LinkedIn — student-to-student
- **Send date: 2026-10-28** · **Hook expiry: NONE** · **Prerequisites: NONE**

**Subject:** Seton Hall student fund — one question about how you run pitches

> Hi — cold email, no mutual, so I'll be quick.
>
> I'm a sophomore at Seton Hall (Stillman, Math Finance) and I work on the student fund here. Your site describes the portfolio team as running fundamental analysis from a value-based perspective, which is close enough to how we work that the comparison is actually useful.
>
> One question: how does a pitch get killed at IAG? Not how one gets approved — how the group says no, and who has the standing to say it. That's the part we're worst at, and I'd rather learn it from a fund that has solved it than keep improvising.
>
> Happy to trade in the other direction — I'll write up how our process works, including what's broken about it, and send it over. And if anyone on your side wants to compare notes in person, we're 35 minutes apart on the train.
>
> Kenneth

**Follow-up trigger:** if no reply by **2026-11-18** (3 weeks), send once:

> Following up once, then I'll leave it. If the pitch-kill question is the wrong one to send to a general inbox, just point me at whoever runs the portfolio team and I'll ask them directly.

If still nothing by **2026-12-09**, park. Re-entry trigger is the **start of the
spring semester**, when a new officer set is reading the inbox — a `college` contact
on a student calendar gets a semester-shaped trigger even though it isn't `faculty`.

**Two structural notes on this draft:**

1. **The undated roster is routed around, not accepted.** `sterniag.org` carries no
   academic-year label and student officers turn over every May. Rather than assert
   a seat that may have changed, the message goes to the club inbox and names no
   officer — **the `katherine-lombardi.md` fix, which `state.md` prescribed and
   which is now precedent rather than a one-off.**
2. **⚠ Pirate boundary.** This is **not** a Hall Street Fund institutional ask — no
   speaker invitation, no event, not written on the fund's behalf. NYU
   undergraduates are not Seton Hall alumni, so `pirate` has no claim here, and
   extro must not create one by borrowing the fund's platform.

**The give is real and unconditional.** Kenneth offers to write up his own fund's
process, flaws included, and send it. That is Ferrazzi's give-before-you-ask
executed literally, and it is the strongest opener currently in the queue. It is
triggered by *sending*, not required *before* sending, so it is **not** a rule-4
violation — same call `state.md` records for the `jim-kirkos.md` one-pager.

---

## The thing that actually matters this pass: both drafts are staged in late October, and that is a symptom

Reconciling the send queue against the two-per-week cap, including the three drafts
the 08-08 pass added:

| Week (Mon) | Staged | Free slots |
|---|---|---|
| 08-10 → 08-31 | 4 / 3 / 4 / 3 | **negative — already over cap** |
| 09-07 | Mackintosh, Oelz | 0 |
| 09-14 | Lombardi, Freeman | 0 |
| 09-21 | Rosario, Bader | 0 |
| 09-28 | Aarons, **Silva (09-30)** | 0 |
| 10-05 | Curnutt (10-07), **Miles (10-06)** | 0 |
| 10-12 | Pell (10-14), Ramsay | 0 |
| **10-19** | **Ejilemele (10-20)** | **1 → Shulyatyeva 10-22** |
| **10-26** | **Xu (10-26)** | **1 → Stern IAG 10-28** |
| 11-02 | Cody (11-03) | 1 |
| 11-09 | Seelaus (11-09) | 1 |

**The first free slot in the entire CRM is 2026-10-22.** Every new `s-and-t` first
touch from here lands ~6 weeks before the Summer-2028 applications are expected to
post (December 2026, per the Citi timing correction). **A first touch six weeks
before the window is not a warm relationship. It is a cold note with a deadline
attached.**

**And the five overdue drafts still have nowhere to land** — Droussiotis, Wood,
Reddy, Nur, Amatelli. `chris-droussiotis.md` expires **2026-09-08** (add/drop);
`vina-reddy.md` and `aubrey-amatelli.md` expire **2026-08-21**, practical send-by
**2026-08-14 — five days from today.**

### The re-staging proposal — a Kenneth decision, staged not applied

Extro will not re-date thirty files on its own authority. One of these three:

1. **Clear the August backlog.** Four of the five overdue drafts are pure
   copy-paste, ~90 seconds each. This is the cheapest option by a wide margin and it
   unblocks everything downstream.
2. **Relax the week cap to three for September–November, as an explicit decision.**
   The cap exists so ten cold notes in a week don't read as a campaign. Three a week
   across four different lanes does not read as a campaign — **but the cap should be
   changed on purpose and written down, not breached by accident**, which is what
   the August weeks are currently doing.
3. **Re-stage the October/November `s-and-t` first touches into September** and
   accept that the standing lanes and `auctus` slip instead. This is the only option
   that puts the recruiting lane in front of the December clock.

**Doing nothing selects option 3's opposite** — the recruiting relationships stay
cold through the window that matters.

---

## Hand-offs

- **→ `hunter`:** Robert Wood Johnson Foundation (Princeton, NJ) is **actively
  recruiting an Investment Analyst, Public Investments** on its Workday board
  (`rwjf.wd1.myworkdayjobs.com`), described first-party as part of a **four-person
  Public Investments team** managing the endowment, plus a private-investments
  analyst seat. **NJ endowment/OCIO seats are absent from the career board.** The
  posting is hunter's; the person (May Ng, CIO) failed extro's currency gate at
  three years and is not entered.
- **→ `stark`:** open thread 14 is unchanged and is now the oldest live item on this
  board. There is still no write-back path for a send. Until one exists, every pass
  prints a growing OVERDUE column at a person who may well have sent things.
- **→ the runner / whoever owns `bin/agents/_runner.ps1`:** open thread 13. Two
  extro instances were scheduled concurrently again today. This pass avoided the
  collision by checking the lock; that is discipline, not a mechanism.

## The standing ask that no amount of sourcing can satisfy

Three lanes are structurally unreachable from public surfaces, and they are the ones
with the shortest half-life:

- **`work` — 0 contacts.** No public page lists Kenneth's WOW manager, his sales
  colleagues, or his Acquisition Network team.
- **`personal` — 0 contacts.** By definition.
- **`faculty` — 5 contacts, all cold-sourced from SHU pages, and not one of them has
  actually taught him.** The lane exists to hold **the professors who write his
  recommendation.** Seventh consecutive pass with zero new faculty, deliberately —
  a sixth cold SHU staff member makes the lane's real problem worse.

**The unblock is three fields, from Kenneth, in one sitting:** *name · how you know
them · why they matter.* No source URL, no title verification — the `entry: known`
gate. Fall term begins **2026-08-31**, which makes the next three weeks the correct
window to name the professors he'll have in class, and **early-semester is the only
good time to open a faculty relationship.**

## Files written this pass

- `areas/network/contacts/yelena-shulyatyeva.md` (new, drafted)
- `areas/network/contacts/aman-nimse.md` (new, drafted)
- `areas/network/contacts/aliyah-sahqani.md` (new, gated)
- `areas/network/contacts/stephen-corson.md` (new, gated)
- `areas/network/state.md` (updated)
- this brief
