---
agent: pirate
date: 2026-08-11
slug: wayback-mirrors-the-blocked-magazine-archive
lane: alumni-relations
area: areas/network/alumni
---

# The Cloudflare wall has a mirror — 43 issues of Seton Hall Magazine are readable after all

**Net-new verified: 3. Net-new unverified: 6. Blocker upgrades: 1. Drafts: 3 (2 primaries + 1
follow-up), 3/3 verified against the real gate functions.** Below the 5–10 sourcing target, reported
as-is, nothing padded.

## The finding

`areas/network/alumni/unverified.md` has recorded since **2026-08-03** that **Seton Hall Magazine's
HALLmarks class-notes archive is the highest-value blocked surface named anywhere in this CRM** — the
only known Seton Hall surface pairing `Name 'YY` with a *new firm and new title* at volume, i.e. the
direct cure for the class-year wall — and that it is unreachable because **`blogs.shu.edu` is
Cloudflare-403 at the domain level**. Six consecutive passes confirmed the block. The standing action
was "Kenneth downloads them in a browser."

The block applies to this agent. It does not apply to the Internet Archive. **All 43 published issues,
1995 through 2023, are retrievable:**

```
curl "http://web.archive.org/cdx/search/cdx?url=blogs.shu.edu%2Fmagazine%2Ffiles*&output=text\
&fl=original,timestamp&collapse=urlkey&filter=original:.*\.pdf"
curl -sL "https://web.archive.org/web/<timestamp>id_/<original-url>" -o issue.pdf
pdftotext -layout issue.pdf - | grep -i "Seton Hall"
```

The `id_` suffix returns the original bytes rather than the Wayback HTML wrapper — the same class of
fix as unwrapping the SIDEARM S3 URL out of `shupirates.com/documents/…`.

**The generalisation is worth more than the artefact.** Every Cloudflare-blocked Seton Hall surface in
this file predates its block. The **Stillman Exchange** — 403 on eight consecutive passes, and the
holder of the Nov 2021 *Stillman Virtual Panel Series: Women in Business* roster this file declared
"not recoverable" — has never once been tried through the archive. That is the next run's first job.

**What the magazine is and is not.** It gives a class year plus a seat *as of publication*. Anything
older than about five years has a dead seat attached, so each row needs a firm-side confirmation before
it can move — which is exactly why one document family produced three verified names and six
unverified ones in the same pass. It is a *year* surface with a *stale seat*, the mirror image of the
firm-side veins. Work it paired, never alone.

## Adds

**1. Perry (Pierino) Mandarino '87 — Senior Managing Director, Co-Head of Investment Banking and Head
of Restructuring, B. Riley Securities, Inc. (New York NY; Red Bank and Asbury Park NJ branches).** The
add of the run and the model of how the magazine closes:

- *Seton Hall side (the year)* — Fall 2016 HALLmarks: "Perry Mandarino '87 will serve as senior
  managing director and head of corporate restructuring for B. Riley & Co. LLC."
- *Firm/industry side (the seat)* — The M&A Advisor's December 2022 release naming him the 2023
  Leadership Award recipient prints the current title in full.
- *Currency (the Blackburn check)* — FINRA BrokerCheck, run today: **CRD 6639730, filed as PIERINO
  MANDARINO, `bc_scope` Active, current employments B. RILEY SECURITIES, INC.** A liveness check on a
  nine-year-old university document and a four-year-old press release, and it passed.

He has represented stakeholders in hundreds of out-of-court and Chapter 11 proceedings — Barneys New
York, Polaroid, Disney Stores, Brookstone — and has served as court-appointed **Examiner, Chief
Restructuring Officer and Chapter 11 Trustee**. Every markets seat in this CRM describes a business
that works; he is the only one whose whole career is what happens when one does not.

**2. Jean M. Stoloff '85 — Senior Vice President, client engagement function, Technology Group,
Federal Reserve Bank of New York** (title as announced 6 Feb 2018; re-check before sending). Seat
honesty is stated in the row and in the draft: **this is a technology executive at a central bank, not
a markets seat.** She joined the Bank in 1985, built core banking and analytical systems, then worked
payments solutions — forty-one years inside the machinery the fund's analysts trade on and have never
seen.

**3. Bryan J. Jakovcic '09 — Founder and President, Fusion Health (Woodbridge, NJ).** Health-records
software, not a markets seat, and **deliberately not drafted to**. He is logged because Seton Hall
states he "often serves as a judge in the University's Pirates Pitch contests," he sits on the Stillman
CIE Board of Advisors and he is twenty minutes from campus. The judge lane already carries seven
unsent invitations; he is a spring name behind Raghavan, Roche and Catalano.

**Blocker upgrade — William M. Staats.** The 2026-08-05 "do not merge" hold is resolved in favour of
the merge: Fall 2013 HALLmarks prints *"William M. Staats '76 is a managing director at U.S. Trust,
Bank of America Private Wealth… became president of the alumni board in July,"* with his wife
**Maryjane Staats '76**. He still does not enter the pipeline, and the reason has changed from identity
to **freshness** — the source is thirteen years old and BrokerCheck returns no matching registration
across 219 results. Next action is a current-seat check.

## Two traps this pass paid for

1. **Seven of the 43 captures are truncated at exactly 1,048,576 bytes** and are damaged PDFs —
   Spring 2020, Summer 2015, W/S 2016, Summer 2017, Spring 2012, W/S 2011, Fall 2014. Re-fetching over
   HTTP/1.1 with `Accept-Encoding: identity` returns the same 1 MB, so the truncation is **in the
   capture**. The CDX query above collapses to one capture per file; **drop `collapse=urlkey`** and try
   another timestamp. Those seven include the two most recent issues.
2. **`pdftotext -layout` interleaves adjacent columns, and class notes run three or four columns
   wide.** A joined line stitches fragments from *different people* together. This nearly produced a
   fabricated career: the Fall 2013 line reads "William M. Staats '76 is a managing director … worked
   with Saatchi & Saatchi, Interbrand, KPMG Peat Marwick and Goldman Sachs" — and the agency/Goldman
   half belongs to **James Orsini '85** in the neighbouring column. **Read raw lines with `cut -c`, one
   column down the page. Never a joined line.**

## The assigned vein, reported honestly: Form ADV 2B is a confirmation tool, not a discovery vein

The 2026-08-10 entry named wrap-fee / SMA programme brochure supplements as this run's first job. It
was worked first and returned a qualified negative:

- **Vanguard's Personal Advisor Select supplement re-grepped — exactly one Seton Hall bio** in 1.4 MB
  (Barakat, already logged). `r129`/`r131`/`r132`/`r133` resolve but are not supplements.
- **Twelve NJ/NY advisers and managers probed for a published Part 2B** (Bleakley/OnePoint, Modera,
  Summit, RegentAtlantic, Beacon Trust, Condor, Silvercrest, Peapack, Granahan, Mercer, Creative
  Planning, NYL Investors). **Every one publishes Part 2A and none publishes 2B.** Simon Quick, which
  produced Belfatto, is the exception rather than the rule.
- **The SEC-hosted route does not substitute.** `reports.adviserinfo.sec.gov/reports/ADV/<CRD>/PDF/<CRD>.pdf`
  resolves cleanly and is **Part 1 only** — no bios, no schools. The IAPD firm-search API works for
  confirming registration and office address, and exposes no brochure version IDs.

**Verdict: keep 2B for confirming a named person at a named firm; stop spending discovery runs on it.**

## A new firm-side vein, in the FINRA-conference house style

**Federal Reserve Bank of New York officer-promotion releases** (`newyorkfed.org/newsevents/news/
aboutthefed/YYYY/oaYYMMDDx`) print a career paragraph per officer closing with degree and school —
*"Ms. Stoloff holds a bachelor's degree in computer science from Seton Hall University."* New York,
tier 5, recurring, and the most under-asked band on the target list. It prints the school and **not**
the class year, so on its own it feeds `unverified.md`. Annual-report officer rosters exist at
`/medialibrary/media/aboutthefed/annual/annualYY/officers.pdf`: `annual05`–`annual17` resolve,
`annual22`–`annual24` 404.

## Closed by enumeration

- **`shu.edu/scholarships/` — 141 pages, all fetched and stripped.** Award amount, deadline,
  eligibility criteria. Zero donor biographies, zero firms, zero titles. Named-endowment pages do not
  describe the donor. Closed.
- **`shu.edu/news/` — 1,979 sitemap URLs keyword-filtered.** No unworked markets alumni. The 2023
  Regents cohort is a parking-services founder, a healthcare CFO, an accounting-firm CEO and a
  non-alumna. The Regents vein stays closed.
- **`shu.edu/business/news/` — 309 non-XML slugs**, every unread finance-adjacent one fetched. The FWA
  mentoring article names two programme co-chairs (Donna Harris, retired Prudential CPO; Carol Doyle,
  Merrill Lynch private wealth) and **asserts no Seton Hall tie for either** — Matthews rule, not
  logged as alumni.
- **Advancement page families are additive; a prior count is not a closure.** `honoree-profile-*` was
  enumerated at seven on 2026-08-07 and is **nine** today. **`law/bov-profile-*` now exists** — the
  Law Board of Visitors, recorded on 2026-08-07 as having no public page at all (three profiles, no
  markets seat among them). Re-enumerate the advancement sitemap every few runs.

## Drafts — 3, machine-verified, 3/3 clear

Verified by importing `parseAlumniPipeline` / `parseAlumniDrafts` / `assessDraftQuality` /
`researchRefusal` from `jarvis-ui/apps/web/lib/network-parse.mjs` and running them read-only over
`pipeline.md`. Character counts below are machine counts of the parsed body.

| Draft | Person | Ask | Channel | Chars | Evidence |
|---|---|---|---|---|---|
| AM | Perry Mandarino '87 | judge one pitch round, 30-min Zoom | LinkedIn | **280** | 4/4 · work, work, event, tie |
| AM2 | Perry Mandarino follow-up | 20 min on where equity ranks in Chapter 11 | LinkedIn | **280** | 2/2 · work, work |
| AN | Jean M. Stoloff '85 | 30-min Zoom | LinkedIn | **288** | 3/3 · work, move, tie |

All three parse as `channel=linkedin` — the `\bemail\b`-in-the-Channel-paragraph misroute documented
on 2026-08-10 was avoided by using "no mailbox recorded, none constructed."

**Neither primary is a Nov 4 invite, and that is the point.** The Nov 4 list was cut to four on
2026-08-10 and nothing has been sent; a fifth name for that evening moves the date not at all.
Mandarino goes to the judge lane (one yes, no room, no date) and Stoloff to a Zoom.

## Binding constraint

**Nov 4 is 11.9 weeks out, needs 3 panelists, has 0 confirmed and 0 invites sent — and the Aug 12 send
date on the four-name list is tomorrow.** The fund does not have a sourcing problem; it has a send
problem, for the seventh consecutive run. `[FILL: N]` is empty for the thirteenth. Route 1 (Drafts S,
AA, AE — three written internal messages to three offices) remains un-attempted and would convert
eighteen sourced senior names at once.

## Coordination

**Christopher Oelz '83 remains reserved to `extro`. No pirate touch.** D'Alessandro, Mary Pat Christie
and the Belfatto-adjacent Regents route via Advancement, never cold.
