---
agent: extro
mode: campaign
date: 2026-09-18
network: s-and-t
people_count: 9
top_priority: Christopher T. Bracco — Santander MD, spoke by phone, dormant 255 days, DUE TODAY
---

# The warm doors were never counted as doors

**[CRM mode + draft mode]** — 2026-09-18 daily networking pass.

Nothing was sent, queued, scheduled or automated on any channel. No LinkedIn action of any kind.
`compass.md`, `memory.md` and `decisions/` untouched.

---

## 0. What this pass actually did, stated before the argument

| | |
|---|---|
| Warm contact files corrected | **6** |
| Net-new drafts written | **1** (`albert-savastano.md` Draft B — the only one of the six that had no sendable text) |
| Drafts re-verified and left unchanged | **5** |
| Collateral files re-dated to clear collisions | **3** (`jason-doneger`, `jody-parker`, `molly-kramer`) |
| Net-new people sourced | *see §5* |
| `md` added | *see §5* |
| Sent | **0** |

**The honest headline is that five of the six "unwritten" re-engagement drafts were already
written.** The task brief said *"no pass has ever written them."* Against disk that is false — the
2026-09-17 pass wrote and `/pitch`-gated all five (Bracco MASS 10 / SIGNAL 74, Rizzo 8 / 74,
Ryan McNeilly 7 / 74, Bradley 5 / 84, Matthew McNeilly 10 / 84). **Re-writing them would have been
this pass's own padding failure.** What was actually missing is narrower and worse, and is §3.

---

## 1. The seed finding, re-derived from disk. It holds, and the mechanism is uglier than stated.

Every figure below was re-parsed from `areas/network/contacts/*.md` at write time, not copied
forward (`les-00012`, `les-00008`).

| file | tier | status | first_touch | last_touch | dormant | × 56-day ceiling | next_touch |
|---|---|---|---|---|---|---|---|
| `chris-bracco.md` | `md` | spoke (phone 2026-01-06) | 2025-12-02 | 2026-01-06 | **255 d** | **4.6×** | **2026-09-18 — TODAY** |
| `anthony-rizzo.md` | `vp` | warm-lapsed | 2025-11-24 | 2026-02-28 | **202 d** | **3.6×** | 2026-09-23 |
| `ryan-mcneilly.md` | `analyst` | warm-dormant | 2025-09-23 | 2026-02-28 | **202 d** | **3.6×** | 2026-09-22 |
| `albert-savastano.md` | `vp` *(was `director`)* | met-in-person 30 Rock | 2026-03-17 | 2026-03-19 | **183 d** | **3.3×** | 2026-09-24 |
| `david-bradley.md` | `md` | connected-no-reply | 2026-04-10 | 2026-04-10 | **161 d** | **2.9×** | 2026-09-25 |
| `matthew-mcneilly.md` | `md` | connected-never-messaged | — | — | **288 d connected, 0 messages** | n/a | **2026-10-01** *(moved)* |

Rizzo's other clock is worse than his `last_touch`: **294 days since the Friday call he cancelled
and promised to reschedule.**

### 1a. `sends_ever: 0` — the exact definition that makes it right, and why it still produced a false brief

**It is defensible under one reading and one only:** *zero messages drafted by this agent have ever
been sent by Kenneth.* That is true. 53 passes, 0 agent-drafted sends.

**It is false under the reading the field's own comment claims.** The comment says
`0 of 247 files carry a non-empty first_touch:`. From disk today: **5 of 257 do.** Kenneth sent
those five himself — cold LinkedIn opens between 2025-09-23 and 2026-04-10 — and two of them
produced a phone call and an in-person meeting at 30 Rockefeller Center.

**The mechanism, pinned by file timestamps:**

| time | artifact | what it did |
|---|---|---|
| 2026-09-17 **11:40** | `2026-09-17-santander-the-crm-was-not-the-network.md` | **wrote the five files that carry a `first_touch`** |
| 2026-09-17 **17:56** | `2026-09-17-santander-cib-coverage-targets.md` | asserted *"0 of 256 contact files carry a `first_touch`"* |

**Six hours and sixteen minutes apart, same day, same agent.** This is not overnight staleness. The
counter was **copied forward while claiming to have been re-derived** — `les-00012` verbatim, and
the receipt is inside the frontmatter itself: a block whose `contacts_total` says **257** reports
its `sends_ever` and `overdue` denominators as **247**. *(247 was the 09-11 denominator. That is the
pass that last genuinely ran `grep '^first_touch:' contacts/*.md`, and on 09-11 the answer really
was zero — the warm files did not exist yet.)*

**Why the wrong reading is load-bearing and not pedantic.** From "no contact has ever been written
to" the 09-17 brief derived *"you cannot follow up on an unsent message; every re-engage in this CRM
is a first touch that was never sent."* That sentence is the reason a **255-day-dormant MD who took
Kenneth's call** was not in anybody's overdue list. The field didn't just misreport a number — it
deleted a whole category of work from the board.

**Corrected in `state.md` as two fields**, because one number cannot carry both meanings:
`sends_ever_by_extro: 0` and `sends_ever_by_kenneth: 5`.

### 1b. `entry: warm` is not a declared value, and that is the same defect one level up

`CRM-SPEC.md` line 51 enumerates **`sourced | known`**. Disk holds three values:

```
sourced   241
directed   10     # source: kenneth-sheet — undeclared, flagged 09-17, still unadjudicated
warm        6     # undeclared, created 09-17
```

**16 files — 6.2% of the CRM — carry an `entry:` the spec does not declare.**

**But the interesting part is the opposite of a data-hygiene problem.** Both undeclared values were
introduced deliberately, with their reasoning written down at the time:

- **`entry: directed`** is created by `bin/network/sheet_sync.py`, which documents the call in its
  own header (lines 20–21): *"`entry: known` — but he has not met these people, so
  `how_kenneth_knows` would be a lie and the relationship is still cold. Hence `entry: directed`."*
- **`entry: warm`** was created 09-17 for cold contacts who **converted** — people who are neither
  strangers nor `known` in the "Kenneth named them" sense, carrying verbatim two-way history from
  his own export.

**Two tools independently needed a third and fourth value, each reasoned it out correctly, and
neither made it into `CRM-SPEC.md`.** That is a **spec lagging practice**, not files drifting from a
spec. **The fix is to update the spec, not to relabel 16 files** — and it is Kenneth's call, not
extro's.

### And the field is read by nobody

Checked against the parser today: `jarvis-ui/apps/web/lib/network-parse.mjs` reads `status`,
`first_touch`, `planned_first_touch`, `last_touch`, `tier`, `network` — and **never reads `entry:`
at all.** `/network` renders no distinction between `sourced`, `directed` and `warm`.

> **`entry:` is a write-only field.** Three tools write it, the spec enumerates half its values, and
> zero consumers read it. **Which gate a contact passed through — the whole reason the field
> exists — is invisible on the board.** That is the mechanism by which six warm relationships could
> sit in this CRM and appear identical to 241 cold strangers.

---

## 2. What this means for send order — the finding the task asked for

**The 09-17 pass applied one-door-per-house to 437 Madison Avenue rigorously, and applied it to the
cold set in isolation from the warm set.** It dated four brand-new cold notes to strangers at 437
Madison — Kramer 10-05, Davies 10-30, Zobkiw 11-13, Torres conditional — while three warm doors
into that same building sat dormant 161–255 days and **were never counted as doors at all.**

Re-parsed from disk, 437 Madison holds **seven** files:

| date | file | entry | relationship |
|---|---|---|---|
| 2026-09-18 | `chris-bracco.md` | **warm** | MD. **Spoke by phone.** |
| 2026-09-22 | `ryan-mcneilly.md` | **warm** | analyst. Kenneth's ask unanswered since Feb. |
| 2026-09-25 | `david-bradley.md` | **warm** | MD. Accepted, never replied. |
| ~~2026-10-05~~ **2026-10-21** | `molly-kramer.md` | sourced | **cold stranger** |
| 2026-10-30 | `gareth-davies.md` | sourced | cold stranger |
| 2026-11-13 | `richard-zobkiw.md` | sourced | cold stranger |
| undated | `robert-torres.md` | sourced | cold stranger, conditional |

**The warm three already sit in front, and that ordering is correct and now locked.** The defect was
downstream: on the old date, **four notes would have entered 437 Madison in eighteen days**, the
fourth being a cold connection request to a stranger sent eleven days after an MD in the same
building was asked a question.

### The ruling, and it is a withdrawal condition rather than a delay

`molly-kramer.md` moved **2026-10-05 → 2026-10-21**, and the send is now **conditional**:

> Send only if **none** of Bracco / Ryan McNeilly / Bradley has replied by **2026-10-19**.
> **If any of them replies, the Kramer note is withdrawn, not rescheduled.**

That asymmetry is the point. A reply from inside 437 Madison converts into an **internal referral**,
which is the single thing this entire lane exists to produce — and a cold fourth note to their
colleague strictly competes with it. **A warm door that opens makes the cold door beside it worse,
not merely redundant.**

### 2b. The bigger house was never checked at all

> **437 Madison is the most saturated *address* in the CRM. It is not the most saturated *house*.**
> The 09-17 brief said *"437 Madison Avenue is now the most saturated house in the CRM at seven
> files."* Counted from disk: **J.P. Morgan holds 10** (12 folding in `JPM Priv. Bank`) against
> Santander's 7. The NY Fed holds 7 and the NYC Comptroller 6.

And J.P. Morgan had **zero** house-level spacing applied. Rizzo's warm slot sat in the middle of
this:

| date | file | firm as written | status |
|---|---|---|---|
| 2026-09-22 | `jason-doneger.md` | JPMC — Head of Americas ECM Syndicate, `md` | cold, `entry: directed` |
| **2026-09-23** | **`anthony-rizzo.md`** | **J.P. Morgan — cross-asset derivatives, `vp`** | **warm. Replied in 11 minutes.** |
| 2026-09-24 | `jody-parker.md` | JPM Chase — Executive Director, Securitized Product | cold, `entry: directed` |
| 2026-09-29 | `micheal-brown.md` | JPM Chase, `md` | cold |
| 2026-09-30 | `helene-sing.md` | JPMC, `md` | cold |

**Five J.P. Morgan notes inside nine days, with the only warm one buried in the middle.**

**Resolution — the warm door holds the date, the cold doors move.** Rizzo stays 09-23.
`jason-doneger` → **2026-11-02**, `jody-parker` → **2026-11-04**, both onto weekdays carrying zero
other `s-and-t` sends. **That was the cheap side of the trade:** both are `entry: directed` with
`channel: ""` and an email whose own `email_pattern_basis` reads **"HYPOTHESIS — never observed"** —
neither was sendable on its old date anyway. Rizzo is the only one of the three with a verified
channel and a reply on record. *(Clearing Parker also clears 09-24, which carried Savastano — the
only person in this CRM Kenneth has actually met.)*

### 2c. `matthew-mcneilly.md` was left on the stack the 09-17 pass cleared

The 09-17 pass found eight `s-and-t` sends on 2026-09-29, re-spaced three Santander notes off it,
and **left this file on it.** Six remained. Moved **09-29 → 2026-10-01**, the first free weekday in
the lane. `blocked_by` unchanged and still set.

---

## 3. The drafts — and what was actually missing

**Send order, locked, with every date confirmed against a full `next_touch` sweep of all 257 files:**

| # | date | person | lane / tier | channel | chars | status |
|---|---|---|---|---|---|---|
| 1 | **2026-09-18 (today)** | Chris Bracco | `s-and-t` / `md` | LinkedIn, existing thread | 504 | re-verified, trigger fixed |
| 2 | 2026-09-22 | Ryan McNeilly | `s-and-t` / `analyst` | LinkedIn, existing thread | 433 | re-verified |
| 3 | 2026-09-23 | Anthony Rizzo | `s-and-t` / `vp` | LinkedIn, existing thread | 426 | re-verified, house cleared |
| 4 | 2026-09-24 | Albert Savastano | `s-and-t` / `vp` | LinkedIn *(not the mobile)* | 603 | **NEW — Draft B** |
| 5 | 2026-09-25 | David Bradley | `s-and-t` / `md` | LinkedIn, existing thread | 433 | re-verified, text repaired |
| 6 | 2026-10-01 | Matthew McNeilly | `s-and-t` / `md` | LinkedIn | 391 | **still `blocked_by`** |

### The 300-character ceiling applies to NONE of these, and saying so is not a technicality

All six are **1st-degree connections already**. Every draft is an **in-thread LinkedIn message**, not
a connection-request note. The 300-char ceiling governs the note attached to an *invitation* — which
is why the 09-17 pass correctly reported 275 / 256 / 283 / 265 on the four **cold** Santander notes,
and why reporting a "failure" here would be inventing a constraint. Counts above are `len()`-derived
against the literal strings (`les-00004`), not estimated.

### 3a. The one genuinely missing message — `albert-savastano.md`

Savastano is the **only person in this CRM Kenneth has met in the flesh**: a cold template answered
in **four minutes**, a personal mobile volunteered unprompted, and a nineteen-year-old at 30
Rockefeller Center inside 48 hours. Kenneth's thank-you closed with *"I will adjust based on your
experiences and advice for IB."* **Six months later Savastano has never been told what changed.**

The 09-17 pass diagnosed this perfectly, wrote a template with two `<INSERT:>` slots only Kenneth can
fill, correctly refused to invent them, wrote the sentence *"If Kenneth genuinely changed nothing,
the honest message is different and shorter"* — **and then did not write that message.**

> **So the highest-value contact on the board carried `next_touch: 2026-09-24` and nothing that
> could be sent on it. A dated draft with an unfilled slot is not a staged send; it is a staged
> stall.**

**Draft B, written this pass — 603 chars, 117 words, LinkedIn:**

> Al — Kenneth Lionel. We met at 30 Rock in March and I have been quiet since, which is the opposite
> of what I said I would do.
>
> I told you I would adjust based on your advice. Honest version: I cannot hand you one clean thing I
> changed because of that conversation, and I would rather say that than invent one. What I can tell
> you is where I am — sophomore year, still Math Finance, and the aim has narrowed to markets rather
> than coverage.
>
> One question, since you read financials from the buy side: what does that seat see in a bank's
> print that the desk trading it misses? One line is plenty.
>
> Kenneth

- **The trade is the honesty itself.** A student who says *"I cannot hand you one clean thing I
  changed"* to the man who gave the advice is doing the rarer thing than one who invents a tidy
  anecdote — and **Savastano was in the room. He will recognise which one he is reading.**
- **No causal claim anywhere.** The narrowing to markets is stated as a fact about Kenneth, never as
  something Savastano caused. That is the line Draft A cannot cross and this one does not approach.
- **The seat is not overstated.** *"You read financials from the buy side"* is what Kenneth knows
  from standing in the office. No title, no firm, no AUM — the file's own rule is that seat and title
  are LinkedIn-stated and not independently verified.
- **117 words is over the 100-word DM cap by design** — the standing rule allows 150–200 for a
  post-meeting follow-up, and this *is* the delayed half of a meeting that happened.
- **Channel: LinkedIn, not the mobile.** He volunteered `(973) 819-2755` six months ago for a meeting
  that has already happened. Texting it now spends a bigger liberty than the thread they already
  have, and the number is unverified-live.
- **Pick one draft. Do not merge them** — A's whole value is the specific reported change, and a
  half-specific version is worse than either.
- **Follow-up: none, 21 days after send.** He gave Kenneth an hour and an office visit; pinging him
  twice for a one-line answer misreads what he already spent.

`tier: director` → **`vp`**, re-derived from the title already in the file (`Director — Financials
Research`), which `contacts/README.md` maps explicitly: *`vp` = VP, Director, Executive Director*.
Same handling as the 09-17 `tier: ed` repair. **Nothing guessed, no title re-read.** It was the last
non-enumerated `tier:` in the lane; **13 empty ones remain.**

### 3b. `les-00020` applied — a chase date anchored to a send that never happens

`chris-bracco.md` carried *"If no reply by **2026-10-02**."* That date was computed off a 09-18 send
**which has never once executed in 53 passes.** Rewritten send-relative:

> **14 days after Kenneth actually sends it, never later than 2026-10-31.** Sent 09-18 → chase 10-02.
> Sent 09-25 → chase 10-09. **Never sent → there is no chase, because there is nothing to chase.**

Checked across the other five: Rizzo, Ryan and Bradley all promise **no follow-up at all** — a
trigger that does not exist cannot go stale, which is the one case `les-00020` does not reach.

### 3c. Two file defects repaired

- **`ryan-mcneilly.md`** — an annotation read *"'No follow-up from me' is a commitment. Honour it."*
  **That sentence appears nowhere in the draft.** What the draft actually promises is *"Not asking you
  to put my name anywhere"* — narrower, and a different promise. An annotation quoting a line the
  message does not contain will eventually be read as licence to send a chase the recipient was never
  promised freedom from.
- **`david-bradley.md`** — a truncated orphan fragment (`restructuring group" or anything like it.**`)
  was dangling off one bullet, duplicating the tail of the next. Removed. **No claim changed.**

---

## 4. The claim three drafts rest on — re-verified, and Santander's own two pages disagree

Three of the six drafts (Bracco 09-18, Ryan 09-22, Bradley 09-25) assert the Santander CIB sophomore
window. **It is the only checkable fact in a message going to three people who work at Santander**,
so it was re-fetched first-party today. Both surfaces were retrieved:

| surface | verbatim |
|---|---|
| **Future Talents hub** | **"Application date: September 2026 – October 2026"** |
| **Program detail page** | **"September 29, 2025 - October 10, 2025"** |

**The detail page is still carrying last cycle's window, un-refreshed.** The hub carries this
cycle's, at month granularity only.

> **This is why the 09-17 instruction "do not sharpen, do not write September 29" was right — for a
> reason that pass had not found.** The only day-level dates on Santander's own site are **2025
> dates**. A pass that had "improved" the draft by naming a day would have quoted **last year's
> deadline back to three of that firm's employees** — the most checkable error available, to the only
> audience that catches it instantly.

**Month granularity is not a hedge. It is the most precise claim the sources support.** Hook expiry
**2026-10-31 confirmed** off the hub string.

Two riders now recorded in-file:

- **Bracco's ask survives the check, which is what makes it a fair ask.** The hub lists the *Summer
  Analyst* program as spanning "Investment Banking, Corporate Banking, Markets (Sales & Trading), and
  Global Transaction Banking" — and says **nothing** about the division split for the **sophomore**
  class. **Kenneth cannot look this up; Bracco knows it cold; it costs one line.** That is the whole
  trade. If a later pass finds it published, the draft needs a new question, not a new date.
- **Do not read "January 2027 – March 2027" as this program's window.** That is the separate junior
  **CIB Summer Analyst** program on the same page. Confusing the two in a note to a Santander MD is
  the error this rider exists to prevent.

---

## 5. Sourcing — net-new people

*Populated below from this pass's sourcing runs.*

---

## 6. The two McNeillys — recorded as a coincidence, settle-path named, nothing asserted

| | `ryan-mcneilly.md` | `matthew-mcneilly.md` |
|---|---|---|
| Full name | Ryan **Nuno** McNeilly | Matthew McNeilly |
| Firm | Santander US Capital Markets (CRD 150696) | HSBC Securities |
| Tier | `analyst` | `md` |
| Seat | CIB sub-investment-grade coverage | Debt Capital Markets |
| FINRA | CRD **7545201**, active | **not in BrokerCheck** |
| Seton Hall | cross country/track 2017–2019, shupirates.com | M.B.A. '02 / M.S. '02, SHU Magazine Winter 2006 |
| Connected | 2025-09-23 | 2025-12-04 |

**What is true:** uncommon surname, both Seton Hall, both in credit, both connected within three
months.

**What is not evidence of anything: all four of those facts together.** Seton Hall has a large NJ
finance alumni base; two credit people from one school is the base rate, not a signal. A ~15-year gap
being *arithmetically consistent* with a family link is consistent with a thousand other things.
**No source retrieved by any pass names the other.**

**What would settle it, cheapest first:**

1. **Kenneth's memory — free, five seconds.** He knows how each connection happened. This is the
   whole `blocked_by` and it has been open since 09-17.
2. **The LinkedIn export.** `Invitations.csv` records direction and date; an INCOMING invite shortly
   after the other was accepted is weak evidence of a *referral path* — still not of a family tie.
3. **A retrieved public source naming both.** None found, and **none should be searched for** — the
   known-contact rule forbids enriching people Kenneth already knows from the web. **Ask him.**

**Until then neither file mentions the other, and `blocked_by` stays set.** The downside of a wrong
guess is not a missed opportunity — it is Kenneth writing *"I think you know Ryan"* to a DCM MD who
does not.

---

## 7. What did not happen, stated plainly

- **Nothing was sent.** `sends_ever_by_extro` remains **0** after 54 passes. **48 contacts are
  overdue and unblocked and every one of them already carries a written draft.** The bottleneck has
  not been drafting for seven weeks and was not drafting today.
- **This pass did not re-write five drafts that already existed** to inflate a count.
- **`entry_known: 0`** for a 54th consecutive pass (`les-00002`, first raised 2026-08-24). The `work`
  and `personal` lanes have still never held a single file. Kenneth has professors, a WOW sales team,
  a manager, teammates and classmates, and **none of them is in this CRM.** This is the oldest
  unaddressed structural gap on the board and it is not a sourcing problem — it is three fields and
  five minutes of Kenneth's time.
- **`faculty` has a live semester trigger and it is not being read.** Fall term has started;
  `dorothy-lee` went overdue 2026-09-02 and `danielle-zanzalari` comes due today, with
  `christine-milano` 09-21, `chris-droussiotis` 09-23 (an **in-person office-hours visit**, not a
  send) and `mark-schild` 09-28. **Faculty is the one standing lane with a cadence, the trigger is
  the academic calendar, and the window for a start-of-term touch closes fast.** Not actioned here —
  this pass was scoped to `s-and-t`. Flagged once.
- **No `personal` or `work` contact was surfaced**, because none exists to surface.
