# defense-intel — POSITIONING (v1, written 2026-10-13 ~00:20 ET)

Status: prototype-stage idea. Not greenlit. Needs `/greenlight`. Every number below is sourced or labeled ASSUMPTION.

## Why this and not drone compliance
Drone supply-chain compliance died 0-7 at the Pitch Council (`os/forge/ventures/drone-compliance/council/2026-10-09/VERDICT.md`). The chair named the scout's #2 wedge as the better fit: a defense contract tape. Source: `JARVIS/wiki/raw/agents/berkshire/2026-10-09-ai-native-defense.md`, wedge 2. JARVIS made this call for Kenneth overnight; he can reverse it.

## Name: MUSTER
A muster is the roll call of who is present. The product is the roll call of who got paid.

| Option | Collision check (web search, 2026-10-13) | Verdict |
|---|---|---|
| **Muster** | No defense, fintech or data company found under this name. Hits were the military term, an AFRL laser-radar program (MUSTER, a lab program, not a company), and ITS Tactical's training event. | **Pick.** Caveat: a generic word, so trademark, domain and handles are UNVERIFIED. Check before any public use. |
| Obligo | Taken. NY fintech (rental deposit alternative), $35M raise Oct 2024, Crunchbase/PitchBook profiles. | Reject. |
| Ironbook | Taken. ironbook.ai, an AI data-migration platform. Not defense, but live and "AI data". | Reject. |

Working brand: **Muster** (wordmark MUSTER, tagline "Who got paid."). Folder id stays `defense-intel`.

## One-liner
Every DoD obligation, resolved to the public company it moves, as a daily tape for people who trade or invest in defense.

## ICP
1. Primary: buy-side analysts and PMs covering aerospace and defense at small and mid hedge funds, and S&T / equity-research desks covering A&D (Kenneth's target career seat, so he talks to them as a peer).
2. Secondary: defense-tech VC and growth investors tracking who is winning real money, not press-release ceilings.
3. Not the ICP: government contractors doing capture and BD (Deltek GovWin, GovDash serve them), and the government.

## The problem
Headlines report IDIQ ceilings, not cash. DoD's daily announcements (defense.gov) list awards of $7.5M and up, with ceilings mixed in. The obligations that become revenue sit in USAspending/FPDS under legal-entity names, often subsidiaries or joint ventures, with no ticker attached. Consortium OTAs hide the performer: GAO found DoD recorded one consortium manager as receiving $7.2B that went almost entirely to five companies (GAO-21-501), and GAO's tracking recommendation is still "Open - Partially Addressed" (GAO-22-105357). An analyst rebuilds the entity-to-ticker mapping by hand every quarter.

## Why now (sourced)
- Defense-tech funding: $35.4B across 415 deals in H1 2026 (PitchBook Q2 2026 first look, via search summary; the page itself returned 403, so treat as trade-sourced).
- FY2027 request is above $74B for drone and counter-drone, about 3x FY26. It is a request, not an appropriation; Senate cloture on the FY27 NDAA failed 50-46 on 2026-07-14 (CRS IN12704). Source: Berkshire brief.
- Nov 2025 Hegseth memo pushing OTAs and non-FAR buys; the FY26 NDAA broadened CSOs. More dollars move through vehicles that headline trackers miss (PilieroMazza, via Berkshire brief).
- Data is open: the USAspending API needs no key.
- **Measured caveat (2026-10-13): USAspending's DoD contract data runs about 90 days behind.** On 2026-10-13 the newest action for Lockheed, Boeing, Raytheon and Northrop was 2026-07-10 to 07-12, and DoD monthly obligations fall from $43.3B (June) to $8.9B (July, partial) to about $0.02B (August). The only later DoD rows are small stragglers. So a "daily tape" built on USAspending is a tape of 3 months ago. The timely source is DoD's own daily contract announcements (defense.gov), which is what ForcedAlpha parses. A real product has to ingest both: defense.gov for speed, USAspending for the full obligation record. The prototype below uses USAspending only and labels its as-of date on every page.

## Incumbents (verified 2026-10-13 unless noted)
| Player | What it is | Overlap |
|---|---|---|
| **HighGround** (highgroundai.com) | $6.5M seed, June 2026, led by Next Frontier Capital (BusinessWire/Axios). "Intelligence layer for defense capital markets": budget and contracting data, recompete exposure, concentration, what-if scenarios. No public pricing found. | Direct, same buyer. Deeper product. |
| **ForcedAlpha** (forcedalpha.com/tools/dod-contracts) | Daily DoD awards of $7.5M+ from defense.gov, 40+ contractors mapped to tickers; free page shows 5 contracts, Pro shows the full list. Pricing not shown on page. | Direct, and the closest to what the prototype does. Cheap to build, so cheap to copy. |
| **Govini** | Verified 2026-10-13 (Bain Capital release, CNBC 2025-10-10/13): $150M growth investment from Bain announced 2025-10-13, >$100M ARR, reported ~$1.25B post-money. Government-side. | Adjacent. Could add a buy-side SKU. |
| Pryzm, Deltek GovWin, G2Xchange | Contractor-side BD tools. | Adjacent, different buyer. |
| Hobby tools | An Apify actor already maps USAspending recipients to tickers (Berkshire brief). | Shows the barrier is near zero. |

## Moat: moderate, stated honestly
The raw feed is public and a competitor (ForcedAlpha) already ships a ticker-mapped version. Moat candidates, none proven:
1. Entity-resolution quality: parent and subsidiary mapping, JV splits, consortium flow-through. Labor plus rules, compounding with an audit trail.
2. An archived, timestamped series that lets a buyer backtest what was knowable on a date (point-in-time). Anyone can start collecting; history takes time.
3. A published pre-registered result. If obligations do lead revisions, the evidence is the brand. If they do not, the product is a convenience feed and the price ceiling is low.
A funded competitor erases (1) in a quarter. Treat the moat as speed plus credibility, not defensibility.

## Offer ladder (ALL prices are ASSUMPTION; no customer has seen them)
| Rung | What | Price (ASSUMPTION) |
|---|---|---|
| 0 | Free daily tape page plus a LinkedIn/Instagram post of the top moves | $0 |
| 1 | Weekly email: obligations by ticker, 7/30/90 days, with award links | $0, email capture |
| 2 | Paid feed: CSV/JSON daily, point-in-time history | ASSUMPTION $300-900/mo per seat |
| 3 | API plus custom ticker universe and alerts for a fund | ASSUMPTION $2-6k/mo |

Anchor for the ceiling: none found. HighGround pricing is not public. Do not quote these to a prospect as market prices.

## Kill test (pre-registered in TEST-PLAN.md)
Do 30-day obligations lead revenue revisions or returns for a 20-ticker universe? Paid consensus data is required for the revisions leg, so only a free proxy (obligations vs next-quarter reported revenue from SEC XBRL) runs tonight, labeled a proxy. Kill if the lead-lag is not distinguishable from zero on the pre-registered threshold, or if the first 5 buy-side conversations produce 0 who would pay.

## Three open risks
1. **Commodity feed.** ForcedAlpha and HighGround already cover the obvious version. Without point-in-time history or a validated signal, there is nothing to charge for.
2. **Signal may not exist.** Obligations are largely known to the market (primes report backlog; big awards are announced). A null result is the base case, not the tail case. Revenue recognition lags obligations by quarters.
3. **Data fidelity and legal posture.** USAspending is revised after the fact. A tape sold as a trading input needs a clear "not investment advice" posture. Kenneth is a student; selling to funds before a track record is a credibility problem, and rung 2 needs a securities-counsel look first.

## What this is not
No clearance, no ITAR, no CMMC, no CUI. Public data only. Separate from Auctus.
