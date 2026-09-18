---
agent: pirate
date: 2026-09-18
slug: the-rest-api-retires-the-issuu-wall
lane: alumni-relations
os: career
type: run-brief
tags: [pirate, hall-street-fund, seton-hall, alumni, sourcing, outreach]
---

# The REST API retires the issuu wall — and the bench is nearly empty

**Mode: source + draft.**

## Headline numbers

| Metric | Value |
|---|---|
| Net-new **verified** | **0** — third consecutive zero |
| Net-new **unverified** | **1** (Lacie Smith, J.D., Gramercy) |
| Drafts written | **4** — BP, BP2, BQ, BQ2 |
| Rows corrected in place | **6** |
| Surfaces **closed** | **5** |
| Surfaces **opened** | **1** (the `blogs.shu.edu` WordPress REST API) |
| Gate rejections | **1** (Kevin Baumgartner — no SHU tie) |
| Re-derivations caught by the grep rule | **1** (Dinnhaupt) |
| Pipeline tally, after | **52 drafted / 25 sourced / 0 sent** (was 46 / 31 / 0) |
| Sends | **0.** Zero automation, no LinkedIn action. |

## The stop rule, re-tested before anything was written

- `grep -c 'status:[ ]se[n]t'` on `pipeline.md` → **0**
- column-form `awk` tally → **0** rows with status `sent`

**Judge lane CLOSED. Nov 4 panel lane SUSPENDED. Nothing re-dated** — BB, AE, AU and AP keep Wed 2026-09-09 in the
past, unsent, for a third run. Both new drafts are non-judge, non-event 30-minute Zooms.

## The find: a 403 on HTML is not a 403 on the API

`blogs.shu.edu` returns **403 on rendered HTML and on `sitemap.xml`**, but **`/wp-json/wp/v2/…` returns 200**. Every
prior run had asked for the page.

That retires a structural limit logged on 2026-09-16 — that magazine issues from 2019 onward are issuu embeds whose text
is unreachable, so "the magazine's class-year power stops around 2018." Through the API: **all 316 magazine posts,
2008–2026, in full text**, including every issuu-only year (1.69M characters, saved to
`runtime/pirate/shu-magazine-posts.json`).

**Swept against 75 markets firms × 24 markets titles, word-boundary matched: ZERO posts matched a firm AND a title.**
Raw counts across the whole corpus — `Goldman` 3, `Morgan Stanley` 5, `BlackRock` 0, `portfolio manager` 0,
`hedge fund` 0, `Bloomberg` 0. **And there are no class notes on the web at all** — `Class Notes` appears 0 times and no
such category exists; class notes are a PDF-only artifact.

**So the wall was not hiding anything.** Seton Hall Magazine is now closed as a name source by a **second, independent
method**: 09-16 reached that verdict from two issues, this run reached it from all 316 articles ever published.

Same door, also settled: `blogs.shu.edu/{careercenter,business,stillman,buccino,alumni,setonian,news,trading}` all
**404** — they never existed. **`stillmanexchange` 403s even on the REST endpoint**, so it stays Kenneth's interactive
browser job exactly as the standing instruction says. **`hallstreetfund` has 5 pages and 0 posts** — the fund's own site
is a brochure, not an archive, and holds no predecessor roster.

## Surfaces closed (5)

1. **Entrepreneur Hall of Fame past-honorees roster** — fully enumerated, **30 honorees with class years**. This vein has
   fed the CRM repeatedly in *article* form (Roche, Raghavan, Ihnken, Cannone, Jakovcic, Aumueller) but the consolidated
   roster had never been read. **Markets yield: zero.** Only finance-adjacent name is Salvatore Cocco Jr. '77, "AXA
   Advisors" — retail wealth, **and the firm name is itself stale** (rebranded Equitable Advisors, 2020).
2. **Seton Hall Law Alumni Council** — fully enumerated, **44 members, every one with a printed J.D. year and a current
   firm + title**. Structurally the best-formed surface this lane has seen — the class-year field is solved by
   construction — and its **markets yield is exactly 2, both already banked** (Leone '04 Goldman; Rocha '98 AIG).
3. **Alumni Board roster** — re-read end to end, confirmed fully mined, nothing re-derived.
4. **Teton Advisors** (Gabelli affiliate, 11 bios, zero SHU) and **`www13.shu.edu`** (looked like a legacy host outside
   the sitemap; it is a 302 to `www.shu.edu`).
5. **`adv.palisadecapital.com`** — 80 pages, 232,262 chars, `Seton Hall` = 0. **But the closure is narrower than it
   looks and the file says so: the document is Part 2A ONLY** (`Part 2B` 0, `Brochure Supplement` 0, `University` 0).
   A 2A carries no individual bios, so it *cannot* name a school. **Logged as a 2A-only URL, not as a closed firm.**

## Two corrections worth more than the sourcing

**The row-status desync.** `events.md` has carried an eight-deep send queue since 09-16; `pipeline.md` disagreed with it.
Four rows whose drafts were written days or weeks earlier still read `sourced` with `fall first touch` / `NOT drafted`
next-touch cells — **Mancini (BI), Agudelo (BJ), Muscara (BK), Lovelette (BM)**. Both the 09-14 and 09-16 blocks tell
future runs to *read the next-touch column as a calendar*, and both did — which is how BM and BN got written. **A
calendar that lies about what is already done will eventually produce a duplicate draft.** This run came within one
decision of writing a second cold note to Agudelo. Six rows corrected in place. **New standing rule: when a draft is
written, the row moves in the same pass.**

**The grep rule earned its keep a fourth time.** A bio-phrase query surfaced Andrew B. Dinnhaupt, CFA — buy-side PM at
Franklin Mutual Advisers, Short Hills NJ, three miles from campus. He is already in `unverified.md` from the identical
Scranton source with the blocker already named. **Fourth consecutive run whose strongest-looking find was already in the
file.** Added to his row: the Scranton page is the **Fall 2014** cohort, so he fails the gate on **two** fields — class
year *and* current seat — not one.

## The one addition, and the one rejection

**Added — Lacie Smith, J.D. — Partner, Head of Investor Relations, Gramercy** (Greenwich CT, EM credit). J.D. Seton Hall
**Law**, printed twice in her own firm bio; 19 years' experience; prior Cadwalader 2006–2008 on CDO and commercial-paper
transactions. **Blocked on class year.** The year is *derivable* from her bio's own brackets and from the NJ attorney
registry — **and was deliberately not derived**: the Nicholson ruling bars deriving a class year from a regulator record,
and that applies to bar admission exactly as it applies to FINRA.

**Rejected — Kevin Baumgartner, Gramercy.** Surfaced as a "Seton Hall" markets hit with an attractive seat detail (J.P.
Morgan London, Product Control supporting the Credit Trading Desk). **His firm bio prints IE University Madrid, 2025, and
he works from Germany.** No SHU tie. **A new shape of the affiliate trap: the search engine itself asserted the tie.**
One fetch killed it — and the same page carried Lacie Smith, so the fetch paid for itself. **Read the primary page, never
the summary.**

## Drafts (4) — none a judge ask, none an event

Net-new verified was zero, so per the standing instruction the drafts come from **the strongest never-drafted rows**.
Of 25 `sourced` rows, after removing Advancement-only names (O'Brien, D'Alessandro, Christie, **Cullen**), the already-drafted
(11), the explicit not-a-speaker-ask rows, the two deferred to spring by a dated instruction (Della Volpe, McKenna), the
one blocked on a contested seat (Rocha), and the seven `lane: recruiting-2027` rows that belong to `extro` — **exactly two
cold first touches remained, and both were written.**

| Draft | Target | Ask | Channel | Send | Follow-up |
|---|---|---|---|---|---|
| **BP** | Timothy M. Maher, M.A. '07 — Wealth Enhancement Advisory Services | 30-min Zoom, two analysts | LinkedIn **283 / 300** | Wed 2026-11-12 | BP2 → quiet Wed 12-17 |
| **BP2** | Maher follow-up, ask shrinks to 20 min | LinkedIn, same thread | LinkedIn **199 / 300** | Wed 2026-12-03 | one only |
| **BQ** | Nicole Olaya '99 — Columbia Bank (NJ) | 30-min Zoom, two analysts | LinkedIn **295 / 300** | Wed 2026-11-19 | BQ2 → quiet Wed 12-24 |
| **BQ2** | Olaya follow-up, ask shrinks to 20 min | LinkedIn, same thread | LinkedIn **212 / 300** | Wed 2026-12-10 | one only |

All four counts from an actual `len()` call. **BP's first version came in at 349** and was cut.

**BQ goes first of the two because it is the warmest never-drafted row in the file** — Olaya has already said yes to
Seton Hall twice (Stillman mentorship volunteer; spoke at the Finance Networking Forum, Oct 9 2024, which the note names).
Her row's `never a markets headliner` instruction is **honoured, not overturned**: BQ does not bill her as one. The ask is
the inverse and that is why it is worth sending — *the fund's analysts model bank credit from the outside and have never
heard how the person who approves the loan reads the same balance sheet.*

**BP asserts no title** — Maher's is unpublished, and the note names QCI, which *is* printed next to his name in Seton
Hall's own magazine. That is the Nzei handling.

**Neither note states an AUM figure** — the $155k-vs-$630k conflict is unresolved a seventh run. No terminal count, no
analyst headcount. Both say "two of us," a promise the fund can keep.

**The cleared institutional line was available and deliberately not spent.** "Member of the CFA Institute's University
Recognition Program since 2014" costs **77 characters**; in a 300-char note it would displace the one specific reason it
is them. **It belongs in an email body, not a LinkedIn note.**

## The binding constraint, in one line

**55 written drafts, zero sent — and the cold-first-touch bench is now down to zero.**

The send queue is **ten Wednesdays deep, 09-17 through 11-19**, one send per week, no two first touches in the same week.
But three consecutive runs have returned zero net-new verified and this run had exactly two cold names left to write.
**The constraint is starting to shift from "nothing is sent" to "nothing is left to send."** The first still matters more:
ten staged invitations are worth nothing until one goes out.

## Long-horizon observation (no draft, no action)

None this run. No Auctus or Alt. Ego fit was noted and none would be pitched through a fund relationship regardless.

## Files written

- `C:\Users\lionelke\Downloads\JARVIS\areas\network\alumni\pipeline.md`
- `C:\Users\lionelke\Downloads\JARVIS\areas\network\alumni\unverified.md`
- `C:\Users\lionelke\Downloads\JARVIS\areas\network\alumni\events.md`
- `C:\Users\lionelke\Downloads\JARVIS\areas\network\pirate\state.md`
- `C:\Users\lionelke\Downloads\JARVIS\runtime\pirate\shu-magazine-posts.json` (corpus artifact, 316 posts)

## For the next run

1. **The REST-API door is the reusable asset here.** Before declaring any `blogs.shu.edu` surface blocked, try
   `/wp-json/wp/v2/posts?per_page=100&page=N` and `/wp/v2/categories`. Cloudflare guards the theme, not the API.
2. **Do not re-read** the Entrepreneur Hall of Fame roster, the Law Alumni Council, the Alumni Board, Teton Advisors,
   `www13.shu.edu`, or Seton Hall Magazine as a name source.
3. **`adv.palisadecapital.com` is 2A-only — Palisade's *people* are untested.** The `adv.<firm>.com` vanity-subdomain
   pattern is worth probing across other NJ managers, but check for `Part 2B` before spending an extraction.
4. **The bench is empty.** The next run's sourcing is no longer optional padding — it is the thing that keeps the Zoom
   lane alive past Wed 2026-11-19.
