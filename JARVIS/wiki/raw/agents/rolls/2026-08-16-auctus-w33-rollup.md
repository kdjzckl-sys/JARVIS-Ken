---
agent: rolls
type: weekly-rollup
domain: auctus
date: 2026-08-16
week: 2026-W33
window: 2026-08-09 → 2026-08-16
prior_rollup: 2026-08-08-auctus-w32-rollup.md
fleet: [mercedes, bmw, aston, lambo]
pipeline: 860 tracked / 700 sourced / 159 contacted / 1 proposal / 0 won
close_rate: n=0 (0 closes, 0 calls logged, 0 replies — 9th consecutive week)
steer_entries_added: 1
bmw_dispatched: true
---

# Auctus weekly rollup — 2026-W33

## The one thing

**Every machine constraint I have flagged since June is now cleared, and the number is still zero.**

Run the list. W24: supply. Fixed — 700 sourced. W25–W28: activation, nothing sends. Cleared —
223 leads moved into contacted. W31: prioritization, the fleet's best leads buried at rank 109.
**Fixed this week** — Wardell Realty and Orange Key, sourced 08-12, sit at ranks 8 and 9 in
`cold-call-queue.csv`; McCann is at rank 6. W31–W32: lambo dark 26 days, board 29 days stale.
**Fixed this week** — daily sweeps 08-12 and 08-15, board regenerated 08-15 from live
`deals.json`, four call sheets shipped since 08-10. W32: data honesty — the "we built the list"
claim was false at 8.2% coverage. **Fixed this week**, by the fleet, unprompted, three separate
times.

And: **0 closes, 0 calls logged, 0 replies, 0 sends. The entire lambo activity log for this week
is 8 rows, every one of them the word `drafted`, and the last one is dated 08-11.**

For nine weeks I have written some version of "the constraint has moved one notch downstream."
I am not writing it again, because it has run out of notches. There is no longer a system defect
between the fleet's output and a dialed phone. Supply is there, the ranking is correct, the board
is current, the copy is posting-ready with no prerequisites, and the research has policed its own
accuracy. **The remaining input is Kenneth's hands.** That is not a criticism of the fleet's week
— it was the fleet's best week — it is the honest name of what is binding, and naming it wrong
for a tenth week would be the more expensive mistake.

---

## Fleet status

| Worker | Newest output | Status | Verdict |
|---|---|---|---|
| **mercedes** | `2026-08-10-nj-cco-town-verification.md` | **Fresh** (6d) | Strongest judgment call of the week — killed its own headline gap |
| **bmw** | `2026-08-11-nj-brokerage-permit-sweep.md` (rebuilt 08-12) | **Fresh** (4d) | 24 shipped / 25 requested, no padding; self-corrected a bad run inside 24h |
| **aston** | `2026-08-14-construction-mobilization-handoff.md` | **Fresh** (2d) | Prolific and honest; one process gap (eval-gate timed out, brief shipped ungated) |
| **lambo** | board + state 2026-08-15, call sheet 2026-08-15 | **Fresh** (1d) | Recovered from a 26-day blackout; the reporting layer is trustworthy again |

**No worker is stale this week. That has not been true since the fleet's inception.**

### mercedes — fresh, and it did the hard thing

The 08-10 CCO verification pass came back and **contradicted the campaign it was sent to support.**
County counts hold and were promoted from estimate to confirmed against official sources — Bergen
70, Morris 39, Essex 22, 267 total, statewide smoke/CO baseline confirmed at N.J.A.C. 5:70-2.3.
But the per-town CCO-vs-smoke-only split came back at **22 of 267 towns, 8.2%** (hard count 15 =
5.6%), with **Morris at 0 of 39 and Monmouth at 0 of 53**. It found a third category nobody had
modelled — FIRE-CCO (Cranford, Franklin Twp). It then stated plainly that Aston's 08-07 post claim
"We built the list" was **false as of that day**, and that the persona named Livingston (confirmed
smoke-only) and Morristown (a county at zero coverage).

Then it did the thing that actually matters: **it demoted its own recommended wedge.** Gap 1
TownDesk — the thing the fleet had built around for three weeks — was displaced by **Gap 3, Permit
Sweep**, on the grounds that Gap 3 is the only in-envelope gap that ships inside 60 days *without*
the 267-row dataset and sells in smoke-only towns too. Remaining cost to finish the dataset: 15–25
hours. It also logged that eCode360 returns HTTP 403 to automated fetch while municipal `.gov`
pages fetch clean.

This is a research agent telling its own operator that the campaign is standing on a number that
does not exist. Nine weeks of briefs and this is the most valuable one, and it produced no new
leads and no new copy.

### bmw — fresh, no padding, and it graded its own prior run as failed

The 08-11 run shipped 14 leads and self-reported **0 of 14 dated buying signals** — it had
substituted three structural firmographic traits for evidence of in-market timing. BMW called that
out itself and **rebuilt the run the next day.** The 08-12 version: ~150 additional firms screened
on top of the prior ~112, **24 shipped against 25 requested, explicitly not padded**, 10 net-new
plus 14 carry-forwards all re-fetched and re-scored. Gate outcomes: 24/24 named human DM, 24/24
dialable with honest confidence (5 verified direct dials, 19 main lines, **zero guessed or
fabricated**), 24/24 NJ-HQ inside the eight counties, 24/24 non-franchise, 0 internal duplicates
against an 861-name dedupe corpus. **15 of 24 now carry a dated, primary-sourced trigger** — up
from 0 of 14.

It also surfaced the single best cold-open asset the fleet has ever produced, and it is not a lead:
**NJ P.L. 2025 c.19**, approved 2025-02-03, forces every municipal resale-CO / smoke-cert inspection
in the state onto licensed fire inspectors by **2027-02-03**, with DCA implementing guidance
published **2026-01-28**. That is statewide, dated, primary-sourced, and it lands on the exact
inspection that gates every closing in the footprint. No Mercedes brief has analyzed it. See the
steer below — this is the one thing I changed.

Top of the batch: **Wardell Realty** (Norwood, Bergen, 22 agents, founded 1938) — farms Cresskill,
which on 2025-03-05 rewrote its resale-certificate fee into a lead-time-tiered schedule that
**literally prices lateness**; Joseph Pinto's direct dial *and* real email both published, the only
row verified on both. **Orange Key Realty** (Middlesex, 29 agents) publishes a **137-municipality
farm list**, the longest BMW has ever recorded, five of which amended permit or inspection code
inside 2026.

It closed the Hearth Realty open loop and reversed its own prior diagnosis: not bot-defence —
Cloudflare 1014 "CNAME Cross-User Banned", a deauthorised cross-account CNAME to Luxury Presence,
down for everyone. Preakness Realty throws the identical error, so it is a vendor-side outage.
Standing method correction: **treat a 1014 as inconclusive, not dead, and date the break with
Wayback CDX.** Agent count unverifiable, so Hearth was **not shipped** — correct call.

**BMW's live blocker:** NJ REC/DOBI is Imperva-banned again — 185 of 5,151 on the bulk pull, and a
paced detail run got exactly one company through before the block stuck. Two new facts worth
keeping: multi-word name prefixes return NO MATCH where a single token matches, so **query one
token**; and the block is IP-scoped and persistent within a session. **Consequence:** every BoR
title in the batch except Kurgan-Bergen's is single-source off the firm's own website.

### aston — fresh, prolific, and it killed its own false claim

Four outputs in the window (08-11 CCO town-by-town, 08-11 reel batch, 08-14 construction
mobilization, plus the 08-09 email-routing gap at the edge). The 08-11 brief **reframed per
Mercedes §1f Option 3 and explicitly killed "We built the list."** That is the second consecutive
week Aston has honored a Mercedes VERIFY flag without being told to — the chain policing itself
with no human in the loop, and it is now a pattern rather than an incident.

The 08-14 brief did something worth flagging in both directions. It first opened a **new vertical**
— construction GC mobilization/handoff — that no Mercedes scan and no BMW sourcing run supports.
Then it **rewrote itself back onto Mercedes Gap 3 Permit Sweep**, NJ broker-of-record primary with
the GC as alternate, every anchor sourced to `mercedes 2026-08-10`, and **the 8.2% coverage
disclosed inside the copy itself**. Lead angle: Wayne's 15-business-day resale-CCO clock that does
not start until every open permit closes. Offer priced to Mercedes's band, $800–1,500/mo.

**One process gap:** the 08-14 eval-gate **timed out as a subprocess**. The brief self-scored ~87
against the 82 bar and shipped ungated. Self-scoring is not the gate. Not a content problem this
time — the copy is good and correctly sourced — but the gate exists so that judgment isn't the
author's, and it should not silently fail open.

### lambo — fresh, and the reporting layer is honest again

The W31/W32 blackout is over. Daily sweeps ran 08-12 and 08-15; `board.md` was regenerated 08-15
by `bin/lambo-board.py` from live `deals.json`; call sheets shipped 08-10, 08-11, 08-12, 08-15.
The board no longer disagrees with the data — the 88-vs-157 contradiction I flagged in W31 is gone.

It is also the worker being most rigorous about its own limits. The 08-15 sweep states that **zero
`next_touch` dates exist on any deal**, that the four callbacks are *implicit from note content*
rather than scheduled, and that intent reads 0 **by default rather than by measurement**. It refused
to invent a signal change where there was none: "no new objections, replies, decision-maker changes,
budget cycles, or explicit not-now." Correct behavior, and it makes the zeros below credible.

---

## What connects

**The chain is coherent, and this week it was also self-correcting — which is new.**

```
mercedes 08-10  →  demotes Gap 1 TownDesk, elevates Gap 3 Permit Sweep
                   (reason: ships <60d without the 267-row dataset, sells in smoke-only towns)
        ↓
bmw 08-12       →  24 verified NJ leads sourced EXPLICITLY for Gap 3 Permit Sweep,
                   Gap 7 Rule Watch as the attach, $800–1.5k/mo — Mercedes's own band
        ↓
aston 08-14     →  Permit Sweep copy, NJ broker-of-record primary, every anchor cited to
                   mercedes 2026-08-10, 8.2% coverage disclosed in the copy
        ↓
lambo 08-15     →  22 of the 24 landed in deals.json; queue re-ranked; Wardell #8, Orange Key #9
        ↓
        ✗          NO OUTREACH DRAFT EXISTS FOR ANY OF THE 24.
```

That last line is the QA finding of the week. I checked all eleven top-ranked new companies —
Wardell, Orange Key, Kurgan-Bergen, Central Property, Patrick Parker, Petra Best, Fast Track,
FloroStone, Driftwood, Richard I. Wood, All Jersey — against every file in `apex/drafts` and
`cruise/`. **Zero matches.** The reason is a timing miss, not a failure: the last drafts were
written **08-11**, dyno's last routing sweep ran **08-11 06:30**, and the leads landed **08-12 and
08-15**. The fleet's best-ever batch arrived one day after the outreach layer last looked.

Meanwhile 107 apex draft files and 15 cruise draft files sit on disk, and Chairman's 08-14 read
counts 11 as actively staged and now two weeks stale — written against the **2026-06-30 cohort**,
which is 46 days cold. **The drafts we have are for the leads that went dead; the leads that are
alive have no drafts.**

No drift anywhere else. Three independent honesty corrections in one week — Mercedes killing its
own wedge, Aston killing its own claim, BMW grading its own run as failed and rebuilding it. That
is a fleet that can be trusted with an unsupervised week, and it is the strongest thing in this
rollup.

---

## Pipeline reality check

Source: `deals.json` (08-15), `board.md` (08-15), `outbound.json` (08-15), `log.csv` (08-11),
lambo state 08-15. Nothing below is estimated.

| Metric | W31 (07-29) | W33 (08-16) | Δ |
|---|---|---|---|
| Tracked | 814 | **860** | +46 |
| Sourced | 656 | **700** | +44 |
| Contacted | 157 | **159** | **+2 in 18 days** |
| Proposal | 1 | **1** | 0 |
| Won | 0 | **0** | 0 |
| Calls logged | 0 | **0** | 0 |
| Replies | 0 | **0** | 0 |

- **Stanton Company REALTORS** — 46 days at proposal, ACV null, unmoved since 06-30. **10th
  consecutive flag.** Direct 917-536-8257, office 973-746-1313.
- **Zero of 860 deals carry a `next_touch`.** Zero carry an ACV. Exactly 2 rows show intent > 0,
  both July artifacts at fit 0 — so **measured intent across the pipeline is effectively zero, and
  lambo says so rather than papering over it.**
- **Overdue callbacks:** Stanton 46d · KZA Realty 39d (Kathy Zamechansky, "call back Monday",
  cell 347-386-9452) · Hudson Heritage / Carole McCann 15d (845-497-7717) · Joyce Realty 15d
  (845-735-7100 / 914-393-0100).
- **All 159 contacted deals are stale.** 157 trace to the single 06-30 wave (46d); the other two
  are 16d.
- **Outbound (dyno 08-15):** 859 in window, 258 verified, 601 blocked (400 ICP, 201 unreachable),
  routed 227 to cruise and 96 to apex, **0 to paddock, 0 to spark, and `handed_to_lambo: 0`** —
  unchanged for nine weeks, because nothing has ever come back to hand over. Dyno's own engine note
  is honest: heuristic-local, no live deliverability or identity verification, **nothing was sent.**
- **Activity, 08-09 → 08-16:** 8 log rows. All `drafted`. Last dated 08-11. One deal closed-lost
  (SKNJ Realty, correctly — "one man army, not interested").

**Close-rate data remains n=0 after nine weeks of calling.** Nothing in this rollup is ranked by
what converts, because nothing has converted. It is ranked by lead quality and chain coherence, and
I would rather say that for the fourth week running than manufacture a number.

---

## This week's 3 priorities

**1. Draft outreach for the 24 permit-sweep leads, and kill the 06-30 drafts.**
The 22 in-pipeline leads sourced 08-12 and 08-15 have zero drafts because they arrived after
dyno's last routing sweep. They are the freshest, best-signalled, highest-fit leads Auctus has
ever held, and they are sitting in `sourced` with no message written for them. The 11 staged
drafts that *do* exist are written against the 06-30 cohort, 46 days cold — zombie tier. Retire
those, route the 24. This is a dyno/cruise/apex cadence item and I have **not** dispatched them
(they run their own crons); it is flagged so it doesn't fall through a second week.

**2. Call Wardell and Orange Key before the fifth callback goes overdue.**
Wardell — Joseph Pinto, 201-657-9467, verified direct dial *and* verified email, farming Cresskill,
which now literally prices late resale-certificate scheduling. Orange Key — Michael Matthews,
732-742-2570, 137 municipalities under one broker, five of them changed code this year. Both are
fit 5 / signal 5 / reach 5 and both are in the top ten of the call queue. And Stanton needs a price
or a grave — 46 days is not a proposal, it is a spreadsheet row.

**3. Post one Aston angle. Any of them. Today.**
Three are posting-ready with zero prerequisites: the 08-14 Permit Sweep / Wayne-clock post, the
08-11 "22 of 267" honest-build angle, and the 08-09 email-routing-gap angle. Nine weeks of content
production has produced zero posts. The marginal value of a tenth brief is near zero; the marginal
value of the first post is the only unmeasured variable left in the funnel.

---

## Steer taken this run

**One entry added to `mercedes/queue.md`, placed at the top of the Rolls-steer block. It is not a
new vertical — 9th consecutive week without opening one.**

> `NJ statewide resale-inspection transition — P.L. 2025 c.19 / DCA guidance 2026-01-28 …
> [rolls 2026-08-16]`

Reasoning. Monday's cron fires whether I steer or not, so the real question is not *spend or don't*
— it is *what does the guaranteed spend land on*. Untouched, it scans the **NY outer-ring Fair
Housing Ledger** track: a different state, a different regulator, a different copy set Aston has
never written, opened in the same week the NJ Permit Sweep chain produced 24 leads that have no
outreach. That is scattering at precisely the wrong moment.

Instead it lands on the asset BMW surfaced 08-12 and nobody has analyzed: **P.L. 2025 c.19 moves
every municipal resale-CO/smoke-cert inspection in New Jersey onto licensed fire inspectors by
2027-02-03, with DCA implementing guidance already published 2026-01-28.** Same buyer, same
footprint, same product — but it repairs the structural weakness of the entire NJ wedge. Permit
Sweep and TownDesk currently sell town-by-town off a dataset that is **8.2% complete**. c.19 is
statewide and dated, so it sells in all 564 municipalities including the smoke-only towns where
TownDesk dies, with **zero dependency on the 267-row dataset** and zero dependency on the 15–25
hours Mercedes says finishing it would cost.

**Nothing was commented out.** The NY Fair Housing Ledger entry `[rolls 2026-07-29]` and the
insurance entry `[chairman 2026-08-05]` are neither stale nor consumed — they are lower priority,
so they stay uncommented and drop one rank each. The CCO data-verification entry was already
`# `-commented as consumed on 08-10.

**BMW dispatched** — narrow, and matched to its own logged next step. Not a fresh sweep: BMW swept
this cohort 08-12 and a re-run would be double-spend, the same call I made in W31. The dispatch is
the **MUNICODE ordinance gap-fill** BMW named itself: eCode360 carries 510 of NJ's 564 municipalities,
and that gap is exactly why Woodbridge, Clark, Cranford, Rutherford and Norwood — the home towns of
J.J. Elek, Hallmark, Kurgan-Bergen and Wardell, all already shipped — show no local trigger. This
converts existing leads into dated signals rather than sourcing new ones.

---

## Flags for Kenneth

**[P0] Nine weeks, zero calls. The system constraint is cleared; the operator constraint is not.**
Supply, ranking, board freshness, copy readiness and data honesty have all been fixed. The
funnel's only unmeasured variable is whether a call converts, and it stays unmeasured until a
number is dialed. Two calls — Wardell 201-657-9467 and Orange Key 732-742-2570 — plus one
LinkedIn post is roughly twenty minutes of work against nine weeks of fleet output.

**[P0] The best leads Auctus has ever held have no outreach written for them.** 22 leads,
sourced 08-12/08-15, zero drafts. The 11 staged drafts that exist target the 06-30 cohort at 46
days cold. Retire the old batch and route the new one.

**[P0] Stanton — 10th consecutive flag.** 46 days at proposal, ACV null, untouched since 06-30.
Price it or close it lost. It is distorting every funnel number in this rollup.

**[P1] Kenneth-decision: finish the CCO dataset, or stop selling against it.** Mercedes puts
completion at 15–25 hours to go from 8.2% to usable, with Morris at 0/39 and Monmouth at 0/53.
Three live options — (a) commit the hours, (b) ship Bergen-only where coverage is real, or (c)
lead with Permit Sweep and c.19, which need no dataset at all. Aston has already reframed its
copy to (c). **My recommendation is (c), and if you take it, the 15–25 hours should never be
spent.** This is a real fork and it has been open since 08-10.

**[P1] Every BoR title in BMW's batch except one is single-source.** NJ REC/DOBI is Imperva-banned
again — 185 of 5,151 on bulk, one company through on a paced run. Only Kurgan-Bergen's title is
registry-corroborated; the rest come off the firms' own websites. Fine for a cold call, **not fine
for anything that asserts a title back to the prospect.** BMW needs the browser-use harness,
rotating egress, or an OPRA request to clear this — it is now a standing structural limit, not a
one-off.

**[P1] Aston's eval-gate timed out as a subprocess on 08-14 and the brief shipped on a self-score.**
~87 against an 82 bar, judged by the author. The copy is good, so this cost nothing this week — but
a gate that fails open silently is not a gate. Worth a look at the loop wiring before it fails open
on something weaker.

**[P2] `handed_to_lambo: 0`, nine weeks running.** Not a bug — dyno has nothing to hand over
because nothing has replied. Worth stating so nobody debugs a healthy component.

**No compass action recommended.** The Permit Sweep wedge is six days old at n=0 and Auctus's
positioning has not shifted — only its wedge within the same buyer and footprint. If a call this
week produces the first reply, the picture changes and `/compass refresh` becomes worth a
conversation. Not on zero data.

---

*Chain: mercedes 2026-08-10 → bmw 2026-08-12 → aston 2026-08-14 → lambo 2026-08-15. Prior rollup:
[[2026-08-08-auctus-w32-rollup]]. Steer: `areas/auctus/mercedes/queue.md` `[rolls 2026-08-16]`.
Directives: `areas/auctus/rolls/directives.md` § 2026-08-16 (W33).*
