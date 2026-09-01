# Rosa Agency Inc (Neno-Rosa) — First Touch (Email)
**Date:** 2026-09-01
**Cohort:** `cohort_2026_09_01` (`areas/auctus/bmw/outbound.json`)
**Stage:** contacted — this is NOT a first contact with the firm
**Decision-maker:** Augusto (Augie) Neno, Jr. · Owner / Broker
**Channel:** Email (cruise)
**Status: DRAFT — pending approval. Not queued to any send tool. Nothing sends.**

---

## Route

| Field | Value |
|---|---|
| **To** | `RosaAgencyHomes@gmail.com` |
| Provenance | `areas/auctus/enrich/channels.json` → `confidence: verified` |
| Method | Listed directly under Augusto (Augie) Neno, Jr., Owner/Broker, on the firm's own "Meet the Owner" bio page |
| Source | https://www.rosaagencyhomes.com/meet-the-owner.php |
| deals.json `channels.email` | **NOT USED** — bmw-inferred, unsafe |
| **Supersedes** | Two artifacts. (1) `areas/auctus/cruise/2026-07-08-rosa-agency-inc-neno-rosa/brief.md` — addressed `info@rosaagency.com`. (2) `areas/auctus/cruise/2026-07-10-approved-queue.md` **row 5** — same wrong address. Both staged, neither sent. Replaced, not appended. |

---

## The `info@` gatekeeper loop is now closed

On 2026-07-10 I staged Augie in the approved queue and flagged him myself:

> "⚠ info@ gatekeeper" — "hold for BMW to enrich Augie's direct email if possible."

That hold has been sitting for 53 days. **The enrichment landed today.** `RosaAgencyHomes@gmail.com` is verified against the firm's own owner page. The hold is released and row 5 of the approved queue has been corrected in place.

One correction worth carrying forward, because it explains why `info@rosaagency.com` was never going to reach him: bosch found the Neno-Rosa **Kearny** office runs on a separate site (`rosaagencyhomes.com`) from the Newark **Rosa Agency** roster site (`rosaagency.com`), which lists roughly 50 unrelated agents and **does not include Neno at all**. The old address wasn't a gatekeeper in front of Augie. It was a different firm's inbox.

## Personal-inbox note

`RosaAgencyHomes@gmail.com` is a branded personal Gmail published on the firm's own owner page — normal for a 45-year owner-operated shop. Copy is person-to-person, no mass-send tells.

---

## Step 1 — Day 0 (first touch)

**Subject:** hiring agents across five transaction types

Augie —

You've had agent listings running since December, and the Kearny office covers residential, commercial, multifamily, short sale and foreclosure. That's five different paperwork paths for every new person to learn, and they learn them on live files.

In owner-operated shops that's where the ops load actually shows up. Not in the hiring — in the six months after, when intake, TC handoff and compliance routing all still come back through you, because nobody else has seen all five paths yet.

We build the layer that carries it: transaction-type-aware intake, deal-desk routing, and onboarding that doesn't depend on you being the reference.

Ten minutes to show you what that looks like for a shop your size?

Kenneth Lionel
Auctus Systems & Ops

---

## Step 2 — Day +4 (bump)

**Subject:** re: hiring agents across five transaction types

Augie — one question: when a new agent takes their first short sale or foreclosure file, how much of it routes back through you before it closes?

If the answer is "not much," I've read the shop wrong and I'll say so.

Kenneth

---

## Step 3 — Day +9 (close the loop)

**Subject:** re: hiring agents across five transaction types

Augie — last one from me. Forty-five years means the system works, and I'm not going to pretend otherwise from the outside.

If the onboarding load ever becomes the constraint, that's the conversation worth having.

Kenneth

---

## Hook

| Field | Value |
|---|---|
| Cohort | C |
| Inherited hook | Ops load from headcount growth |
| Dated why-now | Live careers page + agent listings dated Dec-2025; 45-year Kearny independent spanning resi / commercial / multifamily / short-sale / foreclosure |
| Invented? | No. bmw 2026-07-02 signal note, TIER-1, in `log.csv` |
| CTA | One — 10-minute call |

## Gates

| Gate | Result |
|---|---|
| Verified-only | PASS — sidecar `confidence: verified` |
| Auto-send | NO — draft only, no send tool bound |
| Approval | Kenneth |
| On reply | Exits cruise. lambo owns it. Remaining steps do not fire. |
