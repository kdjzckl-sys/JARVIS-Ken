# What Auctus takes from the super-agents course (2026-10-16)

Source: `source/DIGEST.md`. Every item is fitted to the current positioning in `os/auctus/MEMORY.md` (2026-10-16): growth operator; AI workflows, automations and proprietary software that cut cost and time and grow the top line; any industry; US-wide with the Tri-State as primary; free 20-minute call, then the $2,499 Diagnostic.

The hard rules apply to every item:
- Nothing auto-sends.
- No headless LinkedIn.
- Unverified leads route nowhere.
- lambo owns every reply.
- No fabricated proof.

Status key: **IN PLACE** = it existed before this file. **BUILT 2026-10-16** = built and tested from this file (Kenneth: "apply them to Auctus"). **PROPOSAL** = staged, not built.

## Built 2026-10-16

All of these are internal. Nothing here was posted or sent.

- **Diagnostic menu.** `bin/sop/presentations.json` now carries a `builds` block holding all five builds in §1, each marked `status: menu-only, delivered: false`. `bin/sop/fit.py` prints them under the matching presentation tagged "MENU ONLY, never delivered", and it refuses any build marked delivered. The entry-offer price was also corrected to 2499; it still read 2500. Test: `bin/sop/test_fit_builds.py`. All 5 bin/sop suites are green.
- **Response-time meter.** `bin/auctus/response_meter.py` is the exhibit kit; it runs on a prospect's own export. It reports:
  - median and p90 minutes to first touch, and % answered inside 5 and inside 60 minutes
  - the same figures split by rep, by source, by hour and weekday in ET, and business hours vs after hours
  - the never-touched list, flagged negative gaps, rejected and duplicate rows, and the five slowest leads

  Nothing is dropped silently. The terms match free-course lesson 13. Fixture: `bin/auctus/fixtures/response_meter_sample.csv`. Test: `bin/auctus/test_response_meter.py`, green.
- **"Your numbers" one-pager.** `bin/auctus/your_numbers.py` takes a JSON of facts, each with a claim, value, source_url and read_on date, and writes `areas/auctus/lambo/qualify/<slug>-numbers.md`. It refuses the whole page (exit 2) if any fact lacks an http(s) source or a valid, non-future date, and it flags facts more than 90 days old. It does no scraping and uses no model. Test: `bin/auctus/test_your_numbers.py`, green. It is **not** hooked into `qualify.py`: qualify has no tests, and it writes its brief alongside a live inbound log call, so the hook could not be a one-line, test-covered change. Run it by hand after a booking.
- **One checkable fact in a first touch.** `bin/outbound/send_gate.py` `check_fact()` adds an optional `fact` field to a message: `{text, source_url, read_on}`. When the field is present, the gate refuses the message unless the fact is sourced, dated, and appears verbatim in the body. A message without the field is unchanged, so the check can only add denials. Test: `bin/outbound/test_send_gate_fact.py`. All 6 outbound suites are green. Still a **PROPOSAL**, and walled for TORQUE: one line in `.claude/agents/cruise.md` telling cruise the field exists and must carry a source. Kenneth pastes it.
- **Pilot and testimonial policy.** Written into `os/auctus/inbound/market/free-call-script.md`.
- **Content.** Three LinkedIn drafts, queued in `os/auctus/inbound/queue.jsonl`. All three score slop 0.0, pass `human_voice`, and verify OK in `inbound.py queued`. Each is the fallback for a conditional calendar slot:
  - `li-op-write-your-day`: Sat 10-31, slot 11.
  - `li-op-hiring-an-ai-vendor`: Sat 11-07, slot 14. It never names the course.
  - `li-op-five-star-filter`: Sat 11-14, slot 17. It was **re-headlined**, because "illegal" overclaims. Google's Maps policy does prohibit selectively soliciting positive reviews (verified). But FTC 16 CFR 255.2(d) is guidance, not a rule, and 16 CFR 465.7(b) covers suppression on a business's *own* review pages, not Google. Sources and read dates are in the draft.

## 1. Builds worth adding to the Diagnostic menu

The current menu (`bin/sop/presentations.json`) has four presentations: response-time, compliance-overhead, single-view and founder-bottleneck. Tempo is the real-estate instance of response-time (`os/auctus/gaas/OFFER.md`).

| Build | Outcome it moves | Fits under | Owner | Status |
|---|---|---|---|---|
| **Response-time meter.** A lead hits a shared channel, the rep marks first touch, and the meter reports the minutes between, per rep and per hour of day. It needs no CRM change, and it gives the Diagnostic a measured number in week one. | Revenue | response-time (Tempo is the RE case) | mercedes specs it, the build is Kenneth's | **BUILT 2026-10-16** as an exhibit kit (`bin/auctus/response_meter.py`) and on the menu. A client install is still not built. |
| **Weekly numbers brief.** Read-only pulls from ad accounts (Meta system-user token, read scopes only), the CRM and payments into one Friday page: spend, cost per lead, booked, won, cash in. | Time + revenue | single-view | mercedes | **ON THE MENU 2026-10-16** (presentations.json, menu-only). Not built. |
| **Spend audit.** Parse vendor invoices and subscription receipts from an inbox export into a sheet, flag duplicates, idle seats and price rises, then apply a build-vs-buy test to each tool. | Cost | founder-bottleneck / single-view | mercedes | **ON THE MENU 2026-10-16**. Not built. |
| **Ask-our-SOPs assistant.** An internal Q&A bot over the client's own documents and recorded trainings. It answers staff questions with a cite back to the document, is internal only, and never faces customers. | Time | founder-bottleneck | mercedes specs; ultron audits before any client data goes in | **ON THE MENU 2026-10-16**, with the ultron gate recorded. Not built. |
| **Quote follow-up drafts.** Quotes with no reply after N days get a drafted follow-up in the owner's voice, queued for the owner to send. | Revenue | response-time | mercedes | **ON THE MENU 2026-10-16**. Draft-only by design. Not built. |

Every build above is something a client installs. Auctus still has zero clients, so none of these may appear on the site or in posts as delivered work. They are menu items to discuss on a free call.

## 2. Sales and pitch tactics (screened against the hard rules)

| Tactic from the course | Screened version | Owner | Status |
|---|---|---|---|
| Build the prospect's demo before the call | **Bring a one-page "your numbers" exhibit to the Diagnostic pitch.** For example, take the prospect's own public review response times, or their Google listing gaps, computed before the call. No fake site, no unrequested build sent cold. | lambo (call prep), mercedes (data) | **BUILT 2026-10-16**: `bin/auctus/your_numbers.py` |
| Auto-scrape Maps, auto-build, auto-email ("money printing bot") | **Rejected as built.** The usable part: a personalized artifact (one checkable fact about their business) in the first-touch *draft*. It must pass dyno verification and the `human_voice.py` gate, and go out only through the send gate. The email auto-send ratified 09-28 is still blocked on `physical_address`. | bmw → dyno → cruise | **BUILT 2026-10-16** as a gate rule (`send_gate.check_fact`). The cruise.md line telling cruise about it is a PROPOSAL (walled). |
| "Position the outcome, not the deliverable" | Already the site's growth-operator copy and the free-call script. | aston, lambo | IN PLACE |
| Cold-call 100–150 a day | No change. The tape says the bottleneck is gatekeepers (0 of 29 recorded as passed), not volume. Keep working the opener round in the trainer. | maverick / lambo | IN PLACE (opener round 10-12) |
| Do free work "for a testimonial" | Only as a disclosed pilot with a written scope, and a testimonial is used only with permission and only for work that happened. No "we worked together" for unpaid demos. | Kenneth | **BUILT 2026-10-16** (free-call-script.md) |

## 3. Content angles (aston; all checkable, no client claims)

- **"Write your day as steps."** If an owner can list their Tuesday step by step, most of it can be handed to software. **QUEUED 2026-10-16** as `li-op-write-your-day`. The carousel and Bottleneck issue versions are still PROPOSAL.
- **"What 'AI agency in a weekend' courses leave out."** Verification, consent, keys on screen, cost per run. It stays generic, never names the course, and is framed as a buyer's checklist for owners hiring an AI vendor. **QUEUED 2026-10-16** as `li-op-hiring-an-ai-vendor`.
- **"The 5-star filter."** Review gating versus Google policy and FTC guidance; a public-service post for local businesses. **QUEUED 2026-10-16** as `li-op-five-star-filter`, **re-headlined**: the primary sources do not support "illegal" (see Built above).
- **Response time as the number.** Already the core of response-time and Tempo, and of newsletter issues. IN PLACE.
- **The free course** (`free-course/`) as the top-of-funnel asset, pointing to The Bottleneck and the free call. PROPOSAL; drafted in this folder.

## 4. REJECT list

| Item | Why |
|---|---|
| Auto-send cold email or bulk email at volume from Gmail or Instantly | Breaks "nothing auto-sends" except via the ratified gate. There is no verification or CAN-SPAM address, and it burns the domain. |
| AI voice calls or voicemails ("ElevenLabs") | FCC 2024: AI-generated voice is an "artificial voice" under the TCPA, so it needs prior express consent. spark's gate doesn't cover it (see MEMORY 10-12 on RVM). |
| Review gating (only 5-star reviews get through) | Prohibited by Google review policy; the FTC rule bans review suppression. Do not build it, not even for a client who asks. |
| Auto-reply to comments, auto-post, auto-DM on Instagram or Meta | Write scopes with no approval step, plus account risk. Auctus builds read-only reporting. Posting stays manual (MEMORY: reels are posted by hand). |
| "Billionaire advisor board" bots trained on scraped books | Copyright issues and no measurable outcome. |
| Mass AI-written "SEO-ranked" blogs | No first-hand data; contradicts the newsletter's checkable-figures rule. |
| Websites as an offer, at $500–$1,000 | Outside the growth-operator positioning (Kenneth, 2026-10-16: never "website"). |
| Mindset module content | Not relevant to owner-operators. Personal performance lives in BALLAST. |
| Base44 as the delivery platform | It's an affiliate funnel, and client builds would be locked to one vendor. Auctus builds on tools the client owns or that export cleanly. |
| Income-claim marketing ("$0 to $10k in 13 days") | Auctus has zero clients and publishes no result it can't verify. |
