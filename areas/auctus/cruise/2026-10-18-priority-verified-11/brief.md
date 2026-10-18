# Cruise batch: 11 verified-address first touches (2026-10-18)

**Upstream routing record:** areas/auctus/dyno/2026-10-18-verify-each-lead-in-the-attached-bmw-batch-icp-f/brief.md
**Batch ID:** 2026-10-18-priority-verified-11
**Drafted by:** cruise
**Date:** 2026-10-18
**Status:** STAGED — pending send-gate approval. Kenneth has ratified auto-send (decisions/2026-09-28-auctus-email-auto-send.md); once physical_address block resolves, this batch goes through auctus_autosend.py -> send_gate.py.

---

## Selection logic

Dyno cleared 260 leads for email in today's routing pass. This batch covers the 11 highest-confidence addresses where:

1. The email address is either bosch-sidecar verified (confidence="verified") or a clearly personal address caught directly on the firm's own site.
2. The named decision-maker is confirmed (no authority="false" deals).
3. No prior cruise brief exists for this DM at this address.

Leads already drafted (prior briefs on disk) were skipped: Fortune Title / Nicole Timpanaro (2026-07-31), Jason Pierson / Pierson Commercial (2026-08-02).

The remaining 249-address queue is in the pipeline and should be batched in subsequent cruise runs as bandwidth allows.

---

## Lead summary

| # | Lead slug | DM | Email | Address source | Template |
|---|---|---|---|---|---|
| 1 | leslie-j-garfield-co | Jed Garfield | jhg@lesliegarfield.com | bosch-verified | townhouse-doc-load |
| 2 | prestige-title-agency-inc | Raymond Loffredo | ray@prestigetitle.net | bosch-verified | new-entity-workflow |
| 3 | nicholas-real-estate-agency | Nicholas Tselepis | nick@nicholasrealestate.com | bosch-verified | rent-control-indie |
| 4 | passaic-valley-title-service-inc | Dave Pietkiewicz | DaveP@pvts.com | bosch-verified | title-examiner-desk |
| 5 | rosa-agency-inc-neno-rosa | Augie Neno Jr. | rosaagencyhomes@gmail.com | bosch-verified | indie-growth-ops |
| 6 | all-island-property-options | Jason Romaniello | jason@rentaloptionsmgmt.com | bosch-verified (gk corroboration) | missed-call-churn |
| 7 | coleman-real-estate | Matthew Coleman | matt@colemanrealestate.com | bosch-verified | luxury-deal-desk |
| 8 | md-squared-property-group | Michael Mintz | michael@mdsquaredpropertygroup.com | deals.json (personal) | after-hours-leasing |
| 9 | lone-eagle-management | Ron Debiasse Jr. | ron@loneeaglemanagement.com | deals.json (personal) | founder-ops-hire |
| 10 | corner-property-management | Tony Nardone | tnardone@cp-management.com | deals.json (personal) | multi-jurisdiction-compliance |
| 11 | rem-residential | Rick Elezi | rick@remny.com | deals.json (personal) | rent-stab-scale |

---

## Send-gate notes

- Suppression list checked: suppression.txt is empty, no addresses blocked.
- human_voice.py pre-check: run `python bin/outbound/human_voice.py areas/auctus/cruise/2026-10-18-priority-verified-11/outbox.json` before staging.
- No footer in body; send_cdp.py adds postal address and opt-out line at send time.
- Lead #6 (Jason Romaniello) is intent=32, score=76 (hot) with a gatekeeper note that Jason is expecting an email. Highest-priority send.

---

## Angles used

- **townhouse-doc-load** -- high-value sell-side coordination cost, tied to $5.7M median and townhouse-specific document complexity.
- **new-entity-workflow** -- Raymond stood up two new sister entities and a new office in one year; the signal is a stack-decision moment.
- **rent-control-indie** -- Passaic County independence + rent-control tailwind; compliance checks still manual.
- **title-examiner-desk** -- family-owned title shop, named examiner and closing bench, status-call loop is the bottleneck.
- **indie-growth-ops** -- 45-yr independent actively recruiting, back office absorbing growth without proportional staff.
- **missed-call-churn** -- Long Island SFR solo operator, every missed call is a lost owner; gatekeeper already gave email.
- **luxury-deal-desk** -- NYC luxury boutique, $7M median +400% YoY, coordination load on lean back office.
- **after-hours-leasing** -- 80+ building Brooklyn/NYC multifamily owner markets 24/7 but has the after-hours response gap.
- **founder-ops-hire** -- 6-person NJ shop, founder is ops director, AI triage replaces a hire.
- **multi-jurisdiction-compliance** -- AAMC-accredited NJ manager running three simultaneous rent-control regimes.
- **rent-stab-scale** -- 300+ building, 12K+ unit NYC/metro family-owned portfolio, rent-stab compliance surface.

---

## Log entries

Appended to areas/auctus/lambo/log.csv: 11 rows (drafted,,cruise,,cruise,<this brief path>).
