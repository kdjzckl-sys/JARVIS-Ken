# bmw brief: leads in the top 3 PE/VC-backed niches (2026-11-15)

**Read first:**
- `os/auctus/2026-11-15-pe-vc-niches/README.md` (Kenneth's words and the rules);
- `os/auctus/2026-11-15-pe-vc-niches/niches.md` (mercedes's ranked niches, sources and listening agendas).

**Kenneth's positioning:** "we are listening to their problems and proposing a custom solution, not selling a one size fits all".

## The three niches, in order

1. **PE-backed A/E and environmental engineering firms.** Tri-State first, then CA/OR/WA.
2. **PE- or growth-backed wealth-management RIAs**, with $1.4-29B in assets.
   - The pool is in the SEC adviser file: 152 Tri-State and 170 West Coast firms.
   - The backer is traced through each firm's Form ADV owner schedule.
   - mercedes's scripts in `scripts/` re-run the counts and the owner pass. See `scripts/README.md`, and sample all 152 Tri-State CRDs, not n.
3. **PE-backed CPA and tax firms, Tri-State.**
   - This is a sprint: calls need to land before busy season, about 2027-01-09.
   - Exclude the members of Current, the AI-native roll-up (RRBB, Reid Accountants).

## Every lead row carries

- **Company, `hq_state` and `market_tier`.** Primary is NY/NJ/CT, secondary is any other state.
- **Backer and source URL.** Tag the company `platform` or `add-on`. For an add-on, the target is the platform's COO.
- **`sponsor_captive`.** Set it true when the backer is an Ode-with-Anthropic or OpenAI-DeployCo sponsor:
  - Ode: Blackstone, Hellman & Friedman, Goldman, Apollo, General Atlantic, Leonard Green, GIC, Sequoia.
  - DeployCo: TPG, Advent, Bain Capital, Brookfield.
  - The default, pending Kenneth: rank a captive-sponsor lead below an otherwise-equal lead, but don't drop it.
- **A named decision-maker with a direct phone.** This is your gate, unchanged. Mark the phone verified, or the lead doesn't ship.
- **`problems`.** 2-3 current problems for THIS company, each with an evidence line and URL. Evidence means:
  - their job postings;
  - their press or deal news;
  - integration after an add-on;
  - reviews;
  - their own site.
  The niche-level problems in `niches.md` are only hypotheses to test. Label each problem `company-evidence` or `niche-hypothesis`, and never present a hypothesis as their fact.
- **`ask_first`.** 2-3 discovery questions built from those problems. They are questions, not a pitch, and name no product, package or price.

## Rules

- Verification gate first. No padding, no fabricated contacts. An unverified lead routes nowhere.
- Public, logged-out sources only. No LinkedIn automation.
- Apify is not installed yet (routed to ANVIL). Use WebSearch, WebFetch, `bin/enrich` and EDGAR (Form ADV, Form D).
- Nothing sends. On this run, prepare no cold sequence; dyno verifies the list next.
- Output:
  - your usual brief;
  - a sibling CSV;
  - a copy of both in `os/auctus/2026-11-15-pe-vc-niches/`.

## Target size

Quality over count: up to 15 verified leads per niche. Report how many candidates failed the gate, and why.
