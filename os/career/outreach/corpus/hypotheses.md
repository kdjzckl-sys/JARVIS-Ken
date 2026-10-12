# Outreach hypotheses: claims waiting for evidence

Owner: OUTCRY. A claim goes here when it is worth testing and not yet worth believing. Nothing in this file
changes a weight, a template or a route. Promotion means the ledger (`areas/network/learning/outcomes.jsonl`
joined to `paths.jsonl`) clears the bar written on the entry. Kill means it didn't by the check date.

---

## H1: write to the would-be boss, not HR

**Logged:** 2026-10-12, from Kenneth's Instagram saves (`JARVIS/wiki/raw/manual/2026-10-12-instagram-saved-sweep.md`).

**The claim (IG @luke.stne):** cold-email the person who would be your manager, not HR or recruiting. He
says this got him 15 offers. **Evidence grade: none.** It's one creator's self-report, the denominator is
unknown, survivorship is unexamined, and it's a sales funnel for his content.

**What we already know that bears on it:**

| segment | what our own evidence says | source |
|---|---|---|
| megabank (JPM, MS, GS, ...) | The SA seat is filled through campus recruiting. An MD is `INSTITUTIONAL ONLY`, an analyst can answer a question, and nobody can be asked for a referral by a stranger. The would-be boss **can't create the seat**, so the claim doesn't transfer. | `levels.json` (md tier route), `corpus/level-evidence.md` |
| ≤500 employees | The founder or desk head **can** create a seat. This is the segment where the claim is plausible. | `os/career/small-firm-2027/` brief, OUTCRY memory 2026-10-08 |
| channel | Cold email on Kenneth's tape: 4/66 replied, **0 calls**. LinkedIn threads he opened: 89/213 replied. | `os/career/connect/history.json` |

**Scoped hypothesis.** At firms of 500 or fewer employees, a first touch to the person who would manage
Kenneth (desk head, head trader, PM) books more calls per delivered message than a touch to HR or a
recruiting inbox. At megabanks it is **not tested**: the levels.json route stands.

The claim is about the **recipient**, not the channel. Where a LinkedIn path exists to the would-be boss
(rung 0-3 in `os/career/connect/`), use it. Email is the fallback, not the method.

**How to test it:**
- At freeze, tag `recipient_role: hiring-manager | hr-recruiter | other`. **Not wired yet.** `mark_sent.py`
  / `connect.freeze()` don't record it. This is a proposed field: a one-line add to the freeze record, for
  OUTCRY to build when the first small-firm send is near, not before.
- Outcome = **call booked**, not reply.
- Read it only at n ≥ 20 per arm, with Wilson intervals. Below that, `learn` prints counts and nothing else.
- Current n: **0 / 0.**

**Kill condition:** 20 delivered hiring-manager touches at ≤500-employee firms with 0 calls booked (the
rule of three puts the upper bound near 15%, no better than the channel it's meant to beat).
**Kill check:** 2027-01-31. That's the back half of the Summer 2027 small-firm window, so a result there still changes behavior.
