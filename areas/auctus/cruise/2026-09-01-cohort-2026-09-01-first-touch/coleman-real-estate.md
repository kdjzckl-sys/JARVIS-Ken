# Coleman Real Estate — First Touch (Email)
**Date:** 2026-09-01
**Cohort:** `cohort_2026_09_01` (`areas/auctus/bmw/outbound.json`)
**Stage:** contacted — this is NOT a first contact with the firm
**Decision-maker:** Matthew Coleman · Licensed Broker / President / Owner
**Channel:** Email (cruise)
**Status: DRAFT — pending approval. Not queued to any send tool. Nothing sends.**

---

## Route

| Field | Value |
|---|---|
| **To** | `matt@colemanrealestate.com` |
| Provenance | `areas/auctus/enrich/channels.json` → `confidence: verified` |
| Method | Listed directly under Matthew Coleman, "Licensed Broker - President", on the firm's own agent bio page |
| Source | http://colemanrealestate.com/Agent/29761/Matthew-Coleman |
| deals.json `channels.email` | **NOT USED** — bmw-inferred, unsafe |
| **Supersedes** | `areas/auctus/cruise/2026-07-30-coleman-real-estate-matthew-coleman/brief.md` — addressed `matthew@colemanrealestate.com`, a guessed first-name expansion. Staged, never sent. Replaced, not appended. |

---

## Why the old address was wrong in a way that would not have bounced loudly

The 07-30 brief marked `matthew@` **PASS** on the strength of an MX lookup: "MX confirmed Google Workspace (aspmx.l.google.com), not a role/catch-all address." That check confirms the *domain* accepts mail. It says nothing about whether the *local part* exists. On a Google Workspace domain with a catch-all or a lenient routing rule, `matthew@` can accept and vanish — a silent zero, not a bounce, and no deliverability signal to learn from.

The firm's own bio page says `matt@`. Salutation changed to "Matt" to match.

---

## Step 1 — Day 0 (first touch)

**Subject:** buyer-rep paperwork at a $7M median

Matt —

Your median sale is the highest among the top-25 NYC independents — roughly $7M, up about 400% year over year on the 2025 TRD data. That kind of growth arrives as paperwork before it arrives as revenue: under the buyer-rep mandate every buyer needs a signed written agreement before the first showing, and at your price point each one is a document you cannot afford to have unsigned or unfiled.

At boutique headcount that's the layer that's hardest to delegate. It isn't hard work. It's work that has to be right every single time.

We build the deal desk underneath it: agreement generation and tracking, a showing gate that checks itself, and the follow-up chain — without adding an ops hire.

Fifteen minutes to look at it against your flow?

Kenneth Lionel
Auctus Systems & Ops

---

## Step 2 — Day +4 (bump)

**Subject:** re: buyer-rep paperwork at a $7M median

Matt — narrower question: today, who confirms a buyer agreement is signed before the showing goes on the calendar — the agent, or something that checks?

Kenneth

---

## Step 3 — Day +9 (close the loop)

**Subject:** re: buyer-rep paperwork at a $7M median

Matt — closing the loop. If the paperwork side is keeping pace with the growth, that's a real answer and worth more to me than a maybe.

If it isn't yet, I'm here.

Kenneth

---

## Hook

| Field | Value |
|---|---|
| Cohort | B — NYC luxury boutique |
| Inherited hook | NAR buyer-rep / deal desk |
| Dated why-now | ~$7M median, +400% YoY (2025 TRD); REBNY buyer-rep written-agreement mandate effective 2025-01-13 |
| Invented? | No. bmw 2026-07-02 signal note in `log.csv`, carried from the 07-30 brief |
| CTA | One — 15-minute call |

## Gates

| Gate | Result |
|---|---|
| Verified-only | PASS — sidecar `confidence: verified` |
| Auto-send | NO — draft only, no send tool bound |
| Approval | Kenneth |
| On reply | Exits cruise. lambo owns it. Remaining steps do not fire. |
