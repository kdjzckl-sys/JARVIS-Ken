# pirate — 2026-10-01 — The bio-API anchor, and a rates-desk head

**Run type:** source + draft (daily alumni pass, Hall Street Fund)
**Date run:** Thursday 2026-10-01 (weekday checked)
**Files written:** `areas/network/alumni/pipeline.md` · `areas/network/alumni/events.md` · `areas/network/alumni/unverified.md` ·
`areas/network/pirate/state.md`
**Entities (no wiki pages exist yet; plain text so no dangling links):** Hall Street Fund · Seton Hall University · Stillman School of Business

---

## Headline

**2 net-new verified, 0 net-new unverified, 5 refusals/exclusions, 2 drafts (plus follow-ups and a post-acceptance message).** Below the 5–10
target. The gate rejected the rest, ~4,000 bios across ten rosters, and nothing was padded. **Unlike the last run, both names are markets-facing,
and one is tier 1.**

**The constraint, stated once: `0 sent`, eleventh consecutive week.** BJ (Agudelo) is due today.

## What entered the pipeline (2)

| Name | Seat | Tie | Year handling |
|---|---|---|---|
| **Matthew Scott** | SVP, **Head of Core Fixed Income and Multi-Asset Trading, AllianceBernstein, New York**. Trader since 2007: rates and inflation derivatives, govvies incl. TIPS, securitizations | BS finance + MBA finance, SHU, printed by AB | **~2000–2001, derived** from AB's own structured `yrsOfExperience: 01/01/2001` field |
| **James P. Furey** | **MD, Financial Services capital raising, Piper Sandler** (NYC number; FINRA branch Greenwich CT). Ex-Sandler O'Neill 2009–2020: bank recapitalizations, advised Treasury on ~$4.0bn TARP disposals | BS finance cum laude, SHU, printed by Piper Sandler | **~2009 (band 2008–09), derived**: firm-printed June 2009 join + FINRA CRD 5446500, single employer ever, Series 7 10/5/2009 |

**No draft asserts either year.**

## The door: the employer's bio API

AB's bio pages are JS shells, with nothing in the HTML and WebFetch failing on a header overflow. But the page points at
`/services/commons/bio-api.<slug>.en-us.json`, which returns **industry start and firm start for every person**. That's a firm-printed career-start
date, which is exactly the class-year anchor this file keeps hitting a wall over. Swept all 255 AB slugs: 1 hit. **The pattern (`data-bioapi` or
similar under a JS shell) is the thing to hunt for on the next JS-rendered roster.** Franklin Templeton and Fiduciary Trust are first.

## Closed (real zeros unless marked)

Piper Sandler 616 (1 hit) · AB 246 (1 hit) · PJT 333 · Lincoln 380 · Blue Owl 538 (only Kirshenbaum, already excluded) · Bessemer Trust 327 (2 hits,
both out of scope on seat) · JPM Private Bank NAM 332 · Hamilton Lane 268 · **Janney 947 (weak zero: only 40 pages print education)** · SHU sitemap delta
since 09-19 (323 new URLs, 0 markets).

**Blocked, not zero:** Cerity (WAF block plus a 10s crawl-delay, not bypassed), Evercore / Moelis / Boenning (0-byte), Houlihan Lokey (Incapsula),
Fiduciary Trust (Angular shell). FINRA's API reset after ~5 queries, and Riggi / Guevara / Ken Nguyen have no matching registration anyway.

**Traps refused:** a second James Furey (Princeton '83, Furey Research). **Phrase-first search failed a tenth time:** PGIM's Kenneth Moore has no
Seton Hall on primary read.

## Drafts

- **BX — Matthew Scott, AB.** LinkedIn **293/300**, send **Tue 2026-10-20**. Zoom offered Thu 11-05 or Tue 11-10, 6pm ET, two analysts, 15-min fallback,
  "No is fine." BX-A question: *when do you reach for TIPS over an inflation swap?* BX2 (197/300) Tue 11-10; quiet Tue 12-01.
- **BY — James P. Furey, Piper Sandler.** **Email to the address his own bio page publishes** (not constructed; pattern not extended). Send **Wed
  2026-10-21**. Zoom offered Thu 11-12 or Tue 11-17, 6pm ET; 15-min or two-line-reply fallback. Question: *common vs preferred vs sub debt for a bank
  raise, and how much the investor conversation moves it.* BY2 Tue 11-17; quiet Tue 12-08.

**Why cold, not warm:** nobody has replied, spoken or judged, because nothing has been sent. The warm drafts (Hart, Mushock, Reddy) lapsed and the
stop rule forbids re-dating them.

## Events

No dated event is live. The room is still unbooked (eighth run) and Oct 7 is gone. **No event gap set priority; seat quality did.** No tentative date
was invented.

## Next run

1. **Check for a `sent` status first.** If one exists, the one-per-week rule snaps back and BY slides a week.
2. **Hunt the bio-API pattern** on Franklin Templeton / Fiduciary Trust (NYC, NJ teams) and any other JS-shell asset-manager roster.
3. **Cerity**: only via a slow lane that honours the 10s crawl-delay. Otherwise park it.
4. **Salotti, Riggi**: each closes on one Kenneth question (Riggi via Jim O'Brien's office).

## Compliance

Zero sends. No LinkedIn automation, login or scraping of any authenticated surface. LinkedIn was touched only as search-engine result pages, and those
returned no profiles. No WAF or bot block was bypassed. No fabricated person, firm, title, class year, email or relationship. The one email used is
printed on the recipient's own firm page. `compass.md`, `memory.md` and `decisions/` untouched.

**Long-horizon observation, stopping here:** none this run.
