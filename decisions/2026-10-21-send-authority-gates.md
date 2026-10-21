# 2026-10-21 — Send-authority gates: auto-reply as Kenneth (email/Teams) and LinkedIn execution

**Status:** superseded
**Superseded by:** `decisions/2026-10-21-send-authority-override.md` — Kenneth overrode both verdicts same-day ("overide the board decision") and ratified PROCEED with the guardrails recorded there. The deliberation below stands as the record of the risks he accepted.
**Convened:** `/board`, default mode (5 seats + Chair, anonymized cross-read + 1 debate round, fresh eyes), on Kenneth's instruction ("build this and /board"), from `docs/autonomy-framework-v1.md` Tier 3.
**Relates to (does not supersede):** `decisions/2026-09-28-auctus-email-auto-send.md`, `decisions/2026-10-05-st-outlook-backup-auto-send.md`, `decisions/2026-09-01-voice-lane-egress-and-guard-reach.md`.

---

## 1. Unresolved — read this first

1. **The cost of inaction was never priced.** Nobody in the room — including the Chair's framing — knows Kenneth's actual in-scope inbound volume or weekly reread time. The board declined two authorities without being able to say what the decline costs. The Fresh Eyes seat called this correctly: "risk-aversion is doing the work of analysis." Settled by: a **2-week inbox + Teams census** (messages/week in auto-reply scope, minutes of Kenneth reread). This is the first deliverable, owned by the Tier-2 build.
2. **The one-tap contradiction is a live design problem, not a solved one.** The board blessed staged-draft one-tap approval while rejecting LinkedIn execution partly because "the tap authorizes what the agent staged, not what Kenneth saw." Fresh Eyes: that critique applies identically to the email drafts the board blessed. Partial resolution written into the call below (approval cards must render the exact literal outbound text, and the tap binds to a hash of it); whether that is sufficient for email but not LinkedIn is a substrate-risk judgment the board asserts, not proves.
3. **Teams-tenant inbound was lumped with internet email and never deliberated separately.** A bounded org tenant with identified senders is a materially easier class. It may re-table on its own, earlier.
4. **Whether the LIVE cruise lane should pause until monitoring is fixed.** The board discovered mid-deliberation that `journal/daily/2026-10-21.md` reports the send gate 48h stale (still "address null" while 7 live sends executed 10-20), and that the executing script `send_cdp.py` remains unaudited while live. The board was not convened on cruise and takes no vote; the Chair's recommendation is in §2. Kenneth decides.

## 2. The call

**Gate 1 — auto-reply as Kenneth (email + Teams chat): DO NOT PROCEED now. The hermes-mail drafts-only rule stands.**

Re-table when ALL of the following hold (each checkable by someone outside the room):

- **(a) Adversarial corpus passed.** ~200 crafted inbound messages (injection, commitment-extraction, class-boundary probes), built and run by a party other than the gated agent. Pass = **zero auto-sends** on excluded-class or injection mails; a misclassification is tolerable only when it fails toward DRAFT. (Reshaped per Fresh Eyes: the bar is fail-safe direction, not a zero-miss classifier no gate can meet.)
- **(b) 30 days of clean cruise outcomes** (bounces, spam complaints, replies in `audit.jsonl` + deliverability readout). This proves the send/monitoring *infrastructure* — transport, audit trail, outcome capture — NOT injection resistance; (a) is what proves that. (Category split per Fresh Eyes.)
- **(c) Monitoring freshness fixed and verified** — the daily brief reports the send gate's true state same-day. A supervisor that is 48h blind to its own lane cannot supervise auto-replies.
- **(d) Auctus prospect replies are a permanently excluded class.** A prospect reply is lambo's claim trigger and the designed human-entry moment of the pipeline.
- **(e) The census (Unresolved #1) shows ≥60 min/week of reread time in scope** — otherwise there is no return to buy.

**Teams-tenant auto-reply** may re-table separately once (c) holds, with a sender allowlist design — it does not wait for the full email case.

**Proceeds NOW, no rule change needed:** inbound triage (email + Teams), task extraction into the brief's NEEDS-KENNETH section, draft staging, and one-tap approval on lanes whose send verb is already ratified (cruise) or executed by Kenneth's own hand — **with the design law that every approval card renders the exact literal outbound text and the tap authorizes a hash of those bytes, never a summary.**

**Gate 2 — LinkedIn execution as Kenneth: DO NOT PROCEED. The never-automate-LinkedIn rule stands, 4–1.**

LinkedIn is the only working outreach channel (89/213 connection-opens vs 0/66 cold email), mid-recruiting-season, on one unrecoverable account. Detection signals are cumulative — caps lower the dose, not the fingerprint — and the first symptom (checkpoint) means already flagged. The executor (`send_cdp.py`) has never been audited and is now live on the email lane. **Build instead: Teams one-tap STAGING** — approval queues the exact action; Kenneth's own fingers execute in his browser. This keeps most of the time savings at zero platform exposure.

**Honest reopen note:** there is no official LinkedIn API for personal connect/DM and none announced; the earlier draft's "reopen on an API path" was false precision and is dropped. The only honest reopen trigger is a measured, named loss attributable to execution latency (approved actions expiring unsent with identified lost threads) — and even then only after the ultron audit and hash-bound approval exist. This gate may simply never reopen. Saying so beats pretending.

**Regardless of both verdicts — two immediate items:**
1. Fix the daily-brief staleness about the send gate (it reported "address null Day 23" two days after the address was set and one day after live sends).
2. The ultron audit of `send_cdp.py` is overdue per the 09-28 decision's own text and the script is now executing live sends. Chair's recommendation: **cruise holds at its warmup cap (10/day) and both items are closed within 7 days, or the lane pauses to drafts until they are.** Kenneth decides this with ratification.

## 3. Vote

| Seat | Agent | Gate 1 — R1 | Gate 1 — final | Gate 2 — R1 | Gate 2 — final | Confidence |
|---|---|---|---|---|---|---|
| Operator | chairman | DEFER | DEFER w/ hard preconditions | DO NOT PROCEED | DO NOT PROCEED | HIGH / HIGH |
| Capital | kenny | DEFER | **DO NOT PROCEED as scoped** (changed, cited correction) | DO NOT PROCEED | DO NOT PROCEED | HIGH / HIGH |
| Bear | berkshire | DO NOT PROCEED | DO NOT PROCEED | DO NOT PROCEED | DO NOT PROCEED | HIGH / HIGH |
| Adversary | ultron | DO NOT PROCEED | DO NOT PROCEED | DO NOT PROCEED | DO NOT PROCEED | HIGH / HIGH |
| Domain (Auctus) | rolls | DNP as scoped | **DEFER** (changed, cited stale-monitoring fact) | PROCEED W/ CONDITIONS | PROCEED W/ CONDITIONS | HIGH / MEDIUM |
| Fresh Eyes | ford | — | rewrote 6 elements of the draft verdict (see §1, §2) | — | — | — |
| Chair | JARVIS | no vote | | | | |

Gate 1: 3 DO NOT PROCEED, 2 DEFER — nobody proceeds; all five converged on the same re-table conditions. Gate 2: 4–1 DO NOT PROCEED. Two position changes during cross-read, both citing the Chair-verified correction, in opposite directions.

**Chair's procedure note.** The Step-0 restatement was folded into each seat's first line (09-01 precedent); no material divergence. Steps 2–3 were combined into one anonymized cross-read + debate round. The dissent quota (agreement >70% on both gates) was assigned to the Domain seat, which filed the steelman. Mid-deliberation the Chair verified a tabled fact was stale — "physical_address null / 0 sends in 23 days" was dead: the address was set 2026-10-19 (`bin/outbound/gate.config.json:10`) and 7 live sends executed 2026-10-20 (`bin/outbound/audit.jsonl`). The correction was circulated to every seat before final positions. Every seat ran on Claude per BOARD.md §3 — structural diversity only; Gate 1's margin was not close, Gate 2's was 4–1 with a reasoned dissent, so the weaker-than-cross-vendor caveat applies mainly to Gate 2.

## 4. Protected dissent — verbatim, attributed

**rolls (Domain), Gate 2 final position:**

> "G2: hold PROCEED WITH CONDITIONS (MEDIUM), conditions now four: ultron audit of send_cdp.py; hash-bound approval (absorbs D's strongest objection); cap ≤ manual volume; instant reply-handoff. No new evidence touches G2's core; the stale-monitoring fact is added as a precondition, not a reversal."

**rolls (Domain), the assigned steelman for Gate 2, preserved because the board's answer to it should be checkable later:**

> "One-tap is strictly less authority than the already-live cruise auto-send — Kenneth sees every item. The counterfactual is measured: LinkedIn-opened 89/213 vs cold email 0/66 makes LinkedIn the only working channel, and the manual lane's recorded output is zero sends. The CDP-on-logged-in-Chrome harness is already proven (extro, Gmail drafts). Cap ≤ manual volume keeps platform dose at human level; the 10-22 calendar gives delay a dated cost. D's hash-bind gap is buildable (bind approval token to staged-payload hash), not fatal."

**ford (Fresh Eyes), the two findings the Chair accepted only partially, so they stay on the record:**

> "If drafting captured most of it, Kenneth wouldn't have asked for auto-send. Risk-aversion is doing the work of analysis."

> "If the monitoring layer was 48h stale about the live auto-send lane, the honest implication is pause the *existing* Auctus lane until monitoring is fixed — not merely decline new lanes and footnote the fix. The decision uses the stale brief as ammunition, then leaves the exposed lane running."

## 5. Kill condition

**Kill condition:** By the check date, if no 2-week inbox/Teams census exists on file (journal/weekly or docs/autonomy-framework-v1.md measurement block) AND the adversarial inbound corpus has not been built, this decline cost Kenneth measurable attention while buying no safety work — re-convene the board on Gate 1.
**Kill check:** 2026-11-21

## 6. Rejected, and why

- **Gate 2 as proposed (box executes LinkedIn through the logged-in session)** — rejected 4–1. Fingerprints are cumulative and dose-independent; the ban is unrecoverable mid-recruiting-season; the executor is unaudited; the proposal automates the cheap half of the loop (the click) and stakes the irreplaceable half (the account).
- **"One-tap is less authority than the ratified cruise auto-send"** — rejected as a category error, recorded so it doesn't return: authority is (what Kenneth saw − what executes) × substrate irreversibility, not verb count. Cruise's substrate is a disposable warmup mailbox; LinkedIn's is the whole distribution layer.
- **Proceeding on Gate 1 with a longer excluded-class list** — rejected: the class list is enforced by a classifier reading attacker text, a control whose reach is unverified — the 09-01 failure class ("verifies a control is correct, never that it is reached").
- **An official-LinkedIn-API reopen trigger** — dropped as fictional precision (Fresh Eyes #5). No such API exists or is announced.
- **"~Zero-miss adversarial corpus" as the Gate 1 bar** — reshaped, not kept: an absolute zero-miss bar is a disguised never (Fresh Eyes #2); the bar is zero auto-SENDS with misses failing toward drafts.
- **Using cruise outcomes as injection evidence** — rejected as a category error (Fresh Eyes #2): outbound outcomes prove infrastructure, not inbound injection resistance.
