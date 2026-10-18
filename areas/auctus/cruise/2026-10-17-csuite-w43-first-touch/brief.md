# cruise W43 first touches (C-Suite, 2026-10-17)

Dispatch: dyno cohort `areas/auctus/dyno/2026-10-17-cohort-next-week.json` (cruise fresh, 38). Charter `os/auctus/csuite/CHARTER.md`, COO memo `os/auctus/csuite/2026-10-17-coo.md`.

## Status: QUEUED, BLOCKED. Nothing sent, no send attempted.

The gate denies every batch until Kenneth (1) sets `physical_address` in `bin/outbound/gate.config.json`, (2) publishes DMARC (`_dmarc.auctussystemsops.com` is still NXDOMAIN on 1.1.1.1 today), and (3) signs in the `kenneth-auctus` sending profile. Then run one day file per day: `python bin/outbound/auctus_autosend.py run --outbox <outbox-mon.json>` (dry run first, `--live` only on his call). `daily_cap` 10 enforces the warm-up ceiling.

## Numbers

37 drafted, 1 held. All 37 recipients pass `send_gate.py check` (provenance = the lead's own slug, none suppressed). All 37 pass `human_voice.py` as one batch and as each day file (max batch share 28%, max body 117 words with the link). Every message asks for a named Fri 10-23 / Sat 10-24 time and carries the booking link from `bin/auctus/booking.py` with `utm_source=email&utm_campaign=em-w43`. No `fact` field used: no fact here has a read-on date I can vouch for.

Held: **young-america-capital-llc** (Peter Formanek). Lambo log 9/8: "Called, not a fit but email him for the intern program." He already said no to Auctus; a pitch email reads as not listening. The intern-program email belongs to whoever owns the M&A internship program, not cruise.

Already drafted before, never sent (0 `email-sent` rows in log.csv): cornell-pace-inc, csg-partners-llc, fleetwood-realty, gumley-haft, jamie-pavlis-real-estate-inc, katora-realty, matthew-adam-properties, midcap-advisors-llc, partners-realty-group, silvera-realty-co. These new drafts replace the 09-28, 09-29, 10-01 and 10-15 drafts for those leads. Run THIS outbox, not the 10-15 warm-up batch, or the runner's already-emailed check will drop whichever goes second. dyno's "fresh" flag missed these, so its never-drafted test isn't reading cruise's own outbox files.

## Send order (warm-up cap 10/day, 37 of 40 slots)

Non-RE first (positioning: real estate no longer the priority), then mortgage/title, then RE by signal strength. Thursday's are the weakest (name-only signals) and have the least time to book before the Thu-night 12h cutoff.

| Day | Lead | To | Angle | Subject |
|---|---|---|---|---|
| Mon 10-19 | midcap-advisors-llc | douglas.hendrickson@midcapadvisors.com | deal-volume | Three closings on a 28 person bench |
| Mon 10-19 | csg-partners-llc | pfallon@csgpartners.com | service-line-launch | The ESOP lifecycle work you added |
| Mon 10-19 | aec-advisors | tpomponio@aecadvisors.com | internal-finance | ENTACT, Qualus and the back office |
| Mon 10-19 | cfo-consulting-partners-llc | ddemuth@cfoconsultingpartners.com | capacity-without-headcount | More clients without another partner |
| Mon 10-19 | bst-co-cpas-llp-now-bst-gallagher-flynn | rguzior@bstco.com | merger-integration | A year or more, maybe two |
| Mon 10-19 | lumsden-mccormick-lumsden-mccormick-llp | swilkinson@LumsdenCPA.com | hr-onboarding | Before busy season hits HR |
| Mon 10-19 | corporate-fuel-advisors | john@corporatefuel.com | analyst-load | Four partners, five analysts |
| Mon 10-19 | all-ways-lending | ryan@allwayslending.com | lo-intake | Shopping every file across lenders |
| Mon 10-19 | empire-valuation-consultants-llc | cpayne@empireval.com | recurring-deadlines | Same ESOP deadlines every year |
| Mon 10-19 | cornell-pace-inc | cvasquez@cornellpace.com | lead-registry | Your lead testing program and Albany |
| Tue 10-20 | meadowbrook-financial-mortgage-bankers-corp | EWetherall@mfmbankers.com | association-seat | ESMBA president and loan conditions |
| Tue 10-20 | lynx-mortgage-bank-llc | zjafri@lynxmortgageny.com | vendor-oversight | Vendor oversight at a bank your size |
| Tue 10-20 | premium-mortgage-corporation | MDonoghue@PremiumMortgage.com | cycle-time | Premium at 25 years |
| Tue 10-20 | guardhill-financial-llc | AR@guardhill.com | lender-network | Taking your About page at its word |
| Tue 10-20 | metro-title-agency-inc | sadams@metrotitle.net | title-workflow | Payoffs, searches and status calls |
| Tue 10-20 | camassa-agency-inc | frank@camassaagency.com | ordinance-trigger | Eatontown's new CO chapter |
| Tue 10-20 | jamie-pavlis-real-estate-inc | jpavlis732@aol.com | ordinance-trigger | Absentee landlords and the turnover window |
| Tue 10-20 | silvera-realty-co | esther@silverarealtyco.com | ordinance-trigger | Long Branch, Eatontown and your rentals |
| Tue 10-20 | partners-realty-group | danl@njhomepartners.com | ordinance-trigger | South Amboy lead checks at turnover |
| Tue 10-20 | hudson-heritage-realty-inc | Carole@HudsonHeritageRealty.com | association-seat | Realtor of the Year, and the clerks |
| Wed 10-21 | katora-realty | Katora@KatoraRealty.com | ordinance-trigger | Bradley Beach Chapter 274 and annual rentals |
| Wed 10-21 | fleetwood-realty | LRose@fleetwoodrealty.com | lead-registry | Mount Vernon and the lead registry |
| Wed 10-21 | double-c-realty | doublecrealty@aol.com | lead-registry | Yonkers rentals and Lead Safe NY |
| Wed 10-21 | harborview-properties | dk@hvp.com | lead-registry | Echo Bay is inside 10801 |
| Wed 10-21 | kaled-management-corporation | jordan@kaled.com | hpd-registration | 58 and 64 Third Avenue |
| Wed 10-21 | gumley-haft | dwollman@gumleyhaft.com | hpd-registration | 325 East 72nd registration |
| Wed 10-21 | matthew-adam-properties | imeister@matthewadam.com | hpd-registration | 12 West 18th Street |
| Wed 10-21 | rise-real-estate | dbrus@riserealestatenj.com | ordinance-trigger | One town's rule versus a dozen |
| Wed 10-21 | compass-nj-jc-office | joelle.chilazi@compass.com | relocation-backoffice | Relocation buyers and condo docs |
| Wed 10-21 | fischer-real-estate-brokers-richard-c-fischer-inc | tom@fischerbrokers.com | multi-county | Seven counties since 1937 |
| Thu 10-22 | douglas-elliman-of-nj-llc | lisa.poggi@elliman.com | two-calendars | Hoboken office plus new development |
| Thu 10-22 | simon-harrison-real-estate | SimonTheBroker@aol.com | after-hours-inquiry | Sag Harbor buyers on a Sunday |
| Thu 10-22 | penzone-realty-llc | jpenzone@penzonerealty.com | three-lines | Commercial, residential and management |
| Thu 10-22 | hamptons-realty-associates | drosko@hamptonsrealtyassoc.com | after-hours-inquiry | Broker, manager and weekend inbox |
| Thu 10-22 | netter-real-estate-inc | jan@netterrealestate.com | village-records | Fire Island building departments |
| Thu 10-22 | premium-group-realty-p-realty-ny | drodriguez@prealtyny.com | speed-to-lead | Manhasset to Hampton Bays |
| Thu 10-22 | our-shore-real-estate | jhaberl@ourshorerealestate.net | speed-to-lead | Before next summer at the shore |

## Flags for Kenneth before he sends

- HPD lapses (kaled, gumley-haft, matthew-adam) are from bmw's last HPD pull; each email says "when I last checked". Re-check HPD before Wednesday if you can.
- Every message carries a Calendly link. On a brand-new domain with no DMARC, a link in a first touch is a deliverability cost; it's in because the dispatch asked for it. If the first 20 bounce or land in spam, drop the link and keep the named times.
- douglas-elliman-of-nj-llc and compass-nj-jc-office are agents at national brands with their own tooling; lowest odds in the set.

## Deliverability (no file written)

`areas/auctus/bmw/deliverability.json` stays absent: 0 sends ever, so there is no bounce, spam or unsubscribe rate to report. Domain: SPF `v=spf1 include:_spf.google.com ~all` live, Google DKIM live per gate config, DMARC missing. Blacklist: unknown. Spamhaus DBL refused the query through a public resolver (127.255.255.254), so that's not a clean result. Kill condition per COO memo: bounce >3%, any spam complaint, or 0 replies after 60 sends.
