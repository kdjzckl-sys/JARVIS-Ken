---
title: "Two programmes that never existed — and the CV that had been fixed for three days"
agent: hunter
date: 2026-08-31
type: brief
area: career
tags: [career, hunter, opportunity-board, sophomore-cycle, verification]
---

# Hunter — 2026-08-31

**[scan mode + packet mode]** · 7-day gap, four missed passes.

**Counts: 15 roles sourced · 5 packets written (all reviewed, all revised) · queue 5 live ·
nearest deadline 2026-09-17 (17 days) · board 46 → 61 roles · 2 killed · 5 demoted.**

---

## The headline: two programmes on this board do not exist

`citadel-launch.md` and `palantir-path.md` are killed. **Citadel's own page does not contain the
word "Launch." Palantir's student page returns zero DOM matches for "Path"** across all three
programme tabs. Both had sat at `unverified, score: 0` behind a 403 — one of them for **twenty
days.**

**The 403 was not the failure.** Lesson `les-00003` is right that an inconclusive fetch is an
artifact rather than evidence of death, and this pass proved it **four separate times**: Palantir's
Lever 403, Airtable's browser wall, Amex's Akamai 404 and Citadel's 403 **all rendered fine under
a normal user-agent.** Holding was correct.

**The failure was the drop-dead date.** `citadel-launch.md` carried `revisit: 2026-10-01` —
seven weeks. For a *deadline*, seven weeks is fine. For *"does this exist at all,"* it is not,
because that answer never changes and the cost compounds every pass. **A held item's drop-dead
date should scale to the question, not the calendar.**

**And Amex is the same error inverted.** It scored **66 for 23 days** on the word "Sophomore" —
**which is not in the real title.** An aggregator supplied the word and this board scored it.
Real eligibility: *"graduation date between December 2027 and June 2028."* **Class of 2028.**
66 → 30, `revisit: 2027-08-01`.

> ROLE-SPEC says aggregators are leads, never sources. This was subtler than a bad URL: **a
> lead's paraphrase leaked in and became the premise a score was built on.**

---

## What the 7-day gap actually cost — measured

**No deadline moved. No tracked role closed.** DRF re-verified at 9/17 unchanged; Optiver,
Quadrillion, Auctor, Junior, HOF and EV all live and unchanged. **The board got lucky, and that
is the honest word for it, not vindication.**

What it did cost:
- **DRF went 24 days → 17.**
- **Blackstone posted today and Point72's competition closes 10-01** — four more days of runway
  would have existed.
- **The CV was fixed on 2026-08-28 and this board did not know for three days.**
- **Two automated sweeps ran 08-28 and 08-29** — 5,614 postings, 72 not on the board — **and
  nobody looked.** (Reviewed today: low yield, mostly Chicago quant and class-of-2028. Correctly
  low priority, but unread is unread.)

**Root cause is unchanged and is not hunter's to fix:** `JARVIS-Agent-Hunter` fires daily and
exits `0xC0000142`.

---

## The CV gap is closed — and closing it exposed the biggest packet defect on this board

Four variants at `C:\Users\lionelke\Downloads\resume-2026-08\`, built 08-28, **all four pass
`ats_check.py` hard checks.** Open 49 days. Done.

Then reading the actual resume produced this:

> **`grep "Hall Street\|Merck\|Point72\|Li Auto"` across every role file and the queue returned
> ZERO hits.**
>
> He is an **Equity Research Analyst and Portfolio Manager** on Seton Hall's student-managed fund
> and **wrote the thesis behind a 200-share Merck & Co. allocation.** For applications to be a
> student *investment partner*, a *VC investment intern* and an *equity research intern*, that is
> the single most on-point credential he owns — **and no packet had ever used it.** Nor the
> Point72 Li Auto model, nor the Stillman Exchange seat, nor a single real Auctus number.

**Every packet was written from the profile table. The profile table is a summary; the resume is
the document.** All rebuilt.

**One live correction, and it is not keyword-stuffing.** The ATS flags `python` MISSING against
Quadrillion, whose first requirement names it. The repo says **`bin/loops/gates/boutique-filter.py`
IS the evidence gate and `bin/intent/score.py` IS the intent layer — 114 `.py` commits under his
name.** The two systems his packets lead with are written in Python and his resume doesn't say
so. **Flagged for his decision; hunter did not write the claim in.**

---

## The S&T lane finally has something to do

Eleven passes have correctly said S&T is a 2027–28 event and the work until then is warmth and
reps. **That is no longer the whole truth.** Six employers have a live class-of-2029-gated
application today; across ~60 checked, everything else is penultimate-year gated or unposted.

| Employer | Verbatim gate | Closes | Score |
|---|---|---|---|
| **Blackstone** US Future Leaders | *"current sophomores graduating between Fall 2028 – Spring 2029"* | **2026-10-09** | 86 |
| **Point72** case competition | *"first or second year of university"* | **2026-10-01** | 84 |
| **SIG** Discovery ×4 | *"winter of 2028 or the spring of 2029"* | 2026-11-16 | 83 |
| **T. Rowe Price** equity research | *"December 2027 – May/June 2029"*, GPA 3.5 | none | 82 |

**T. Rowe Price is the one to notice: it is the only PAID BUY-SIDE SEAT in the whole wave.**
Everything else is an insight day, a coffee chat or a competition.

**`sales` went from 1 role to 5.** Top score is **Simular GTM Growth Ops (76)** — whose job
description is a line-for-line description of the Auctus intent layer, and which is **remote**,
defeating the courseload objection that caps every other role in the lane.

---

## The reviewer blocked every packet, and the pattern is a drafting defect

Fresh-context reviewers saw only the posting, the verified facts, the draft and the ATS output —
no score, no rationale.

- **DRF: three fabrications.** *"already sits on an investment committee"* (he **pitches to**
  one); an invented *"Newark startup base"*, twice; weekly operator conversations no record
  supports.
- **Quadrillion: seven**, plus a strategic error worth the pass — **the posting says *"Python or
  React"*, React is the first line of his skills, and the draft never used the word once** while
  apologising about Python.
- **Cross-packet:** every packet inflated a collaborative or architectural contribution into sole
  authorship. One editing pass across seven files.

> **The defect, stated as mine:** the fabrications weren't random. **Every one traded a vaguer
> true thing for a sharper false one.** "Pitches to the committee" is less punchy than "sits on
> it." The fix isn't more review — it's writing the quiet true version first.

---

## Referral: the strongest path this board has produced, and it displaces last pass's

**`areas/network/contacts/abe-ejilemele.md` — Quantitative Researcher, Two Sigma.**
**Same employer AND same programme** — Two Sigma published his account of going through New
Seekers Summit, then interning, then joining. `priority: high`, **blocked by nothing**, first
touch already staged **2026-10-20**.

**This displaces `dirk-willer.md` / Citi.** Willer doesn't run Early ID, is `priority: medium`,
and has sat behind `blocked_by: kenneth-confirmation` **for 29 days** — re-checked today per the
prompt, **still not cleared.** On 08-24 he was "the single best ask on the board." He isn't now.

**Handed to extro as ONE ask, named, not drafted.** Extro is 23+ unsent; nothing added to that
pile. A third path (`cheryl-glory.md`, Morgan Stanley, SHU '91) is recorded but **not** handed
over — she's `blocked_by: pirate-speaker-ask`.

> **Method note, second pass running:** the CRM is 147 files, up from 121. **The Two Sigma match
> was already there on 08-24 and that pass missed it**, because it grepped for the finding it was
> chasing rather than re-running the board sweep. A zero is a snapshot. So is a one.

---

## The queue — 5 items, ~92 minutes, not padded

1. **Dorm Room Fund** — 2026-09-17, **17 days**, ~20 min. Blocked on one named investment pick.
2. **Point72 case competition** — 2026-10-01, **31 days**, ~10 min. **Blocked on finding 1–3
   Seton Hall teammates** — the only board item that depends on other people, which is why it
   outranks two nearer-scoring roles.
3. **Blackstone Future Leaders** — 2026-10-09, **39 days**, ~35 min. Pymetrics + digital
   interview must be **finished** by the deadline.
4. **T. Rowe Price** — no deadline, ~15 min. Blocked on a stock pitch; use Merck.
5. **Quadrillion Labs** — no deadline, ~12 min.

**Left out deliberately:** Emergent Ventures (81, blocked on two budget fields only he can fill),
HOF (80, needs SAT scores), Optiver (80, Chicago-only and honestly long odds), SIG (83, but 77
days). **Auctor, Junior, NewForm and Revise Robotics all lose on the same sentence — on-site NYC,
five days, against a full sophomore courseload.** That rule held even where the role was
attractive.

**A correction three passes old:** three of six open roles said `closes: rolling` where the page
says **nothing at all.** "Rolling" promises no cliff; "no date stated" means a cliff may exist and
you can't see it. Corrected on Optiver, Quadrillion, Auctor and Junior.

---

## What needs Kenneth, not another pass

1. **A public repo or portfolio link** — now recorded in **four** role files, and the weakest
   point of the two strongest packets. **Highest-value non-writing task on the board.**
2. **The investment pick** — unblocks DRF permanently. It also blocked Pear, which closed
   unactioned 08-09.
3. **Three pages that need a browser, not a fourth agent retry** — **Nomura opens tomorrow
   (2026-09-01) behind an ALTCHA gate**, Goldman (403 ×3), Morgan Stanley (ECONNRESET ×3).
4. **The Python line in `content.py`** — 60 seconds, verifiable in his own commits.
5. **The scheduler.** Four missed passes. Infrastructure, not hunter.
