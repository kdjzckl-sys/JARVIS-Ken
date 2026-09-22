---
name: Maria Scaminaci
network: college
entry: sourced
role: Portfolio Manager, Financials sector — Fordham Student Managed Investment Fund (Spring 2026)
firm: Fordham University (graduated) — incoming analyst, BNP Paribas Global Markets
how_kenneth_knows: ""
how_met: cold
status: cold
sourced: 2026-08-08
first_touch: ""
planned_first_touch: ""
last_touch: ""
next_touch: ""
priority: medium
pirate_overlap: false
# Channel block
email: mscaminaci@fordham.edu
email_source: harvested from this file's own evidence 2026-09-17
email_verified: ""
email_pattern: ""
email_pattern_basis: ""
linkedin: ""
phone: ""
inbox: ""
channel: email
channel_source: ""
channel_verified: verified
channel_checked: 2026-09-17
blocked_by: seat-currency
source_urls:
  - https://www.fordhamsmif.com/current-members
---

# Maria Scaminaci

## Gate fields

| Field | Value |
|---|---|
| Full name | Maria Scaminaci |
| Current firm | ⚠ **CONTESTED — see below.** Fordham University as of Spring 2026; **BNP Paribas Global Markets** thereafter, per a forward-looking statement |
| Current seat | **"portfolio manager for the Financials sector and the ATW coordinator for the Spring 2026 semester"** — verbatim from the roster. Bio opens: **"Maria Scaminaci is a senior from Buenos Aires, Argentina pursuing a B.S. in Finance with a concentration in Value Investing"** |
| Why-them | The roster states she interned at **BNP Paribas Global Markets** and **will be returning after graduation as an analyst for the Strategic Equity Solutions team.** If that happened, she is — as of August 2026 — sitting in a **New York sell-side markets seat**, which is precisely the seat Kenneth is recruiting toward, one to three years ahead of him. **She would be the most directly on-target near-peer in this CRM.** |
| Source URL | `fordhamsmif.com/current-members` (retrieved 2026-08-08) |

## Why there is no draft — two independent failures, either sufficient

**1. The seat is a prediction, not a verified fact.** The roster sentence is
**forward-looking prose written in Spring 2026** — *will be returning after
graduation*. It establishes an intention, not an employment status. **No first-party
page was retrieved that says she currently works at BNP Paribas.** Offers get
deferred, rescinded, and declined. **Field 3 of the gate asks for a current seat, and
this is a future one** — the same failure class as `richard-holowczak`'s snippet-only
directorship and the `patricia-zobel` stale title, differing only in which direction
the error runs. Writing to someone about a job they did not start is worse than
writing to no one.

**2. The destination is probably dead.** `mscaminaci@fordham.edu` is published in
readable text on the roster, **but she graduated in May 2026.** Fordham's alumni
address policy was not retrieved and **must not be assumed.** A LinkedIn fallback was
proposed on the grounds that "Scaminaci" is a rare surname and "BNP Paribas" an
unambiguous employer — **that argument is sound on the destination test and unsound on
the seat**, because it uses the unverified employer to disambiguate the profile. **You
cannot use a claim you have not verified as the tool for verifying it.**

## What would unblock this file

**One first-party retrieval placing her at BNP Paribas today** — a signed piece, a
firm page, a conference roster, a FINRA BrokerCheck record. **BrokerCheck is the right
surface and is known to work**: `api.brokercheck.finra.org/search/individual/<CRD>`
returned clean JSON for Gildea. **A Strategic Equity Solutions analyst is very likely
registered**, so a BrokerCheck name search is the cheapest available unblock and
should be tried on the next pass. If it confirms her, the seat *and* a current firm
affiliation both resolve in one call, and the LinkedIn destination argument then
becomes valid rather than circular.

**⛔ Until then, no draft, and no `@bnpparibas.com` address may be constructed.**

## Cadence

`college` — not applicable. No cadence starts until a first touch exists.

## Touchpoints

- 2026-08-08 — Sourced by extro from the Fordham SMIF member roster. Entered gated on seat currency and destination currency. No contact.

## Notes

- **Also `blocked_by: tucker-silva.md` on one-door-per-board grounds**, independently
  of the two failures above. She is the third of three Fordham SMIF members cleared on
  a single retrieval; Silva is the only one drafted.
- **Method note — a forward-looking sentence on a first-party page is not a first-party
  fact about the present.** The page is authoritative about what was *said in Spring
  2026*. It is not evidence about August. **This is a new entry in this CRM's rejection
  taxonomy**: previous seat failures were *stale* (the page describes a past that has
  ended); this one is *premature* (the page describes a future that may not have
  begun). Both produce the same wrong message. Recorded here because student and
  early-career rosters are full of this sentence shape, and the SMIF sweep proposed for
  the next pass will hit it repeatedly.
- **⛔ Not entered at all — the SMIF "Managing Directors."** Three further roster
  members (Giovanni Crecco, Anagha Nair, Luke Sheth) carry the fund title *Managing
  Director*. These are **student titles, not industry seats**, and entering them would
  put three fictional MDs in a CRM whose whole discipline is that titles are load-
  bearing. Left out deliberately.
