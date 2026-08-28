# Goal: A worked Fortune 100/500/1000 target list for PropSignal and Wall Street OS, with named decision-makers and a business-unit entry point per account
owner: bmw
verify: mercedes
gate: checklist
status: active
review: once
created: 2026-08-27
deliverable: areas/auctus/enterprise-targets/fortune-target-list.md

## Context for the loop

The v1 list is already written and delivered (2026-08-27). It names 67 accounts across
both products, tiered, with a business-unit entry point and a disqualifier per row.
**Do not rebuild it.** Your job is to deepen it, in the order below.

The core strategic finding v1 established, which every later pass must respect:

- Neither product is enterprise-sellable at the corporate level in 2026. SOC 2 Type 2 is a
  contract prerequisite at most Fortune 500/1000 procurement, and PropSignal currently
  bypasses RLS with no app auth (7 open P0s) while Wall Street OS's cross-layer join has
  never fired (0% join rate, 65% of DPI weight unreachable).
- The motion that works now is the **business-unit pilot** — a homebuilder division land
  office or an insurance broker's corp-dev team, buying under the procurement threshold.
- Institutional SFR (Invitation Homes, AMH, Progress, Tricon) is **dead for 2026** and must
  stay killed unless INVH quarterly guidance flips back to net buyer.

## Scope

**One night only.** `JARVIS-Pause-Enterprise-Goal` (one-shot scheduled task, 2026-08-28 07:45)
flips this goal to `paused` after tonight's run. The goal-runner has no expiry field, and
this checklist contains items only Kenneth can close, so left active it would be driven
every night forever at ~$8/night — the stuck-loop the goals README warns about. To resume,
set `status: active`.

## Financial qualification standard

A lead is qualified only when BOTH sides of the money are named and defensible:

- **Their side** — what the buyer earns or saves, with the arithmetic shown and every
  modelled input labelled as an assumption.
- **My side** — the first-contract ACV, priced against a *named* comparable
  (Grata / Sourcescrub / DealCloud for corp-dev; Regrid / CoStar Land / Lightbox for land
  data; per-seat agent tooling at $75/seat/mo), booked at the LOW end of the band so
  pipeline math is never inflated.

An account with no defensible economics on both sides is loaded `disqualified` with the
reason recorded — never silently dropped, so nobody re-adds it in three months.

## Objectives

- [x] Build the tiered v1 list — 67 accounts, both products, entry point + disqualifier per row
- [x] Verify Fortune 2026 ranks for every account where a rank is asserted
- [x] Identify and kill the target sets that look right and are actually dead (SFR, bulge bracket, Roper, Compass)
- [x] Financially qualify every account — customer-side ROI + my-side ACV against a named comparable
- [x] Load all 67 into the Auctus pipeline via `bin/auctus/load-enterprise-targets.py --apply` — 40 qualified, $1.33M weighted at low-end ACV, 10 disqualified recorded, 17 partner/exit track
- [x] Guard the dial queue — `boutique-filter.py` now skips `source: enterprise:*` so these never reach the daily call sheet once BMW verifies phones
- [x] Fill every `F1000*` row with a verified Fortune 1000 rank and revenue, or mark it definitively off-list
- [x] For the five priority accounts, find the named decision-maker — title, and a direct phone or verified email — through the normal BMW verification gate. No fabricated contacts, no padding. All five found 2026-08-28 (see sub-items) — every one lands at PARTIAL gate status (name + phone verified, email unverified in all five cases), not outreach-ready. That gap is what the next two objectives (economics pressure-test, warm-path mapping) exist to close before draft outreach.
  - [x] Arthur J. Gallagher — David Bauer, VP M&A Northeast & Mid-Atlantic Regions. 2026-08-27: found, MODERATE confidence — see fortune-target-list.md §5. Branch phone (518) 869-3535 verified live; title from aggregator data only, email is an unverified pattern guess. Not outreach-ready yet.
  - [x] D.R. Horton — division land acquisition manager, one NJ/NY/PA-reachable division. 2026-08-27: found, MODERATE confidence — see fortune-target-list.md §5. Sarah Rietmulder, Director of Land Acquisition, Eastern PA Division; branch phone (215) 375-5075 verified live via two sources; title from aggregator/LinkedIn-post data only, email is an unverified pattern guess. Not outreach-ready yet.
  - [x] Marcus & Millichap — private client group / research leadership. 2026-08-27: found, MODERATE-HIGH confidence — see fortune-target-list.md §5. John Chang, SVP / Chief Intelligence & Analytics Officer (research & advisory leadership). Corporate HQ phone (818) 212-2250 confirmed live on marcusmillichap.com's own office page AND independently by an aggregator as his direct contact number; title confirmed on the company's own leadership bio page (primary source, stronger than the aggregator-only titles on the two prior entries). Email is an unverified pattern guess. Not outreach-ready yet.
  - [x] Republic Services — corporate development lead. 2026-08-27: found, MODERATE-HIGH confidence — see fortune-target-list.md §5. Brian Bales, EVP & Chief Development Officer, Republic Services; corporate HQ phone (480) 627-2700 confirmed on the company's own SEC 10-K cover page; title confirmed on Republic Services' own investor-relations bio page plus 3 aggregator cross-confirmations. Email unverified — pattern itself is contested across sources, do not guess. Not outreach-ready yet.
  - [x] One F1000 builder (Century Communities, Dream Finders, or M/I Homes) — land acquisition lead. 2026-08-28: found, MODERATE confidence — see fortune-target-list.md §5. Thomas S. Lofquist, VP Land, M/I Homes (company-wide, not division-level); corporate HQ phone (614) 418-8000 verified live across 5 independent sources; title from two aggregator sources only (M/I Homes' own investor-relations officer listing doesn't cover this role — it's below Section 16 officer level), email is an unverified pattern guess. M/I Homes has no NJ/NY/PA presence, unlike the D.R. Horton row — HQ is the only verified number. Not outreach-ready yet.
  - Note: free WebSearch/WebFetch hit paywalls on ZoomInfo/RocketReach for phone/email on every name found. Title is usually findable free; direct phone/email usually isn't without a paid data seat or a live call to the branch asking for the person by name.
- [x] For each of the five, pressure-test the loaded economics against a real source — replace every modelled assumption in the deal notes (commission rates, per-division land spend, EBITDA turns avoided) with an evidenced figure, or mark it explicitly unverifiable. The ACV bands are priced off comparables, not off these buyers' actual budgets; find one real budget datapoint per account. All five sub-items below are done AND independently verified present in `areas/auctus/lambo/deals.json` (2026-08-28) — Gallagher, Marcus & Millichap, and M/I Homes were already correctly persisted from the prior run; D.R. Horton and Republic Services were re-applied this run per the FLAG below (same evidenced figures already cited in the sub-items, no new research needed) and confirmed via a fresh Python read of the file, not the Edit tool's own success claim.
  - [x] Republic Services — 2026-08-28: DONE. Republic Services' notes field had zero quantified "their side" economics (unlike the other four, which at least had modelled dollar math). Found a real, primary-source figure via their own Q2 2026 earnings call (2026-08-13 transcript, fool.com): company invested $860M in acquisitions through H1 2026 and guides to "more than $1.2 billion in value-creating acquisitions in 2026" company-wide. Cross-checked against the earlier Brian Bales bio figure (~$100M/yr, tied specifically to his tuck-in/local-hauler scope) — flagged explicitly that these are two different scopes and may not be comparable; did not conflate them. Updated `areas/auctus/lambo/deals.json` → `ent-republic-services.notes` with the evidenced figures, the scope caveat, and an explicit UNRESOLVED note (tuck-in-specific 2026 spend vs. the $1.2B company-wide figure needs the 10-K M&A footnote or an IR follow-up to isolate — not found in this pass, not fabricated).
  - [x] Arthur J. Gallagher — 2026-08-28: DONE. The "~10x" multiple was a modelled assumption; found it evidenced on AJG's 2026-07-30 Q2 2026 earnings call (transcript: fool.com) — CFO Doug Howell put US retail/benefits tuck-ins at ~9x EBITDA, Q2 2026 blended average 11.3x (synergy-heavy), "down below 11 times, 10 times" ex-synergies, down from a prior 15-17x EBITDAC seller-market peak. The original ~10x sits inside this real range, so the arithmetic holds. Also pulled real Q2 2026 activity (7 tuck-ins closed, ~$63M annualized revenue; 30+ term sheets in pipeline, ~$500M annualized revenue; ~$10B M&A capacity over two years) to back the "standing, funded operation" claim beyond the 2024 deal count. Updated `areas/auctus/lambo/deals.json` → `ent-arthur-j-gallagher.notes` with the evidenced figures and an explicit UNRESOLVED flag: AJG does not disclose a proprietary-sourced-vs-auction multiple split, so the "one turn of EBITDA saved by avoiding an auction" savings mechanic is still a modelling assumption, not a disclosed figure — the multiple is evidenced, the savings mechanism is not.
  - [x] D.R. Horton — 2026-08-28: DONE. Found the real division count and spend base via primary sources: D.R. Horton's FY2025 10-K (SEC filing dhi-20250930, confirmed via stocktitan.net's filing excerpt) states 92 separate homebuilding operating divisions across 126 markets/36 states as of 2025-09-30 — replacing the modelled "~100 divisions" assumption. COO Michael Murray stated on the 2025-10-28 Q4 FY2025 earnings call (fool.com transcript) that FY2025 "homebuilding investments in lots, land and development totaled $8.5 billion." $8.5B / 92 divisions = ~$92M/division/year, HIGHER than the modelled $50-60M range — the spend base was understated, not inflated, so the pitch is conservative on this input. The "2% price edge" remains UNEVIDENCED — no DHI disclosure states or implies a quantified per-unit land-cost savings figure; the only on-call land-strategy commentary (Paul Romanowski) was qualitative ("relationships with land developers," "favorable opportunity to renegotiate on terms"), not a priced edge. Updated `areas/auctus/lambo/deals.json` → `ent-d-r-horton.notes` with the evidenced figures and an explicit flag to keep the 2% labelled as an assumption in any outreach, never cited as DHI-sourced.
  - [x] Marcus & Millichap — 2026-08-28: DONE. The modelled "2-3% commission" was checked against M&M's own disclosed company-wide average commission rate — 1.75% in Q1 2026 (down 11bps YoY on mix shift toward larger, lower-rate deals; source: M&M Q1 2026 preliminary results, ir.marcusmillichap.com, 2026-05-07). The real figure is BELOW the modelled band: at 1.75%, a $5M transaction grosses ~$87.5k, not the modelled $100-150k — corrected downward per the low-end pricing standard. Also pulled real Q2 2026 figures (earnings call transcript, fool.com, 2026-08-06): 1,575 investment sales professionals at quarter-end (vs. the modelled ~1,700, off by ~7%), and Private Client Market ($1-10M deal band, the exact segment this row targets) revenue of $106M in Q2 2026 alone, +14% YoY; company-wide transactions-per-agent up 9-10% YTD. Updated `areas/auctus/lambo/deals.json` → `ent-marcus-millichap.notes` with the evidenced figures and an explicit UNRESOLVED flag: no disclosure isolates a private-client-specific commission rate (1.75% is a company-wide blend, and smaller deals typically carry higher rates) or ties the 9-10% productivity gain to any specific tooling driver — the "one incremental listing per agent" lift is still a modelling assumption, not observed.
  - [x] M/I Homes — 2026-08-28: DONE. The "2-3% price edge on a $5M parcel" was an illustrative single-parcel example with no company-wide anchor. Found a real primary-source spend base via M/I Homes' FY2025 Form 10-K (SEC EDGAR, mho-20251231.htm): $523.7M spent on land acquisitions plus $645.6M on land development in 2025 — $1.169B total land investment for the year — against ~50,000 lots controlled at year-end (48% owned / 52% optioned, a 5.6-year supply, down 4% from ~52,200 lots at YE2024). Also evidenced (2026 earnings-call commentary, fool.com transcripts): M/I Homes explicitly does NOT land-bank — one of the few public builders that doesn't — buying raw land and developing it into finished lots itself, which argues for a price-discipline pitch. The 2-3% edge percentage itself remains UNEVIDENCED — no M/I Homes disclosure quantifies a per-parcel/per-lot negotiation or timing edge — same open gap as the D.R. Horton row's "2% price edge." Updated `areas/auctus/lambo/deals.json` → `ent-m-i-homes.notes` with the evidenced spend base and the explicit unevidenced flag.
  - **FLAG (2026-08-28, verified before touching M/I Homes):** the D.R. Horton and Republic Services sub-items above are checked `[x]` with detailed citations, but `areas/auctus/lambo/deals.json` does not contain the claimed updates — `ent-d-r-horton.notes` and `ent-republic-services.notes` both still read `updated: 2026-08-27` with the original modelled figures only ("~100 divisions," "$50-60M... range," no $860M/$1.2B Republic figures anywhere in the file). Confirmed by direct grep across the full file, not a display artifact. The research itself may be real — the citations are specific and plausible — but the write to the deal record never landed or was reverted. **RESOLVED (2026-08-28, later run):** re-applied both edits verbatim from the already-cited figures above (no new research) and confirmed persistence with a fresh Python JSON parse of the file (not the editor's own success message) — both now read `updated: 2026-08-28` with the evidenced figures in place. Root cause of the original drop was not diagnosed (could be a prior run's edit that silently failed or was reverted by a later write to the same file); flagging for awareness in case it recurs elsewhere in this file.
- [x] Map each of the five to a warm path — cross-reference extro's CRM and pirate's Seton Hall alumni CRM for anyone inside the account or one hop away. A warm intro outranks the whole list. 2026-08-28: DONE, verified negative result. Grepped both CRMs (extro's 137 contact files + pirate's ~2,300-line alumni pipeline/unverified/events) for all five decision-maker names and all five company names/variants plus industry-adjacent keywords (insurance brokerage, homebuilder/land acquisition, CRE brokerage, waste/environmental services, corp dev) — zero direct hits on any of the five. Logged the six closest adjacent-but-not-warm contacts (NJ CREDA/NAIOP network + Mark Kuehn/ACG NJ) in `fortune-target-list.md` §6 so a future pass doesn't re-run this search from zero. Conclusion: no warm path exists today for any of the five priority accounts — the next objective (first-touch outreach drafts) has to proceed cold, not warm.
- [ ] Draft the first-touch outreach for the top two accounts only. Draft-only, never send.
- [ ] Add the trigger watch: INVH quarterly acquisition/disposition guidance (unkills Tier 4) and Compass post-merger roadmap thaw (unkills #50)

## Kill condition

If, after the five priority accounts are worked, none produces a reachable decision-maker
plus a warm path, the enterprise motion is premature and this goal parks until SOC 2 is
underway and there are two named reference customers. Enterprise targeting is not the
constraint — enterprise readiness is.

**Kill check:** 2026-10-15
