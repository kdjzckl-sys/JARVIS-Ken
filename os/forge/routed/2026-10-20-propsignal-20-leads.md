# PropSignal: 20 "close fast" leads, two lists of 10

Date: 2026-10-20. For TORQUE, on Kenneth's answer ("10 leads for 2 people" = PropSignal output, 10 per user). The two users are **unnamed**; Kenneth decides who gets A and who gets B.

## Where the lists are, and why not here

The working lists, with owner name, owner mailing address and property address, are:

- `C:\Users\lionelke\Downloads\Prop-Signal-AI\propsignal_LIST_A_rtxl_2026-10-20.csv`
- `C:\Users\lionelke\Downloads\Prop-Signal-AI\propsignal_LIST_B_rtxl_2026-10-20.csv`

Both are gitignored by that repo's `propsignal_*.csv` rule and confirmed untracked. They're not in `os/forge/` because nothing in this folder is gitignored, and the JARVIS auto-commit hook would push owner names and home addresses to GitHub. This file is the scorecard, and it carries no names or addresses.

## Labels (they travel with every row)

- **NOT phone-ready.** ACRIS carries names and mailing addresses only. These lists are for mail or door-knocking. Getting phones needs skip tracing (BatchData, unkeyed).
- **Pre-MLS = "not listed per RentCast at check time 2026-10-20".** There was no other MLS check. 15 of the 20 are "no sale listing on record", which is the absence of a record; RentCast's coverage gaps would read the same way. 5 are "off-market status: Inactive", meaning they were listed once and are now withdrawn or expired.
- **Not scored by the live product.** `compute_lead_score` runs only on ingest, and ingest needs SUPABASE_SERVICE_ROLE_KEY. The score below is `work_rank`, the certification triage rank from `scripts/certify_premls.py`, and every row reproduces it exactly from its parts (asserted in code).

## Why these 20 count as "close fast"

Every lead is an **RTXL**: a release of a NYC estate tax lien recorded in ACRIS. The estate has settled, and the heirs are now legally free to sell. This is the only NYC signal in the stack with a near-term trigger. The TOD and Life Estate deeds that dominate raw ACRIS volume are estate planning by a living owner, so I excluded them.

Two extra filters ran, both free:

1. **Sold check.** For every parcel, I searched ACRIS for any deed, mortgage, satisfaction, contract or agreement recorded after the lien release. Across both passes, **6 had already sold** (a deed after the release), and 5 more had a mortgage or payoff filed since. All 11 were dropped. Every lead below has **no recorded filing after the release**.
2. **RentCast pre-MLS gate** (through the repo's budgeted chokepoint). 29 checks were run; none came back "listed".

Funnel: 45 RTXL filings (240 days) -> top 24 checked -> 7 dropped by the sold check. On the remaining 21, the sold check ran first (free), dropped 4, and the top 5 clean ones were checked. That gave 22 certified and clean; the top 20 are used and 2 are spare. 12 clean candidates are UNEVALUATED. They aren't rejects. The sold check, not the MLS gate, is the biggest filter here: it caught 6 sales among all 45 RTXL parcels, while RentCast flagged 0 of 29 as listed.

## Score breakdown

`work_rank` = 85 (RTXL) + 10 if the owner's mailing address is not the property (absentee heir) + recency (released ≤30d: 25, ≤60d: 18, ≤90d: 10, ≤180d: 3, older: 0).

The lists were snake-drafted by rank (A B B A A B ...), so they're even: A sums to 977, B to 975.

"assessed $" is the NYC DOF assessed value. That's a tax base, not market value: for 1-3 family homes it runs at roughly 6% of market. Use it to compare rows, never as a price.

### List A

| id | work_rank | = RTXL | + absentee | + recency | days since lien released | borough | units | assessed $ | built | RentCast | post-release filings |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A01 | 120 | 85 | 10 | 25 | 28 | Queens | 2 | 48,960 | 1930 | no sale listing on record | none |
| A02 | 110 | 85 | 0 | 25 | 29 | Brooklyn | 1 | 147,240 | 1930 | off-market status: Inactive | none |
| A03 | 103 | 85 | 0 | 18 | 50 | Queens | 1 | 38,100 | 1910 | no sale listing on record | none |
| A04 | 95 | 85 | 0 | 10 | 62 | Brooklyn | 2 | 198,900 | 1899 | off-market status: Inactive | none |
| A05 | 95 | 85 | 0 | 10 | 77 | Queens | 3 | 80,580 | 1960 | no sale listing on record | none |
| A06 | 95 | 85 | 0 | 10 | 89 | Queens | 1 | 59,820 | 1945 | no sale listing on record | none |
| A07 | 95 | 85 | 10 | 0 | 181 | Queens | 1 | 59,220 | 1940 | no sale listing on record | none |
| A08 | 88 | 85 | 0 | 3 | 98 | Brooklyn | 1 | 71,160 | 1940 | off-market status: Inactive | none |
| A09 | 88 | 85 | 0 | 3 | 104 | Queens | 3 | 101,940 | 1960 | no sale listing on record | none |
| A10 | 88 | 85 | 0 | 3 | 146 | Brooklyn | 2 | 180,780 | 1955 | off-market status: Inactive | none |

### List B

| id | work_rank | = RTXL | + absentee | + recency | days since lien released | borough | units | assessed $ | built | RentCast | post-release filings |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B01 | 113 | 85 | 10 | 18 | 42 | Queens | 2 | 128,400 | 1925 | off-market status: Inactive | none |
| B02 | 110 | 85 | 0 | 25 | 27 | Queens | 2 | 66,420 | 1925 | no sale listing on record | none |
| B03 | 98 | 85 | 10 | 3 | 111 | Queens | 3 | 124,440 | 1975 | no sale listing on record | none |
| B04 | 98 | 85 | 10 | 3 | 179 | Manhattan | 3 | 1,476,900 | 1920 | no sale listing on record | none |
| B05 | 95 | 85 | 0 | 10 | 83 | Queens | 4 | 338,850 | 1930 | no sale listing on record | none |
| B06 | 95 | 85 | 0 | 10 | 85 | Brooklyn | 2 | 122,520 | 1899 | no sale listing on record | none |
| B07 | 95 | 85 | 10 | 0 | 193 | Brooklyn | 2 | 108,180 | 1910 | no sale listing on record | none |
| B08 | 95 | 85 | 10 | 0 | 236 | Queens | 1 | 61,020 | 1935 | no sale listing on record | none |
| B09 | 88 | 85 | 0 | 3 | 137 | Brooklyn | 3 | 102,720 | 1899 | no sale listing on record | none |
| B10 | 88 | 85 | 0 | 3 | 141 | Brooklyn | 3 | 254,820 | 1847 | no sale listing on record | none |

## Spend and what's left

RentCast: **29 of 45 spent; 16 remain** in the rolling 30-day window (it rolls off from 2026-11-19). The sold check and ACRIS discovery cost nothing.

## What I can't promise

- "Can close within a short amount of time" is a signal-based inference, not a measurement. Settled estates with no sale filed are the most likely sellers in this data, but nobody has called them, and PropSignal has **0 resolved outcomes** to calibrate against.
- The "owner" on an RTXL row is a party from the release filing (often the estate or executor). It may not be the heir who decides. The mailing address is the best route to that person.
- The list is NYC only. NJ (PropSignal's home market) has no free callable distress source live today. The sheriff-sale connector stays off (Daniel's Law).
- Nothing was sent or contacted. Outreach on these lists is Kenneth's call and the users' to make.
