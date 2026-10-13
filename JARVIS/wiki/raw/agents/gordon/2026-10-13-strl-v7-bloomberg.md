---
agent: gordon
query: STRL pitch model v7, Street inputs to Bloomberg as of 10/7/26, the v6 target method re-run, scenarios for slide 12
date: 2026-10-13
subject: Sterling Infrastructure (STRL), BAM Pitch Comp long
mode: build
methods: P/E 2027E (target), EV/EBITDA, DCF (PGM + exit), scenarios
pricing_date: 2026-10-07
value_range: DCF-PGM $359; EV/EBITDA 2026E $476; DCF exit $526; P/E 2027E today $582; 12-month target $645
call: none asked (model output Overweight / Buy, +20.8% vs. $534.13; the call is the team's)
key_driver: peer-mean P/E 2027E, $2.87/share per 0.1x; our 2027E EPS, $24.97 per $1.00
audit: 0 errors / 0 warnings
recompute_delta: $0.00/share (29 of 29 checks tie to the cent)
---

# STRL v7: Bloomberg 10/7/26 inputs, target $645

VERIFY: (1) the Street-high 2027E EPS behind the bull case ($28.09, Yahoo 10/9; not in the Bloomberg export); (2) the 25/50/25 scenario probabilities, a team assumption; (3) the peer mean leans on FIX at 28.9x, and on the median the target is $630.

**Result.** The same method as v6 (our 2027E adjusted EPS × peer-mean P/E 2027E × (1 + Ke)) gives **$645** on Bloomberg 10/7/26 inputs. v6 gave $635 on Yahoo 10/9. Upside is **+20.8%** against the $534.13 close on 10/7. Recompute and audit are both clean.

**Bridge, v6 to v7 (+$12.18 unrounded).** Peer closes moving from 10/9 back to 10/7 add **+$12.02**: IESC +3.8%, MTZ +5.0% and FIX +1.5% were higher on 10/7, which lifts the peer-mean P/E 2027E from 22.11x to 22.52x. Swapping Yahoo EPS for Bloomberg BEst EPS costs −$0.10. Ke goes from 10.81% to 10.86% (rf 5.24% to 5.28%), adding +$0.26. Our EPS is unchanged at $25.85. No input was chosen for its effect on the target.

**Historicals.** No value changed. Bloomberg ties 2021-25 segment revenue to the cent, along with the 2022-25 P&L, capex, SBC and the LTM legs. It confirms the FY25 segment margins (23.6 / 12.1 / 10.2%). It also confirms GAAP EBIT of $405.9mm: Bloomberg's $467mm figure is its adjusted headline, and its own line items sum to $405.91mm. Two notes were corrected. Q2-26 E-Infra revenue was $905.0mm, not ~$911mm. Segment gross margin is disclosed for FY24-25 (E-Infra 28.9%); the v6 note said it wasn't.

**Findings that matter for the pitch.**
- EV/EBITDA: the v6 "+17.8% premium" was an artifact of the proxy EBITDA. On BEst EBITDA STRL is +6.5% on our NCI-at-value EV and −2.4% on Bloomberg's screen.
- The EPS beat is not operating. On GAAP operating EPS our 2027E is ~$1.23 below the Street, because G&A runs 6.0% vs. the Street's 5.2%. The +$0.23 adjusted beat comes from the add-back held at the FY26 gap (+$0.62) and from interest income on net cash (+$0.84). The Street split is approximate (unverified: BEst GAAP and adjusted EPS can come from different analyst sets).
- Using the disclosed segment GM in the mix build would give $650. Not applied: it is a team call and it raises a STRETCH input.

**Slide 12.** Bear $400 (DCF-PGM rolled forward 12 months at Ke) / base $645 / bull $700 (Street-high EPS × peer-mean P/E). At 25/50/25 the expected price is $597.50 (+11.9%). The expected return turns negative above a 51% bear weight, with the bull held at 25%.

**Files.** `os/career/strl-valuation/STRL_PE_Comps_DCF_v7.xlsx` (also in Downloads), `bloomberg-2026-10-07/` (source pack and SOURCES.md), `2026-10-13-deck-numbers-v7.md`, `2026-10-13-slides-9-12-v7.md`.
