# Primerica pipeline — five frameworks, measured

Built 2026-09-12 from three training-session summaries (district-leader pipeline, cash-value
training, team rankings) plus the live state of `areas/primerica/warm-list.json` and
`replies.jsonl`. Every number here is reproducible from those two files. Nothing is estimated
except where it says "projection", and every projection names the rate it borrows.

Companion to `docs/primerica-sop.md` (the procedure), `docs/appointment-setting-playbook.md`
(the method, as measured) and `/primerica` (the execution).

---

## 0. The premise correction

The ask was "qualified people who become recruits or clients with **100% certainty**."

The training material rules that out in its own numbers: *8 appointments → 3 closed → 1 recruit*
and *20 invites → 4 shows → 1 recruit*. That is a 20% show rate and a 5% recruit-per-invite
rate. A framework cannot move an outcome rate to 1.0, and anyone who says otherwise is selling
something.

**Certainty is available on the input side only.** Three terms multiply into results:

| Term | Controllable? | Where certainty lives |
|---|---|---|
| Qualified contacts entering the pipe | **Yes, fully** | Count them. This is the only term you own outright. |
| Show rate | Partly | Speed of reply, two named slots, confirmation before the call |
| Close / recruit rate | **No** | It is a rate. You can only feed it more attempts. |

So the frameworks below make two things certain — **that nobody unqualified enters the pipe**,
and **that nobody who replies falls out of it** — and leave the rate alone.

---

## 1. Framework 1 — The qualification gate

This is the framework the question was actually asking for. It did not exist until
2026-09-12; it is now `bin/sop/gate_queue.py` and a mandatory step on every import.

`import_warm_list.py` firewalls career contacts by **keyword**: it matches `goldman`, `citi`,
`jpmorgan`, `investment banking`, `trading`, `asset management`, `wealth management`,
`seton hall`. It catches the named brands and misses every firm not on the list. Measured
2026-09-12 against the 548-row paste queue:

| Segment | Count | % of 548 | Disposition |
|---|---:|---:|---|
| **Licensed competitor** | **12** | 2.2% | Gated — never contact |
| **Career bet (S&T / IB / AM)** | **52** | 9.5% | Gated — never contact |
| **Borderline** — student/intern holding an industry job | **20** | 3.6% | Gated fail-closed — Kenneth's call to restore |
| Remaining sendable | **464** | 84.7% | Contact |

Within those 464, roughly one in eight reads as student- or intern-shaped and one in fifteen
carries no title at all (worth a one-look triage before contact). That split is indicative, not
a partition the gate enforces — the gate's only job is the three rows above it.

**Applied 2026-09-12 via `bin/sop/gate_queue.py --apply`: 84 rows moved out of the send
queue into `review`. Sendable went 548 → 464.** The production regexes are broader than the
first measurement, which is why 84 and not 80 — the extra catches include a **district leader
at Primerica itself** sitting in the paste queue. The script only ever moves rows *out* of the
send list, backs the list up first, and refuses to move anything back; restoring a row is a
deliberate hand edit. It is a step on every import, not a one-time cleanup, because a keyword
firewall drifts as the graph grows.

The gate splits the pulled rows three ways. `competitor` (12) and `career` (52) are not
negotiable. **`borderline` (20) is Kenneth's call** — students and interns who happen to hold
an industry job are peers, not gatekeepers, and gating an M&A intern at a no-name firm discards
exactly the recruit-shaped contact this warm market is strongest in while protecting nothing.
They are gated fail-closed and reported separately so he can restore any of them by hand.

### 1.1 The two hard disqualifiers, and the one that is Kenneth's

**Licensed competitors (12).** Sitting in the sendable queue: four Prudential Financial
analysts, two Equitable Advisors financial consultants (one titled "Financial Professional"),
a Farmers Insurance rep whose title reads *Sales Associate (Life Licensed)*, plus Northwestern
Mutual, Voya, Brighthouse — and a **district leader at Primerica itself**. Pitching a licensed
rival agent is not a prospecting motion, and it is the worst possible audience for an
unlicensed invitation: they know precisely what you are not allowed to say.

**Career-bet contacts (52).** A Managing Director at D. Boral Capital. A Partner at IA Capital
Group. Head of US Debt at ExCorde Capital. Global Head of Operations at Squarepoint Capital.
SMBC Capital Markets, BNP Paribas, EY-Parthenon, Samuel A. Ramirez & Co., Shenkman Capital.

These are the seats the Summer 2028 S&T bet runs through. The trade on offer is a Managing
Director relationship against a district-leader override — roughly **$1k/month** by the
training's own figure. That is not a close call, and it does not reverse: a Primerica pitch
cannot be un-sent to somebody you want to intern for. CLAUDE.md holds the career network as a
compass-level bet; the SOP already says the firewall is not adjustable. The keyword list simply
failed to enforce what the rule already said.

### 1.2 The sorting question, after the gate

Survivors split by **which conversation they are for**, because the training conflates two
different funnels:

- **Recruit-shaped** — time-flexible, income-motivated, peers and early-career. Terminal state
  is an IBA. This is where a 19-year-old's warm network is genuinely strong.
- **Client-shaped** — income, dependents, or assets. Terminal state is a conversation **a
  licensed upline runs**. See Framework 4.

The training says to target retirees 50+ and small-business retirement plans because that is
where assets are. Honest read of this list: a college freshman's LinkedIn graph is
overwhelmingly peers and early-career, and the professions the training names are nearly
absent — **3 accountants, 2 teachers, 1 coach** across all 548 rows. This river is strong for
recruiting and thin for assets. Do not force it to be an asset river; that is what Framework 2
River 5 is for.

---

## 2. Framework 2 — Five rivers, ranked by evidence and sequenced

The training says pick 5+ rivers and run each to exhaustion. The ranking below is by measured
evidence, not by appeal, and the sequencing rule matters more than the list.

**River 0 — the August cohort. Closed 2026-09-12 down to five.**
41 people replied and 0 became a held conversation. On Kenneth's call the cohort was closed:
**34 threads logged `dropped`** (a deliberate close, deliberately excluded from the show-rate
denominator — it is not a `no_show`), 2 declines recorded, and **5 kept**: the four who handed
over a phone number or email and asked to move off LinkedIn, plus the one who agreed to a time.
Those five asked to be contacted — that is an unanswered request, not a stale thread. Front
door: `bin/sop/setter_queue.py`, `/primerica` step 7. Everything else starts clean from the
gated 464.

**River 1 — LinkedIn warm DM. The only river with data.**
Measured: 99 sent → 40 replied = **40% reply rate**, 0 opt-outs. 464 contactable rows remain
after the gate. Unexhausted. Hand-pasted at ~8 seconds each.

**Correction, 2026-09-12:** earlier revisions of this file and of `/primerica` said §6
"forbids automating LinkedIn." It does not. §6 bans **headless-scheduled** LinkedIn
actions and routes LinkedIn work as **interactive via `extro`** — so driving it in a
supervised session is a listed path. Keeping the paste manual is a *risk judgement*
about burst-pattern detection on an account that also carries apex, extro, pirate and
hunter. That is a call for Kenneth to make, not a rule that makes it for him.

**River 2 — Warm market not on LinkedIn.**
Family friends, high-school network, teammates, gym, coworkers, church. The training's
"warm market first — personal contacts not yet approached." No export exists for this, which
is exactly why it is unworked; it needs a written list before it is a river.

**River 3 — Campus and club three-foot rule.**
Maddox's story in the training material is literally this: casual campus conversations → 4–5
appointments → 2 term policies, 2 IRAs, referrals. Kenneth is on campus. **Boundary required:**
Hall Street Fund, Stillman finance clubs and faculty are career-bet territory and stay
firewalled — see `pirate`'s institutional lane. Campus is a river for the general student body,
not for the finance network.

**River 4 — Referral chain off held conversations.**
Zero cost and the highest-converting channel in any outbound system. **Gated:** it requires
held conversations to exist, and there are currently zero. Opens automatically once River 0
produces its first outcomes.

**River 5 — Asset-bearing introductions, via parents and small business.**
The only honest route to the 50+ asset segment from this graph: the parents and employers of
the peer network, and small businesses without a retirement plan. Slowest to build, and the
only river that addresses the second lever (assets under management).

**Passive — content.** Kenneth already posts. Cross-posting Primerica to an audience built for
Auctus and Alt. Ego has a cost to all three brands; treat it as a deliberate decision, not a
free channel.

### 2.1 The sequencing rule

> **Do not open a new river while the previous one has unworked replies.**

This is not tidiness. It is the exact failure already on the record: 555 contacts sourced, 99
messages sent, 41 replies earned, 39 left to rot, and a new-river conversation starting anyway.
Opening River 3 now converts a pipeline problem into a bigger pipeline problem. **River 0 to
zero, then River 1 to exhaustion, then anything else.**

---

## 3. Framework 3 — Pipe integrity: every stage has an owner and a measurement

The August run's hole was structural, not motivational. `setter_queue.py` — the step that turns
a reply into a conversation — existed from 2026-09-06 and was referenced by neither the SOP nor
the command, so it was never run. A stage with no step is a stage that does not happen.

**This has now happened three times in the same lane, which makes it the lane's signature
failure, not bad luck.** `build_outbox` was a stage owner named in the manifest with no script
behind it (2026-09-06). `setter_queue.py` was a script nothing referenced (2026-09-12). And the
LinkedIn batch builder — for the channel carrying **462 of the 464** contactable rows — never
existed at all: `render_linkedin.py` consumed an outbox JSON, `build_outbox.py` produced one
only for the 7-address email lane, and SOP §2 instructed you to run the renderer against a file
nothing wrote. Built 2026-09-12 as `bin/outbound/build_linkedin_outbox.py`.

In every one of the three, both halves worked and the join was missing — which is exactly the
defect an end-to-end test catches and a per-module test never will. Standing check: for every
arrow in the table below, name the file that draws it.

| Stage | Instrument | Owner |
|---|---|---|
| List built + gated | `import_warm_list.py` → Framework 1 | agent |
| Template cleared | `check_template.py` (hash-pinned receipt) | agent |
| Batch built (LinkedIn) | `build_linkedin_outbox.py` | agent |
| Message pasted | `render_linkedin.py` paste queue | **Kenneth** |
| Reply captured | `capture_replies.py` | agent |
| **Reply → appointment** | **`setter_queue.py`** | **Kenneth** |
| Appointment → held | `log_conversation.py --outcome held` | **Kenneth** |
| Product interest | hand to licensed upline, log `handed_to_licensed` | **Kenneth** |

**All six agent-owned stages now run from one command:** `python bin/sop/run_funnel.py`
(dry-run by default, `--apply` to write). It stops at each of the three human links and says
why. Three things it enforces that prose could not:

- **Backpressure, not failure.** The batch builder exits 3 while the existing queue is
  unpasted, and the runner reads that as `[hold]` and carries on to the reply stages. The
  pacing rule was advisory until this existed — three orchestrator runs queued 45 people in
  fifteen minutes because a batch file marks nobody as touched and nothing checked the backlog.
- **No duplicate queues.** A batch on disk now excludes its people from the next build. Without
  that, two runs produced two identical queues.
- **Capture is always scoped.** `capture_replies` bare puts every LinkedIn thread Kenneth has
  in scope — run that way once it captured 380 threads and appended 82 replies from
  conversations that were never pitched. The runner passes the union of every cohort roster, or
  skips the stage entirely rather than sweeping.

Run `python bin/sop/measure.py primerica-warm-outreach` before any session. It reports BLOCKED
preconditions and, as of 2026-09-12, correctly scopes them — the three failing gate credentials
cover the **7-person email lane only** and explain nothing about the 464-row LinkedIn channel or
the zero held conversations.

### 3.1 Two instruments that currently lie

- **`replies.jsonl` classifications.** A hard decline sits in `interested`; "Thanks" and "Same
  to you" sit in `question`; the three most engaged threads sit in `unclassified`. Read the
  person's last message, never the label. `setter_queue.py` now does this and prints the label
  only so the drift stays visible.
- **`availability.json` — resolved 2026-09-12.** Its six slots were reconstructed from August
  sent messages and never confirmed, so they were **discarded; the lane starts fresh.** The file
  now ships empty and the hardcoded default was emptied too — a default that regenerates a time
  is the tool committing Kenneth to an appointment he never agreed to. Pass `--slots` for one
  run or set the file for a standing week; with neither, the queue refuses to name a time and
  says so at the top of its output.

---

## 4. Framework 4 — The unlicensed boundary

Kenneth is **not licensed**. Most of the pasted training material is therefore instruction he
cannot execute yet, and this is the framework that keeps the lane alive. The permitted motion is
an invitation to a conversation. That is all of it.

| He can | He cannot, until licensed |
|---|---|
| Invite someone to a Zoom with him and his trainer | Name or compare any insurance or securities product |
| Say he started something new and is excited about it | Cash-value talking points — loss on death, rate of return, 7–8% loan interest, the "bank" analogy |
| Ask who they know who might be interested | Group vs. personal life insurance comparison |
| Set the appointment and collect an email | 401(k) / IRA / Roth mechanics, contribution limits, tax treatment |
| Ask the three questions — "What do you mean?", "What concerns you?", "How did you reach that conclusion?" | Run an FNA, quote a premium, or state a rate |
| Hand a product question to a licensed upline | Fund-lineup discussion (Fidelity vs. Franklin Templeton) |
| Sit in on appointments and co-work calls | Take the client conversation himself |

**Two specific traps in the pasted material:**

1. **The three-question framework is the one tactic that is fully available to him** — and it is
   also the compliance-safe way to handle a product question. "What concerns you about that?"
   is a question. "Cash value disappears when you die" is a statement, it is product
   disparagement, and it is not his to make. Ask, then hand off.
2. **Every income figure in the material is a claim requiring the current Income Disclosure
   Statement alongside it** — the $1k/month per district leader, the 5% rule ($240k → $12k/yr),
   the leaderboard premium numbers. No IDS attached, cut the claim. Internal motivation is
   fine; repeating it to a prospect is not.

Also note: the training's group-vs-personal and cash-value scripts are **conversations for the
licensed upline on the Zoom**, not content for a first-touch DM. The measured first-touch
message names no product at all — that is a feature, and `check_template.py` enforces it.

---

## 5. Framework 5 — The block, sized honestly

The training prescribes 10 hrs/week full-time or 3 hrs/week part-time, calendared and labelled
do-not-disturb. Kenneth is a college freshman running Auctus and Alt. Ego and training 4–5x a
week. **3 hrs/week is the honest number**; a 10-hour block he does not keep is worse than a
3-hour block he does.

What the block is **not** is "prospecting" in the abstract. At ~8 seconds a paste, three hours
is far more capacity than the entire remaining queue. **The block is not the constraint and
neither is the list** — the constraint is the 39 unworked replies and the appointments that
were never set. So the block's contents, in priority order:

1. Work `setter_queue.py --state off_platform`, then every other state. Paste, then log.
2. Log outcomes the same day: `log_conversation.py --person "<name>" --outcome held`.
3. Paste new River 1 first-touches from the gated queue.
4. Add five names to River 2's written list.

---

## 6. The projection, with its assumptions exposed

| Step | Count | Rate applied | Source of the rate |
|---|---:|---|---|
| Contactable after the gate | 464 | — | **applied** — 548 minus the 84 gated, this file §1 |
| Replies | ~186 | 40% | **measured** — 99 sent, 40 replied, August |
| Appointments set | ~63 | 34% of replies | **measured** — 41 replies → 14 appointment statuses |
| Recruits | ~8 | 1 per 8 appointments | **training ratio**, not yet verified here |
| Premium | ~$24k | $3k per 8 appointments | **training ratio**, not yet verified here |

District Leader is 3 recruits + $3,000 premium inside 30 days. **The existing queue holds
roughly 2.5 District Leader qualifications** — before River 2 through 5 are opened at all.

Two honest caveats. The only conversion Kenneth has actually measured past the appointment stage
is **14 appointment statuses → 1 logged result**, and the 39 unworked threads are the whole
explanation for that gap; the rows above assume the pipe gets fixed. And RVP at 6 district
leaders is a different, much longer game than anything on this page — it depends on recruits
recruiting, which no framework can schedule.

---

## Related

`docs/primerica-sop.md` · `docs/appointment-setting-playbook.md` · `bin/sop/setter_queue.py` ·
`bin/sop/import_warm_list.py` · `bin/sop/measure.py` · `/primerica`

_The 80-row gate finding is reproducible: segment `warm-list.json` → `linkedin_only[]` on title
and company. Re-run it after every export — a keyword firewall drifts as the graph grows._
