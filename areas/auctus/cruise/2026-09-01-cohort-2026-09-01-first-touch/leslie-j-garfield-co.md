# Leslie J. Garfield & Co — First Touch (Email)
**Date:** 2026-09-01
**Cohort:** `cohort_2026_09_01` (`areas/auctus/bmw/outbound.json`)
**Stage:** contacted — this is NOT a first contact with the firm
**Decision-maker:** Jed Garfield · Managing Partner
**Channel:** Email (cruise)
**Status: DRAFT — pending approval. Not queued to any send tool. Nothing sends.**

---

## Route

| Field | Value |
|---|---|
| **To** | `jhg@lesliegarfield.com` |
| Provenance | `areas/auctus/enrich/channels.json` → `confidence: verified` |
| Method | Listed directly under Jed Garfield, Managing Partner, on the firm's own agent bio page |
| Source | https://lesliegarfield.com/agents/jed-garfield |
| deals.json `channels.email` | **NOT USED** — bmw-inferred, unsafe |
| **Supersedes** | `areas/auctus/cruise/2026-07-02-leslie-j-garfield-co/brief.md` — addressed `jed@lesliegarfield.com`, a guessed first-name expansion, and marked it "direct-name pattern on firm domain, not a catch-all." It was neither verified nor correct. Real local part is `jhg@` — initials, not first name. Staged, never sent. Replaced, not appended. |

---

## Hook adjustment, stated rather than buried

Garfield inherits cohort B's hook, "NAR buyer-rep / deal desk." **I am running the deal-desk half and dropping the buyer-rep half**, and the reason is in the lead's own signal: roughly 90% of Garfield's transactions are **sell-side**. A buyer-representation-agreement pitch to a firm that mostly represents sellers is a message about somebody else's business, and Jed would clock that in the first line.

This is not a new hook. It is the half of the inherited hook that survives contact with the account.

One correction to the 07-02 brief while I'm here: it cited a "~$5.7M median" from the 2026-07-02 log note. The routing record for this cohort states ~90% sell-side townhouse and does not restate that figure, so I have left the dollar median out rather than carry a number I cannot re-source today.

---

## Step 1 — Day 0 (first touch)

**Subject:** the document load on a sell-side townhouse file

Jed —

Roughly nine in ten of your transactions are sell-side townhouse, which is the most document-heavy file type in Manhattan residential. Title chain, certificate of occupancy history, landmark questions where they apply, counsel on both sides to coordinate, and a diligence package that gets assembled once and then re-assembled every time a deal falls through and the next buyer starts from zero.

At a firm your size that work lands on partners, because there is no back office to push it to.

We build the deal desk that carries it: package assembly with version control, requirement tracking per file, and counterparty follow-up that runs on its own clock instead of yours.

Twenty minutes to walk one live file through it?

Kenneth Lionel
Auctus Systems & Ops

---

## Step 2 — Day +4 (bump)

**Subject:** re: the document load on a sell-side townhouse file

Jed — the narrow version: when a townhouse deal dies and re-trades, how much of the diligence package gets rebuilt by hand versus reused?

That answer tells me whether this is worth either of our time.

Kenneth

---

## Step 3 — Day +9 (close the loop)

**Subject:** re: the document load on a sell-side townhouse file

Jed — closing this out. You've owned the firm since 2003 and the townhouse niche is about as well-run as it gets, so a no here is entirely reasonable.

If the package-assembly load ever becomes the bottleneck, that's the call to make.

Kenneth

---

## Hook

| Field | Value |
|---|---|
| Cohort | B — NYC luxury boutique |
| Inherited hook | NAR buyer-rep / deal desk — **deal-desk half only**, see above |
| Dated why-now | ~90% sell-side townhouse, high-doc transactions |
| Invented? | No. bmw 2026-07-02 signal note in `log.csv`; the narrowing is documented above, not silent |
| CTA | One — 20-minute call |

## Gates

| Gate | Result |
|---|---|
| Verified-only | PASS — sidecar `confidence: verified` |
| Auto-send | NO — draft only, no send tool bound |
| Approval | Kenneth |
| On reply | Exits cruise. lambo owns it. Remaining steps do not fire. |
