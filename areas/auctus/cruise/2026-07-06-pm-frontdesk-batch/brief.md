# Cruise brief — PM FrontDesk batch, 2026-07-06
agent: cruise
date: 2026-07-06
source: dyno routing record → areas/auctus/dyno/2026-07-06-context-from-jarviswikirawagentsrolls2026-07-05/brief.md
draft file: areas/auctus/cruise/pm-frontdesk-drafts-2026-07-06.md
status: STAGED — pending Kenneth approval. Nothing sent.

---

## What I drafted

4 first-touch emails for the PM FrontDesk cohort routed by dyno today. Every one is grounded in Aston's after-hours leasing/maintenance wedge (FrontDesk + TriageLine bundle, $600–900/mo, live under 30 days). Messaging brief: wiki/raw/agents/aston/2026-06-26-pm-247-front-door.md. Each email is per-DM — no blank merge fields, no cohort template.

| Lead | DM | Address | Variant | Ready? |
|---|---|---|---|---|
| Viza Property Management | Thomas Visaggio, Principal | info@vizapropertymanagement.com | A (conservative) | ⚠ flag — see below |
| Mile Square PM | Steve (last name unconfirmed) | steve@milesquarepm.com | B (assertive) | ⚠ flag — unit count missing |
| Corner Property Management | Tony Nardone, Founder/CEO | tnardone@cp-management.com | B (HOA-adapted) | ✅ clean |
| Value Companies Inc | Jack Linefsky, VP PM | jlinefsky@valuecompanies.com | A (conservative) | ⚠ flag — address derived |

All 4 are logged to lambo/log.csv (lines 481–484, 2026-07-06). All 4 are in the draft file. Nothing auto-sends — Kenneth releases.

---

## 3 flags before anything goes out

**1. Viza PM — info@ gatekeeper risk**
`info@vizapropertymanagement.com` is the generic catch-all, not Thomas Visaggio's direct. BMW has his name confirmed in ZoomInfo but hasn't enriched a personal email yet. Email as-is will work — the subject line ("your after-hours line") is gatekeeper-neutral — but Thomas seeing it directly is meaningfully higher-conversion. Ask BMW to pull Thomas's direct before send if you have a day's runway. If you want to move now, the draft holds up at info@.

**2. Mile Square PM — no unit count, no confirmed last name**
Steve's last name isn't confirmed in any source; the draft uses first name only (fine). More importantly: no unit count in deals.json, so the copy pivots to "Hoboken after-hours tax" rather than anchoring to a specific door count. If BMW surfaces a unit count before send, drop it into line 1 of the body — it sharpens the hook materially. If the book is under 100 doors, the $600–900 price point may need a softer frame; check before sending.

**3. Value Companies — email address derived, not source-confirmed**
`jlinefsky@valuecompanies.com` is an inference from the domain pattern (firstinitiallastname@). It has not been confirmed from any primary source. It may bounce. Jack Linefsky's name and role (VP Property Management) are confirmed; the email itself is a guess. Verify against Hunter.io or ZoomInfo before send — bouncing a derived address on a 3,200-unit account with a named VP is a deliverability hit you don't want to waste on an unverified send.

Corner Property Management (Tony Nardone, tnardone@cp-management.com) is the only fully clean send. That one can go on its own if you want a live test before the others are enriched.

---

## 16 leads still blocked — need BMW enrichment

These leads have named, verified decision-makers in the PM cohort but no confirmed email on file. Cruise cannot draft for them until BMW delivers a confirmed deliverable address. All 16 are documented in outbound.json (pm_cohort.enrichment_needed block) with DM name, unit count, PMS signal, and buying signal — ready to hand BMW as a single enrichment job.

Shamco · Tverdov Housing · McCaw · Cervelli Real Estate & Property Management · Ashoka · Viking · JWB · Corsa · RPM Charlotte · TCS · Excalibur · Hekemian · RHO Residential · Taylor · SureWay · Specialized

The enrichment_needed block has everything BMW needs: they don't need to re-source these leads, just enrich emails on known DMs. One BMW run should unblock at least half of them.

---

## Messaging QA

The Aston brief grounds three recurring proof points: Digible's 170k-call sample (62% of inquiries arrive outside 9–5), emergency dispatch markup (2–3x standard rate for non-emergency calls), and the $600–900/mo price anchor. All three appear where relevant without over-citing. The HOA variant for Corner swaps the leasing-capture angle (weak for a condo book) for the owner-call-answering / dispatch-triage angle, which is the correct wedge for Tony's AAMC-accredited, several-thousand-unit portfolio.

Variants A and B are used intentionally: A (conservative) for the generic-address send to Viza and the VP-not-owner send to Value Companies, B (assertive, personal-scene opener) for the named-principal direct sends to Steve and Tony. The variance is deliberate — not randomized.

---

## Deliverability

No `deliverability.json` exists in `areas/auctus/bmw/`. No sending-tool export has landed. No fabricated numbers here — the panel will show "no deliverability data" and that's correct. Once Kenneth starts sending through Instantly/Apollo/Reply.io and exports a stats file, hand it to me and I'll normalize it into that file against standard gates (bounce <2% healthy / >3% at-risk; spam <0.1% / >0.3% at-risk; any blacklist = at-risk).

Current domain health is unknown by instrument. Pragmatically: the domain hasn't been used for cold email at volume yet, which means it's clean but also unwarmed. If Kenneth is starting fresh sends, suggest a warm-up ramp (10–20/day increasing over 2–3 weeks) before pushing full volume on the 92-draft backlog that's been frozen. Burning a cold domain on an unwarmed blast is a faster route to spam than any copy error.

---

## What's next for cruise

1. **Kenneth releases** one or all of the 4 staged drafts (or hands back with edits). Corner PM is the cleanest to send first.
2. **BMW enriches** the 16 blocked leads → I draft the next PM cohort wave.
3. **Warm-up ramp** — if this is the first live send from the domain, start slow. Don't push the full staged backlog at once.
4. **Export file** — once Instantly/Apollo/Reply.io fires the first batch, export the stats and drop the file; I'll write deliverability.json from real numbers.
5. **Replies** — any reply from any of these 4 accounts exits cruise scope immediately. lambo owns it from the first response, and the sending window closes for that lead.
