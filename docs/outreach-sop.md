# Outreach SOP — cold contact to a held appointment

**Owner:** Auctus Systems & Ops
**Created:** 2026-09-05
**Applies to:** every cold outbound motion Auctus runs — email, phone, social, referral.
**Runs as:** `/outreach` · **Instrument:** `python bin/sop/measure.py outreach-to-booked-appointment`
**North star:** qualified calls **held** per week. Not booked. Held.

Every rule below either comes from established outbound practice or from something this pipeline actually did. Where a rule exists because something broke, it says so — those are the ones worth re-reading.

---

## 0. Read this first: the constraint is the send verb, not the procedure

Measured 2026-09-05, live stores:

| Stage | Count | Store |
|---|---:|---|
| Sourced (whole book) | **1,064** | `deals.json` |
| Email-reachable | **288** | `channels.email` |
| Drafted, live queue | **18** | `cruise/drafts/` |
| **Gate-authorized, live** | **0** | `bin/outbound/audit.jsonl` |
| **Sent** | **0** | no `.sent.json` receipt exists anywhere |
| Replied | 2 | `log.csv` |
| Appointment booked | 4 | `log.csv` |
| **Held** | **unmeasured** | no store existed until this SOP created one |

`log.csv` carries **331 `drafted` events and exactly 1 `call` event**. The send gate's audit log holds **5 lines, all self-tests from 2026-08-23**, and has never authorized a real batch. `areas/auctus/state.md` has said *"Pipeline frozen until Kenneth approves batch send"* since **2026-06-24**; the Chairman repeated it on 2026-09-03.

**So the process does not need documenting. It needs a send.** An SOP that carefully specified how to research, route, and draft would specify the three things that already work 331 times over, and would change nothing. This document is written backwards from the break.

---

## 1. What the instrument is, and why it is not a third learning layer

`docs/learning-layers-audit.md` §3.4 says plainly: **don't build a third learning layer.** It is right. The two that exist are correct and both starved on outcome density — `deals.json` holds 1,064 deals and one contested win. A learner keyed to booked-appointment outcomes would have four labels, ever.

So `bin/sop/measure.py` never reads an outcome label. It is the transplant of §3.2, which that audit calls *"the most reusable artifact"*:

> *Nightly, assert that what the human sees matches what the model scores. Fail the run — do not log.*

Generalized from a scoring path to a procedure: **assert that every step this SOP claims to run actually emitted evidence, and fail loudly when it did not.** Its unit of observation is a step-execution, of which the repo holds thousands. It is fully powered from day one.

It reports four verdicts:

| Verdict | Meaning |
|---|---|
| **BLOCKED** | a precondition is false. Every zero below it is explained by it, and conversion rates under a blocked gate are not rates. |
| **BREAK** | a stage at zero with supply upstream. The procedure is cut here; steps past the cut have never run. |
| **STALL** | a stage whose count has not moved in 7+ days while upstream grew. |
| **CONSTRAINT** | the largest drop between consecutive stages. Work this before anything downstream. |

**It raises.** Exit 1 on BLOCKED or BREAK, so a loop that cannot send cannot report success. A view nobody queries is the same as no check at all — that is exactly how `lead_signals` stayed empty through 168 successful nightly runs.

**Done means:** `python bin/sop/measure.py outreach-to-booked-appointment` exits 0.

---

## 2. What this document is, in the taxonomy

Strictly, a procedure that is end-to-end, mixes automated and manual steps, and carries one judgment gate is a **runbook**, not an SOP. SOPs govern zero-variance repetition; playbooks offer a menu requiring judgment ([cutover.com](https://cutover.com/blog/differences-runbooks-playbooks-sops)). The useful line: *"SOPs create consistency; playbooks create coherence."*

Calling it an SOP is fine. Writing it like a checklist is not — a checklist assumes the steps already run, and here they do not.

**The one field the mainstream SOP template lacks is exit criteria.** Quality-systems writing has purpose, scope, roles, steps, references, approvals — and no named field for "how you know the step finished." ISO 9001 comes closest with "criteria and records." This repo already solved it: **`Done means:`**, from `docs/production-stack-checklist.md`, where *a checked box needs the "Done means" to be literally true, verified, not "I wrote the code."* Every stage below carries one.

---

## 3. The five preconditions, and the one that is the whole blocker

The gate is fail-closed: when a check cannot be *proven* to pass, the batch is denied. These are not steps. They are one-time unblocks, and until they clear, every downstream number is a zero that means nothing.

| # | Precondition | State (2026-09-05) | Unblock |
|---|---|---|---|
| 1 | `physical_address` in `gate.config.json` | **null — denies every batch** | Set a PO box or registered-agent address. CAN-SPAM, 15 U.S.C. 7704. Not the dorm address. |
| 2 | `AUCTUS_GMAIL_APP_PASSWORD` | **unset** | 2FA on → App passwords → `setx`. |
| 3 | 69 of 245 addresses are inferred patterns | **28% of the store** | Enrich to confirmed mailboxes or drop them. |
| 4 | Ultron audits the send surface | **not done** | `/audit bin/outbound` — required by CLAUDE.md §6. |
| 5 | `AUCTUS_ALLOW_SEND=1` | **unset** | Last, after 1–4. |

**#2 is the highest-leverage single action in the stack.** The same Gmail app password unlocks SMTP send *and* IMAP reply capture on the same mailbox — and reply capture is currently impossible by a different route: the Gmail connector reads `astanwa@gmail.com` while the sending identity is `kenneth.lionel73@gmail.com`. **Replies to Auctus outreach land in a mailbox nothing in the stack can read.**

**The booking surface is also down.** Calendly's API returns `401 Unauthenticated`; 0 of 7 calendar accounts are authorized. Until one works, the CTA cannot be a scheduling link — it must be a direct time proposal, answered by reply.

**Done means:** `measure.py` shows every precondition PASS.

---

## 4. The procedure

One actor per step. Every step emits an artifact — a step with no observable output cannot be verified, retried, or resumed, and is the specific defect that kills agent-run procedures.

| # | Step | Owner | Done means |
|---|---|---|---|
| 1 | Source and verify to the five-field gate | `bmw` | Lead in `deals.json` with a named decision-maker and a direct phone. |
| 2 | Complete the cold channel (email / social / referral) | `bosch` | A `verified` address in the enrich sidecar. Pattern-matched never routes. |
| 3 | Route by cleared channel | `dyno` | A routing record per lead. A failed check drops one channel, not the lead. |
| 4 | Draft the sequence, 4–7 touches over 3–4 weeks | `cruise` / `apex` | A draft file carrying the dated entry signal, an opt-out line, and the postal address. |
| 5 | **Authorize** a capped batch | `send_gate.py` | An `ALLOW` row with `live:true` in `audit.jsonl`. |
| 6 | **Transmit** what the gate allowed | `send_gmail.py` | A `.sent.json` receipt. |
| 7 | Capture the reply | IMAP poll → `lambo` | An `inbound_reply` row against the lead. |
| 8 | Book, and propose a time by reply | `lambo` | `to_stage=meeting` in `log.csv`. |
| 9 | **Choose the presentation** | **Kenneth** | A row in `presentations.jsonl`. |
| 10 | Hold the call, log the outcome | Kenneth | `outcome=held` in `appointments.jsonl`. |

Steps 5 and 6 are deliberately separate. The gate decides and does not transmit; the adapter transmits and decides nothing. It accepts only a `*.authorized.json` the gate wrote, refuses an authorization older than 30 minutes, and re-checks the killswitch before every single message.

---

## 5. Kenneth's single decision, and why it is only one

Gate by consequence. *"If you gate everything, the human stops being a safeguard and becomes a rubber stamp"* — the always-gate list is production deploys, money movement, and external communications ([explainx.ai](https://explainx.ai/blog/human-in-the-loop-ai-when-to-let-agent-run-2026)).

External communication is on that list, so it is gated — but **structurally, at the send verb, not per message.** The Gmail and Outlook send verbs are denied project-wide in `.claude/settings.json`; `send_gate.py` is the only path through, and it re-verifies suppression, provenance, CAN-SPAM compliance and the daily cap on every message. Kenneth authorizes the *policy* once (preconditions 1–5); the gate enforces it 25 times a day without him.

That leaves exactly one judgment call: **which presentation fits.** It arrives as a card, not a research task:

```bash
python bin/sop/fit.py --stage meeting
```

Class C, deterministic, no model. It returns the top 3 with the matched evidence, the opening question, the proof stance, and one line on what would change the ranking. Kenneth confirms or overrides; `--choose <id>` records it.

**A model is deliberately not used here.** Asked to "pick the best pitch," one produces an equally fluent ranking from an empty record as from a rich one, and nothing afterwards distinguishes them. `fit.py` prints the substrings it matched and says **LOW CONFIDENCE** when there are fewer than two, and **NO FIT COMPUTABLE** when there are none. Both are findings about the record, not tool failures.

**Overrides are the only unstarved learning signal this SOP produces.** A pattern of them means the triggers in `presentations.json` are wrong. That is a step-level label, available immediately, and it needs no won deal.

**Done means:** every deal at `meeting` has a row in `presentations.jsonl`.

---

## 6. The presentation library

Four presentations, one per symptom the site already publishes; three engagement modes; one entry offer. Nothing here is invented — every line is lifted from the live copy at auctussystemsops.com and stored in `bin/sop/presentations.json` with its source recorded.

| Presentation | Symptom | Lead mode | Fires on |
|---|---|---|---|
| **Response time** | *Leads cool faster than they can be called back.* | Build | leasing, inbound, showings, screening, 24/7 |
| **Compliance overhead** | *The work that fills the day isn't the work that grows the firm.* | Advisory | title, settlement, FinCEN, GLBA, licensure, c.19 |
| **Single view** | *Data exists in seven systems that don't talk.* | Build | multi-office, expansion, CRM, integration |
| **Founder bottleneck** | *Every important workflow runs through the founder's calendar.* | Managed | owner-led, solo, principal, small team |

Entry offer for all four: **the Diagnostic — one week, $2,500 fixed, credited to the build.** The number is on the public page; do not re-quote it upward on a call.

**The proof rule.** A presentation may cite only a proof block marked `available`. Every cell currently resolves to **the mechanism demo** — walking the live pipeline, the verification gate, and what the gate throws away. That is not a weakness to hide; the site already leads with it: *"No client list yet. So here's the machine."*

The one case study that could exist is **blocked on purpose.** `deals.json` records Stanton Company REALTORS as `stage: lost` while carrying `acv: 3000` and `next_action: "Onboard"`; the log shows `won` on 2026-08-24, flipped three times by the board write-rename bug, and finally flipped to `lost` on 2026-09-01. **Until Kenneth resolves that record, it is not citable.** An unresolved win is a fabrication risk, not a proof point — and this pipeline has produced fabricated figures before (`project_reels_learning_layer`).

**Weighting note.** `fit.py` scores the researched entry signal at 3× the contact's job title. Scored together, "founder / CEO / president" matches every owner-operated lead in the book and every small firm ranks as a founder-bottleneck pitch — a tautology wearing a score.

### 6.1 The naming gate — an offer can be blocked even when the symptom is real

A presentation carries `external_use.blocked` when the *symptom* is safe to discuss but the *product behind it* is not safe to name. `fit.py` prints `!! NAME BLOCKED` on the card and says what to sell instead.

**One is blocked today: Keel**, behind the founder-bottleneck presentation. `projects/keel.md:56` — *"'Keel' is a recommendation, not a decision. Trademark and domain are **unverified** — clear both before any external use."* `:48` — *"Research complete, nothing built… no code written and no operator contacted."* Paid installs are **Phase 3 of 4** at $1,750–2,500/mo, and Phase 0 is unticked.

On 2026-09-02 the Chairman escalated *"EFK Group meeting TODAY 1pm… be prepped on Keel pitch"* — which is how an unbuilt product with an unverified name reached the only live opportunity in the business. **That is the exposure to close before the send gate, not after it.** The founder-bottleneck conversation is real and can be had honestly; what follows it is the $2,500 Diagnostic, scoped after.

Two related decisions are open and unrouted in `inbox.md`, and both are Kenneth's:

- **TownDesk Angle 2** (`inbox.md:132`) — cannot ship as *"we built the list"*; the sweep is 22 of 267 towns (8.2%). Option A is the honest Angle 1 (*"22 of 267"*), writing-ready now and arguably the stronger hook; option B is 15–25h to finish the sweep.
- **Permit Sweep** (`inbox.md:69`) — paste-ready with **no prerequisites**, parked since 2026-08-11.

---

## 7. What to expect, in numbers

Ranges, not point estimates. Most published outbound benchmarks are vendor blogs with no stated sample; the one methodized dataset below is labelled.

**Email.** Reply 2–3%; positive reply 0.5–2%; **meetings booked per email sent 0.8–1.5%** at good, over a 4–7 touch sequence ([leadhaste.com](https://leadhaste.com/blog/cold-email-meeting-booked-rate-benchmarks-2026)). Top of the band is roughly **one booked meeting per 100 verified contacts.** Track positive reply separately — total reply over-forecasts pipeline by ~7×.

Applied here: **288 email-reachable contacts** at a 25/day cap over a 5-touch sequence is ~1,440 sends, about **58 working days**, for roughly **3 booked and ~2 held.**

**Phone.** On verified direct-dial lines, **25–35 dials per booked meeting** (top performers 12–18). On a raw list including bad numbers, 370 ([belkins.io](https://belkins.io/blog/cold-calling-benchmarks) — 175,000+ dials, full-year 2025, methodized). **State which denominator you are using; do not average them.**

Applied here: **641 dialable leads ÷ ~30 = roughly 21 booked meetings.**

**The phone lane is worth ~7× the email lane on current supply, and it needs zero unblocks.** One call has ever been logged.

**The price of the compass target.** 10 held calls/week ⇒ ~300–350 dials/week ⇒ **50–70 dials/day, five days a week** — about 1.5–2.5 hours of dialing daily at the measured call lengths (3.7 min for a booking call, 0.3 min for a no-answer). That is what the target costs. It is reachable; it is not reachable by accident, and not by email alone.

**Timing, from the methodized set:** best hour **6 PM** (1.47% positive), then 3–4 PM; 9–11 AM is high volume and low conversion. Best day Wednesday, worst Friday. And **Q3 is the worst quarter of the year** — 3.0% vs 6.8% in H1. The September ramp target lands in the seasonal trough; read a miss against that, not as a lane failure.

**Deliverability floor** ([Google, std](https://support.google.com/a/answer/81126)): spam rate **below 0.30%, target below 0.10%**. Consumer Gmail needs no DNS work and no warmup — SPF/DKIM/DMARC are Google's. The tradeoff is that there is no throwaway domain absorbing reputation risk: a complaint pattern lands on the account that is the recovery email for everything else. **That is what the 25/day cap defends** — not a quota (Gmail's own is ~500/day) but a behavioural signature.

---

## 8. Report held, not booked

*"'Qualified' means the AE accepted the meeting AND the prospect showed up. Booked meetings that no-show don't count"* ([marketbetter.ai](https://marketbetter.ai/blog/sdr-metrics-kpis-benchmarks-2026/)). SDR-booked outbound holds at **55–65%**; inbound demo requests hold at 75–85% ([ziellab.com](https://ziellab.com/post/sales-meeting-no-show-rate-b2b-revops-guide)).

Reporting bookings inflates the funnel by ~40% and is the single most common way an outbound process reports a number that is not real. `appointments.jsonl` exists for this reason and had no predecessor — **the terminal state of this process has never been measured.**

Qualification gate: **BANT**, not MEDDIC. At a $2,500 entry price with one decision-maker, MEDDIC is over-engineering.

---

## 9. Failure modes seen in the wild

| Failure | Looks like | Fix |
|---|---|---|
| **The procedure isn't where the work happens** | A well-written doc in `docs/` that nothing executes | This file has a twin at `.claude/commands/outreach.md`. The doc is doctrine; the command is the run. Neither alone works. §2 |
| **Drafts substitute for sends** | 331 `drafted` events, 0 sends, every surface green | The instrument BREAKs on `gate_authorized`. §1 |
| **Two stores agree on a wrong value** | Log says `lost`, store says `lost`, record carries `acv: 3000` and `next_action: "Onboard"` | `stores_agree` catches divergence; `no_contradiction` catches agreement on nonsense. Both needed. §6 |
| **A starved learner returns green** | Clean output, plausible numbers, no data underneath | Instrument arrival, not just math. `docs/learning-layers-audit.md` |
| **Guessed addresses burn the domain** | 28% inferred patterns, ~28% bounce, 3% is the at-risk threshold | Gate denies on provenance. §3 |
| **Booked reported as held** | Funnel overstated ~40% | `appointments.jsonl`. §8 |
| **A pitch cites a win that isn't settled** | A case study built on a contested record | Proof blocks carry `available: false` with the reason. §6 |
| **Job title mistaken for signal** | Every small firm ranks founder-bottleneck | Signal weighted 3× identity in `fit.py`. §6 |
| **Ambiguous verbs** | An agent interprets rather than stops, and variance goes silent | One actor per step, one artifact per step. §4 |

---

## 10. Pre-flight checklist

- [ ] `measure.py` exits 0 — every precondition PASS, no BREAK
- [ ] `physical_address` is a real PO box or registered agent, not a dorm
- [ ] Gmail app password set; SMTP send **and** IMAP reply capture both proven on `kenneth.lionel73@`
- [ ] All pattern-matched addresses enriched to `verified` or dropped
- [ ] Ultron has audited `bin/outbound` and signed off
- [ ] `suppression.txt` exists and is writable
- [ ] Stanton's record resolved — won or lost, with `acv` and `next_action` consistent either way
- [ ] A working booking surface, or the CTA proposes a specific time by reply
- [ ] Daily cap is 25 and the killswitch path is known: `touch bin/outbound/KILLSWITCH`
- [ ] Every draft body carries an opt-out line and the postal address
- [ ] `appointments.jsonl` is being written after every call — held, no-show, or rescheduled
- [ ] The weekly number reported is **held**, never booked

---

## Related

`.claude/commands/outreach.md` · `bin/outbound/README.md` · `bin/sop/measure.py` · `bin/sop/fit.py` · `bin/sop/presentations.json` · `docs/learning-layers-audit.md` · `docs/intent-layer.md` · `docs/production-stack-checklist.md` · `areas/auctus/state.md`

_Pipeline figures measured from the live stores on 2026-09-05 and reproducible with `measure.py`. Presentation copy lifted verbatim from auctussystemsops.com the same day. Outbound benchmarks are vendor-published unless labelled `std` (Google sender requirements) or methodized (Belkins, 175k dials) — treat the ranges as real and the point estimates as not._
