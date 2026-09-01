# All Island Property Options — First Touch (Email)
**Date:** 2026-09-01
**Cohort:** `cohort_2026_09_01` (`areas/auctus/bmw/outbound.json`)
**Stage:** contacted — this is NOT a first contact with the firm
**Decision-maker:** Jason Romaniello · Owner
**Channel:** Email (cruise)
**Status: DRAFT — pending approval. Not queued to any send tool. Nothing sends.**

---

## Route

| Field | Value |
|---|---|
| **To** | `jason@rentaloptionsmgmt.com` |
| Provenance | `areas/auctus/enrich/channels.json` → `confidence: verified` |
| Method | Listed directly under Jason Romaniello, Owner, on the firm's own site |
| Source | https://allislandmanagement.com/ |
| deals.json `channels.email` | **NOT USED** — bmw-inferred, unsafe |
| **Supersedes** | Nothing. No prior cruise draft on file for this lead. |

---

## This is an invited email, not a cold open

`areas/auctus/lambo/log.csv`, 2026-08-19 note, verbatim:

> "Mya-gk passing my info to Jason, will call back, jason@rentaloptionsmgmt.com is his email. email him, expect call back from him."

A gatekeeper named Mya took Kenneth's number, named this address, and told him to write. bosch then confirmed the same address independently on the firm's own page rather than resting on the call note — **two independent confirmations plus an explicit invitation.**

Writing this as a cold first touch would be the worst available use of it. The opener names Mya.

---

## Step 1 — Day 0 (first touch)

**Subject:** following up from Mya

Jason —

Mya passed my number along a couple of weeks back and gave me this address, so I'm following up rather than letting it sit.

The reason I called: you're running scatter-site single-family across Riverhead, Patchogue and Hampton Bays on month-to-month terms. No long-term contracts means every owner relationship is re-won continuously — and the cheapest way to lose one is a call that rang out. An owner's, or a prospective tenant's on their unit.

We put a line in front of that. It answers after hours, handles the availability and status questions, and routes anything real to you with the context already attached. You stop hearing about the call from the voicemail.

Fifteen minutes this week?

Kenneth Lionel
Auctus Systems & Ops

---

## Step 2 — Day +4 (bump)

**Subject:** re: following up from Mya

Jason — short version of the question: when a call comes in after hours on one of the scatter-site units, who picks it up?

If it's covered, say so and I'll leave it there.

Kenneth

---

## Step 3 — Day +9 (close the loop)

**Subject:** re: following up from Mya

Jason — I'll stop here so this doesn't turn into noise. Mya said you'd call back; that offer stands from my side whenever the week allows.

Kenneth

---

## Hook

| Field | Value |
|---|---|
| Cohort | C / front-desk |
| Inherited hook | Missed call → lost owner |
| Dated why-now | LI SFR scatter leasing across Riverhead / Patchogue / Hampton Bays, no long-term contracts, churn-sensitive. Intent band HOT, score 76 |
| Invented? | No. bmw 2026-07-14 signal note, re-logged 2026-08-19 |
| CTA | One — 15-minute call |

## Gates

| Gate | Result |
|---|---|
| Verified-only | PASS — sidecar `confidence: verified`, corroborated by the 08-19 call note |
| Auto-send | NO — draft only, no send tool bound |
| Approval | Kenneth |
| On reply | Exits cruise. lambo owns it. **The file already expects an inbound callback — if Jason calls first, this sequence stops on the spot.** |
