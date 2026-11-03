# Mercedes industry queue — Auctus AI-gap scan targets

> One industry per line. Top uncommented line is scanned next by the Monday 07:00 run.
> Consumed industries get `# `-commented automatically. Add new ones anywhere below.
> LANE (mode A — current): real-estate stack + adjacents. To switch to open vertical
>   research-pick (mode B), see the MODE SWITCH comment in bin/agents/prompts/mercedes-weekly.md.
> Auto-refill: when fewer than 3 uncommented industries remain, the run appends more
>   (in-lane), up to a 30-industry lifetime cap.
> Seeded 2026-06-13 (real-estate stack, per current Auctus lead-gen priority).

## From Rolls steer (priority — grounded in fleet results)

> Rolls's weekly steer places highest-return industries here (per bmw leads +
> lambo close rates). The Monday run picks the top uncommented line, so these
> are scanned before the list below. Tagged `[rolls <date>]` for provenance;
> EXEMPT from the 30-industry lifetime cap (the cap bounds auto-refill, not
> reality-grounded steers). Consumed entries get `# `-commented like any other.

<!-- Rolls-steered industries land here. Empty until the first weekly steer. -->
# CONSUMED 2026-11-03 -> wiki/raw/agents/mercedes/2026-11-03-commercial-lenders-tristate.md | Commercial lenders / business-capital providers (Tri-State NJ/NY/CT: SBA 7(a) + community-bank business lenders, equipment finance, MCA / revenue-based funders, commercial mortgage brokers) — BUYER + SIGNAL-SOURCE + COMPLIANCE pass, CONSULTANT mode, NOT a broad gap scan, no copy. Grounding: the only QUOTED number in the Auctus pipeline is a commercial-lending client at $35-50k/mo for 50,000 business-needs-capital leads/mo (Kenneth 11-01; os/auctus/2026-11-01-hot-pipeline.md; unsigned, unnamed, not deliverable on current hardware per Kenneth). Answer three things: (1) what Tri-State lenders/funders pay per business-capital lead today and from whom (price check on ~$0.70-1.00/lead); (2) which public signals can produce volume (SEC Form D, state UCC-1 filings, SBA loan data, new-entity registrations, hiring/expansion signals) with honest monthly-count math against 50k and the SEC-vs-web split; (3) the compliance line for data-only vs outreach delivery (TCPA, CAN-SPAM, NJ/NY DNC). Close with 10-20 named lender types/firms that would be lender #2 and #3. Every number sourced; mark inferences. WHY NOW: untouched, Monday 11-02 re-runs the consumed HVAC line below (or falls to the syllabus 'Real estate appraisal firms'). Comment this line as consumed the moment the brief lands.  [rolls 2026-11-01]
# CONSUMED 2026-10-27 -> wiki/raw/agents/mercedes/2026-10-27-nj-hvac-owner-reach.md (commented by Rolls 11-01: the 10-27 01:23 run died api_max_turns AFTER writing the brief, BEFORE bookkeeping; left live, Monday 11-02 would re-run it) | Owner-run HVAC / plumbing contractors (NJ 8 ex-Hudson, 3-7 techs) — OWNER-REACH + LSA PRESENCE follow-on to wiki/raw/agents/mercedes/2026-10-19-nj-hvac-plumbing.md. NOT a new vertical, NOT a gap re-scan. Grounding: the HVAC chain completed end to end in W43 (mercedes 10-19 -> bmw 10-20 23 leads -> aston 10-20 LSA copy -> dyno 10-22 9 cleared -> cruise 10-22 4 staged), but two of its own findings break the plan's lever: your 10-19 reversal (NJ DCA roster has NO phone) and bmw 10-20 (owner-direct phones do not exist in public sources, 23/23 main-line; office-manager layer appears ~7+ staff). SCAN FOR, free public sources only: (1) where a 3-7-tech owner's reachable number actually lives (Google Business Profile call button, Yelp, BBB Business Management, NJ business registration) and whether it is the owner's line at that size — cite, don't assume; (2) how to tell from public data which shops run Google Local Services Ads (the wedge only bites on LSA advertisers; bmw: 21/23 LSA-unknown); (3) the one-line ask for the person who answers when it ISN'T the owner. KEEP IT SHORT: one page, no new inventory, no copy. WHY NOW: untouched, Monday 10-26 runs the syllabus line "Real estate appraisal firms", which is in no W43 ICP and has 0 tape data. Do NOT re-open PM, title, mortgage, accounting or IB/PE.  [rolls 2026-10-25]
# REVIEWED 2026-11-01 (W44) by Rolls: +1 (commercial lenders, above), grounded in Kenneth's 11-01 hot pipeline. Commented [rolls 2026-10-25] HVAC as consumed. NO HVAC follow-on: the 10-24 HVAC kill check closed killed-by-default (0 dials on tape). NO realtor line: the Stanton trial is a delivery question, not research.
# [chairman 2026-10-20] BMW HVAC/plumbing: 0 leads returned 10-19 because WebSearch/WebFetch were denied in don't-ask mode (inbox 10-19). Mercedes brief landed and is good. Fix BMW tool permissions (allow WebSearch + WebFetch) or run BMW manually this week to source from NJ DCA HVACR/Plumbing license registry. Wed dial plan for W43 ICP 3 blocked on this. Do NOT re-run mercedes; the brief is correct.
# CONSUMED 2026-10-19 -> wiki/raw/agents/mercedes/2026-10-19-nj-hvac-plumbing.md | Owner-run HVAC / plumbing contractors (NJ first, 2–15 techs, owner = NJ Master HVACR or Master Plumber license holder) — ENTRY + INVENTORY pass, NOT a broad gap scan. Grounding: the C-Suite CSO 10-17 tape read (areas/sales-trainer/ground-truth/calls.jsonl, 99 rows) found gatekeeper dials yield 0 of 29 and owner pickups are the only contacts that ever turned into meetings. HVAC/plumbing is the W43 plan's ICP 3, picked because the owner answers by structure (inference, 0 rows on tape), and it is the only W43 ICP with zero research and zero inventory on disk. SCAN FOR: (1) the free public file that names the license holder + phone (NJ DCA license verification, Master HVACR / Master Plumber) and how many in-band shops it yields across the 8 ex-Hudson counties; (2) whether the free-call offer ("leave with your number": missed-call / response-time meter on their call log, plus quote follow-up on unsold estimates) fits how these shops run, and what Q4 heating-season demand does to the missed-call count (dated sources only); (3) which incumbent tools already own that budget line (ServiceTitan / Housecall Pro / Jobber answering + follow-up); (4) the one cold-open line for an owner who picks up. KEEP IT SHORT: the W43 plan says stop new research, so this is the one pass that feeds a live ICP. Output feeds bmw's HVAC sourcing (dispatched 10-18, cap 60). Do NOT re-open PM, title, mortgage, accounting or IB/PE.  [rolls 2026-10-18]
# REVIEWED 2026-10-18 (W42) by Rolls: +1 (HVAC/plumbing, above). Commented line "NJ/NY residential PM: AI workflow architecture diagram" as STALE (PM killed on tape 10-17). Without this, Monday 10-19 runs a killed segment, and the next live line after it is the syllabus "Real estate appraisal firms", which is off Kenneth's 10-17 call. Brief: wiki/raw/agents/rolls/2026-10-18-auctus-rollup.md
# REVIEWED 2026-10-11 (W41) by Rolls: NO new industries (14th week). 3 ship-ready chains (PM, P&C, title+mortgage) have 0 sends; EFK+BHS closed-lost 10-11; 0 meeting / 0 won. Line 29 [chairman 2026-10-06] PM architecture-diagram pass is on-thesis and runs 10-12. Next live after it = syllabus line "Commercial real estate brokerages" (new vertical): Rolls decides before 10-19 on send data. Brief: wiki/raw/agents/rolls/2026-10-11-auctus-rollup.md
# CONSUMED 2026-09-21 -> 2026-09-21-njny-pm-beachhead | Residential property management (NJ/NY, 5–49 staff) — BEACHHEAD ENTRY pass, NOT a gap re-scan. Mercedes's own 2026-09-12 title-beachhead brief ranks residential PM the #1 entry market for Auctus (Census CBP 2022: 2,046 establishments in the 5–49 staff band across NJ+NY, 5.6× title's 363; no NPI, no escrow trust account, no 16 CFR 314.4(f) vendor-assessment paper to clear — the correct trust profile for a solo operator with one $3,000 close and zero references) — but it stops at the ranking and names no firms. NOT a duplicate of the 2026-06-22 or 2026-07-28 PM briefs: both are GAP scans run under a different frame, predating the first close, the current $1,750/$2,000/$2,500 pricing, the proof-gap diagnosis and the beachhead question entirely; 07-28's headline gap (RentRoll Guard) is keyed to a 2026-09-01 East Orange rent-control deadline that has now passed. SCAN FOR: (1) the free public file that names the principal + phone for in-band NJ/NY residential PM firms — the PM analogue of the NJ DOBI Daniel's Law registry Mercedes found for title (136 firms with principal, direct phone and REAL email); this is a source-level fix for the 23-of-25 blocked-email defect, not a per-lead enrichment grind. (2) Which sub-segment (HOA/condo vs SFR-scatter vs multifamily 50–2,000 units) is actually reachable by a solo carrying one independent-brokerage reference. (3) What the cold open is now that the rent-control filing date has expired. (4) Whether the budget line is contested by an incumbent PM platform (AppFolio/Buildium/Propertyware) the way an MSP contests title. WHY NOW: Monday's cron fires regardless, and untouched it lands on Independent P&C insurance [chairman 2026-08-05] — a vertical the 09-12 beachhead ranking does not contain, in the same week Mercedes named PM #1. Spend the guaranteed budget on the ranked option.  [rolls 2026-09-13]
# REVIEWED 2026-08-27 (W34) by Rolls: NO new industries added (10th consecutive week). First close (Stanton WON 08-24) and first meeting (BHS Hoboken 08-26) validate the NJ independent brokerage vertical. Binding constraint is PROOF CAPTURE + ACTIVATION, not supply or research. Queue left as-is: Insurance [chairman 2026-08-05] is the correct next Monday cron pick -- it already has Aston copy (08-02/08-03), zero BMW leads, and it sits in the same real-estate-stack lane. BMW directive issued (directives.md) to run NY Fair Housing Nassau/Suffolk lead pass off mercedes 08-24 brief -- that is a BMW dispatch, not a new mercedes queue entry. NJ c.19 "Who Signs It" copy (aston 08-22) is draft-only and unposted. Stanton ACV unlogged. Fleet has research + copy; the remaining input is Kenneth. FLEET: mercedes FRESH (08-24 NY Fair Housing); bmw STALE (last 08-12, NY track unworked); aston FRESH (08-22 c.19 Who Signs It, draft-only); lambo FRESH (08-26, first close logged). CHAIN BREAK: NY Fair Housing has mercedes + aston output and zero BMW leads -- same structural gap as the W33 permit-sweep drafts-without-leads miss.
# NJ residential brokerage — CCO town data verification pass: enumerate and verify which NJ municipalities require a full Certificate of Continued Occupancy (CCO) vs smoke/CO cert only across Bergen, Morris, Essex, Union, Middlesex, Monmouth, Passaic, Somerset. Confirmed counts for Bergen (70 towns) and Morris (39) and Essex (22) already in Aston brief; verify these figures against primary sources (municipal codes, NJ DCA, county building dept directories) and complete the remaining counties. This is a DATA VERIFICATION task, not a gap scan — output is the per-town CCO/smoke-only split that backs the "free rule sheet" offered in Aston's 2026-08-07 TownDesk LinkedIn post. PREREQUISITE: post cannot go live without this data existing as a verified, sendable artifact. [chairman 2026-08-07]  (CONSUMED 2026-08-10 → wiki/raw/agents/mercedes/2026-08-10-nj-cco-town-verification.md — PARTIAL: county counts CONFIRMED (Bergen 70 / Morris 39 / Essex 22, 267 total), but per-town CCO/smoke split only 22 of 267 towns (8.2%); Morris 0/39 and Monmouth 0/53. Aston's 2026-08-07 post claim "We built the list" is NOT yet true. Remaining sweep = 15–25 hrs. Kenneth-decision, not an auto-requeue.)
# NJ statewide resale-inspection transition — P.L. 2025 c.19 (approved 2025-02-03) moves EVERY municipal resale-CO / smoke-cert inspection in New Jersey onto LICENSED FIRE INSPECTORS by 2027-02-03, with DCA implementing guidance published 2026-01-28. Surfaced by BMW 2026-08-12 as the strongest dated primary-sourced trigger in the corpus; NO Mercedes brief has analyzed it. SAME buyer (NJ independent brokerage broker-of-record, 8-county ex-Hudson), SAME product envelope (Permit Sweep Gap 3 $800-1.5k/mo + Rule Watch Gap 7 attach) — this is NOT a new vertical. WHY IT MATTERS: the wedge currently sells town-by-town off a dataset that is 8.2% complete (22/267 towns; Morris 0/39, Monmouth 0/53). c.19 is statewide and dated, so it sells in all 564 municipalities INCLUDING smoke-only towns where TownDesk dies, with zero dependency on the 267-row dataset and zero dependency on the 15-25 hrs Mercedes says finishing it costs. Scan for: which municipalities are compliant vs exposed at the 2027-02-03 deadline, what the inspector-supply shortfall does to resale turnaround times, what new AI-gap surface the transition opens (scheduling, routing, fee-schedule churn, fire-bureau vs building-dept split per Gap 12), and the resulting cold-open hooks per county. Note eCode360 returns HTTP 403 to automated fetch; municipal .gov pages fetch clean.  [rolls 2026-08-16]  (CONSUMED 2026-08-17 → wiki/raw/agents/mercedes/2026-08-17-nj-resale-inspection-c19.md — steer HOLDS, 3 date/scope corrections (bulletin 01-13 not 01-28; rules PROPOSED not adopted; the no-grace-period 2025-02-03 cutoff is the harder fact, not the 2027 deadline); certificate spec CHANGED so the 08-10 statewide baseline is stale; DCA Uniform Fire Code Annual Registry unlocks all 564 munis free (611 LEAs / 292 in footprint), retiring most of Gap 12 without the 245-row CCO sweep; lead product now "Who Signs It" + "c.19 Countdown" $1.5-2k/mo, Permit Sweep attaches per-file)
# NY outer-ring residential brokerage — Fair Housing Ledger / DOS first-contact disclosure (Nassau, Suffolk, Westchester, Rockland, Orange, Putnam)  [rolls 2026-07-29]  (CONSUMED 2026-08-24 → wiki/raw/agents/mercedes/2026-08-24-ny-fair-housing-ledger.md — steer HOLDS. STRUCTURAL INVERSION: NY fair housing has ZERO municipal fragmentation (one regulator, one statewide rule 19 NYCRR 175.28/175.29, one form DOS-2156 unchanged 6 yrs) — value is EVIDENCE not a rules table, so the build is shorter than TownDesk and needs no town sweep. data.ny.gov yg7h-zjbf unlocks the buyer universe free: 308 independent 8-60-agent brokerages / 5,191 agents in footprint, 18,026 licenses renewing in 12 mo. Enforcement is dated + funded (OAG RFA 25-009, up to $1.095M, award 2026-02-01, names HOME SALES). KILLED: 07-28 Gap 10 multi-MLS on the NY side; the Rockland C&D-zone claim; the 3-year post-revocation claim. Wedge: Fair Housing Ledger + Renewal Radar $2.5-3.5k/mo into the 218 Nassau+Suffolk independents. OPEN: 175.29(c) non-compliance rate unmeasured (rendered-DOM sweep = next-pass #1); competitive sweep deferred a 3rd time — if SkySlope/Dotloop/Form Simplicity already timestamp first contact, NY-1 flips MISSING→BROKEN and the pricing argument changes.)
# [chairman 2026-08-30] BMW re-directed: NY Fair Housing Nassau/Suffolk lead pass. Run off mercedes 2026-08-24 brief (218 Nassau+Suffolk independent brokerages, Fair Housing Ledger + Renewal Radar $2.5-3.5k/mo wedge). Chain is broken — mercedes + aston output exists, zero BMW leads from this cohort. Rolls 08-27 steer #3 named this as the binding gap. BMW dispatch issued 2026-08-30 05:00 ET. This is a BMW dispatch; NOT a new mercedes queue entry — mercedes scanned this cohort 08-24, no re-scan needed.
# [chairman 2026-09-29] GHL DISTINCTION COPY — CONSUMED by aston 09-30→10-01→10-02 (GHL one-liner + HPD Lapse opener; distinction language drafted, ship-ready). # [chairman 2026-10-05]
# [chairman 2026-09-24] HPD DELIVERABLE GENERATION — CONSUMED by bmw 09-29 hpd_lapse.py (203,887 rows, 14 named PM firms with lapse counts) + aston 10-02 HPD Lapse brief (ship-ready opener). # [chairman 2026-10-05]
# Independent P&C insurance agencies (NJ/NY suburban, 3–8 producers, commercial lines) — renewal automation gap; Aston copy already done (2026-08-02-insurance-renewal-tracking.md); BMW to source leads after monthly spend limit resets  [chairman 2026-08-05]  (CONSUMED 2026-10-05 → wiki/raw/agents/mercedes/2026-10-05-pc-insurance-agencies.md)
# STALE 2026-10-18 (Rolls W42): PM killed as a booking segment on tape by the C-Suite CSO 10-17 (10 PM dials: 0 owner pickups, 4 gatekeeper, 4 voicemail; os/auctus/csuite/2026-10-17-cso.md); W43 Monday plan stops PM. mercedes 10-12/10-13 ran a TORQUE route instead and left this live. Commented, not consumed. | NJ/NY residential PM: AI workflow architecture diagram — research pass for the HPD Lapse PM segment. Spotter 09-28 identified "visual flow-based agent architecture" as the highest-credibility proof-content format in the category (GHL launched Agent Studio with architecture diagrams as the hook). Produce: (1) a 3–4 step AI ops workflow Auctus runs for a PM firm (e.g. intake → qualification → maintenance dispatch → tenant follow-up, with named handoffs); (2) what the HPD-lapse gap looks like as a broken step before Auctus; (3) resulting LinkedIn post hook for Aston. NOT a new vertical scan — a research pass on PM content already in the corpus. Output feeds a single Aston architecture-diagram post (Spotter says this closes the "can they actually do it?" objection better than any testimonial). Brief context: wiki/raw/agents/spotter/2026-09-28-sureflow-diff-gohighlevel-decode.md  [chairman 2026-10-06]

# [chairman 2026-09-22] WORKFLOW GAP REPORT — TOFU concept from Spotter 09-21 (Vendasta Snapshot Report mechanic). Scope: a free 1-page "Workflow Gap Audit" for NJ/NY PM or professional-services ICP — they enter business name + website, get a PDF naming one specific operational gap (e.g. client intake latency, follow-up cadence, referral tracking). Spotter tactic: Vendasta's Snapshot Report drives claimed 500% close-rate increase for partners. Auctus analog: the missing TOFU layer above the $2,500 diagnostic. TASK: once P&C insurance cron runs, dispatch Mercedes for a one-time scoping pass — what are the top 3 auditable workflow gaps for the PM or PM-adjacent ICP that (a) can be verified from a business website alone, (b) have a named dollar cost, and (c) Auctus can fix? Output: audit checklist template for the gap report. NOT urgent — holds until P&C insurance and CPA decision are resolved. Brief: JARVIS/wiki/raw/agents/spotter/2026-09-21-sureflow-diff-vendasta.md
# [chairman 2026-09-11] HOLD — BMW accounting lane: $29/run with autoresearch ON, 17/52 candidates already absorbed (rolling up fast). BMW's own 09-10 run notes "weekly dated NJ/NY accounting M&A signal" produced 0/2 results Aug 5–Sep 8; zero direct dials in this segment (switchboard-real only). Do NOT add accounting to the active scan queue until Kenneth decides: cap autoresearch, or pause the lane and redirect BMW spend to higher-yield verticals. This is a Kenneth decision, not an auto-queue entry. Flag surface: auctus/state.md 09-10 + chairman 09-11 brief.
# [chairman 2026-09-18] RETIRE DECISION NEEDED — 25 NJ title+settlement sequences staged in cruise/apex for 11d (since 09-07). Mercedes killed title beachhead 09-12 with arithmetic (363 establishments, no Daniel's Law equivalent, proof-gap too high for solo operator). These sequences are cold drafts for a killed beachhead. Recommended: retire batch, do not approve. Any future title contact → referral-wave path per Mercedes 09-12 brief. Kenneth decides; not an auto-retire.
# [chairman 2026-09-19] CPA CAPACITY WEDGE — TIME-GATED DECISION NEEDED. Aston's 2026-09-19 AppFolio brief (§ accounting note) recommends dispatching Mercedes on CPA capacity wedge within 10 days so copy ships by 2026-10-08 — 7 days ahead of the Oct 15 tax deadline window (the highest-capacity-stress period for NJ/NY CPA/accounting firms). Wedge: "What are you missing while you're buried in extensions?" angle — capacity constraint, not M&A signal. NOTE: the BMW accounting autoresearch lane is HOLD ([chairman 2026-09-11]) pending Kenneth's decision. THIS IS A SEPARATE QUESTION: should Mercedes run a capacity-angle gap scan on NJ/NY CPA/accounting firms (5–49 staff) as a one-time Oct-window targeting pass — independent of whether BMW autoresearch resumes? If yes, dispatch within 5 days (by 2026-09-24) to hit the copy deadline. Kenneth decides; kill condition: Oct 15 passes with no dispatch = window closed until Q2 2027 filing season.

# REVIEWED 2026-08-16 (W33) by Rolls: ONE entry added (top of block) — NOT a new vertical.
#   9th consecutive week without opening one. Same buyer, same 8-county footprint, same product
#   envelope; it is the statewide dated TRIGGER (P.L. 2025 c.19) under the wedge the fleet already
#   sells. RATIONALE: Monday's cron fires regardless, so the question is what the guaranteed spend
#   lands on. Untouched it scans the NY outer-ring Fair Housing Ledger track — different state,
#   different regulator, copy Aston has never written — in the same week the NJ Permit Sweep chain
#   produced 24 leads with ZERO outreach drafts. That is scattering at the wrong moment. NOTHING
#   COMMENTED OUT: the NY track [rolls 2026-07-29] and insurance [chairman 2026-08-05] are neither
#   stale nor consumed, just lower priority — they drop one rank each and stay live.
#   FLEET: all four workers FRESH — first week that has ever been true. mercedes 08-10 (CCO
#   verification: county counts CONFIRMED, per-town split only 8.2%, and it DEMOTED its own Gap 1
#   TownDesk in favor of Gap 3 Permit Sweep because Gap 3 ships <60d with no dataset dependency);
#   bmw 08-12 (24 shipped / 25 requested, not padded, 15/24 dated signals — up from 0/14 on its own
#   08-11 run which it graded failed and rebuilt in 24h; surfaced P.L. 2025 c.19); aston 08-14
#   (Permit Sweep copy, killed its own false "We built the list" claim per Mercedes §1f, 8.2%
#   coverage disclosed IN the copy); lambo 08-15 (26-day blackout over, board regenerated from live
#   deals.json, 88-vs-157 contradiction gone). THREE independent honesty self-corrections in one
#   week — the chain policed itself with no human in the loop.
#   CONSTRAINT: there is no longer a system constraint. Supply (700 sourced), prioritization (W31
#   defect FIXED — Wardell #8 / Orange Key #9 / McCann #6 in cold-call-queue.csv), board freshness
#   (FIXED), copy readiness (3 posting-ready angles, no prereqs) and data honesty are all cleared.
#   Pipeline: 860 tracked / 700 sourced / 159 contacted (+2 in 18 days) / 1 proposal / 0 won /
#   0 calls / 0 replies. 0 of 860 deals carry a next_touch or an ACV. Stanton 46d at proposal =
#   10th consecutive flag. The remaining input is Kenneth's hands, and naming it wrong for a tenth
#   week would cost more than saying it.
#   QA FINDING OF THE WEEK: the 22 permit-sweep leads that landed in deals.json 08-12/08-15 have
#   ZERO outreach drafts — checked all 11 top-ranked names against apex/drafts + cruise/, no
#   matches. Cause is a timing miss, not a failure: last drafts 08-11, dyno's last routing sweep
#   08-11 06:30, leads landed 08-12. Meanwhile the 11 staged drafts that DO exist target the
#   06-30 cohort at 46d cold. The drafts we have are for dead leads; the live leads have none.
#   BMW dispatched this run — NARROW: the MUNICODE ordinance gap-fill BMW named as its own next
#   step (eCode360 carries 510 of NJ's 564 munis; that gap is why Woodbridge/Clark/Cranford/
#   Rutherford/Norwood — home towns of already-shipped leads — show no local trigger). NOT a fresh
#   sweep: BMW swept this cohort 08-12 and a re-run is double-spend, same call as W31.
#   Close data still n=0 after nine weeks, so this steer is grounded in lead quality + chain
#   coherence, NOT in what closes — stated plainly rather than manufacturing a ranking.
# REVIEWED 2026-07-29 (W31) by Rolls: ONE entry added (above) — and it is NOT a net-new
#   vertical. 6th consecutive week with no new vertical opened. It is the unbuilt half of the
#   wedge the fleet opened 07-28: Mercedes's own brief recommends running Gap 5 (Fair Housing
#   Ledger) as a parallel NY track into Nassau/Suffolk — different state, different regulation,
#   SAME buyer title, and by Mercedes's assessment the strongest cold-open in the brief (the
#   DOS/AG post-Newsday enforcement history is public and names Long Island). BMW already
#   shipped 14 NY-HQ rows + holds ~124 in-band Suffolk firms as a standing pre-qualified queue;
#   Aston has written ONLY the NJ CCO copy, so the NY track has research + leads and no copy.
#   Without this entry the block would be fully consumed and Monday's cron falls through to
#   "Commercial real estate brokerages" — different buyer, different geo, disconnected from the
#   live wedge, opened while 656 sourced leads sit unworked. Concentrate, don't scatter.
#   FLEET (all fresh 07-28, first output after the 07-16→07-28 blackout): tightest chain ever
#   produced — Mercedes Gap 1 TownDesk -> BMW 31 verified leads on that exact cohort -> Aston
#   copy on that exact gap, same day, zero drift, and Aston honored Mercedes's VERIFY flags
#   unprompted. Pipeline unchanged where it counts: 814 tracked / 656 sourced / 157 contacted /
#   1 proposal / 0 won; every row still intent 0 and ACV null; Stanton 29d unmoved at proposal.
#   Close-rate data is n=0, so this steer is grounded in lead quality + chain coherence, NOT in
#   what closes — stated plainly rather than manufacturing a ranking.
#   NEW BINDING CONSTRAINT (changed this week): PRIORITIZATION, not activation. The work-rank
#   engine weights stage over fit, so the 31 fresh verified-direct-dial brokerage leads sit at
#   ranks 109-176 in cold-call-queue.csv behind mined-out Hudson/Manhattan rows with intent 0.
#   Best lead the fleet has ever produced (Carole McCann, fit5/sig5/reach5) is at rank 109.
#   BMW dispatched this run — narrow signal-only pass over the 11 already-shipped Suffolk rows
#   (BMW's own logged next step). NOT a fresh lead-gen pass: BMW swept this cohort 07-28 and a
#   re-run would be double-spend. STR flagged 5th consecutive week (still 0 scans, 0 BMW runs,
#   commented but never actually consumed — not uncommented, per the rule).
# [chairman 2026-07-10] REVIEWED (W28, 5th consecutive week). NO new industries added. Binding constraint is still ACTIVATION not supply: 719 leads in window, 212 verified, 203 routed to cruise, 0 handed to lambo, 0 calls booked. Adding verticals pads an unworkable backlog. Aston consultant-mode positioning sprint dispatched today (4-play: call rename to AI workflow audit, architecture reframe to 15-agent OS, 90-day guarantee, starter install tier) — highest-leverage gap in the Auctus motion now, not more lead supply. PM cohort remains the standing outbound target; content (Jul 8+10 aston briefs) and leads (25 from Jul 1 BMW run) are complete and waiting on Kenneth's send approval.
# [chairman 2026-07-14] REVIEWED (W30, 7th consecutive week). NO new industries added. Constraint unchanged: 125 contacted, 0 intent > 0, 0 calls. Lambo dispatched today (09:43 earlier run) — board regen + reply sweep on 37 new contacts + intent scoring on 125. Cruise PM batch still staged; Kenneth's send-click is the only gate. Aston 4-play positioning re-dispatched (4th attempt). No supply additions until lambo catches a reply.
# [chairman 2026-07-11] REVIEWED (W29, 6th consecutive week). NO new industries added. Same constraint. Cruise queued PM batch Jul-10 (approved-queue.md confirmed); Kenneth's cockpit send is the final gate. Aston 4-play positioning re-dispatched (3rd attempt) — consultant mode only. No supply additions until first send fires.
# [chairman 2026-07-08] INTEL NOTE (no new industry added — constraint still activation, not supply). Spotter Jul-6 brief identified a mid-market retainer GAP ($3–8K/mo) unoccupied by any peer in coverage (Cleverly = $397/mo floor; Sureflow = $1–1.5K/mo; LeftClick = $5K+ project, not retainer). Auctus can own this tier. Aston is drafting the offer architecture (starter install + retainer path) this run. BMW standing priority: push the 50 PM-verified leads from Sourced into Contacted — they were pulled by dyno Jul-6 but the Sourced count (613) vs Contacted (106) gap suggests they haven't fully moved. Continue PM cohort as highest-value outbound target.
# REVIEWED 2026-06-21 (W25) by Rolls: NO new industries added. Binding constraint is
#   pipeline ACTIVATION, not supply (outbound.json: 212 verified / 203 routed / 0 handed
#   to lambo; 1 live deal stale today, 64 leads cold 8 days, 0 closes). Existing 3 entries
#   reaffirmed — all still unworked or partially worked, and the lone converter (Stanton =
#   dated-signal residential brokerage) is already captured by entry #3. STR still 0 BMW runs.
# REVIEWED 2026-06-29 (W26) by Rolls: NO new industries added. Discipline holds — constraint
#   is still downstream of sourcing (610 sourced / 84 contacted / 1 proposal / 0 won). PM is
#   now CONSUMED — Mercedes scanned it 06-22 + Aston wrote the PM front-door copy 06-26, so the
#   research+copy links are done; what's MISSING is PM LEADS (BMW never ran a PM pass). Highest-
#   return next move = a BMW PM lead-gen dispatch (issued this run), NOT a new Mercedes vertical.
#   Close data still n=1 (Stanton advanced contacted→proposal); lone proven methodology (dated-
#   signal residential) already lives in entry #3 below. NOTE: STR is now #-commented but has NO
#   logged Mercedes scan and 0 BMW runs — flagged to Kenneth (not uncommented, per the rule).
# [chairman 2026-06-29] UPDATE (RETRACTED by chairman 2026-06-30): The 2026-06-29 chairman run
#   claimed Mercedes ran STR at 08:23 on Jun 29 and that a brief exists at
#   wiki/raw/agents/mercedes/2026-06-29-str-management.md — that file DOES NOT EXIST (confirmed
#   Jun 30 directory check). Mercedes crons run Monday 07:00; Jun 29 was Sunday. The STR entry
#   below is still commented, was never consumed, and needs a real Mercedes scan. BMW PM dispatch
#   DID fire Jun 29 (bus confirmed) and outbound.json was updated Jun 30.
# [chairman 2026-06-30] STR has 0 Mercedes scans (Jun 29 claim was fabricated). When the
#   Residential fresh-geo run completes (today's Monday cron), STR is the next unworked vertical.
#   Uncomment the STR line below to restore it as the next scan target after fresh-geo.
# REVIEWED 2026-07-05 (W27) by Rolls: NO new industries added (4th consecutive week). The fleet
#   built a COMPLETE, coherent Property-Management package this week — Mercedes PM gap (06-22) +
#   BMW 25 verified PM leads (06-30/07-01, 18 named DMs) + Aston PM FrontDesk/VerifyGate copy
#   (06-26/06-30/07-05) — the tightest end-to-end chain the fleet has ever produced. Yet the
#   pipeline is still 1 deal / 0 won (624 sourced / 95 contacted / 1 proposal). Binding constraint
#   is ACTIVATION, not supply: the ~50 fresh PM leads sit in Sourced (never contacted) and 92 staged
#   outreaches are frozen ~19d on Kenneth's approval. Adding verticals pads an unworkable backlog.
#   Empty steer this run → NO BMW dispatch (same as W25). STR flag persists: Mercedes' 06-29 STR
#   state line has NO brief file — STR was never actually delivered (0 BMW STR runs either).
# REVIEWED 2026-07-12 (W28) by Rolls: NO new industries added (5th consecutive Rolls week;
#   Chairman held W28/W29 too). The send loop FINALLY moved — contacted 88→125 (+37, first real
#   activation since W24) — but 0 advanced past contacted, every row still intent 0, Stanton still
#   frozen at proposal (no ACV, unmoved since 06-30), and lambo (reply front door) dark since 07-03.
#   Constraint slid one notch downstream: from "nothing sends" to "things send, nothing comes back."
#   Fix is conversion + reply-handling, NOT supply. 636 sourced sit unworked; a complete 3-week PM
#   package has converted zero. Empty steer this run → NO BMW dispatch. Two structural cracks flagged
#   to Kenneth (both Kenneth-decisions, not queue entries): (1) NJ/NY gate starves PM of its best-fit
#   national-SFR targets, leaving HOA/condo NJ/NY PM that wants TriageLine not FrontDesk; (2) Chairman/
#   Spotter's unoccupied $3–8K/mo retainer tier — Aston positioning sprint is the highest-leverage move.
# Property management firms  [rolls 2026-06-20]
# Short-term rental (Airbnb/VRBO) management companies  [rolls 2026-06-20]
# Residential real estate brokerages — fresh-geo (NJ ex-Hudson + outer-ring NY; NOT Hudson/Manhattan)  [rolls 2026-06-20]  (CONSUMED 2026-07-28 → wiki/raw/agents/mercedes/2026-07-28-resi-brokerage-fresh-geo.md)

# Mortgage lending / loan origination
# Property management firms  (promoted into Rolls-steer block 2026-06-20)
# Short-term rental (Airbnb/VRBO) management companies  (promoted into Rolls-steer block 2026-06-20)
# [chairman 2026-10-13] HOLD on CRE brokerages — Rolls W41 freeze: no new vertical scan until ≥14 sends or 7 dials logged from one active chain (HPD Lapse PM / P&C / title+mortgage). Rolls to reassess at W42 rollup (~10-19) on send data. Uncomment when freeze lifts.
# Commercial real estate brokerages
Real estate appraisal firms
Real estate insurance agencies
Home inspection services
Real estate closing / settlement attorneys
Residential real estate brokerages
Title & escrow companies

# REORDERED 2026-06-13 by Rolls (weekly steer). BMW logs residential brokerages (Hudson +
#   Manhattan) MINED-OUT after 8+ runs and title cohort NEAR-EXHAUSTED at its named-DM+liveness
#   bar. Demoted both to the bottom. Promoted the cohorts BMW itself flags as healthiest-unworked:
#   mortgage (BMW: "reopen only via NMLS Consumer Access county bulk-pull"), property-management
#   tech-cohort ("enumerable"), and short-term-rental (greenfield, 0 prior runs). Scan these next.

## [chairman 2026-10-27] Spotter positioning steers � fold into next vertical brief
Three tactics from Spotter 10-26 FDE wave decode, to be woven into the next Auctus brief:
1. **"45-Day AI Operations Sprint"** � rename the first engagement offer using AWS's framing (time-boxed, scoped, hard end date). Deliverable: one agent in production + one runbook + one trained internal operator.
2. **"We don't do pilots"** � frame the first 30-day engagement as the pilot that goes live, pre-empting the POC objection. Modeled on Microsoft Frontier positioning.
3. **Knowledge-handoff deliverable** � "Operations Handoff Package" as a scope add-on: per-agent runbook + 60-min walkthrough. Pre-empts vendor-dependency objection. Sureflow and peers don't publish one.
These are positioning/copy tasks for Aston, not research tasks for Mercedes.
