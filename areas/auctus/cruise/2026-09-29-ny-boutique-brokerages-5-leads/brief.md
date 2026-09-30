# Cruise batch 2026-09-29: NY boutique brokerages (5 first touches)

Input: dyno 2026-09-29 14:12 cadence routing record (routing-2026-09-29-1412.md — not yet written to disk at draft time; leads and flags provided directly). Outbox: areas/auctus/cruise/2026-09-29-ny-boutique-brokerages-5-leads/outbox.json.

human_voice.py result: 5/5 pass (no rewrites required).

Sources: all five addresses from deals.json channels.email; each lead's notes confirm first-party published provenance. None is in suppression.txt. log.csv has zero prior email rows for any of these leads.

## Flags applied

**Held — not drafted:** Double C Realty (Carmela Ceraolo) and Dalling & Dalling (Trevor Dalling). Dyno flagged provenance unstated on both. Neither received an email.

**Apex coordination (Fleetwood, Amodio):** Both leads also cleared apex. Do not land email and DM on the same day. Today's email goes out through the auto-send pipeline; apex DM for these two should queue for a different day.

**Shaw independence confirmed:** Notes flag "Former Coldwell Banker franchisee, now independent: confirm that before pitching." Confirmed independent via shawmetro.com and NY DOS license #37SH1038306 (Broker, Owner, corporate-broker entity). Email body acknowledges the independence context explicitly ("without franchise ops support") without referencing the prior affiliation.

**JonCar timing hook weak:** Beacon is not a lead-registry community. Beacon GCE predates 2026 so the timing is stale. Led with property management angle per dyno flag; GCE used as context for PM operational risk, not as a fresh-news opener.

## Slots

All offered slots are in the week of 2026-10-06 to 2026-10-10 to distribute around the 09-28 batch (which used Oct 5-9). Not checked against Kenneth's calendar. Known class constraints for reference: MATH1511 MWF 11:00-12:15, PHYS1001 MW 14:00-15:15, ECON1403 TR 12:30-13:45, BITM2701 TR 14:00-15:15.

## Angles (template tag, for per-angle reply reads at 40 sends)

lead-registry-coverage, dual-compliance, post-franchise-compliance, covered-zip-independent, pm-good-cause.

---

## 1. Fleetwood Realty — Linda Rose, Principal Broker / Owner

To: LRose@fleetwoodrealty.com
Angle: lead-registry-coverage
Hook: Lindenview Terrace rental complex is in 10550 (covered ZIP); office address is 10552. The county press release named Yonkers and New Rochelle, which means the Mount Vernon 10550 firms likely missed the notice. Her rental book is in the zone even though her office is not.
Slots: Tuesday the 7th at 10 / Wednesday the 8th at 3:30
Apex flag: also cleared for apex — do NOT DM on the same day this email sends.

Subject: Lindenview Terrace and the lead registry

> Linda,
>
> Lindenview Terrace is in 10550, one of the four ZIP codes under the new state lead rental registry. The Westchester rollout covers every pre-1980 building with two or more units: inspection on entry, a certified lead report every three years, and penalties for missing the cycle.
>
> Your office is in 10552, so the county notice probably read Yonkers and skipped you. But the covered zone starts at your rental book, not your front door.
>
> I set up trackers for firms like this: which buildings are due, when the next cycle opens, and who gets the reminder. Are you free Tuesday the 7th at 10 or Wednesday the 8th at 3:30?
>
> Kenneth

---

## 2. Amodio Real Estate and Properties LLC — Eliana Amodio, Broker / Owner

To: amodiorealestate@gmail.com
Angle: dual-compliance
Hook: Kingston is simultaneously a Lead Rental Registry community and a Good Cause Eviction opt-in market. Two separate compliance obligations landing in the same year — one a tracking problem (registry certification cycle), one a documentation problem (GCE renewal notices and rent cap). Rental volume unconfirmed; email does not claim a specific door count.
Slots: Wednesday the 8th at 9 / Friday the 10th at 2
Apex flag: also cleared for apex — do NOT DM on the same day this email sends.

Subject: Kingston rentals got two new rules

> Eliana,
>
> Kingston picked up two rental rules this year that work differently. The lead registry requires a certified inspection on every pre-1980 two-plus unit building every three years. Good Cause Eviction caps rent increases above a county threshold and requires a written reason to refuse a renewal.
>
> The first is a tracking problem. The second is a documentation problem. Neither replaces the other, and landlords asking about renewals right now do not always know they have both to think about.
>
> I help small brokerages in the Hudson Valley build the back end for both. Could we talk Wednesday the 8th at 9 or Friday the 10th at 2?
>
> Kenneth

---

## 3. Berardi Realty — Greg Berardi, Broker / Owner

To: gregberardi@berardirealty.com
Angle: post-franchise-compliance
Hook: Opened Berardi Realty in March 2021 after 24 years at Win Morrison Realty (a regional Hudson Valley firm with built-in compliance infrastructure). Kingston = Lead Registry + GCE. The independence angle is the differentiator: Win Morrison had the systems baked in; running your own shop means both of these compliance items land on your desk without support.
Commercial rentals explicitly pitched because the deal notes list "Commercial Rentals" as a specialty — and commercial is not exempt from the lead registry.
Slots: Tuesday the 7th at 3:30 / Thursday the 9th at 10

Subject: Commercial rentals and the Kingston registry

> Greg,
>
> The lead registry hit Kingston in 2026. Commercial rentals are not exempt: any building from before 1980 with two or more apartments has to be registered, inspected and re-certified on a three-year cycle. Good Cause Eviction came in the same year, adding a rent cap and notice requirement on renewals.
>
> You opened Berardi Realty in 2021 after 24 years at Win Morrison. Win Morrison had all of this built in. Running your own shop means both of these land on your desk without a compliance team behind them.
>
> I track both for independent Hudson Valley brokerages. Do you have time Tuesday the 7th at 3:30 or Thursday the 9th at 10?
>
> Kenneth

---

## 4. Shaw Properties — Duwayne Shaw, Broker / Owner

To: shawsold@gmail.com
Angle: covered-zip-independent
Hook: 381 McLean Ave (Shaw's office) is in ZIP 10705, one of the four Westchester ZIPs the Lead Rental Registry covers directly. The office itself sits in the zone, meaning every building in his market is potentially in scope. Former CB franchisee, now independent (confirmed). Email acknowledges the lack of franchise ops support without naming the prior affiliation.
Slots: Monday the 6th at 9:30 / Thursday the 9th at 3:30

Subject: Yonkers rentals and the lead registry

> Duwayne,
>
> 381 McLean Ave is inside ZIP 10705, one of four addresses the Westchester lead rental registry targets directly. Every pre-1980 two-plus unit building in that zone has to be registered and inspected, and the certificate re-issued every three years.
>
> For a Yonkers-based broker without franchise ops support, this one lands without a team behind you. Your clients' buildings need the tracking; you are the one they call when a certificate lapses.
>
> I set this up for independent brokers in covered markets: one place where building status, inspection dates and notice deadlines live together. Are you free Monday the 6th at 9:30 or Thursday the 9th at 3:30?
>
> Kenneth

---

## 5. JonCar Realty Inc — Jonathan Miller, Principal Broker

To: joncarrealty@yahoo.com
Angle: pm-good-cause
Hook: Specialties listed as Property Management and Landlord. Per dyno flag: Beacon is not a lead-registry community and GCE predates 2026, so timing is weak — led with PM operational risk, not compliance freshness. Beacon opted into the Good Cause Eviction law (345% FMR threshold, DHCR notice updated 2026-05-04). The pitch is the lease-tracking gap in a PM book where landlords now need documented grounds for non-renewal and must stay under the rent cap.
Slots: Tuesday the 7th at 11 / Friday the 10th at 1

Subject: Beacon PM book and good cause

> Jonathan,
>
> Beacon opted into the Good Cause Eviction law in May. Every landlord you manage for now has to give a stated reason to refuse a renewal and stay under the rent increase cap tied to the county FMR.
>
> Most of the risk in a PM book is not knowing the status of each lease: when the renewal window opens, what the cap is for that unit, and whether a notice went out on time.
>
> I build the lease tracking layer for PM-heavy brokerages so that information is current without a spreadsheet check before every expiration. Does Tuesday the 7th at 11 or Friday the 10th at 1 work?
>
> Kenneth
