# Auctus Systems & Ops

## North-star & targets
**North-star metric:** qualified discovery calls booked / week.

> Unit note: stated as "1 appointment/day by mid-July → 10 → 15 by mid-Oct."
> Read as WEEKLY (a solo founder + student can't hold 15 calls/day). Correct if wrong.

| Milestone | Target | By |
|-----------|--------|----|
| Now (2026-06-20) | ~0 systematic booked calls/wk; 2 active clients | — |
| Ramp start | 1 qualified call/day ≈ 5/wk | 2026-07-15 (mid-July) |
| Mid-ramp | 10 qualified calls/wk | ~Sept |
| Ultimate | 15 qualified calls/wk (~3/day weekdays) | 2026-10-15 (mid-Oct) |

The outbound fleet (bmw → dyno → cruise/apex/paddock/spark, replies → lambo) exists to move this number. The Chairman optimizes the queue weekly against the gap between current and target.

## Current state
2 active clients. Outbound pipeline built but not yet goal-anchored to a booking target. Selling AI infrastructure implementation to small/mid/large businesses.

## Open threads

## Recent context
2026-06-20 — North-star set (qualified calls/wk) and ramp defined as part of the Chairman autonomy build.

---
_inbox-processor update 2026-06-24_

## Open threads (added)
- **[P0] Stanton Company REALTORS** — 8 days stale (last touch Jun 16), 3rd consecutive Chairman P0. Cruise sequences staged and awaiting send approval. Act today. Brief: `JARVIS/wiki/raw/agents/chairman/2026-06-24-executive-brief.md`
- **64 contacted leads, 11-12 days cold** — Cruise follow-up sequences drafted and ready at `areas/auctus/cruise/2026-06-21-draft-approval-ready-cold-email-follow-up-sequen/brief.md`. Pipeline frozen until Kenneth approves batch send.

## Recent context (added)
2026-06-24 — Chairman flagged both Stanton (P0) and leads cold (P1) for the 3rd time. Sequences are staged; Kenneth is the only blocker.

---
_inbox-processor update 2026-09-10_

## Open threads (added)
- **BMW accounting lane: saturating fast, high cost-per-run** — As of 2026-09-09, 17 of 52 candidates already absorbed (rolling up faster than the 4 standing verticals). 09-10 overnight run cost $29 with autoresearch. Lane note in `bin/loops/nightly-vertical.py` promises "weekly dated NJ/NY accounting M&A signal" but Aug 5–Sep 8 produced only 2; ZERO direct dials exist in this segment (switchboard-real only). Recommendation: rewrite the Wednesday lane note to lead with firm newsrooms + IPA Top 500 instead of trade-press M&A, and cap or pause autoresearch until yield review.

## Recent context (added)
2026-09-10 — BMW accounting vertical flagged: saturation + $29/run cost unsustainable. Decide: cap autoresearch or pause the lane.

2026-08-17 (Mercedes) — **The 267-row dataset blocker has a partial free solution.** DCA Division of Fire Safety publishes a Uniform Fire Code Annual Registry naming the fire-code enforcing agency for every one of NJ's 564 municipalities, free, primary, refreshed quarterly (Q2 April 2026 pulled and reconciled: 611 LEAs, 201 fire-dept / 185 municipality / 83 district / 89 state / 52 county). It does NOT give the CCO-vs-smoke-only split, so TownDesk stays blocked — but it does give the office to call for every town, which was old Gap 12 and a large share of Gap 1's phone-tag cost. Separately, P.L. 2025 c.19 changed the statewide certificate itself (extinguisher struck, secondary-power-source label added, CSACMAPFEC -> CSACMASPSIL) with a 2027-02-03 licensure deadline, giving the wedge a dated statewide trigger that works in all 564 towns including smoke-only ones. Recommended lead changes from Permit Sweep alone to "Who Signs It" + "c.19 Countdown" bundle with Permit Sweep attached. Not a bet shift — a cheaper path to the same bet. Worth a look before the next `/compass refresh`. Brief: `JARVIS/wiki/raw/agents/mercedes/2026-08-17-nj-resale-inspection-c19.md`

2026-08-28 — **New project opened under Auctus: Keel** (`projects/keel.md`). Productizes the JARVIS attention layer into a repeatable install Auctus sells as a retainer, rather than another consulting engagement. Research complete, nothing built. Hard constraints already fixed by the research: connector-first only, phone is a console never an executor, no unattended computer-use, price against the human EA benchmark not the SaaS one. Next move is Phase 0 — 12 operator conversations off the existing pipeline, which costs nothing and can kill it. **Kill check 2026-11-28.** Briefs: `JARVIS/wiki/raw/agents/{mercedes,vision,berkshire,aston}/2026-08-28-*.md`

---
_lambo update 2026-09-11_

## Open threads (added)
- **[GATE] Keel Phase-0 gate review — Mon 09-14** — Dial window closed 09-11. Score: 2 tagged conversations logged (Librett + KeyVest Day-7 on 09-08), 2 emails sent (Lenin Paredes + Raymond Loffredo 09-10), 1 dial block 09-10 9:30-11:30am ET with outcomes not yet logged. Yes/maybe count is 0 per log. **Kenneth must log today's and 09-10 dial outcomes before Monday, then score the gate (≥4 yes = Phase-0 PASS).** Project: `projects/keel.md`.

## Recent context (added)
2026-09-11 — Keel Phase-0 dial window closed. Gate scoring deferred to Kenneth Mon 09-14. Scorecard in lambo log.csv row 09-11.

---
_inbox-processor update 2026-09-21_

## Open threads (added)
- **All Jersey MLS public Broker Search** — `alljerseymls.com/broker-search/` exposes named brokers against firms, no auth. Highest-value unworked source in the real-estate lane (same class as Realtor-board "Our Leadership" rosters). Worth a one-time scraper pass, not a per-run sweep. Note from 2026-09-21 BMW RE run.
- **NY zero structural cap** — `appsext.dos.ny.gov` (NY DOS licence search) is Imperva-blocked from this box, same shape as NJ REC/DOBI. Every vertical needing a licensee registry is NJ-only until the browser-use harness covers both. Not a bad-run artefact — a structural footprint cap on the NY half.

## Recent context (added)
2026-09-21 — BMW RE lane overran its $8/day sub-budget (~$20/run, cause: discovery fan-out with two parallel subagents). Lane shipped 7/15 leads. Decide: cap fan-out or raise sub-budget (see inbox [DECIDE]).

---
_inbox-processor update 2026-10-02_

## Open threads (added)
- **Contract duration options** — voice note 2026-10-01: "You can do quarterly yearly contracts." Consider offering quarterly and annual retainer structures as alternatives to month-to-month. Pricing/packaging call to make at next Auctus positioning review.

---
_inbox-processor update 2026-10-10_

## Open threads (added)
- **Autoresearch overwrites rotating-lane bmw slugs** — `_autoresearch.ps1` retries fold the newest bmw brief into the OLD slug and delete it; on 2026-10-09 hedgefund-st got overwritten by IB/PE. Fix: skip rotating-lane agents in autoresearch or pass lane/slug in the improvement hint. `hedgefund-st` missed its 10-09 sweep and needs its own run. (bmw diagnostic 2026-10-09)

---
_inbox-processor update 2026-11-07_

## Recent context (added)
2026-11-07 — **[cruise] DMARC/batch status (Nov 6 brief):** DMARC PASS — `_dmarc.auctussystemsops.com` live, `p=none` (monitoring), SPF + DKIM aligned. Graduation target: `p=quarantine` after 2–4 clean `rua` weeks. Physical address confirmed SET since Oct 19. Email batch did NOT auto-fire (rule: Kenneth must run the send command per decisions/2026-09-28-auctus-email-auto-send.md). Total live sends since Oct 20: **7** (all from 2026-10-20 w43-followup batch). **185 pending messages** across 13 batches (10/day cap ≈ 19 days to clear). HVAC batch (9 msgs, NJ plumbing/HVAC): gates confirmed clean Nov 1 + Nov 3, NOT yet in autosend-queue.json — add it to the queue or run directly: `python bin/outbound/auctus_autosend.py areas/auctus/cruise/2026-10-22-nj-plumbing-hvac/outbox.json`. Full brief: `areas/auctus/cruise/2026-11-03-physical-address-is-confirmed-set-oct-19-run-dma/brief.md`.

2026-11-10 — **[CT UCC lien-type finding — Aston]** `tx_lien_descript` field labels lien type directly; Mercedes 11-09 VERIFY (1) is closed by count (not sample): 19,001 of 52,107 originals (36.5%) are MUNICIPAL/IRS/DRS/LABOR/STATE vs 34.4% name-pattern. April spike = municipal liens (3,455 vs 2,744 OFS); OFS held 2,089–3,134/mo (1.5×), so a lien-stripped SLA swings ~1.5×, not 2.3×. Use as Row-1 spec input. Detail: `JARVIS/wiki/raw/agents/aston/2026-11-10-ucc-lien-type-filter.md`
