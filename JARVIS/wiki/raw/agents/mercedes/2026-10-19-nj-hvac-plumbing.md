---
agent: mercedes
query: "Owner-run HVAC / plumbing contractors (NJ first, 2-15 techs): ENTRY + INVENTORY pass. Owner-name + phone source file, fit of the free 'leave with your number' call, incumbent tools, one cold-open line. Full AI-gap scan with Auctus-fit callout."
date: 2026-10-19
industry: Owner-run HVAC / plumbing contractors
sub_segment: NJ 8 ex-Hudson counties (Bergen, Essex, Middlesex, Monmouth, Morris, Passaic, Somerset, Union), NAICS 238220 shops with roughly 2-15 techs, where the owner is the NJ Master HVACR or Master Plumber licensee
steer: "[rolls 2026-10-18]: C-Suite W43 ICP 3 (os/auctus/csuite/2026-10-17-cso.md)"
lane_note: Outside the mode-A real-estate lane by design. This is a Rolls steer and exempt from the lifetime cap.
---

# Owner-run HVAC / plumbing (NJ): entry + inventory pass

VERIFY: (1) the HVAC 34% / plumbing 74% answered-by-a-person split is one vendor's customer base, reached only through secondary coverage, so it is internal-only until the gated report is read; (2) whether NJ requires the license number on the shop's vehicles and advertising, which is the cheapest shop-to-licensee join (not confirmed this pass); (3) the owner-pickup premise itself has 0 rows on tape, and the first 20 dials are the test.

**Two premises in the steer don't survive as written. Read these before anything else.**

1. **The free state file names the license holder but carries no phone.** NJ DCA's bulk roster search returns **6,683 active Master HVACR Contractors and 4,933 active Master Plumbers** (queried 2026-10-19). Its columns are name, license number, profession, type, status, city and state. There is no business name, no county and no phone. The download page states it outright: *"The Division of Consumer Affairs does not provide phone numbers for individual's license"*, and the results grid adds *"NOTE: You will NO longer get phone numbers in your download list."* The full-list download also sits behind a requester-login page, which this run did not create an account for. So the owner-direct phone has to come from GBP, the shop's own site or the van, never from the state. The roster's job is **verifying the owner name**, not sourcing.
2. **Q4 is not a demand surge this year.** EIA's 2026-10-06 Winter Fuels Outlook puts Northeast heating degree days at **4,331 for Nov-Mar, down 12% from last winter**. The fall-to-winter seasonal rise is still real (inference), but don't pitch "busiest winter yet". The dated trigger that *does* hold is new and better: **since 2026-10-01, Google Local Services Ads bills unanswered business-hours calls once the caller stays on the line past 20 seconds** [6][7][8]. A missed call now costs a shop the job *and* the lead fee.

What survives: the inventory is real (**2,056 employer shops in the 8 counties, 584 of them at 5-19 employees** [3]), the owner is legally an owner when they're the shop's licensee of record, and the "leave with your number" offer fits. Answering itself is now a commodity that every field-service suite sells, so the number has to be the product, not the receptionist.

## Restate

This is an entry and inventory pass, not a broad sweep. The question is whether Auctus can reach and book NJ HVAC/plumbing owners this week with the response-time / missed-call offer. Scope is NAICS 238220 (plumbing, heating and air-conditioning contractors) in the fleet's standard 8 ex-Hudson counties, at roughly 2-15 techs. That is a proxy of 5-19 employees in Census size classes, plus the top of the 1-4 class, which can't be split. The buyer is the owner who holds the license: under NJ law the business's licensee of record must own ≥10% of a plumbing business [10] or ≥1% of an HVACR business [9]. Gaps extend to electrical contractors (same license-portal structure: "Electrical Contractors" is a profession in the same bulk search) and to roofing/garage-door trades on LSA. Out of scope: PM, title, mortgage, accounting, IB/PE (steer says do not re-open).

## Answers to the four SCAN FOR questions

1. **Source file + yield.** NJ DCA mylicense bulk search [1]: 6,683 Master HVACR + 4,933 Master Plumber, all active, statewide, including out-of-state residents (page-one sample rows show NY and PA addresses). The file has no phone and no business name. 11,616 licensees against 3,500 NJ employer shops [3] means most licensees are not a shop's owner of record: they're employees, licensed but inactive in contracting, or out-of-state. **Yield for bmw:** go from shop to phone first (GBP/site), then confirm the owner by matching the name and license number against the roster. Census in-band universe is 584 shops at 5-19 employees in the 8 counties, plus an unknown slice of the 1,306 shops at 1-4. The W43 cap of 60 is ~10% of the 5-19 band, so supply is not the constraint.
2. **Offer fit.** Yes, with one change to Auctus's own kit. The pain is measurable. Invoca's July 2026 benchmark has a person answering **52%** of home-services calls overall, **34% in HVAC and 74% in plumbing** [4] (vendor customer base, n undisclosed, read via secondary [6]). CallRail's Jan 2025 benchmark says **14%** missed [5]. That spread comes from what each study counts (call-level vs lead-level), so **don't average them; quote neither to a prospect.** The number the free call produces is *their own*. **Kit gap:** `bin/auctus/response_meter.py` needs a lead-level CSV (`lead_id, received_at, first_touch_at, rep, source`). A trade shop has a **call log**. It needs a Class C adapter: missed inbound call → first outbound call to the same number = first touch. Without it, the Friday call has nothing to run on.
3. **Incumbents owning the budget line.** Jobber Receptionist answers calls and texts 24/7, books, texts back hang-ups, and logs transcripts. Quote drafting ("Receptionist Companion") is *coming soon* [11]. Its price is disputed: $29/mo add-on in two sources, $99 in one [12]. Housecall Pro's CSR AI is a separate add-on with no public price, on top of $59-$299/mo plans [12]. ServiceTitan sells voice agents through Contact Center Pro, quote-only, and has a native Follow Up screen for unsold estimates [12][13]. A long tail of AI receptionists runs $49-$497/mo [12]. **So answering is owned and cheap. Two things nobody sells to a 5-tech shop: the measured number, and reconciling LSA charges against the call log.**
4. **Cold-open line for an owner who picks up** (prospect-safe; it uses only the Google-announced rule):
   > "Quick one. Since October 1st, Google bills you for Local Services calls you don't pick up during business hours. Do you know how many of those you paid for last month?"
   If they don't run LSA: *"When you're under a sink and the phone rings, what happens to that call?"* Close on two dated slots: *"Twenty minutes Friday or Saturday, and you leave with your missed-call number off your own call log."*

## Top gaps (ranked, all buckets)

| # | Gap (workflow → buyer title) | Bucket | Pain (1-5) |
|---|---|---|---|
| 1 | **Missed-call recovery / call-back speed**: the owner-tech answers from the job site or lets it go to voicemail, and calls back at night. A person answers 34% of HVAC calls (vendor) [4][6], and a lead that isn't answered goes to the next result. | Make-more | 5 |
| 2 | **LSA missed-call charge reconciliation**: since 2026-10-01 the owner pays for unanswered business-hours calls over 20s [7][8]. Nobody matches LSA's charged-lead list against the phone log. A third-party estimate puts it at ~$230/mo for a 40-call, 70%-answer, $40-CPL shop [8] (estimated). | Tooling MISSING | 4 |
| 3 | **Unsold-estimate follow-up**: the owner or comfort advisor gives a replacement quote and makes one call or none. FSM native follow-up is "1-2 touches" per a vendor that sells the add-on [13] (unverified). | Make-more | 4 |
| 4 | **After-hours no-heat / no-water triage**: the owner's cell is the night line. They triage emergency vs. morning by voice, and every call wakes them. | Save-time | 4 |
| 5 | **Maintenance-agreement renewal + fall tune-up booking**: the office calls through a spreadsheet or whatever the FSM flags (inference: the cadence is manual below ~5 techs). | Make-more | 3 |
| 6 | **Municipal permit + inspection scheduling**: each NJ town runs its own UCC construction office, so the office manager files and books per town (inference; the fleet's 564-municipality ordinance work [prior briefs] shows the variance). | Save-time | 3 |
| 7 | **Rebate / incentive paperwork on heat-pump and boiler jobs**: the owner or office assembles utility/program forms (program specifics not researched this pass). | Save-time | 3 |
| 8 | **FSM overbuy / underuse**: 2-15-tech shops either pay for a ServiceTitan tier they can't run (quote-only pricing [12]) or run QuickBooks plus paper (inference). | Tooling BROKEN | 3 |
| 9 | **Review response + GBP upkeep**: the owner ignores reviews because there's no time, and callback complaints sit unanswered. | Make-more | 2 |

### Bucket counts
- **Make-more:** 4 (gaps #1, #3, #5, #9)
- **Save-time:** 3 (gaps #4, #6, #7)
- **Tooling MISSING:** 1 (gap #2)
- **Tooling BROKEN:** 1 (gap #8)

## Why these (evidence)
- **Inventory:** 3,500 NJ employer establishments in 238220; **2,056 in the 8 counties**; size split 1,306 (1-4) / 373 (5-9) / 211 (10-19) / 119 (20-49) / 30 (50-99) / 4 (100+) [3]. Prospect-safe: no (internal sizing).
- **Licensees:** 6,683 active Master HVACR, 4,933 active Master Plumber; fields name / license # / city / state; no phone [1]. Internal-only.
- **Owner = licensee of record:** plumbing ≥10% ownership (N.J.S.A. 45:14C-2) [10]; HVACR ≥1% since the 2018 amendment, effective 2018-10-04 [9]. A shop's bona fide rep is legally an owner. Not every licensee is a rep.
- **Answer rates:** 52% overall / 34% HVAC / 74% plumbing answered by a person; of answered calls, 38% are leads and 45% of those convert on the call [4][6]. **Internal-only: one vendor's customer base, single source for the trade split.**
- **LSA billing change:** announced 2026-08-24, effective 2026-10-01, business-hours unanswered calls over 20s are billable; IVR clock starts after the key press; repeat calls within 15 days are charged once [6][7][8]. **Prospect-safe.**
- **Demand:** Northeast HDD 4,331, -12% YoY; heating-oil households pay ~21% more, prices +30% [2]. Prospect-safe as a fact; don't use it as a hook.
- **Incumbents:** Jobber Receptionist live, quote drafting not yet [11]; HCP CSR AI add-on; ServiceTitan Contact Center Pro + Follow Up screen [12][13].

## Product hypotheses
- **Gap 1 + 2: "Missed-Call Number"**: Auctus pulls 30 days of the shop's call log plus the LSA lead report and returns three numbers: calls missed in business hours, median minutes to call back, and LSA charges on calls nobody answered. Pitch to the owner/licensee. It replaces "I think we get most of them." ACV: the free call produces the number, and the $2,499 Diagnostic (ratified) is the paid version. Why now: the LSA billing change went live 2026-10-01.
- **Gap 3: "Estimate Chase"**: multi-touch follow-up drafts on every open replacement quote over 48h old, sent from the owner's own number/email. Pitch to the owner or comfort advisor. It replaces the one callback that never happens. ACV: Build tier, unpriced (unratified, internal-only). Why now: FSM-native follow-up is thin at this tier (vendor claim, unverified), and Jobber's quote companion isn't shipped [11].
- **Gap 4: "Night Line Triage"**: after-hours answering that sorts emergency from morning and wakes the owner only for the former. Pitch to the owner. Replaces the cell phone on the nightstand. ACV: commodity ($29-$497/mo in market [12]). **Don't build it; recommend the shop's own FSM add-on and measure it.**

## Where I'm uncertain
- **Owner pickup rate is unmeasured.** The CSO picked this ICP because the "owner answers by structure", and that has 0 rows on tape. Plumbing's 74% answer rate vs HVAC's 34% [4] suggests **plumbing shops answer and HVAC shops don't**. If it holds, it cuts both ways: plumbing owners are easier to reach but have less pain, HVAC owners have more pain and are harder to reach.
- **LSA share is unknown.** No figure for how many 5-19-employee NJ shops run LSA. Gap 2's hook only lands on those that do. The fallback opener covers the rest.
- **Shop-to-licensee join.** The roster has no business name. The cheapest join is the license number printed on the van, site or ads; whether NJ requires that wasn't confirmed this pass (VERIFY #2).
- **Census proxy.** Employees ≠ techs, and 2022 CBP is three years old. The 1-4 class mixes solo operators (out of band) with 2-3-tech shops (in band).
- **Not researched:** NJ heat-pump/utility rebate program mechanics (gap 7), permit volumes by town (gap 6).

## Auctus-fit callout

**In-envelope today (<$50k ACV, <60-day ship, no in-house AI team needed):**
- Gap 1 (Missed-Call Number): it's the response-time meter on a different input. The ratified Diagnostic price applies. It ships this week once the call-log adapter exists.
- Gap 2 (LSA charge reconciliation): a deterministic join of two exports the owner already has. It's the most concrete dollar number Auctus can show on a free call.
- Gap 3 (Estimate Chase): a Build, drafts only, same pattern as insurance quote follow-up.

**Out of envelope today but worth tracking:**
- Gap 4 (night-line answering): commoditized and owned by the FSMs. Auctus only measures it.
- Gap 8 (FSM migration/rescue): an implementation project, over 60 days, and needs vendor partnerships.
- Gaps 6-7 (permits, rebates): they need per-town and per-program research Auctus hasn't done.

**Recommended wedge:** Lead every owner call with **Gap 2's line (the LSA charge) and close on Gap 1's number** ("leave with your missed-call count"). Run the Diagnostic as gaps 1+2 measured off their own exports, and expand into Gap 3 (Estimate Chase) as the first Build. Sell the measurement, never the receptionist: the receptionist is $29 from Jobber.

**Falsifier + kill check (2026-10-24):** dial the first 20 owner-direct numbers bmw verifies. If **owner pickups are under 3 of 20** (the CSO's brokerage baseline is 6/27, about 22%), the "owner answers by structure" premise is dead for this ICP. If **0 free calls are booked from ≥5 owner conversations**, the LSA line didn't land and the segment drops to email-only.

## Next pass
- **Before Wednesday's dials (stark/anvil, Class C, ~1 hour):** a call-log adapter for `response_meter.py` (missed inbound → first outbound to the same number), plus an LSA charged-lead join. Without it, the Friday call promises a number Auctus can't compute.
- **bmw re-run:** the 10-18 HVAC dispatch returned **0 rows**, because WebSearch/WebFetch were denied in its don't-ask mode (`areas/auctus/bmw/2026-10-18-.../brief.md`). Re-run it with web tools allowed, working from GBP to phone and then the roster, with the license number on the site/van as the join. Wed-Thu dials have no inventory until this runs.

## Sources

Accessed 2026-10-19. Tiers: **primary** (gov, association survey, SEC filing), **trade** (industry press), **vendor** (vendor blog, use with caution).

1. **NJ Division of Consumer Affairs, mylicense bulk verification search.** https://newjersey.mylicense.com/Verification_Bulk/Search.aspx?facility=N. Queried 2026-10-19 with profession HVACR / type Master HVACR Contractor / Active → 6,683, and Master Plumbers / Master Plumber / Active → 4,933 (grid item counts). Columns observed on the grid; no-phone notice quoted. The full-list download redirects to a requester login, which wasn't used. Tier: primary.
2. **EIA, Winter Fuels Outlook 2026-27, 2026-10-06.** https://www.eia.gov/outlooks/steo/report/perspectives/2026/10-winterfuels/article.php. Northeast HDD -12%, heating-oil spend +21%. Tier: primary.
3. **US Census Bureau, County Business Patterns 2022, county file.** https://www2.census.gov/programs-surveys/cbp/datasets/2022/cbp22co.zip. NAICS 238220, NJ (FIPS 34), 8 counties summed locally. Tier: primary.
4. **Invoca, 2026 Home Services Lead Conversion Benchmarks (July 2026).** https://invoca.com/reports/the-invoca-home-services-lead-conversion-benchmarks-report-2026. Gated; figures read via [6]. Tier: vendor.
5. **CallRail small-business benchmark, Jan 2025** (via secondary summaries; primary not opened). Home services 14% missed. Tier: vendor, next-pass verification.
6. **PPC Land, "Invoca packages AI agents as Google bills missed LSA calls over 20 seconds," 2026-10-06.** https://ppc.land/invoca-packages-ai-agents-as-google-bills-missed-lsa-calls-over-20-seconds/. Tier: trade.
7. **Search Engine Roundtable, "Google To Charge For Missed & Subsequent Calls On LSAs."** https://seroundtable.com/google-lsa-missed-subsequent-calls-41940.html. Tier: trade.
8. **Relevant Audience / PPC Land / Search Engine Watch coverage of the LSA change.** https://www.relevantaudience.com/google-ads-en/google-lsa-missed-call-charges-october-2026/ ; https://ppc.land/google-lsa-advertisers-face-missed-call-charges-from-october-1/. The $230.40 example is a third-party calculator. Tier: trade.
9. **NJ HVACR bona fide representative 1% ownership (2018 amendment, effective 2018-10-04).** https://njlaw.rutgers.edu/collections/njleg/2018/2018-125.pdf ; implementing rule proposal https://njconsumeraffairs.gov/Proposals/Pages/HVACR-06172019-proposal.aspx. The chapter number was read off the search index and is unverified. Tier: primary.
10. **N.J.S.A. 45:14C-2 (definitions), 10% bona fide representative.** https://us.vlex.com/vid/definitions-661184605 ; N.J.A.C. 13:32-1.3 https://www.law.cornell.edu/regulations/new-jersey/N-J-A-C-13-32-1-3. Tier: primary (via secondary host).
11. **Jobber, AI Receptionist feature page.** https://www.getjobber.com/features/ai-receptionist/. Tier: vendor.
12. **Pricing round-ups:** https://contractortoolstack.com/software/housecall-pro/pricing/ ; https://pipelineon.com/blog/ai-receptionist-contractor/ ; https://blog.fastbots.ai/best-ai-tools-for-home-service-businesses/. Tier: vendor.
13. **ServiceTitan Follow Up / unsold estimates:** https://www.wrk.com/blog/how-to-automate-dispatch-scheduling-and-follow-ups-in-servicetitan ; https://ustechautomations.com/resources/blog/how-to-home-services-estimate-follow-up-2026. The second sells a competing add-on. Tier: vendor.

### Triangulation notes
- **LSA bills missed calls from 2026-10-01**: [6][7][8] are three independent trade outlets citing the same 2026-08-24 Google advertiser notice. Confirmed. The Google notice itself wasn't opened.
- **Answer rates**: [4] via [6] (52/34/74) vs [5] (14% missed). They disagree because they measure different things: person-answered share of all calls vs missed share of leads. Surfaced, not averaged. Neither is prospect-safe.
- **No phone in the state file**: the portal states it twice [1] (download page + results grid). Confirmed on the primary.
- **Ownership thresholds**: plumbing 10% is consistent across statute, rule and 1997 bill text [10]. HVACR 1% comes from a single statutory source [9]. The licensee-as-owner inference holds for the shop's licensee of record only.
- **Q4 demand**: the steer's "Q4 heating-season demand" premise is refuted on the YoY reading by [2]. The seasonal rise within the year is still inference, with no dated source this pass.
