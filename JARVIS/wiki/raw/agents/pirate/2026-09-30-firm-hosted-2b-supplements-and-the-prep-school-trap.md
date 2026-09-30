# pirate — 2026-09-30 — Firm-hosted 2B supplements, and the prep-school trap

**Run type:** source + draft (daily alumni pass, Hall Street Fund)
**Date run:** Wednesday 2026-09-30 (weekday checked against a calendar)
**Files written:** `areas/network/alumni/pipeline.md` · `areas/network/alumni/events.md` ·
`areas/network/alumni/unverified.md` · `areas/network/pirate/state.md`
**Entities (no wiki pages exist yet; plain text so no dangling links):** Hall Street Fund · Seton Hall University · Stillman School of Business

---

## Headline

**2 net-new verified, 1 net-new unverified, 1 affiliate-trap refusal, 2 drafts written (plus follow-ups and
post-acceptance messages).** Below the 5–10 target. The gate rejected the rest and nothing was padded.

**The constraint, stated once: `0 sent`, ten consecutive weeks.** Since 09-21 three more send dates have passed with
nothing sent (BT Reddy 09-22, BI Mancini 09-24, BU Harnischfeger 09-29). None is re-dated.

## What entered the pipeline (2)

| Name | Seat | Tie | Year handling |
|---|---|---|---|
| **Jerry Weidner, CFA** | VP, Wealth Investment Advisor, Wilmington Trust N.A. (Portland, ME); prior People's United client PM 2019–22, **JPMorgan Asset Management 2010–19** | B.A. Finance, SHU, printed in Wilmington's own Part 2B (dated 18 Aug 2026) | **~2009–2010, derived** from a printed birth year (1987) and a printed first employer (2010). Two anchors that agree |
| **Joseph R. Pecoraro, CFP** | Wealth Advisor, Beacon Pointe Advisors, **Summit, NJ**, about 15 minutes from campus | BS Business Admin, Finance, SHU, printed in Beacon Pointe's Part 2B (June 2026) | **~2013 (band 2012–14), derived from the printed birth year (1991) alone.** Flagged as the weaker derivation |

Both are **tier 3 (wealth)**. That's an honest result: this run's productive vein surfaces advisers, not traders.
**No draft asserts either year.**

## The vein: Part 2B supplements the firm itself publishes

A Form ADV Part 2B supplement prints **year of birth + education + dated business history** for every advisory
person, and some firms host their own. Four directories were worked in full:

- **Wilmington Trust** (3 editions): 1 hit (Weidner).
- **Beacon Pointe**, enumerated through the WordPress media API (`/wp-json/wp/v2/media?search=ADV2B`). 361 files,
  reduced to the latest per office, gives 60 office supplements, both NJ offices included: 1 real hit (Pecoraro) and 1 trap.
- **Baird's other-manager ADV directory**: 29 manager ADVs/2Bs (AB, Allspring, Franklin, Loomis, **Neuberger**,
  Nuveen, PIMCO…): 0.
- **Chase/J.P. Morgan single-manager-strategies index**: 51 manager ADVs, a real index replacing the 09-03
  filename guessing. Its one hit was the known positive (James P. Cullen, already banked), so the method works; it has no new names.

**The WordPress media-API trick now works on two unrelated sites** (`blogs.shu.edu` on 09-18, Beacon Pointe today).
It's a general tool for any RIA that uploads its 2Bs to WordPress.

## The trap: Seton Hall **Preparatory** School

Beacon Pointe's Roseland, NJ supplement matched `grep -i "seton hall"` on an associate whose degree is from Elon.
The line was *"Full-Time Student, Seton Hall Preparatory School, 2018–2022."* Seton Hall Prep is in West Orange,
so NJ firms will keep printing it. **That makes ten instances of the affiliate trap. From now on every grep hit is
read for "Preparatory" before it counts.**

## Closed with real zeros (content verified, not assumed)

MetLife Investment Management 212 bios · Nuveen 266 · Invesco 115 · Wealthspire 373 · Focus Partners 1,314 (1 hit,
Salotti; 337 pages hit HTTP 429 on the first pass and were **all re-fetched**, 0 errors) · StoneX Prime Services 26 (only Khalil; most bios carry no education, so this zero is weak) ·
PGIM US sitemap diffed vs 09-21 (no change).

**Not closed: Cerity Partners** (NYC, NJ offices; 1,601 bios enumerated). The first 301 fetches all timed out, which
looks like throttling, so the sweep was aborted. A timeout is not a negative. Re-run it single-threaded.

**Phrase-first search failed for the ninth time.** Eight bio pages were surfaced with Seton Hall "ties" in the
search engine's summaries. **None of them prints Seton Hall on primary read.** All refused.

## The one that got away: Matthew Salotti, CFA

**MD, Research at Focus Partners Wealth, 599 Lexington Ave.** He leads the institutional diversifying-strategies
team: public and private credit, fixed income, royalties, real assets, specialty finance. **B.S. Finance, SHU,
printed by the employer.** He's the best seat this run found, and **there is no year and no dated anchor anywhere
public.** Focus publishes only its 2A. He is in `unverified.md`, and one question from Kenneth closes it.

## Drafts (2 cold first touches, both tier 1, both flagged "draft next run" on 09-21)

- **BV — Joseph Khalil, StoneX global macro trading.** LinkedIn **272/300**, send **Tue 2026-10-06**; Zoom offered
  Thu 10-22 or Tue 10-27, 6pm ET, two analysts; 15-min fallback; "No is fine." BV2 (188/300) Tue 10-27; quiet Tue
  11-17. Hook: a Seton Hall **math** degree taken to Soros and Graham, and Kenneth is a Math Finance major.
- **BW — Scott J. Motta, PGIM securitized products PM/trader, Newark.** LinkedIn **266/300**, send **Tue
  2026-10-13**; Zoom Thu 10-29 or Tue 11-03, 6pm ET; 15-min fallback. The Pathfinder half-day desk visit is held
  for a third message, sent only after a good Zoom. BW2 (187/300) Tue 11-03; quiet Tue 11-24.
  **PGIM one-note lock: BU or BW, never both open at once.**

Neither draft asserts a class year, an AUM, a terminal count or a headcount. Both have post-acceptance messages
written (BV-A, BW-A) that name the date, time, format, audience and a single concrete question.

**Not drafted, on purpose:** Weidner and Pecoraro (tier 3; Pecoraro is earmarked for the first in-person networking
night with a booked room) and Mak (PGIM lock).

## Events

No event is live. Bethany Hall 118 is still unbooked (seventh run), so **Oct 7 is effectively lost** for this
semester. The panel lane is suspended and the judge lane is closed. Every ask is the standing 30-minute Zoom.

## Next run

1. **Before sourcing, check for a `sent` status.** If there is one, the one-per-week rule snaps back on.
2. The 2B vein is portable. **Work NJ-headquartered RIAs and trust banks that self-host 2Bs** (WordPress media API
   first, then `/wp-content/uploads/` search results). Expect wealth seats, and say so.
3. **Salotti's year** is one Kenneth question. So are Godwin, Maxwell and Casale, via the unanswered 09-21
   provenance ruling.
4. **Re-run Cerity Partners single-threaded** (1,601 bios, NYC + NJ offices). It's the largest unswept NJ/NY roster
   on the board.
5. Horbacz: both US bio paths 404. Treat it as weak evidence of a departure. Don't assert his seat.

## Compliance

Zero sends. No LinkedIn automation, login or scraping of any authenticated surface. StoneX was read through
WebFetch after a Cloudflare challenge on curl: public pages, no bypass tooling. No fabricated person, firm,
title, class year, email or relationship. No email constructed. Salotti's page publishes one and it is not
extended to anyone. `compass.md`, `memory.md` and `decisions/` untouched. Stillman Exchange untouched.

**Long-horizon observation, stopping here:** today's vein is dense with multi-office wealth RIAs. That's an
Auctus-shaped observation. It goes into no draft, no CRM row, and no conversation routed through the fund.
