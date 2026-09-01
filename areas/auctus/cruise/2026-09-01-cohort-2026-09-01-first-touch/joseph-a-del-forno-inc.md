# Joseph A. Del Forno Inc — First Touch (Email)
**Date:** 2026-09-01
**Cohort:** `cohort_2026_09_01` (`areas/auctus/bmw/outbound.json`)
**Stage:** contacted — this is NOT a first contact with the firm
**Decision-maker:** Paul Del Forno · Broker / Principal
**Channel:** Email (cruise)
**Status: DRAFT — pending approval. Not queued to any send tool. Nothing sends.**

---

## Route

| Field | Value |
|---|---|
| **To** | `pauldelforno@gmail.com` |
| Provenance | `areas/auctus/enrich/channels.json` → `confidence: verified` |
| Method | Listed directly under Paul Del Forno on the firm's own staff directory |
| Source | https://www.delfornorealestate.com/our-team/ |
| deals.json `channels.email` | **NOT USED** — bmw-inferred, unsafe |
| **Supersedes** | `areas/auctus/cruise/2026-07-14-contacted-straggler-batch-20/brief.md` §1 — addressed `info@delfornorealestate.com` (role box) and opened with a bare `Hi,` and no name. Staged, never sent. Replaced, not appended. |

---

## DM authority — read before release

`dyno` routed Paul Del Forno as Broker/Principal. The bosch sidecar note records that the same team page lists **Vito Del Forno as Broker of Record** (`Vito@DelFornoRealEstate.com`), with Paul listed as an agent.

Both addresses sit on the firm's own page. But Broker of Record is the title that signs. **Confirm Paul holds the operating decision before release** — if he doesn't, this copy runs to Vito unchanged. I am not re-routing on my own judgment: dyno named Paul, and the sidecar note is context, not a contradiction I get to settle.

## Personal-inbox note

`pauldelforno@gmail.com` is a personal Gmail published on the firm's own team page — normal for a family brokerage of this age. The copy is written person-to-person: no statistic in the opener, no cohort framing, nothing that reads as a mass send.

---

## Step 1 — Day 0 (first touch)

**Subject:** JC landlord registration — the March 3 clock on your managed units

Paul —

Del Forno has run brokerage and property management out of Jersey City since 1962, which puts you on both sides of Ordinance 25-125: the units you manage have to be current on the March 3 annual registration, and the October 2025 minimum-penalty schedule starts the clock at $100 per unit per day when one isn't.

On a book that size the exposure isn't the rule. It's that nobody owns the calendar — registration status, filing dates and the tenant notices that go with them sit across a few people and a spreadsheet, and you find out one lapsed when somebody else tells you.

We build the layer that holds it: registration tracking per unit, filing-date alerts before the window closes, and the tenant comms that follow, without anyone re-checking it by hand.

Worth fifteen minutes to walk your portfolio through it?

Kenneth Lionel
Auctus Systems & Ops

---

## Step 2 — Day +4 (bump)

**Subject:** re: JC landlord registration — the March 3 clock on your managed units

Paul — a question rather than a pitch: on the managed units, does someone tell you when a registration is about to lapse, or do you catch it?

If it doesn't happen, that's genuinely useful to hear and I'll stop.

Kenneth

---

## Step 3 — Day +9 (close the loop)

**Subject:** re: JC landlord registration — the March 3 clock on your managed units

Paul — closing this out on my end. If the registration calendar is already handled, that's the right answer and I'd rather know it than keep writing.

If it isn't, the door's open whenever.

Kenneth

---

## Hook

| Field | Value |
|---|---|
| Cohort | C — NJ PM / landlord ops |
| Inherited hook | Rent-control compliance stack |
| Dated why-now | JC Ordinance 25-125; Oct-2025 minimum-penalty schedule ($100/unit/day); Mar 3 annual registration. Brokerage **+ PM arm** since 1962 — bmw "tier-1 double-wedge" |
| Invented? | No. Both dates and the double-wedge come from bmw's 2026-07-02 signal note in `log.csv` |
| CTA | One — 15-minute call |

## Gates

| Gate | Result |
|---|---|
| Verified-only | PASS — sidecar `confidence: verified` |
| Auto-send | NO — draft only, no send tool bound |
| Approval | Kenneth |
| On reply | Exits cruise immediately. lambo owns it. Remaining steps do not fire. |
