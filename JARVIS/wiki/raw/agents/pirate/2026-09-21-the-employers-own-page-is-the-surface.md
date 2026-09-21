# pirate — 2026-09-21 — The employer's own page is the surface

**Run type:** source + draft (daily alumni pass, Hall Street Fund)
**Date run:** Monday 2026-09-21 *(the launching brief said Sunday; it is a Monday — see below)*
**Files written:** `areas/network/alumni/pipeline.md` · `areas/network/alumni/events.md` ·
`areas/network/alumni/unverified.md` · `areas/network/pirate/state.md`

---

## Headline

**4 net-new verified, 6 net-new unverified, 1 gate-complete-but-seat-excluded, 4 drafts written (1 conversion,
1 net-new cold touch, 2 follow-ups).** The four-run zero-verified streak is broken, and it broke because the
*method* changed rather than because the run tried harder.

**The constraint is unchanged and is stated once: 58 written drafts, `0 sent`, nine consecutive weeks.** Nothing in
this brief moves that number. Only Kenneth sending does.

## The finding: stop reading school-side pages

Every surface the last four runs exhausted — the Seton Hall news corpus, the magazine archive, the Advancement
estate, the commencement programs, EDGAR, the SEC-hosted ADV route — is **school-side**. A school-side page answers
*"is this person an alumnus"* and almost never *"what is their seat today."* That is why those runs kept producing
`unverified.md` rows blocked on **current firm** and **current title**.

**The employer's own biography page answers both fields at once, and firm sitemaps make those pages enumerable.**

### The method, written down so it can be re-run

1. `https://www.<firm>.com/sitemap.xml` → locale sitemap index → `us-sitemap`.
2. Filter `<loc>` to biography paths and **dedupe by page slug** — PGIM publishes each person under four audience
   paths (institutional / intermediary / individual / borrower), so **1,881 URLs are 503 people**.
3. Fetch the **rendered** variant. Only some paths render server-side. `/us/en/institutional/about/biographies/…`
   and `/us/en/intermediary/about-us/biographies/…` return the bio. `/fixed-income/biography/…`, `/borrower/…` and
   every non-US locale return a JS shell (8 bytes of `Router`, or a 37KB chrome-only skeleton).
   **A skeleton is a fetch failure that looks like a clean negative — check the byte count before believing a zero.**
   This produced three false negatives (Harnischfeger, Mak, Horbacz) before it was caught.
4. `grep -li 'seton hall'`, then read each primary page — never a search-engine summary (Baumgartner ruling).

### Measured yield

| Firm | Unique people fetched | Seton Hall hits |
|---|---|---|
| PGIM (institutional bios, excl. real estate + media contacts) | **350** | **8** |
| PGIM Real Estate | **134** | **2** |
| Jennison Associates (PGIM's fundamental-equity affiliate) | **81** | **0** |

Jennison is the negative control: same parent, same site platform, same method, **zero** — so the method
discriminates rather than pattern-matching on the word "Seton."

**2.3% of one Newark asset manager's investment staff is Seton Hall.** It is the densest verified alumni cluster
this CRM has ever held and the closest one to campus — Prudential Tower, 655 Broad Street, Newark.

## What entered the pipeline (4)

| Name | Seat | Tie | Year handling |
|---|---|---|---|
| **Johnny Mak** | Executive Director & PM, PGIM Credit — Emerging Markets Debt; regional PM for Non-Japan Asia | B.S. Finance (Asian Studies / International Business focus), printed by employer | ~1997, **derived** from *"joined the Firm in 1997"* |
| **Andrew Harnischfeger, CFA** | VP & PM, Agency MBS Team, PGIM Fixed Income — *"actively trades and manages the MBS exposures across our client portfolios"* | B.S. Finance, printed by employer | ~2005–2007, **derived** from *"joined the Firm in 2007"* |
| **Scott J. Motta, CFA, FRM** | VP, Securitized Products — ABS and non-agency mortgage **PM and trading**; prior student-loan ABS credit research | B.A. Political Science **and** M.B.A. Finance via SHU's BA/MBA joint programme, both with honours — **double alumnus**, printed by employer | ~2000 / ~2001, **derived** from *"joined the team in 2007 following six years … in the Firm"* |
| **Joseph Khalil** | Global Macro Trading, StoneX Financial Inc.; ex-Soros, Laurion Capital, Graham Capital; NY and Hong Kong | **B.S. Mathematics + M.B.A. Finance + M.A. Diplomacy — all three Seton Hall, all three printed by employer.** Triple alumnus | band **~2006–2010, the widest in the file**, flagged as such |

**No draft asserts a class year for any of them.** Khalil's band rests on an undated *"over 12 years of buyside
experience"* and a 2022 FINRA registration that post-dates the buy-side career — it is explicitly the weakest year
field in the CRM, and one question from Kenneth closes it.

**Khalil's B.S. Mathematics is Kenneth's own degree family and is the single best "why them" hook in the file.**

## What the gate rejected, and the ruling that is now on the table

Four more — **Derek Godwin, CPA** (VP & PM, PGIM US High Yield Bond Team; formerly VP and **high-yield trader at
GSAM**, head trader at W.R. Huff), **John Maxwell** (Principal, PGIM US Leveraged Finance Credit Research; **MD at
Jefferies 2009–2015**, previously MD at Merrill), **Antonio Casale, CFA** (VP Client Management, PGIM Fixed Income;
**M.B.A. Stillman School by name**) and **Edward J. Lithgow, CFA** (PM, PGIM Quantitative Solutions — Quantitative
Equity; the only quant-equity seat this CRM has found) — have their **Seton Hall degree printed by their own
employer** and fail on **one field only: the year**.

**This batch is the exact inverse of every previous class-year blocker in the file.** The old shape was *Seton Hall
says they are an alumnus, nobody knows where they work now*. The new shape is *the employer says the degree, the
title, and the office, and says nothing about when*.

> **Proposed ruling, logged in `unverified.md` and deliberately NOT enacted:** the class-year field does two jobs —
> stop a false year going out in a cold email, and prove the person is a real alumnus rather than an affiliate trap.
> **Job two is discharged more strongly here than by any derived year the file has ever accepted, because the
> employer printed the degree.** Job one is discharged by a mechanism that already exists — the
> `NO DRAFT ASSERTS A YEAR` lock carried today by Muscara, Guevara, Saltaformaggio and Khalil, all of whom are in
> the pipeline. **The proposal is that the test becomes tie *provenance*, not year *presence*.** It was not enacted
> because the launching brief restated the five-field gate verbatim and an agent does not loosen its own gate.
> **The cost of holding it is that Godwin and Maxwell are better seats than anything this run banked.** If accepted,
> four rows promote with no new sourcing.

One more, **Michelle Cabala '04** (VP, PGIM Real Estate, DC Platform PM team), is the **only printed class year in
the whole batch** — *"a bachelor's degree in marketing from Seton Hall University in 2004"* — and is **excluded on
seat**, the Flagg handling. The pattern is worth remembering: **employers print graduation years for people whose
careers are told as a story and omit them for people whose careers are told as a sequence of desks.** A missing year
is not a weak candidate.

## The drafting half: the queue was sorted by the wrong key

The brief said not to make this the ninth week of adding drafts to an outbox that never opens, and to favour
converting the cheapest existing yes. Reading the twelve-week queue as a calendar rather than as a list showed why
that has kept failing:

**The three warmest names in the CRM sit in weeks 8, 10 and 12** — Cannone (Stillman CIE Board Vice Chair),
Olaya (two prior yeses to Seton Hall), Kelly '24 (already sat on an unpaid Buccino alumni panel). **And Vina Reddy —
Alumni Board member *and* a panelist on Seton Hall's own BlackRock alumni panel at the 16th O'Brien Colloquium —
was not in the queue at all.**

The mechanism is the file's own **one-first-touch-per-week collision rule**, which fills weeks in the order drafts
happen to get written. With twelve weeks occupied, the next free week was **Mon 2026-12-14**.

> **That rule exists to stop two live reply threads opening in one week. There are zero live reply threads.
> It is throttling a pipe with no flow in it.** It is **suspended until a `sent` status exists** and snaps back on
> automatically the moment one does. **Nothing already scheduled was re-dated.**

### Drafts written (4)

- **BT — Vina Reddy '17, BlackRock.** Re-engage, **supersedes Draft B** (the oldest draft in the file, written
  before the no-AUM / no-terminal-count / no-headcount rules). LinkedIn, **290/300**, send **Tue 2026-09-22**.
  Follow-up **BT2** (144/300) Tue 2026-10-13; `quiet` Tue 2026-11-03. Fallback — a single panel seat on a future
  BlackRock alumni panel — is **held for the reply, not offered in the note**, because the panel has no room.
  Asserts no title, so a title change cannot break it.
- **BU — Andrew Harnischfeger, CFA, PGIM Fixed Income, Newark.** The one net-new cold touch, against four verified
  finds. LinkedIn, **286/300**, send **Tue 2026-09-29**. Follow-up **BU2** (141/300) Tue 2026-10-20; `quiet`
  Tue 2026-11-10. Fallback — a **half-day Pathfinder desk visit for two analysts at 655 Broad Street** — is the
  second message, deliberately not in the first touch.

Mak, Motta and Khalil were **found and deliberately left undrafted**, and their rows say so. One net-new cold touch
was the cap this run set itself.

## Guardrail that had to be written down

**PGIM Real Estate biography pages publish direct work emails in the `firstname.lastname@pgim.com` pattern. The
PGIM Fixed Income pages do not.** Reading a published address is sourcing; extending the pattern to someone who did
not publish one is **guessing an email** — a hard rule that does not bend because the guess would probably be right.
**No address for Mak, Harnischfeger, Motta or Khalil exists anywhere in the CRM and none is to be constructed.**
Both drafts are LinkedIn notes for exactly this reason.

## Calendar correction

The launching brief said *"Today is 2026-09-21 (a Sunday)"* while warning the run about a weekday bug. **It is a
Monday.** The 09-19 rule — *verify every send date against a real calendar* — now extends: **that applies to dates
arriving from upstream too. An instruction is not a calendar.**

Consequence: **BH (Mushock) was scheduled for Thu 2026-09-17, four days ago, and has LAPSED UNSENT** — the first
lapse in the Zoom lane. **Not re-dated**; the 2026-09-03 stop rule holds.

## Channels worked, and what each returned

| Channel | Result |
|---|---|
| **Firm bio-sitemap sweep — PGIM** | **OPENED, then fully enumerated and CLOSED.** 350 bios, 8 SHU. Re-run only against a sitemap diff. |
| **— PGIM Real Estate** | 134 bios, 2 SHU, **both below the seat band.** Closed. |
| **— Jennison Associates** | 81 bios, **0 SHU.** Closed. Negative control. |
| **FINRA BrokerCheck individual API** | **RULING: corroborator, never a discovery vein.** Carries **no education field**, so it can never supply the tie; buy-side PMs at an RIA are usually unregistered. Confirmed Khalil's and Casale's current firms; returned clean negatives on Kolesaire and Pomponio, so those rows cannot be unblocked this way. |
| **NJBIZ** (Finance Power List A–J, K–Z; Leaders in Finance 2025 and 2026) | **CLOSED for the gate.** ~900KB across four pages; *"Seton Hall"* appears **once** and it is Edward Bishof, Seton Hall's own CFO — an employee, not an alumnus. Honoree pages carry **no education field**. Keep as event intelligence. |
| **Simon Quick Advisors' firm-hosted ADV Part 2B** | Re-fetched in full (392KB). **Belfatto is the only Seton Hall mention.** William Conger, who surfaced beside him, is Red Hook Management's CIO with **no SHU tie** — checked and rejected, not assumed. |
| **CFA Society New York — Benjamin Graham Conference bios** | **`cfany.org` returns HTTP 403 to this agent. NOT CLOSED — a Kenneth-browser job**, same category as the Stillman Exchange. A search surface asserts a SHU finance graduate / CFA charterholder, ex-PM in **BofA Capital Management's Quantitative Strategies Group**, is on the page. **Refused, not used** — and the profile is consistent with **Matthew W. Wright, CFA, already banked.** One browser fetch settles it. |
| **CFA Society New Jersey** | **Does not exist.** New Jersey is an *interest group* of CFA Society New York (`cfany.org/new-jersey-group/`). Factual correction for the file. |
| **SHU athletics as an alumni-in-finance channel** | **CLOSED.** Returns Mike Nzei and nothing else; banked since August. |
| **Lord Abbett · Neuberger Berman · Cohen & Steers · First Eagle** | Sitemaps carry **no per-person biography URLs**; directories are client-rendered. **NOT closed — not sitemap-addressable.** They need a different handle. |
| **State Street** | Published leadership bio URL for Anthony C. Bisegna (head of State Street Markets) **404s.** |
| **Generic phrase-first web search** (`"Seton Hall University" + equity research analyst` etc.) | Returns the university-SEO trap for the eighth documented time — SHU course catalogues and program pages. **Firm-first works; stop re-testing phrase-first.** |

## Next run

1. **Draft Mak, Motta and Khalil** — three verified Newark/NYC seats already banked, no sourcing required.
2. **One rendered fetch of the Gary Horbacz PGIM bio** resolves tie, seat and possibly a joined-in anchor in a
   single step. Highest-value single fetch on the board.
3. **Apply the bio-sitemap sweep to the next NJ/NY firm with server-rendered bios.** The method is portable and
   most of the map is unswept.
4. **Ask Kenneth to settle the employer-printed-tie ruling.** Four rows promote on a yes.
5. **The expectation for this lane is revised up, from zero-to-two verified per run to two-to-five** — the first
   upward revision since 2026-09-12, and it is method-backed rather than hopeful.

## Compliance

Zero sends. Zero LinkedIn automation, zero logins, zero scraping of any authenticated surface. No fabricated person,
firm, title, class year, email or relationship. No email address guessed or constructed. No Auctus or Alt. Ego
content anywhere near a fund relationship. `compass.md`, `memory.md` and `decisions/` untouched. Stillman Exchange
untouched, per the standing Kenneth-browser instruction.

**Long-horizon observation, recorded here and going no further: PGIM runs a large, NJ-based investment operation
with a dense Seton Hall population. That is an Auctus-shaped observation. It stops at this line and does not enter
any draft, any CRM row, or any conversation routed through the fund.**
