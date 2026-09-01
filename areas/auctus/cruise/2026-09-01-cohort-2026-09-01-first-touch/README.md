# Cruise — cohort_2026_09_01 first touches
**Date:** 2026-09-01
**Routing record:** `areas/auctus/bmw/outbound.json` → `routed.cruise`, `cohort_2026_09_01`
**Address provenance:** `areas/auctus/enrich/channels.json`, `confidence: verified` only
**Status: ALL STAGED — pending Kenneth's approval gate. Nothing queued for auto-send. Nothing sends.**

---

## What shipped

**7 drafted, 1 held.** Eight leads cleared; seven earned a first touch; one did not and is marked hold-for-signal rather than padded with an invented trigger.

| # | Lead | DM | Routed to | Hook | State |
|---|---|---|---|---|---|
| 1 | Joseph A. Del Forno Inc | Paul Del Forno | `pauldelforno@gmail.com` | JC Ord 25-125 + Mar 3 registration + $100/unit/day | **DRAFTED** · ⚠ DM authority check |
| 2 | All Island Property Options | Jason Romaniello | `jason@rentaloptionsmgmt.com` | Missed call → lost owner | **DRAFTED** · invited email |
| 3 | Rosa Agency Inc (Neno-Rosa) | Augie Neno | `RosaAgencyHomes@gmail.com` | Ops load from Dec-2025 agent hiring | **DRAFTED** · closes the 07-10 `info@` hold |
| 4 | Coleman Real Estate | Matthew Coleman | `matt@colemanrealestate.com` | Buyer-rep paperwork at ~$7M median, +400% YoY | **DRAFTED** |
| 5 | Leslie J. Garfield & Co | Jed Garfield | `jhg@lesliegarfield.com` | Deal-desk half only — ~90% sell-side townhouse | **DRAFTED** · hook narrowed, stated |
| 6 | Prestige Title Agency Inc | Ray Loffredo | `ray@prestigetitle.net` | FinCEN whiplash + PTCS sister entities | **DRAFTED** · ⚠ dial collision |
| 7 | Passaic Valley Title Service Inc | Dave Pietkiewicz | `DaveP@pvts.com` | FinCEN whiplash + split clearance/closing desks | **DRAFTED** · ⚠ dial collision |
| 8 | Nicholas Real Estate Agency | Nicholas Tselepis | `Nick@NicholasRealEstate.Com` | — | **HELD FOR SIGNAL** |

Every step is a 3-step cadence: **Day 0 first touch → Day +4 bump (one question, no new pitch) → Day +9 close the loop.** Any reply at any step exits cruise immediately and lambo owns the lead; remaining steps do not fire.

---

## The title hook decision — **(a) FinCEN**, for both Prestige and Passaic Valley

I was given two documented, inherited hooks and told to pick one, use it for both, and not blend them. **I picked (a), FinCEN compliance whiplash** — rule vacated nationwide 2026-03-19, FinCEN appealed 2026-05-11. Three reasons, in weight order.

**1. The stated reason for (b) is factually inverted, and this is the load-bearing finding.**

The brief argued for c.19 on the grounds that "Auctus is opening Keel Phase-0 on 12 NJ title dials this week, so this hook is live on the phone right now." I checked the copy those dials actually run. **They run FinCEN, verbatim.** From `JARVIS/wiki/raw/agents/aston/2026-08-28-ai-chief-of-staff-positioning.md`, the LinkedIn hook that is Kenneth's warm-name cover for the dial window:

> "March 19 vacated the FinCEN rule that made the settlement agent the reporter. May 11 FinCEN appealed. Nobody told NJ title what happens now."

And the per-account `{{PIVOT}}` lines in the same brief's merge table are FinCEN-anchored — All Jersey Title: *"Essex County's LLC-buyer volume is where the FinCEN standby exposure actually sits."* Hometown Title: *"The investor and LLC purchases are exactly the files the vacated FinCEN rule would have made you the reporter on."*

There is **no c.19 reference anywhere in the Keel dial copy.** So "live on the phone right now" is an argument *for* (a), not for (b). Picking c.19 would have put the email channel on a different hook than the phone channel, against the same twelve accounts, in the same eleven-day window.

**2. c.19's documented buyer is not a title agency.**

`mercedes/2026-08-17-nj-resale-inspection-c19.md` states its buyer explicitly: "the broker of record / transaction coordinator at an 8-60-agent NJ independent." Its scope is 1–2 family residential resale and the municipal smoke/CO certificate. **The brief mentions title agencies exactly once, at line 248 — and puts them on the *vendor* side**, as customers of municipal-search vendors like Signature Information Solutions and Surety Title. c.19 is a real, strong, dated trigger. It is aimed at brokerages.

That reading is corroborated by `mercedes/2026-08-28-ai-ea-landscape.md`, which resolved Keel's vertical as "New Jersey title and settlement agencies, 5–60 staff — **not real-estate brokerage**," on the grounds that the title compliance surface (GLBA, 16 CFR 314.4(f), ALTA Pillar 3) is the barrier brokerage lacks.

**3. Continuity with what was already staged.**

The existing 06-26 drafts for both Prestige and Passaic Valley already run FinCEN with per-account inserts. Choosing (a) means the address is corrected and the argument is sharpened — not that the account gets told something different from what it was going to be told in June and is being told on the phone in September.

**What I did not do:** blend them. No message below mentions both. c.19 appears nowhere in the title copy. It appears once in this cohort, in the Nicholas hold file, as a *recommendation for a brokerage* — which is what it is.

---

## ⚠ Channel collision — both title leads are on the live Keel dial list

This is the thing to look at before releasing anything.

- **Prestige Title is Keel Phase-0 account #2**, assigned the **Assertive** variant, dial window **2026-09-01 → 2026-09-11**.
- **Passaic Valley is the Conservative variant's fully worked example** — the Keel copy is already written to "Mr. Pietkiewicz" and names Nancy Withers and Mary Kuepfer, with a complete FU1/FU2/FU3 ladder and a voicemail script.

Both are on today's call sheet (`areas/auctus/lambo/2026-09-01-context-from-jarviswikirawagentsaston2026-08-28/brief.md` §1). Releasing these two emails into that window puts the same argument in front of the same two men through two channels simultaneously.

**Both title drafts are marked SEQUENCING HOLD.** Recommendation: the email defers to the dial. For Passaic Valley specifically, the better move is probably to give the *existing Keel sequence* its email leg using the newly verified address, rather than run a parallel cruise thread. I have not edited aston's copy or lambo's call sheet to do that — not my files, and it is a routing call.

**Related:** the Keel pre-send checklist item 3 states "Passaic Valley, Action Title and Hometown have **no address on file** ... no draft sends to an unconfirmed mailbox." bosch closed the Passaic Valley half of that blocker this morning. Worth telling whoever owns the dial.

---

## What was superseded

Seven staged artifacts, none ever sent, all addressed wrong. **Superseded, not appended alongside.**

| Superseded artifact | Old address | Problem | Now |
|---|---|---|---|
| `2026-07-02-leslie-j-garfield-co/brief.md` | `jed@lesliegarfield.com` | Guessed first-name expansion, marked PASS as a "direct-name pattern" | `jhg@` — initials, off the firm's bio page |
| `2026-07-30-coleman-real-estate-matthew-coleman/brief.md` | `matthew@colemanrealestate.com` | Guessed expansion; MX lookup confirmed the *domain*, which says nothing about the local part | `matt@` — off the firm's bio page |
| `2026-07-08-rosa-agency-inc-neno-rosa/brief.md` | `info@rosaagency.com` | Role box — and the wrong firm's role box (see below) | `RosaAgencyHomes@gmail.com` |
| `2026-07-10-approved-queue.md` **row 5** | `info@rosaagency.com` | Same, flagged at the time as "⚠ info@ gatekeeper / hold for BMW" | Corrected in place, hold released |
| `2026-07-12-nicholas-real-estate-agency-...brief.md` | `info@nicholasrealestate.com` | Role box **and** a two-year-old hook | Withdrawn — lead held, see below |
| `2026-07-14-contacted-straggler-batch-20/brief.md` §1 (Del Forno) | `info@delfornorealestate.com` | Role box, opened with a bare "Hi," and no name | `pauldelforno@gmail.com` |
| `2026-06-26-...first-touch-for/brief.md` (Prestige + Passaic entries) | `contact@prestigetitle.net`, `info@pvts.com` | Role boxes; also signed "Kenneth Stanwa" | `ray@prestigetitle.net`, `DaveP@pvts.com` |

The last two were **not** on the list of four I was given. I found them in `log.csv` and superseded them too — leaving them staged would have left five more wrong-addressed drafts in the queue behind the four that got fixed.

### The Rosa `info@` loop, closed explicitly

On 2026-07-10 I staged Augie Neno in the approved queue and flagged him in my own words: *"⚠ info@ gatekeeper"*, with *"hold for BMW to enrich Augie's direct email if possible."* That hold sat 53 days. **The enrichment landed today** — `RosaAgencyHomes@gmail.com`, verified against the firm's own owner page. Hold released, row 5 corrected.

And bosch found the reason the old address was never going to work: the Neno-Rosa **Kearny** office runs on `rosaagencyhomes.com`, a different site from the Newark **Rosa Agency** roster at `rosaagency.com`, which lists ~50 unrelated agents and **does not include Neno at all**. `info@rosaagency.com` was not a gatekeeper standing in front of Augie. It was a different firm's inbox.

---

## Two things I am escalating rather than deciding

**1. Del Forno DM authority.** dyno routed Paul Del Forno as Broker/Principal. The bosch sidecar records that the same team page names **Vito Del Forno as Broker of Record** (`Vito@DelFornoRealEstate.com`), with Paul listed as an agent. Broker of Record is the title that signs. Confirm before release; the copy runs to Vito unchanged if Paul isn't the operating decision-maker. I did not re-route on my own.

**2. Nicholas.** No firm-level signal exists (bmw: "name-only", signal 2). The segment-level Passaic rent-control angle does not carry it — rent control lands on landlords and PM arms, and nothing in the corpus shows Nicholas Real Estate manages rental inventory. Opening on it would mean asserting a property-management arm no source supports, to a man who has run the firm 46 years. Held. Full reasoning and two unblock options in `nicholas-real-estate-agency.md`.

---

## Deliverability

`areas/auctus/bmw/deliverability.json` **does not exist and I have not created it.** No sending-tool export has landed — no Instantly, Apollo or Reply.io data — so there are no bounce, spam-complaint or blacklist numbers to report. Per the no-fabrication rule the file stays absent and the Outbound panel correctly shows "no deliverability data" for cruise. I will not invent a baseline to fill a row.

What I can say without numbers, and it matters for this batch:

- **The domain is still unwarmed.** As of the 07-10 queue note, no batch had gone out. Nothing in `log.csv` shows a send since. Cruise has drafted continuously since June and, as far as the log shows, **sent nothing** — so there is no sending reputation, good or bad.
- **First real send should be a warm-up ramp**, 10–20/day rising over 2–3 weeks, not a seven-lead batch on day one. Seven at once off a cold domain is small enough to be survivable but it is not how you'd choose to start.
- **Three of the seven are personal Gmail mailboxes** (Del Forno, Rosa, and effectively All Island's small-business domain). Consumer Gmail filtering is less forgiving of cold bulk patterns than corporate filtering. These read as person-to-person mail and should be sent that way — spaced out, not as a batch.
- **Safest first sends, on deliverability grounds:** All Island (invited, expects the mail, near-zero complaint risk) and Rosa (verified owner mailbox, no competing channel). Both title accounts are held on sequencing anyway.
- **The moment a send actually happens**, get the export back to me and I will stand `deliverability.json` up properly against the standard gates — bounce <2% healthy / >3% at-risk, spam <0.1% / >0.3% at-risk, any blacklist = at-risk.

---

## Standing rules applied

- **Verified-only.** All eight addresses came from `channels.json` at `confidence: verified`, read off each firm's own page. `deals.json channels.email` was used for nothing.
- **Never send.** Every artifact here is a draft behind Kenneth's approval gate. No send tool is bound. `deals.json` was not modified.
- **No fabrication.** One lead is held rather than given an invented why-now. `deliverability.json` stays absent rather than estimated.
- **Replies leave cruise.** First response of any kind, on any step, hands the lead to lambo and stops the sequence.
