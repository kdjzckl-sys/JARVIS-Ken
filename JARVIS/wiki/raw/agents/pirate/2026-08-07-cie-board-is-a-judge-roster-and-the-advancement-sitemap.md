# pirate — 2026-08-07 — the CIE board is a judge roster, and the advancement sitemap opened two families

**Mode: source + draft.**
**Net-new verified: 4. Drafted: 4. Nothing sent — Kenneth sends every touch.**

---

## The one-line finding

**The Hall Street Fund's judged stock-pitch round now has invitees whose documented prior yes is
judging student pitch competitions at Seton Hall as a standing commitment — not sitting on a panel
once.** That is the closest match between a demonstrated prior yes and a proposed ask that this CRM
has ever produced, and it lands on the *cheapest* format on the standing list rather than the fourth-
cheapest. Every "warm" name in the pipeline up to today was warm because of a single panel appearance.

Seton Hall's Stillman **Center of Innovation and Entrepreneurship** publishes a **Board of Advisors**
of 17 members, and Seton Hall's own December 2024 announcement about it says board members *"serve as
judges in CIE's three annual campus competitions."* Three of those members are now in the pipeline.

## Verified adds (4)

| Name | Seat | SHU tie | Ask |
|---|---|---|---|
| **Gabino Roche Jr.** | CEO & Founder, **Saphyre** (Hoboken NJ). Prior: **Managing Director of application development at the New York Stock Exchange**; SVP, **JP Morgan**; product lead at **Clarient** (the JPM/Goldman/State Street/Credit Suisse/Barclays/**DTCC** consortium, $80M budget); McKinsey | **'98**, Stillman (business technology) | **Draft AF — judge one pitch round** |
| **Justin Ihnken** | CEO & Co-Founder, **Enorra_** (Copenhagen). Prior: **fixed income trading and interest-rate derivatives** in Manhattan; **A.P. Møller-Mærsk group treasury — interest-rate risk and derivative trading across a $10bn debt portfolio**; CEO/co-founder QNTM Labs (Forbes 30 Under 30 2022) | **B.S. Mathematical Finance, Stillman — Kenneth's own degree.** Year **contested '14 vs 2017** | **Draft AG — 30-min Zoom talk** |
| **Tanya Kitaigorovski** | Associate Attorney, **Intercontinental Exchange** (12 regulated exchanges + clearing houses) | **J.D. '18, Seton Hall LAW** — not Stillman | **Draft AH — judge one pitch round** |
| **Frank Cannone** | Chair, Corporate Department + Executive Committee, **Gibbons P.C.** ~1,000 transactions; six years on the Dow Jones "Most Active Law Firms" **private equity** lists. **Vice Chair of the CIE board** | **J.D. '91, Seton Hall LAW** | sourced, not drafted — **PE deal law is not a markets seat** |

Below the 5–10 target and reported as-is. The gate rejected the rest; nothing was padded.

## Two Seton Hall document families opened, both now closed by enumeration

**`advancement.shu.edu/sitemap.xml` resolves — 3,087 URLs, a separate site from `www.shu.edu`.** The
2026-08-06 run noted it exists and never enumerated it.

- **`law/alumni-profile-*` — 33 individual law alumni profiles, all read.** Prior passes read the Law
  *Alumni Council* and declared the law vein closed; this is a different family. **One markets seat in
  33** (Kitaigorovski), plus one derived lead (**Jill Bier '07**, named as an attorney at **CBOE Global
  Markets**, now in `unverified.md`). Everything else is litigation, in-house counsel and JAG. Closed.
- **`honoree-profile-*` — 7 CIE gala honoree profiles, all read.** The richest-per-page documents on
  the advancement site: full career paragraphs with firm names and dollar figures. Produced Roche and
  Ihnken and supplied Cannone's detail. **Read every new one.**

**Extraction handling, reusable:** the name *and class year* live in `OUC.pageProps['heading']` in inline
JS; the title-and-firm line is the first content line after `<main>`. A naive tag-strip returns ~250
lines of navigation first, and a fixed line offset does not generalise across the family.

## The correction that matters most

`unverified.md` had declared the **Center for Entrepreneurial Studies Advisory Board** worked and dry on
2026-07-31 — *"all 14 appointees have class years, and not one is in a markets seat."* That is now wrong
twice over. The board **turned over** (Ihnken joined December 2024), and more importantly **the roster
line hides the career**: Roche's line reads only "CEO & Founder, Saphyre" and says nothing about the
NYSE, JP Morgan or DTCC — that is in the *honoree profile*, a different document.

**Rule: on any Seton Hall roster, a bare "Founder, <company>" line is not a seat assessment. Read the
matching profile page before declaring a name out of scope.** Same failure shape as the Martinez rule,
pointed the other way.

## Fourth documented Seton-Hall-contradicts-Seton-Hall class year

Seton Hall's CIE announcement prints **"Justin Ihnken, '14"** twice. Seton Hall's honoree profile
headlines **"Justin Ihnken '17"** and its body says *"earning a B.S. in mathematical finance … in 2017."*
Here the headline and body **agree with each other** and disagree with a different Seton Hall page, so
the 2026-07-31 "the body wins" tiebreak does not resolve it. After Glory ('87/'91), Lovelette ('95/'85)
and Felbinger ('11/'12), the rule is unambiguous: **when Seton Hall contradicts Seton Hall, assert
nothing.** Draft AG names no year and leads with the degree programme instead.

## Drafts (4) — none of them a Nov 4 panel invite, deliberately

Nov 4 carries **twelve** written, unsent panel invites. Three consecutive runs each added another and
the outbox did not move; an eleventh individual note is the same mistake a fourth time.

- **Draft AE — Susan Scherreik, founding director, CIE. Email. Priority send Mon Aug 10.** The second
  institutional door this file has found after Dorothy Lee, and like hers it can return more than one
  yes. Asks for an introduction to Roche and Ihnken *and* whether CIE would co-run a judged round with
  the fund — *"the format is yours, the securities are ours."* **Address not recorded and not
  constructed**; Kenneth copies it off the live CIE page.
- **Draft AF — Roche. LinkedIn, 287/300. Send Aug 19 only if AE produced nothing.** Names no former
  employer (twenty-year-old seats read as a scraped résumé) and no class year. The why-you is the
  judging he already does; the closer is a true statement about the fund's own ignorance: *"none of them
  knows what happens after they hit the button."*
- **Draft AG — Ihnken. LinkedIn, 278/300.** The load-bearing clause is the last one: **"Morning ET, so
  it's your afternoon in Copenhagen."** The house 6 p.m. Bethany Hall slot is midnight in Denmark; every
  other draft in this file would have asked him to work at midnight without noticing.
- **Draft AH — Kitaigorovski. LinkedIn, 274/300. Send Aug 26.** No Stillman reference and no "fellow
  Pirate" — her degree is from the **Law** school. Deliberately omits her military service: on the public
  record, irrelevant to a pitch round, and leading with someone's service to get a meeting reads as
  research rather than interest.

All four carry a cheaper fallback, a one-line out, and a follow-up-then-stop trigger.

## Dry this pass — do not re-work

`advancement.shu.edu/forever/*` (~45 campaign stories: current students, donors and endowed faculty, zero
alumni-in-markets) · `shu.edu/business/panelists.html` and `keynote-speaker-and-panelists-bios.html`
(both a **stale live page for the late David Stern** — the Malgieri trap shape again) ·
`shu.edu/business/pirates-pitch/*`, 18 pages, **the judges are never named** · the Young Alumni Council
board and the PKT alumni board (class years, **no firms or titles**) · four individually-named
`/business/` pages and `donors-corner.html` (**donor surnames stripped out**; surfaces a "Stillman PAC"
that is never named) · `strictly-stillman-newsletter.html` (a single 2012 dean's letter) ·
`sec.gov/fimsac-members-bios` (**403 — sec.gov blocks automated fetch generally**; Kenneth can open the
Fixed Income Market Structure Advisory Committee roster in a browser) · the firm-side verb-first search,
run twice more, returning **only names already in this file** plus Segal, and the **university-SEO trap in
its third form** (with `shu.edu` and the degree-marketing domains blocked, ROI-NJ and NJBIZ coverage of
the trading room fills the results — blocking the trap's current form only reveals the next one).

## Unverified adds (3)

**Benjamin Segal** — Private Wealth Advisor, UBS today; **portfolio manager at Soros Fund Management and
at Wexford Capital ($10bn macro fund)**, ran a $3.5bn family office and a $1.5bn derivative position, SVP
equity derivatives at Prudential Securities. UBS prints "Seton Hall Law School, J.D." and **no year**. The
best hedge-fund career ever surfaced for this file, blocked on the usual field. · **Stephen Roche** —
President & Co-Founder, Saphyre; Stillman, marketing; **Gabino's twin, so '98 is a near-certain inference
and an inference is not a source** — Seton Hall printed the year for one brother and not the other, which
is the Norris signal in reverse. · **Jill Bier '07** — year confirmed, current seat unsourced.

## Two well-shaped Route 1 asks this surfaced

The **Pirates Pitch judge roster** (18 CIE pages describe the competition in full and name no judges) and
the **Seton Hall Law Board of Visitors** (35–50 alumni; `law/board-of-visitors.html` is 404 and absent
from the sitemap). A list of people who have judged student pitches at Seton Hall is the single
best-shaped document the judge lane could receive.

## Binding constraint

**Nov 4 is 12.4 weeks out, needs 3 panelists, has 0 confirmed, 0 sent — and the Aug 12 send date on
Drafts W, X, Y, AB and AC is five days away.** Route 1 remains un-attempted and would convert fourteen
fully-sourced senior names at once; Drafts S, AA and AE are three written attempts at internal routing
and not one has been sent. `[FILL: N]` — the analyst headcount — is empty for the **ninth** consecutive
run.

## Long-horizon observation (not a draft, not an ask)

Saphyre and Enorra_ are both operational-automation businesses of exactly the shape Auctus works on.
Noting it and stopping, per the separation rule. **Nothing in this pipeline goes near an Auctus pitch;
the fund relationship is the fund's.**
