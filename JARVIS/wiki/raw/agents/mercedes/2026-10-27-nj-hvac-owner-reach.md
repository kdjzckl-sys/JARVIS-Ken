---
agent: mercedes
query: "Owner-run HVAC / plumbing (NJ 8 ex-Hudson, 3-7 techs): OWNER-REACH + LSA PRESENCE follow-on. Where the owner's reachable number lives, how to tell LSA advertisers from public data, the one-line ask for a non-owner who answers. One page, no new inventory, no copy."
date: 2026-10-27
industry: Owner-run HVAC / plumbing contractors
sub_segment: NJ 8 ex-Hudson counties, NAICS 238220, 3-7 techs; the 23 bmw 2026-10-20 leads as the test set
steer: "[rolls 2026-10-25]: follow-on to mercedes 2026-10-19-nj-hvac-plumbing.md"
lane_note: Outside the mode-A real-estate lane by design. Rolls steer, exempt from the lifetime cap.
scope_note: The weekly prompt asks for a full AI-gap scan; the Rolls steer narrows it to three reach questions on a gap set already scanned 10-19. The steer is the more specific instruction and wins. The gap table below covers only the reach/LSA layer, not a re-scan.
---

# Owner-run HVAC / plumbing (NJ): owner reach + LSA presence

VERIFY: (1) the prefix read below shows *original* carrier assignment only; number porting can move a landline number to a cell and back, so "wireless" is a lead, not proof of an owner cell; (2) whether the Google search "Sponsored · Get competitive quotes" unit lists *all* LSA advertisers in a town or a ranked subset (observed once, headless, 2026-10-26 ET); (3) the 10-19 falsifier has **0 rows on tape**, so owner pickup is still unmeasured.

**Three answers, then the one reversal.**

1. **There is no free public source for an owner's direct line at 3-7 techs. The published number *is* the reach, and 19 of 23 are not cell numbers.** I ran every bmw 10-20 phone through the NANP prefix/thousands-block registry (localcallingguide.com, which mirrors the industry LERG/NPAC block data): **13 are Verizon NJ wireline (ILEC), 6 are CLEC/VoIP blocks (Bandwidth.com ×2, CSC Voice ×3, Onvoy ×1), 4 are Verizon Wireless** (Allure, Continental, Force, Above and Beyond). Two of the four wireless rows (Force, Above and Beyond) already show an office layer on BBB, so a cell number does not mean the owner answers. The other sources don't help: NJ DCA's roster carries no phone [10-19 brief]; NJ's free business-name search returns 5 fields (name, entity ID, city, type, date) with no phone and no officers, and the officer list sits in a paid per-entity report [3]; BBB gives the owner's name and the main line [bmw 10-20]. The Google Business Profile call button and the LSA "Get phone number" both serve **Google forwarding numbers** that route to the shop line [4][5]. So none of them reveals a second number.
2. **LSA presence is readable from one public surface: the Google search results page itself.** A headless search for `plumber near Hackensack NJ` (2026-10-26 ET) returned a **"Sponsored · Plumbers | Hackensack · Get competitive quotes"** unit with 3 advertisers (Dr. Drip Plumbing and Heating, Arctic Plumbing & HVAC, Roto-Rooter), a "Get phone number" button instead of a visible phone, and "Show more". That unit is the LSA ad. Lanzo (bmw rank #1, Hackensack) was **not** in it and ranked only through organic and Yelp results. The legacy LSA directory URL (`google.com/localservices/prolist`) now returns **HTTP 410 Gone** to both WebFetch and a real browser. **Method for bmw:** for each lead's home town, run `plumber near <town> NJ` and `heating repair near <town> NJ`, expand "Show more", and record every advertiser name. Shop in list = LSA advertiser. That is ~2 queries × ~20 towns. My browser hung on the expand click, so plan for it to be fragile.
3. **The ask for a non-owner who answers:**
   > "Is Doug around, or is he on a job? I'm calling about the Google calls, the ones Google now bills for when nobody picks up. When's the best time to catch him, before 8 or after 5?"
   It names the owner (BBB gives the first name), gives a reason that is the owner's money and not a pitch, and asks for a **time**, not a transfer. That's because gatekeeper transfers have gone 0 for 29 on tape [CSO 10-17]. Log the time they give as the next dial.

**Reversal: the LSA signal bmw searched for no longer exists.** bmw 10-20 counted "1 of ~110 sites showed a Google Guaranteed badge" and concluded LSA share was unknown. Google **retired the Google Guaranteed, Google Screened and License Verified badges** and replaced them with a single **Google Verified** badge, announced 2025-08-21, effective 2025-10-20 [1][2]. Google's own help page dates the end of the guarantee to 2025-11-07 [2]. A site still showing the green badge is stale marketing, not an LSA signal. The 1-of-110 number tells you nothing about LSA share. Re-measure it with the search-page method above.

## Restate

This is a reach pass on a segment already scanned and sourced. The 10-19 brief found the gaps, bmw 10-20 found 23 leads, and aston and cruise wrote copy and staged it. The open problem is reaching the owner and qualifying for the LSA opener. Test set: the 23 bmw leads. No new inventory, no copy, no gap re-scan. Electrical contractors and the roofing/garage-door LSA trades take the same method unchanged.

## Top gaps (ranked, all buckets)

These are scoped to the reach layer and add to the 10-19 table; they don't replace it.

| # | Gap (workflow → buyer title) | Bucket | Pain (1-5) |
|---|---|---|---|
| 1 | **LSA charge blindness**: the owner pays for unanswered LSA calls over 20s since 2026-10-01 [10-19 brief], but the LSA call number is a Google forwarding number [5], so the shop's own phone bill doesn't show which calls were Google's. Only the LSA lead inbox (with recordings, US only [5]) does. | Tooling MISSING | 4 |
| 2 | **Single-line shop phone**: at 3-7 techs, 19 of 23 published lines are wireline/VoIP blocks (this run). Whoever is near the desk answers, or nobody does. Of self-employed owners who use a personal mobile for business, 93% have missed business calls, and 17% miss them twice a week or more (UK, 2020, not trades-specific [6]). | Make-more | 4 |
| 3 | **No call log on the free GBP surface**: GBP "call history" is experimental, available to select US/CA businesses, and keeps 45 days [4]. Most owners don't have a missed-call count. | Tooling MISSING | 3 |

### Bucket counts
- **Make-more:** 1 (gap #2)
- **Save-time:** 0
- **Tooling MISSING:** 2 (gaps #1, #3)
- **Tooling BROKEN:** 0

## Why these (evidence)
- **Carrier mix of the 23 published lines:** ILEC 13 / CLEC-VoIP 6 / wireless 4. Among the 14 reach≥3 rows: ILEC 9, CLEC 3, wireless 2 (Allure, Continental). From a prefix + thousands-block lookup run 2026-10-27 [7]. Internal-only.
- **No phone in the state sources:** DCA roster [10-19 brief, primary]; NJ free entity search returns 5 fields [3] (secondary summaries of the portal; the portal wasn't opened this pass).
- **LSA calls ride Google forwarding numbers:** "Call from Google" whisper, dynamic number, recordings in the lead inbox [5]. GBP call-button forwarding is the same pattern [4].
- **Badge retirement:** SERoundtable 2025-08-21 (effective 2025-10-20) [1]; Google support (guarantee discontinued 2025-11-07) [2]. The sources disagree on the date. Both dates are a year past, so the conclusion holds either way.
- **LSA unit on the results page:** observed directly once (Hackensack, plumber, 3 advertisers + "Show more") [8]. Single observation, unverified as exhaustive.

## Product hypotheses
- **Gap 1 + 3, "LSA Charge Check"**, the 10-19 Missed-Call Number with a second input: the owner exports the LSA lead report (charged/missed flags plus recordings), and Auctus matches it against the shop's call log. Pitch to the owner. It replaces the guess at what Google billed for. ACV: it's the free call's number, and the $2,499 Diagnostic (ratified) is the paid version. Why now: the 2026-10-01 billing rule. **No new build. It's the same adapter the 10-19 brief asked stark for.**

## Where I'm uncertain
- **Porting.** Prefix data shows the block's original carrier. A ported number reads as its old carrier. 4/23 wireless is a floor for cell-routed lines, not a count. Calls forwarded from the shop line to the owner's cell can't be seen from outside at all (inference: common at this size, unmeasured).
- **CLEC/VoIP rows.** Bandwidth, Onvoy and CSC Voice blocks back VoIP and call-tracking products (inference). Those 6 lines may already ring a softphone or an answering service. Ask on the call.
- **LSA list completeness.** One search, one town, one trade, no "Show more" expansion captured. Google may rank and cap the unit by budget or proximity (unverified). A shop absent from the top 3 may still advertise.
- **Ads Transparency Center** lists Search advertisers by name and location [9]. Whether it covers LSA wasn't checked. Try it before building a SERP sweep.
- **Tape.** The 10-19 falsifier (dial 20 owner numbers by 10-24) produced **0 HVAC rows** in `areas/sales-trainer/ground-truth/calls.jsonl` (99 rows, 0 plumbing/HVAC). The kill check passed with no data. It wasn't failed and it wasn't met.
- **Copy drift (QA, out of scope):** cruise's 10-22 Lanzo email sells "the after-hours call layer … it picks up", which is the receptionist the 10-19 wedge said not to sell ($29 from Jobber). Flagged to Rolls, not rewritten.

## Auctus-fit callout

**In-envelope today (<$50k ACV, <60-day ship, no in-house AI team needed):**
- Gap 1 + 3 (LSA Charge Check): a deterministic join of two exports the owner already has, and the free call's number. It's in envelope once the call-log adapter exists.
- Gap 2 isn't sold. It's the reason the dial list needs a time-of-day field (catch the owner before 8 or after 5).

**Out of envelope today but worth tracking:**
- A paid line-type/carrier API (e.g. live porting status) would turn the floor into a count. That's a cost decision, not a research one.

**Recommended wedge:** Unchanged from 10-19: open on the LSA charge, close on the owner's own missed-call number. Two changes. **First, qualify LSA before the dial, with the search-page sweep** (a stale badge on the site is not a signal). **Second, when someone else answers, get a callback time, not a transfer.** Dial order: the 2 wireless reach≥3 rows (Allure, Continental) and Bobby Van (owner-answered review) first, then the rest of the reach≥3 rows. Log owner / gatekeeper+time / voicemail on every dial.

**Falsifier + kill check (2026-11-07):** 20 logged dials on this list. If owner pickups are under 3 of 20, including callbacks at the time the gatekeeper gave, owner-reach by phone is dead for this ICP and it moves to email-first (Lanzo-style published owner addresses, 12 of 23 rows). If the LSA sweep finds **under 4 of 23** leads advertising, the LSA opener becomes the fallback line and the "under a sink" opener leads.

## Next pass
- **bmw (Class C, no model judgment needed):** the LSA sweep over the ~20 lead towns, recorded as `lsa: yes/no/unknown` plus the date seen. Add `line_type` from the prefix script (`%TEMP%/merc/prefix.py`, ~1 minute for 23 rows).
- **rolls:** reconcile the cruise 10-22 copy with the measurement-not-receptionist wedge before those 4 send.

## Sources

Accessed 2026-10-26/27. Tiers: **primary** (gov, regulator, platform's own documentation, direct observation), **trade** (industry press), **vendor** (vendor blog, use with caution).

1. **Search Engine Roundtable, "Google To Replace Local Service Ads Badges With One Verified Badge," 2025-08-21.** https://seroundtable.com/google-verified-local-service-ads-badge-39975.html. Guaranteed/Screened/License Verified → Google Verified, effective 2025-10-20, Money Back Guarantee discontinued. Tier: trade.
2. **Google support, "The Google Guarantee."** https://support.google.com/assistant/answer/7549288?hl=en. Guarantee and badge discontinued effective 2025-11-07 (read via search summary). Corroborated by https://footbridgemedia.com/marketing-tips/google-guaranteed-going-away and https://www.ciwebgroup.com/blog/google-replaces-google-guaranteed-with-the-new-google-verified-badge--what-contractors-need-to-know. Tier: primary + vendor.
3. **NJ DORES free Business Name Search (fields), via** https://secure.www.zenbusiness.com/new-jersey-business-search/ and https://cobaltintelligence.com/secretary-of-state/new-jersey-business-search. 5 fields; officers/address only in the paid report. Portal (njportal.com/DOR/BusinessNameSearch) not opened, so next-pass verification. Tier: vendor.
4. **Google Business Profile call history.** https://support.google.com/business/answer/9688285. Experimental, select US/CA, forwarding number, 45-day retention. Tier: primary.
5. **Google Local Services, "Manage leads and jobs."** https://support.google.com/localservices/answer/6224859. "Call from Google," dynamic forwarding number, phone-lead recordings (US). Tier: primary (read via search summary).
6. **Moneypenny, self-employed personal-mobile study (UK, 2020, n=500).** https://resources.moneypenny.com/blog/new-study-over-three-quarters-of-self-employed-people-use-personal-mobiles-for-business. 77% always used a personal mobile; 93% of those missed business calls. Not US, not trades: directional only. Tier: vendor.
7. **Local Calling Guide prefix/thousands-block XML** (NANP block assignments). https://localcallingguide.com/xmlprefix.php?npa=201&nxx=488 (×23, one per lead). company-type I/C/W. Tier: primary-adjacent (mirrors industry assignment data).
8. **Direct observation: Google Search, "plumber near Hackensack NJ," headless Playwright, 2026-10-26 ET.** LSA "Sponsored · Get competitive quotes" unit, 3 advertisers. `google.com/localservices/prolist` returned 410. Tier: primary (observation, n=1).
9. **Google Ads Transparency Center.** https://support.google.com/adspolicy/answer/13733850. Advertiser search by name/location; LSA coverage unchecked. Tier: primary.

### Triangulation notes
- **Badge retired:** [1] trade, [2] Google, plus two vendor posts. They agree on the replacement and disagree on the date (10-20 vs 11-07 2025). Surfaced, not reconciled. Either date makes the bmw badge check obsolete.
- **No owner-direct number in public sources:** DCA [10-19, primary], NJ entity search [3], BBB/GBP [bmw 10-20; 4]. Four independent surfaces, same answer. Confirmed.
- **Owner-cell share at 3-7 techs:** single directional source [6] plus this run's prefix floor (4/23). Not triangulated. Unverified.
