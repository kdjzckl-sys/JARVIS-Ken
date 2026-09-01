# Passaic Valley Title Service Inc — First Touch (Email)
**Date:** 2026-09-01
**Cohort:** `cohort_2026_09_01` (`areas/auctus/bmw/outbound.json`)
**Stage:** contacted — this is NOT a first contact with the firm
**Decision-maker:** Dave Pietkiewicz · President
**Channel:** Email (cruise)
**Status: DRAFT — pending approval. Not queued to any send tool. Nothing sends.**
**⚠ SEQUENCING HOLD — this account is on a live phone dial window. Read "Channel collision" before release.**

---

## Route

| Field | Value |
|---|---|
| **To** | `DaveP@pvts.com` |
| Provenance | `areas/auctus/enrich/channels.json` → `confidence: verified` |
| Method | Listed directly under "Dave Pietkiewicz, President" on the firm's own staff directory |
| Source | https://www.nj-title-insurance.com/nj-title-service-staff.shtml |
| deals.json `channels.email` | **NOT USED** — bmw-inferred (`info@pvts.com`), unsafe |
| **Supersedes** | `areas/auctus/cruise/2026-06-26-draft-approval-ready-cold-email-first-touch-for/brief.md` — the Cohort A/E entry for Passaic Valley (Pietkiewicz), on the pre-enrichment address and signed "Kenneth Stanwa". Staged, never sent. Replaced, not appended. |

---

## A second blocker closed today, and it wasn't on my list

The Keel pre-send checklist (`aston/2026-08-28-ai-chief-of-staff-positioning.md` §4, item 3) states plainly:

> "Passaic Valley, Action Title and Hometown have **no address on file**... No address is guessed, no pattern is inferred, no draft sends to an unconfirmed mailbox."

That is why Passaic Valley — the account whose org chart the Keel product was literally modelled on — was **phone-only** for the entire Phase-0 build. bosch closed it this morning: `DaveP@pvts.com`, read directly off the firm's staff page.

bosch also corroborated a clean `firstname+initial@pvts.com` pattern across `TomC@`, `NancyW@` and `MaryK@` — and correctly declined to route any of them, since Dave is the DM `deals.json` names. Recording it here because those are the two seats the copy below references, and it means a future paddock or reply path has real addresses if it needs them. **They are context, not routes.**

---

## ⚠ Channel collision — Passaic Valley is the Keel worked example

Passaic Valley is not merely on the 12-account Keel Phase-0 list; it is the **Conservative variant's fully worked example** — the copy in `aston/2026-08-28-ai-chief-of-staff-positioning.md` §2 is addressed "Mr. Pietkiewicz" and names Nancy Withers and Mary Kuepfer in the body. Dial window **2026-09-01 to 2026-09-11**. That copy also carries a full follow-up ladder (FU1/FU2/FU3) and a voicemail script.

So there are now two sequences pointed at one man in one eleven-day window, and mine is the newer one.

**Recommendation: this email defers to the Keel sequence, not the other way round.** Keel's copy is deeper, it has the price tier and the objection ladder attached, and the dial is already scheduled. The right use of the newly verified address is probably to give the *existing Keel sequence* its email leg — not to run a parallel cruise thread beside it.

Two things I will not do on my own: re-point Keel's copy (that is aston's file and lambo's call sheet), or release this into the same window. **Kenneth picks one lane.** The draft below stands ready if cruise is the lane chosen.

---

## Step 1 — Day 0 (first touch)

**Subject:** clearance and closing as separate desks

Dave —

Passaic Valley is one of the few shops your size where clearance and closing sit as separate named seats — Nancy Withers on title, Mary Kuepfer on closings. Most family-owned agencies formed in the early eighties never split those desks. Yours did.

That split is why the FinCEN question lands differently here than it does at a shop where one person does both. The residential real estate rule that would have made the settlement agent the reporter was vacated nationwide on March 19; FinCEN appealed on May 11. If it reinstates, the capture obligation sits on the closing desk and the verification sits on the title desk — two seats, one file, and nothing today that reconciles them without someone walking down the hall.

We build that reconciliation into the file: requirement tracking across both desks, with the audit trail assembled as the file moves rather than after it closes.

Fifteen minutes?

Kenneth Lionel
Auctus Systems & Ops

---

## Step 2 — Day +4 (bump)

**Subject:** re: clearance and closing as separate desks

Dave — the narrow question, and it's the one I'd actually ask on a call: when a clearance date slips, does somebody tell you, or do you catch it?

If it doesn't happen at Passaic Valley, that is the single most useful thing I could hear this month.

Kenneth

---

## Step 3 — Day +9 (close the loop)

**Subject:** re: clearance and closing as separate desks

Dave — I'll close this out. Family-owned since 1982 with a named chief title officer is not a shop with an obvious hole in it, and I'd rather say that than keep writing.

If the FinCEN appeal moves and the two desks need to reconcile on a clock, that's the call.

Kenneth

---

## Hook

| Field | Value |
|---|---|
| Cohort | E — NJ title |
| Hook chosen | **(a) FinCEN compliance whiplash** — see `README.md` §"The title hook decision". Same hook as Prestige, per instruction. |
| Dated why-now | RRE rule vacated nationwide **2026-03-19**; FinCEN appealed to the Fifth Circuit **2026-05-11**. Firm-level: family-owned since 1982, named bench (Withers / Kuepfer) |
| Sources | `[46]` fincen.gov/rre-faqs · `[47]` appeal status · bmw 2026-07-02 signal note in `log.csv` · staff page for the named bench |
| Invented? | No. Every fact above is primary-sourced or bmw's |
| CTA | One — 15-minute call |

## Gates

| Gate | Result |
|---|---|
| Verified-only | PASS — sidecar `confidence: verified` |
| Auto-send | NO — draft only, no send tool bound |
| Approval | Kenneth |
| Sequencing | **HELD — defers to the live Keel sequence** unless Kenneth routes it to cruise |
| On reply | Exits cruise. lambo owns it. A connected dial counts as a reply for this purpose. |
