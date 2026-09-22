---
agent: hunter
date: 2026-09-22
mode: scan
area: career
tags: [career, hunter, opportunity-board, internships, class-of-2029]
sourced: 5
killed: 6
packets: 1
queue_live: 5
nearest_deadline: 2026-09-22
---

# Hunter — 2026-09-22 — the second surface shipped, and it caught a death on its first run

## The one-line answer

**The undated-qualifier surface got built**, it rendered **17 invisible roles** into the file
Kenneth actually opens, and **on its first run it flagged a role that turned out to be dead** —
which is precisely the failure it was built to stop, caught for the first time instead of
discovered three weeks late.

**Churchill is still submittable. It closes tonight.**

---

## 1. Churchill: `"12 hours left to apply"`, `canApply: true`

Item 1 resolves to **today**, as the 09-21 pass predicted, and it is **open right now**. ~20
minutes, most of which is creating the TIAA Workday account.

**And the offset rule stopped being a heuristic.** The board adopted *"where Workday publishes
both, the countdown is the deadline and `endDate` is the ceiling"* from two same-direction
observations. Today's reading explains **why** it is true:

> A countdown of **12 hours** against a published `endDate` of **2026-09-23** means the requisition
> expires around **23:00–24:00 ET tonight**. So `endDate` is the **midnight boundary that opens**
> 09-23 — and the last day a human can submit is the day before it.

That converts an empirical offset into a derivation, and a derivation survives a tenant that
publishes only `endDate`: read it as midnight-opening, operative last day is `endDate − 1`.
Three readings, three days (09-19 "3 days", 09-21 "1 day", 09-22 "12 hours"), all resolving to
**2026-09-22**.

---

## 2. The undated surface — `bin/career/undated.py`, Class C, $0

Eight passes deferred this. It had already cost an **87** (Houlihan Lokey) and an **80** (Optiver).

`queue_query.py` sorts by close date, so **a role with no published close date can never be ranked,
so it is never surfaced, so it is never submitted — however high it scores.** It had been printing
these to stdout since 09-08. Nobody reads stdout.

**What shipped:** a deterministic renderer writing all 17 undated ≥70 roles into `apply-queue.md`
between markers, **below** the five dated items, with a `--check` mode. It does not take a queue
slot and never creates a sixth live item.

**The ranking is score DESC, then staleness DESC — and the second key is the point.** Houlihan
Lokey was the *top-scoring* undated role when it died, so ranking by score alone would not have
saved it. An undated role's only real urgency is decay risk, and the observable proxy is how long
since anyone last opened the file.

### What it found immediately

**14 of 18 rows had gone 14+ days without a touch** — including the board's **top-scoring role
(Quadrillion Labs, 91) at 16 days**, and four at 22 days.

**So all 14 were checked against the employer's own page this pass.** Results:

| Outcome | Roles |
|---|---|
| **Dead** | **NewForm BD Intern (70)** |
| False alarm, caught by a control | Verition (82) |
| Held, re-verified first-party | Quadrillion Labs 91 · PGIM Credit 87 · Garda Rates 84 · SIG 83 · PGIM RE 83 · T. Rowe 82 · Garda Credit 82 · Emergent Ventures 81 · HOF 80 · Simular 78 · Revise 74 · Auctor 72 · KPMG 71 · Junior 70 |

---

## 3. NewForm is the sixth role to die with a finished packet and zero submissions

After Pear VC, Dorm Room Fund, Prudential FIP, Houlihan Lokey and Optiver. **Three of the six died
in the last eight days, and all three were undated.**

**Conclusive, with controls:** the posting ID is absent from a board endpoint that returned **HTTP
200 with 22 live jobs** on the same request, while **five sibling boards queried in the same run
each resolved their exact target ID** with `isListed: true`. Nothing 403'd.

> **It is the first one that was caught rather than discovered** — flagged by the new surface at 16
> days stale, on the surface's first run. The three before it were found by accident, weeks late.

---

## 4. The most dangerous thing found today was not a death. It was a one-word title difference.

Probing the Prudential Workday tenant directly (an own-portal employer the sweep cannot see)
surfaced **five net-new 2027 requisitions, four posted in the last 48 hours.** All five killed on
the employer's own words:

> *"Candidates must be enrolled in an accredited bachelor's program graduating between **December
> 2027 and May 2028**."*

He graduates **May 2029**.

> ### PGIM runs two parallel 2027 tracks whose titles differ by one word.
>
> | Track | Stated window | Whose |
> |---|---|---|
> | *"Sophomore **Externship** Program"* | Dec 2028 – May 2029 | **HIS** — on the board at 87 and 83 |
> | *"**Internship** Program"* | Dec 2027 – May 2028 | Class of 2028 |
>
> Same `PGIM: 2027` prefix, same Newark location, same Workday tenant. **Two of the five are sales
> seats — in a lane that emptied today when NewForm died.** Scoring by employer and programme name
> would have put a class-of-2028 seat in the queue. Scoring by requisition ID, and reading the
> education line on each, caught it.

This is `les-00008` confirmed on a live employer, and it closes the PGIM half of the
pair-enumeration task: a tenant-wide search for *"Externship"* returns **total = 2** — the two
sophomore seats already on the board. There is no third.

---

## 5. Two defects found in hunter's own process

**(a) A `## Packet` heading is not a packet.** `drafts.py` keyed off the heading, so two role files
whose entire packet body was a paragraph *explaining why no packet was written* were exported as
finished review drafts and counted in the headline. **The real number of finished packets is 33,
not 35.** One of the two phantoms — **Cursor Ambassadors — scores above the ≥70 packet gate and had
been counted as done for fifteen days.** Fixed: `drafts.py` now trusts the frontmatter `packet:`
field, which ROLE-SPEC already defines.

**(b) Hunter read `apply_url` when `source_urls` already had the answer.** The Verition 404 came
from guessing a Greenhouse board token off the employer name, **while the correct token was sitting
on line 18 of that same role file.** A pass that re-derives what the gate already verified will
occasionally re-derive it wrong. The control is what stopped a false death: all four guessed tokens
404'd on the **board index**, not just the job — and a 404 under a token whose index also 404s
proves nothing.

**(c) And one in the reviewer loop.** The adversarial reviewer flagged *"falsified 5 parameters"* as
a fabrication. **It is verbatim on the resume.** The reviewer never saw it because hunter's brief
pasted a *paraphrased* resume instead of the verbatim PDF text layer. **A summary silently converts
every real claim it drops into a false fabrication finding** — hand the reviewer the extracted text,
never a précis.

---

## 6. One packet written, and its score went down

**Cursor Ambassadors — the only open role scoring ≥70 with no packet.** Its own file set a trigger
twice (*"the next pass writes it unless Kenneth has submitted at least one application"*) and
deferred three times. Zero applications have been submitted; the trigger fired on 09-15.

**The cap argument that deferred it was also just wrong** — `closes: rolling` means it could never
enter the dated queue, so it was never competing with Churchill for a slot.

**Retrieving the actual Typeform dropped the score 77 → 71.** Four of its eleven questions are about
his relationship with the *product* (*"what you love about Cursor"*, *"how long have you been using
Cursor"*); **none is about building.** There is no `.cursor/` directory in the repo and nothing on
the resume recording Cursor usage, so **those three answers are left blank for him** — writing warm
product prose hunter cannot evidence is fabrication, and they are the first thing a reviewer reads.

**Honest read: this is a 71 with a career vector of 6/20, the lowest on the board.** No stipend is
stated. It is worth ~15 minutes because *"I run an AI build night for business students"* is a true
sentence he can use in a Goldman interview whether or not Cursor replies.

The reviewer blocked it on first read — cut an unevidenced "mailing list", downgraded "eight
production systems" to "working" (what the resume says), cut an unsourced student count, **cut a
distance claim that was wrong** (Seton Hall to Stevens is ~12 miles, not "a few"), and **fixed a
contrast drawn against an engineering school Seton Hall does not have.** It also found the strongest
unused argument, sitting in plain text on the posting: **the four listed ambassador cities are
Bangalore, San Francisco, Florence and Tallinn — nothing on the US East Coast.** Revised once.

---

## 7. What is NOT actionable, said plainly

- **S&T remains 17 of 34 open roles and almost none of it is a September application.** Evercore
  (90 and 88) don't close until 11-15; Citi early-ID opens November. The live S&T work this month
  is Goldman and the NY Fed, both already queued.
- **`sales` is down to 2 open roles** after NewForm died, and the two fresh Newark sales seats found
  today were class of 2028.
- **`founder-edge` is 2 open roles**, one of which is the Cursor 71.
- **Zero referral asks generated, fourth consecutive pass.** The single outstanding ask
  (`dorothy-lee.md`) is now **20 days overdue**. Extro's constraint is Kenneth's send action, not
  draft supply.

---

## The numbers

| | |
|---|---|
| Roles on board | **118** (+2) |
| Open | 34 · watch 46 · killed **18** (+2) · closed **16** (+1) · applied 1 · unverified 3 |
| Live queue | **5 / 5** |
| Undated qualifiers surfaced | **17 — for the first time, in the file he opens** |
| Packets (corrected) | **33**, not 35 |
| Submitted | **0**, thirteen passes |
| `queue_query --check` | PASS, exit 0 |
| `undated --check` | PASS |
| `cv_route check` | missing 0 · prose 0 disagreeing · stale ATS verdicts **4** (was 6) |
| strict-YAML failures | 0 |
