# Auctus call sheet — 2026-07-29

Generated off `areas/auctus/lambo/cold-call-queue.csv` after the ranking fix in
`bin/loops/gates/boutique-filter.py`. 371 dialable independents; this is the top 20.

**What changed today:** verification was the outright primary sort key, so all 106
phone-verified leads outranked every unverified one regardless of fit. That buried
26 of the 49 best-fit leads below rank 100 — Carole McCann (score 50, tied with the
#1 lead) sat at rank 109. Ranking now buckets by fit tier first, verified-first
*within* a tier. McCann moved 109 → 6, Kevin Joyce 116 → 51.

`V` = phone confirmed direct-dial. `n` = number sourced but unconfirmed — still
worth dialling (30-second cost to test), just expect a higher bounce rate.

---

## Group A — NJ residential (ranks 1–5, 8–15)

The Aston angle applies here and only here. Wedge: **municipal resale-certificate
(CCO) clearance**. NJ is ~70 towns with ~70 different rulebooks, and in most shops
the knowledge of which town wants what lives in one person's head. That is the
opening idea — it converts something the broker treats as normal into a risk he
personally owns. A single-town shop shrugs; a six-town shop stops.

Opener (Angle 1, adapted for phone):

> "Quick question and I'll be 30 seconds — when a file needs a resale cert or CCO
> pulled, how many towns are you covering, and is there one person who knows all of
> them? … Right. That's the thing I fix. When they're out, does the closing move?"

Qualifier: **six or more towns** = keep going. One or two towns = thank them, hang up.

| # | Fit | V | Company | Decision maker | Phone | City |
|---|-----|---|---------|----------------|-------|------|
| 1 | 50 | V | Hauss & Dwell Real Estate | Julio Gallardo · Broker/Founder | 201-877-5815 | Hoboken |
| 2 | 50 | V | Coldwell Banker Realty – Hoboken *(franchisee)* | Jill Biggs · Team Leader | 201-798-3300 | Hoboken |
| 3 | 50 | V | Harper Management | Bob Harper · Principal | 973-674-5700 | East Orange |
| 4 | 50 | n | Joseph A. Del Forno Inc | Paul Del Forno · Broker/Principal | 201-432-7000 | Jersey City |
| 5 | 50 | n | MIG Real Estate | Anthony Marin · CEO/Founder | 973-771-5170 | Newark |
| 8 | 48 | V | Hudson Digs Realty LLC | Michael Dibi · Broker of Record | 703-217-1659 | West New York |
| 9 | 48 | V | EXIT Realty Urban Living | Sunil Chillar · Broker/Owner | 201-954-0292 | Jersey City |
| 10 | 48 | V | Mid-Realty Inc | Jarlynn Hyde · Owner/Broker | 201-991-5719 | Kearny |
| 11 | 48 | V | Rosa Agency Inc | Augusto (Augie) Neno · Owner/Broker | 201-997-7860 | Kearny |
| 12 | 48 | V | JCity Realty LLC | Natalie Miniard · Principal Broker | 201-714-7777 | Jersey City |
| 13 | 48 | V | D'Amario Management Inc. | Gina D'Amario-Aubin · Owner | 973-345-7117 | Paterson |
| 14 | 48 | V | Scott Title Services LLC | Richard Scott · Principal | 732-842-9900 | Shrewsbury |
| 15 | 48 | V | Realty Executives Elite Homes *(franchisee)* | Matthew De Fede · Broker/Owner | 862-228-0554 | Nutley |

Two notes on this group:

- **#14 Scott Title Services is a title company, not a brokerage.** It scores 48
  because the scorer rewards ops-heavy real-estate-adjacent firms, but it sits on
  the other side of the closing desk. The CCO angle lands differently — they *are*
  the clearance function. Either re-pitch as "you're doing this manually for every
  file" or skip.
- **#2 and #15 are franchisees.** Kept deliberately (brand-affiliated but
  independently owned, so the owner still buys), but they may have some
  corporate tooling already. Expect a "we already have a system" objection.

## Group B — NY (ranks 6, 7, 16–20)

**Do not use the NJ CCO angle on these.** New York has no NJ-style municipal
resale-certificate regime, and leading with it marks you as someone reading a
script. This group needs its own wedge and Aston has not written one — that is the
gap to close before this half of the sheet is callable.

| # | Fit | V | Company | Decision maker | Phone | City |
|---|-----|---|---------|----------------|-------|------|
| 6 | 50 | n | Hudson Heritage Realty, Inc. | Carole M. McCann · Broker/Owner (est. 1991) | 845-656-1651 | Washingtonville |
| 7 | 48 | V | The Modlin Group | Adam Modlin · Founder & CEO | 212-586-3821 | Manhattan |
| 16 | 48 | V | Salmon Real Estate | Christine DeHart · Broker/Owner | 917-417-9450 | Staten Island |
| 17 | 46 | V | Leslie J. Garfield & Co | Jed Garfield · Owner/Managing Partner | 212-574-6980 | Manhattan |
| 18 | 46 | V | Bohemia Realty Group | Sarah Saltzberg · Co-Founder/Principal Broker | (212) 663-6215 | Manhattan |
| 19 | 46 | V | Mirador Real Estate | Karla Saladino · Managing Partner | (212) 248-3333 | Manhattan |
| 20 | 46 | V | Coleman Real Estate | Matthew Coleman · Owner/Broker/President | 212-677-4040 | Manhattan |

McCann is the one to call by name regardless — HGAR REALTOR of the Year, founder-owner
since 1991, fit 50. Upstate NY (Orange County), so the pitch is volume-driven ops,
not municipal clearance.

---

## The honest read

The Chairman's Jul-31 checkpoint (2 calls/wk) is at 0/2 with two days left — the
fourth consecutive miss. The queue has not been the blocker for some weeks; 106
confirmed direct-dials were sitting there. The ranking bug made the *best* names
hard to find, which is worth fixing and now is, but it does not explain 0/2.

Group A is callable right now. Group B is not, until someone writes the NY angle.
