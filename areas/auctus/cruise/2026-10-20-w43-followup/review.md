# W43 follow-ups: stage=contacted, email-verified (2026-10-20)

Owner: cruise, on TORQUE's dispatch. **DRAFT ONLY.** Nothing here has been authorized or sent. The send verb is Kenneth's.

## Counts

- Eligible (stage=contacted with an address in `send_gate.load_verified_recipients('auctus')`): **100 leads / 106 addresses**. TORQUE's 106 counts addresses; 6 leads carry two verified addresses, and one address per lead was used.
- Drafted: **79**. Skipped: **21** (table below).
- Angle mix: C research pulse 32 (40%), B situation 33 (41%), A sourced fact 14 (17%).
- Gates: `human_voice.py` 79/79 pass. Batch 5-gram sameness: max 25%, mean 20% (the limit is 30%). The booking link alone accounts for about 15 points of every message's share. `/slop` (bin/slop/score.py): 79/79 clean, 0 lexical tells. Each A message's `fact` passes `send_gate.check_fact`. With the runner footer simulated, `send_gate.check_message` returns 79/79 ok.
- 31 of the 79 go to a role mailbox (info@, office@ and similar). The gate warns on these but does not deny. Expect a lower reply rate on them.
- Sent in the last 5 days: none. `bin/outbound/audit.jsonl` has **zero live sends ever** (last entry 2026-09-28, a denial), so no lead has received an email from the runner. Every "prior touch" referenced below is a logged call, voicemail or gatekeeper conversation from `log.csv` and the deal notes. When none was logged, the email is written as a first touch.

## Copy rules applied

- Subject 2-5 plain words, no Re:. Body 35-70 words, not counting the greeting, link and signature. Signed Kenneth Lionel / Auctus Systems & Ops. No footer; the runner adds the postal address and opt-out.
- Every message closes on a free 20 minute call about where AI fits, with a named Friday or Saturday slot. Times fall only inside the Calendly windows SEND.md recorded on 10-19: Fri 8-10am, 12-12:30, 5:30-6:30pm; Sat 10:30-4:30. Friday times carry am/pm. Re-run the slot check if Calendly availability changes.
- Link: `BOOK_BASE?utm_source=email&utm_campaign=w43-followup&utm_content=<A|B|C>`.
- C cites `os/auctus/research/2026-10-20-ai-adoption-pulse.md`: the 3 questions in short form, with a promise to send the results back. Under the pulse's kill rule, if fewer than 8 answers arrive by 11-20, the angle is dropped.
- A facts, all re-read today or taken from TORQUE-verified staging: ALTA seller impersonation 59% vs 28% (PDF read 10-20), NAR RCI 12% delayed settlements (PDF read 10-20), NAR 2025 tech survey 46% neutral/no noticeable impact (PDF read 10-20), MBA $10,936 per loan (staged 10-09; mba.org returned 403 today, so it was not re-read), HMDA NJ 26.5% withdrawn/incomplete (TORQUE recompute 10-08).

## Before anything sends

1. **Double-send risk.** These drafts supersede earlier unsent drafts for the same leads (list below). Several of those older files are still on SEND.md's schedule: `os/auctus/sprints/2026-10-19/outbox.json` (Harper, Salmon, Zona, Librett, Stone-Goff, MidCap, Coleman) and `queue-tue.json` (Empire Valuation, Hudson Heritage, slated for Wed 10-21). Do not run those files for these leads. Strike them there, or run only this file.
2. **DMARC** for auctussystemsops.com was still listed as a to-do in SEND.md on 10-19, and I could not confirm it from here. Add the `_dmarc` TXT before the first send.
3. **Cap 10/day.** This file takes 8 send days, so its tail lands in W44. The outbox is ordered hot-first by qual score.
4. `physical_address` is set (10-19). It is a residential address, by Kenneth's choice.
5. The Hudson Heritage dial set for Wed 1:30 (cro.md #16) assumes an email lands that morning. This file now holds Carole's draft (rank 7).

## Skipped

| Reason | Lead | Detail |
|---|---|---|
| Reply logged | coldwell-banker-realty-hoboken | Stage moved contacted>replied on 2026-06-20 (reverted same day). Treated as a reply: lambo owns it. |
| Warm draft already queued for 10-20 | all-island-property-options | os/auctus/csuite/2026-10-19-hour/cro-warm-outbox.json (not named for supersede) |
| Warm draft already queued for 10-20 | mission-realty | same cro-warm-outbox.json |
| Warm draft already queued for 10-20 | wardell-realty-inc | same cro-warm-outbox.json |
| Warm draft already queued for 10-20 | the-gallery-residential-brokerage | same cro-warm-outbox.json |
| Warm draft already queued for 10-20 | prime-mortgage-company | same cro-warm-outbox.json |
| Warm draft already queued for 10-20 | hometown-title-agency-llc | same cro-warm-outbox.json |
| Address failed 10-19 live check | jcity-realty-llc | STALE: Natalie Miniard left the firm (now Corcoran) |
| Address failed 10-19 live check | csg-partners-llc | PATTERN-ONLY: pfallon@ not published |
| Address failed 10-19 live check | boyne-realty | UNVERIFIED |
| Address failed 10-19 live check | coccia-realty-inc-better-homes-gardens | UNVERIFIED |
| Address failed 10-19 live check | kza-realty-group | UNVERIFIED (aol address not first-party) |
| Address failed 10-19 live check | power-realty-group | UNVERIFIED (gmail not published) |
| Call logged a no | young-america-capital-llc | 9/8 call: not a fit (intern-program contact, career lane) |
| Call logged a no | municipal-credit-union-mcu | 9/8 call: no go |
| DM gone | atlantic-westchester-inc | 8/28 gatekeeper: Bud Hammer no longer there |
| No named decision-maker | sutton-property-management | no DM on record |
| No named decision-maker | lifestyle-international-realty-llc | no DM identified |
| No named decision-maker | swensen-heights-realty-inc | no DM identified |
| No named decision-maker | ruiz-realty-llc | no DM identified |
| No named decision-maker | vera-nechama-realty-v-and-n-group | DM surname is an inference, and the gatekeeper said she wouldn't be interested |

## Superseded unsent drafts (do not send these for the leads listed)

- `areas/auctus/cruise/2026-09-28-first-autosend-batch/outbox.json`: botwinick-company-llc, librett-real-estate-group, midcap-advisors-llc, oneill-logistics, stone-goff-partners
- `areas/auctus/cruise/2026-09-28-first-autosend-batch/outbox.pre-calendar.json`: botwinick-company-llc, librett-real-estate-group, midcap-advisors-llc, oneill-logistics, stone-goff-partners
- `areas/auctus/cruise/2026-10-15-workspace-warmup-batch/outbox.json`: botwinick-company-llc, librett-real-estate-group, midcap-advisors-llc, stone-goff-partners
- `areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox-mon.json.HELD-false-claim`: empire-valuation-consultants-llc, midcap-advisors-llc
- `areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox-tue.json.HELD-false-claim`: hudson-heritage-realty-inc
- `areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/outbox.json.HELD-false-claim`: empire-valuation-consultants-llc, hudson-heritage-realty-inc, midcap-advisors-llc
- `areas/auctus/cruise/2026-10-18-priority-verified-11/outbox.json`: coleman-real-estate, leslie-j-garfield-co, nicholas-real-estate-agency, passaic-valley-title-service-inc, prestige-title-agency-inc, rosa-agency-inc-neno-rosa
- `os/auctus/sprints/2026-10-19/outbox.all-20.json`: coleman-real-estate, harper-management, librett-real-estate-group, midcap-advisors-llc, salmon-real-estate, stone-goff-partners, zona-properties
- `os/auctus/sprints/2026-10-19/outbox.json`: coleman-real-estate, harper-management, librett-real-estate-group, midcap-advisors-llc, salmon-real-estate, stone-goff-partners, zona-properties
- `os/auctus/sprints/2026-10-19/queue-tue.json`: empire-valuation-consultants-llc, hudson-heritage-realty-inc
- `os/auctus/sprints/2026-10-19/w43-rewrite.json`: empire-valuation-consultants-llc, hudson-heritage-realty-inc

## Drafts, hot-first

| # | Company | Contact | To | Band/score | Angle | Subject |
|---|---|---|---|---|---|---|
| 1 | Engel & Volkers Hoboken / Jersey City | Lisa Troyano-Ascolese | lisa.troyano@evrealestate.com | warm 57 | B-second-office | The new Jersey City office |
| 2 | Lette Management Group | Nicolette Viscusi | leads@lettegrp.com | warm 54 | B-after-hours-leasing | Your leasing inquiries |
| 3 | Hauss & Dwell Real Estate | Julio Gallardo | info@haussdwell.com | warm 50 | C-pulse | AI at Hauss & Dwell |
| 4 | Joseph A. Del Forno Inc | Paul Del Forno | pauldelforno@gmail.com | warm 50 | B-jc-registration | Jersey City landlord registration |
| 5 | Harper Management | Bob Harper | bob@harpermgt.com | warm 50 | B-rent-roll-filing | East Orange rent rolls |
| 6 | MIG Real Estate | Anthony Marin | info@mig.properties | warm 50 | C-pulse | AI at a Newark manager |
| 7 | Hudson Heritage Realty, Inc. | Carole M. McCann | carole@hudsonheritagerealty.com | warm 50 | C-pulse | Two calls, no luck |
| 8 | Librett Real Estate Group | Steve Librett | steve@librett.com | warm 50 | B-lead-registry | Lead certificates in 10801 |
| 9 | DeFino Realtors | Adam DeFino | adamdefino201@gmail.com | warm 49 | C-pulse | Not using AI yet |
| 10 | Hudson Digs Realty LLC | Michael Dibi | hiring@hudsondigsrealty.com | warm 48 | B-crm-double-entry | Lofty and the MLS |
| 11 | EXIT Realty Urban Living | Sunil Chillar | success@joinexitrealtyurbanliving.com | warm 48 | C-pulse | Recruiting and AI |
| 12 | Costanza Realtors Inc | Ben Costanza | info@costanzarealtors.com | warm 48 | B-lease-up | B22 and Prospect Crossing |
| 13 | Mid-Realty Inc | Jarlynn Hyde | jarlynnhyde@midrealty.com | warm 48 | A-nar-46 | AI and your 50 agents |
| 14 | Rosa Agency Inc (Neno-Rosa) | Augusto (Augie) Neno | rosaagencyhomes@gmail.com | warm 48 | C-pulse | 45 years in Kearny |
| 15 | Keller Williams City Life Realty Hoboken | Paige Wilgocki | paige.wilgocki@kw.com | warm 48 | A-nar-rci-12 | Late closings in Hoboken |
| 16 | D'Amario Management Inc. | Gina D'Amario-Aubin | office@damarioproperties.net | warm 48 | B-rent-leveling | Paterson rent leveling |
| 17 | Salmon Real Estate | Christine DeHart | christine@salmonrealestate.com | warm 48 | C-pulse | FARE Act and AI |
| 18 | Prestige Title Agency Inc | Raymond Loffredo | ray@prestigetitle.net | warm 48 | A-alta-59 | Seller impersonation numbers |
| 19 | Blue Wolf Capital Partners LLC | Vanessa Generelli | vanessa@bluewolfcapital.com | warm 48 | C-pulse | My voicemail from August |
| 20 | Stone-Goff Partners | Dave DeFelice | dave@stonegoff.com | warm 48 | B-post-close-reporting | After the add-on closes |
| 21 | O'Neill Logistics | Stephen Reilly | sreilly@oneilllogistics.com | warm 48 | B-robot-exceptions | After the Carter robots |
| 22 | MidCap Advisors, LLC | Douglas T. Hendrickson | douglas.hendrickson@midcapadvisors.com | warm 48 | C-pulse | Deal teams and AI |
| 23 | Clarion Capital Partners, LLC | Jonathan Haas | jhaas@clarion-capital.com | warm 48 | B-portfolio-reporting | Portfolio transformation work |
| 24 | Bright Energy Services | Peter Arbeeny | info@brightenergyservices.com | warm 48 | C-pulse | The AI Intensive |
| 25 | RRBB (Rosenberg Rich Baker Berman) | Dave Roth | droth@rrbb.com | warm 48 | B-two-site-workflow | Somerset and Martinsville |
| 26 | Botwinick & Company LLC | Steven Botwinick | steveb@botwinick.com | warm 48 | C-pulse | After the merger |
| 27 | Leslie J. Garfield & Co | Jed Garfield | jhg@lesliegarfield.com | warm 46 | A-nar-rci-12 | Townhouse closings |
| 28 | Coleman Real Estate | Matthew Coleman | matt@colemanrealestate.com | warm 46 | C-pulse | Luxury and AI |
| 29 | Group Twenty Six LLC | Richard Capac | info@grouptwentysix.com | warm 46 | B-second-office | The new Hudson office |
| 30 | BSG Management Company | Raymond Eshaghoff | info@bsgmanagement.com | warm 46 | B-work-orders | 700 units of requests |
| 31 | Michael Cervelli Real Estate LLC (North Bergen brokerage office) | Michael Cervelli | info@realestatenj.com | warm 46 | C-pulse | 42 years in Hudson County |
| 32 | Smart Realty Inc | Lennard Schwartz Charles | info@smart-realty.com | warm 46 | A-nar-46 | AI on the Gold Coast |
| 33 | R. Fiore Real Estate LLC | Raymond J. Fiore | info@rfiore.com | warm 46 | C-pulse | AI at R. Fiore |
| 34 | Elysian Realty | Robert Brennan | elysianrealty@gmail.com | warm 46 | B-hoboken-registration | Hoboken registrations |
| 35 | Scarpato Real Estate | Salvatore Scarpato | info@scarpatorealestate.com | warm 46 | A-nar-rci-12 | Delayed closings |
| 36 | AFRM Title & Abstract LLC | Carrie Cooper | cooper@afrmtitle.com | warm 46 | B-clearance-tracking | Your clearance desk |
| 37 | Passaic Valley Title Service Inc | Dave Pietkiewicz | davep@pvts.com | warm 46 | A-alta-59 | Seller fraud at PVTS |
| 38 | Title Agency of New Jersey Inc | Patrick Santosuosso | mail@taofnj.net | warm 46 | C-pulse | AI at your agency |
| 39 | Zona Properties | Richard Zona | dick.zona@zonaproperties.com | warm 46 | B-after-hours-leasing | The after hours call |
| 40 | HomeQuest Realty Group, LLC | Rachele Jeanlouis | rachelejeanlouis@homequestgrp.com | warm 46 | B-manual-ai-to-automated | Thirty hours a week |
| 41 | Foya Hospitality Group | Adenah Bayoh | development@foyagroup.us | warm 46 | C-pulse | After the NJRHA summit |
| 42 | Triumph Group Real Estate | Mohamed Eisa | info@triumphbrokerage.com | warm 44 | C-pulse | AI at Triumph |
| 43 | San Philip Real Estate Agency Inc | Tony San Philip | info@sanphiliprealtors.com | warm 44 | A-nar-46 | AI and Bayonne brokers |
| 44 | Riverfront Realty Corp | Carolyn Criscitiello | info@riverfrontrealty.com | warm 44 | B-condo-docs | Galaxy Towers closings |
| 45 | Twill Realty LLC | George Twill | info@twillrealty.com | warm 44 | C-pulse | Union City and AI |
| 46 | Independence Search & Abstract Co. Inc. | Sanal Perveev | independenceabst@aol.com | warm 44 | B-search-turnaround | Your 48 hour turnaround |
| 47 | Nicholas Real Estate Agency | Nicholas Tselepis | nick@nicholasrealestate.com | warm 44 | C-pulse | 46 years in Clifton |
| 48 | Petra Best Realty LLC | Enrique Hernandez | ehernandez@petrabestrealty.com | warm 44 | B-ops-staff-load | Two offices, one back office |
| 49 | DBD Investment Bank | Iliya P. Zogovic | iliya@dbdinvestmentbank.com | warm 44 | C-pulse | AI at DBD |
| 50 | Bertelsen Realty & Management Co. | Nils H. Bertelsen | info@bertelsenrealty.com | warm 44 | C-pulse | AI at Bertelsen |
| 51 | HQM Loans (High Quality Mortgage) | John V. Fornino | jfornino@hqmloans.com | warm 42 | B-lo-intake | Intake with a growing team |
| 52 | Southern United Title Agency LLC | Rene't Kondras | info@southernunitedtitle.com | warm 42 | A-alta-59 | Seller impersonation in Marlton |
| 53 | Q Home Sales | Kayla Wiederman | kayla.wiederman@qhomesales.com | warm 42 | B-manual-ai-to-automated | Follow ups across four offices |
| 54 | Briante Realty Group, LLC | Angela J. Briante | abriante@brianterealtygroup.com | warm 42 | C-pulse | AI in Carmel |
| 55 | David Realty Group | David Barbosa | dbarbosa@davidrealtygroup.com | warm 42 | B-speed-to-lead | Leads from Real Geeks |
| 56 | Aliano Real Estate | Nicholas Aliano Jr. | naliano1@yahoo.com | warm 42 | B-speed-to-lead | Miller Place night leads |
| 57 | Leesa Byrnes Realty | Leesa Byrnes | lbyrnes@leesabrealty.com | warm 42 | B-second-office | The Hauppauge branch |
| 58 | Kerrigan Country Realty | Denise 'Dee' Kerrigan Perfido | dee@kerriganrealty.com | warm 42 | C-pulse | AI in Westhampton Beach |
| 59 | Century 21 Semiao & Associates - Kearny | Oscar Alban | oscar.alban@century21.com | warm 40 | A-nar-rci-12 | Late closings in Kearny |
| 60 | Golden Mortgage Corporation | Ted W. Ark | tark@goldmortgage.com | warm 40 | A-mba-10936 | The $10,936 loan |
| 61 | AMS Mortgage Services Inc. | Manny Morgado | mmorgado@amsmtg.com | warm 40 | A-hmda-265 | Withdrawn applications in NJ |
| 62 | SPiRALNY | Marcel Bellucci | info@spiralny.com | warm 40 | C-pulse | AI at SPiRALNY |
| 63 | Investment Title | Brian Teel | info@investmenttitle.com | warm 40 | B-merger-systems | After the Noble merger |
| 64 | Keller Williams Park Views (Secaucus MC) | Keith Duffy | keith.duffy@kw.com | cold 38 | B-compliance-review | Compliance at Park Views |
| 65 | RE/MAX 1st Advantage - Dekanski Home Selling Team | Robert Dekanski | robert@dekanski.com | cold 38 | A-nar-rci-12 | Delays on a big team |
| 66 | Great Realty | Fernando Tafur | info@greatrealty1.com | cold 38 | C-pulse | AI at Great Realty |
| 67 | Platinum Abstract Company LLC | Marnie Clauss | admin@platinumtitlenj.com | cold 38 | B-closing-status | Closing updates at Platinum |
| 68 | Tarvin Realtors | Everett Roy Tarvin II | contact@tarvinrealtors.com | cold 38 | C-pulse | AI in Ridgewood |
| 69 | Christina Gibbons Group | Christina Gibbons | christina@christinagibbonsgroup.com | cold 38 | C-pulse | AI on a $240M team |
| 70 | Lattimer Realty | Jeffrey Lattimer Sr. | jeffreyslattimer@aol.com | cold 38 | C-pulse | AI in Caldwell |
| 71 | R2M Realty, Inc. (Ready to Move) | Kenyatta Jones-Arietta | info@ready2mov.com | cold 38 | B-multistate-forms | Four state licenses |
| 72 | Richmond Property Management | Matthew Nichol | matthew@richmondpm.com | cold 38 | B-after-hours-leasing | Calls after six |
| 73 | Driftwood Real Estate Group | Susan Ashmore Montanti | susanmontanti@gmail.com | cold 38 | C-pulse | AI in Keyport |
| 74 | Empire Valuation Consultants, LLC | Chris Payne | cpayne@empireval.com | cold 38 | B-esop-data-requests | The ESOP calendar |
| 75 | VSS Capital Partners | Jacqueline (Jackie) Jacobs | jacobsj@vss.com | cold 38 | C-pulse | Compliance and AI |
| 76 | Davis Realtors (Davis Realty Group) | Stuart Davis | info@davisrealtors.net | cold 36 | C-pulse | Following up for Johnathan |
| 77 | LeConte Realty Corporation | Susan LeConte | sales@leconterealty.com | cold 36 | C-pulse | AI in Hasbrouck Heights |
| 78 | RVN Management LLC | Richard LaBarbiera | info@rvnmanagement.com | cold 34 | B-work-orders | New units from RVN |
| 79 | Quintessential Mortgage Group LLC | Ashley Ramos | aramos@qmgllc.com | cold 34 | A-hmda-265 | Clifton loan applications |

## Full bodies

### 1. Engel & Volkers Hoboken / Jersey City (B-second-office)

To: lisa.troyano@evrealestate.com  
Subject: The new Jersey City office

```
Lisa,

I called your Hoboken office on October 19 and missed you. Once Jersey City opens, will its closing files run through Hoboken's back office or stay separate? That split is where AI could take work off your staff. I study math finance at Seton Hall and build these myself. Could we look at where AI fits for Engel & Volkers, free, 20 minutes, Friday 9am or Saturday 11? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 2. Lette Management Group (B-after-hours-leasing)

To: leads@lettegrp.com  
Subject: Your leasing inquiries

```
Nicolette,

Your office told me in August to email, so here it is. Lette runs leasing in house, from the ads all the way through screening, which means every late night inquiry lands on your team. What happens when a prospect asks about a Rotterdam unit at 10pm? AI covers that gap best. A free 20 minute call would show you how. Saturday at 1 or Friday at 8:30am? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 3. Hauss & Dwell Real Estate (C-pulse)

To: info@haussdwell.com  
Subject: AI at Hauss & Dwell

```
Julio,

Your agent job post mentions AI lead generation. Few Hoboken brokers say that out loud, so I'm curious what it means in practice, for a study on how Tri-State firms use AI. Which tools does Hauss & Dwell run? What eats your agents' hours? Anything quit? Results come back to you. Or twenty free minutes on where else AI fits, Friday at noon or Saturday at 3. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 4. Joseph A. Del Forno Inc (B-jc-registration)

To: pauldelforno@gmail.com  
Subject: Jersey City landlord registration

```
Paul,

Your management side has worked Jersey City since 1962, so you know the March landlord registration. Do your staff still key each building into the city portal, insurance attestation included? With a $100 per unit per day minimum penalty now, that's the step I'd hand to AI. Paul, can I walk you through it? Free, 20 minutes, Saturday around 10:30, or Friday around 9:30am. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 5. Harper Management (B-rent-roll-filing)

To: bob@harpermgt.com  
Subject: East Orange rent rolls

```
Bob,

East Orange won't approve an increase without a current rent roll on file each September 1, and Paterson has its own leveling rules. How did Harper get this year's filings done, by hand or out of software? That paperwork is a good fit for AI. Bob, want to see how on a free 20 minute call, Friday around 5:30pm, or Saturday around noon? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 6. MIG Real Estate (C-pulse)

To: info@mig.properties  
Subject: AI at a Newark manager

```
Anthony,

Newark now wants every rental unit registered. I'm doing a study on how Newark area firms use AI. Has anyone at MIG started with it? Which Ironbound chore burns the most staff time? Was there a tool you dropped? I'll mail the findings to every firm that answers. Or Anthony, twenty minutes on AI for MIG at no charge, Saturday around 2, or Friday around 8am. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 7. Hudson Heritage Realty, Inc. (C-pulse)

To: carole@hudsonheritagerealty.com  
Subject: Two calls, no luck

```
Carole,

I called twice over the summer and never caught you. Congratulations on HGAR Realtor of the Year. I'm studying how brokerages across Orange County and the Hudson Valley actually use AI day to day. Using any yet? Where do your hours go? Anything fail to stick? A line each is plenty, and I'll send the summary. Or a free 20 minutes on AI, Friday 9am or Saturday 1:30. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 8. Librett Real Estate Group (B-lead-registry)

To: steve@librett.com  
Subject: Lead certificates in 10801

```
Steve,

The state lead rental registry now covers pre-1980 rentals of two or more units in 10801, your home ZIP. On a 3,000 unit book, who tracks which buildings hold a Lead Safety Certificate and when each recertifies? If that sits in a spreadsheet, AI can run the tracker. Steve, could we spend a free 20 minutes on it Friday around noon, or Saturday around 4? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 9. DeFino Realtors (C-pulse)

To: adamdefino201@gmail.com  
Subject: Not using AI yet

```
Adam,

When I called in August I heard DeFino isn't using AI yet but wants to. That helps a study I'm running on Bergen brokerages. Two questions: what eats the most hours at a 1.9% commission shop, and have you tried any tool that didn't last? Everyone who replies gets the results. Or Adam, talk AI with me free for 20 minutes, Saturday around 11, or Friday around 6pm. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 10. Hudson Digs Realty LLC (B-crm-double-entry)

To: hiring@hudsondigsrealty.com  
Subject: Lofty and the MLS

```
Michael,

Your agent posting asks for CRM and MLS skills, and I understand you run Lofty. How much of a new listing still gets typed twice, once in Lofty and once in the MLS? AI can remove that double entry. I'm Kenneth, a Seton Hall student, and I write these myself. Would Hudson Digs spare 20 free minutes Friday at 8:30am, or Saturday at 2:30? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 11. EXIT Realty Urban Living (C-pulse)

To: success@joinexitrealtyurbanliving.com  
Subject: Recruiting and AI

```
Sunil,

Two recruiting funnels for EXIT Urban Living means a growing back office. I'm putting together a study of how Jersey City brokerages use AI. Is your team on any of it? Which admin task costs the most hours? Anything faded out? Results go to everyone who answers, no names attached. Sunil, a free 20 minute call on AI works too: Saturday around noon, or Friday around 9am. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 12. Costanza Realtors Inc (B-lease-up)

To: info@costanzarealtors.com  
Subject: B22 and Prospect Crossing

```
Ben,

Costanza leads Bayonne in sales and manages a big rental book too. When B22 and Prospect Crossing start leasing, will the same people who run your buildings today also take on every showing request and application? Lease up floods an inbox. AI handles that load well. Ben, I'd like to hear your plan and show where AI fits. noon on Friday, or 3:30 on Saturday, twenty minutes, no charge? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 13. Mid-Realty Inc (A-nar-46)

To: jarlynnhyde@midrealty.com  
Subject: AI and your 50 agents

Fact source: https://cms.nar.realtor/sites/default/files/2025-09/2025-realtors-technology-survey-report-09-18-2025.pdf (read 2026-10-20)

```
Jarlynn,

In NAR's 2025 technology survey, 46% of Realtors said AI had a neutral or no noticeable impact on their business. Usually it never reaches the back office. At Mid-Realty, with 50 agents, I'd guess onboarding new hires is what eats your week. Jarlynn, I could show you where AI fits in twenty free minutes. 1 on Saturday, or 5:30pm on Friday? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 14. Rosa Agency Inc (Neno-Rosa) (C-pulse)

To: rosaagencyhomes@gmail.com  
Subject: 45 years in Kearny

```
Augie,

Rosa Agency covers nearly every kind of deal out of one Kearny office, from multifamily to foreclosures and everything between. I'm studying how Hudson County brokerages use AI. Using it yet? Which job swallows the most time? Given up on a tool? Results go back to each office. Or Augie, let me show Rosa where AI fits in a free twenty minutes, 9:30am on Friday, or 10:30 on Saturday. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 15. Keller Williams City Life Realty Hoboken (A-nar-rci-12)

To: paige.wilgocki@kw.com  
Subject: Late closings in Hoboken

Fact source: https://www.nar.realtor/sites/default/files/2026-08/2026-07-realtors-confidence-index-08-11-2026.pdf (read 2026-10-20)

```
Paige,

NAR's July survey found 12% of contracts had a delayed settlement in the past three months. Appraisals, the one cause NAR tracks, explain about 6% of those. The rest is handoffs nobody owns. Does that match what City Life agents see? Paige, I'd show you how AI flags a stalled file early, twenty free minutes, Friday around 8am, or Saturday around 12:30. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 16. D'Amario Management Inc. (B-rent-leveling)

To: office@damarioproperties.net  
Subject: Paterson rent leveling

```
Gina,

D'Amario has managed in Paterson long enough to know the rent leveling board well. When you raise rent on a covered unit, how does the paperwork get assembled, by hand from your records or from software? That's the step I'd look at first for AI. I'm a Seton Hall student who builds these. Gina, is Saturday at 2, or maybe Friday at noon good for a free 20 minutes? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 17. Salmon Real Estate (C-pulse)

To: christine@salmonrealestate.com  
Subject: FARE Act and AI

```
Christine,

Between the FARE Act and the stabilized building you ran, you've seen more rental compliance than most. I'm surveying NYC firms on AI. Is Salmon using it for anything? What takes longest on the rental side? Have you dropped a tool? Salmon gets the summary if you answer. Or call me free for twenty minutes about AI at Salmon, 9am on Friday, or 11:30 on Saturday.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 18. Prestige Title Agency Inc (A-alta-59)

To: ray@prestigetitle.net  
Subject: Seller impersonation numbers

Fact source: https://alta.org/file/Seller-Impersonation-Fraud-Study-Report.pdf (read 2026-10-20)

```
Ray,

ALTA says seller impersonation attempts reached 59% of firms in the prior year, against 28% in its 2024 survey. With PTCS Title and PTCS Paralegal next to Prestige, does seller ID get checked the same way at each? A mismatch caught before the wire goes out is the cheap one. Ray, would 3 on Saturday, or 6pm on Friday work for a free twenty minutes on where AI fits? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 19. Blue Wolf Capital Partners LLC (C-pulse)

To: vanessa@bluewolfcapital.com  
Subject: My voicemail from August

```
Vanessa,

I left a voicemail in August, so this is short. I'm studying how finance teams at mid-size funds use AI. Is Blue Wolf's team using any today? Which close or LP reporting job takes longest? Has anything been piloted and shelved? Answers are reported in aggregate. Or Vanessa, I'd walk through AI for the finance seat, free, twenty minutes, Friday around 9:30am, or Saturday around 1. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 20. Stone-Goff Partners (B-post-close-reporting)

To: dave@stonegoff.com  
Subject: After the add-on closes

```
Dave,

My voicemail from August probably got buried, so here's a note. When a platform and an add-on close together, how does portfolio operations pull the first months of numbers from each company? If someone rebuilds that reporting by hand every deal, AI can take it. Dave, could we look at Stone-Goff's version Saturday at 10:30 or Friday at 8am? Twenty minutes, free.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 21. O'Neill Logistics (B-robot-exceptions)

To: sreilly@oneilllogistics.com  
Subject: After the Carter robots

```
Stephen,

You said the goal with the Carter robots was more productive associates without adding complexity to the floor. Once Monroe and Savannah go live, who handles the exceptions they kick back to the WMS, like short picks? That glue is where AI fits. Stephen, could O'Neill spare twenty free minutes Friday noon or Saturday 2? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 22. MidCap Advisors, LLC (C-pulse)

To: douglas.hendrickson@midcapadvisors.com  
Subject: Deal teams and AI

```
Doug,

Your line was busy in August. I'm running a study on how lower middle market banks in New York use AI. Has MidCap put it on CIMs or buyer lists? Where do analysts lose the most hours? What did you test and drop? You'd get the write up, no firm named. Or Doug, we can cover AI live in twenty free minutes, Saturday around 4, or Friday around 5:30pm. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 23. Clarion Capital Partners, LLC (B-portfolio-reporting)

To: jhaas@clarion-capital.com  
Subject: Portfolio transformation work

```
Jonathan,

I called in August and was told to try back, so here's an email. Your team was stood up this year to fix operations inside portfolio companies. When you start with a new company, what's the first report someone still builds by hand? That's usually where AI saves the most time. Jonathan, could we compare notes Friday at 9am, or maybe Saturday at noon? Twenty minutes, free. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 24. Bright Energy Services (C-pulse)

To: info@brightenergyservices.com  
Subject: The AI Intensive

```
Peter,

I left a message on your line in September. You're in the Business Council of Westchester's AI Intensive, so you've thought about this more than most. What is Bright Energy using AI for so far? Does LL97 reporting take the most hours? Has any tool not stuck? It's for a study, and every respondent gets the results. Or Peter, twenty free minutes, Saturday 11 or Friday 6pm. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 25. RRBB (Rosenberg Rich Baker Berman) (B-two-site-workflow)

To: droth@rrbb.com  
Subject: Somerset and Martinsville

```
Dave,

I called in September and your voicemail was full. The Martinsville team kept its own office after joining RRBB. Does tax work move between the two sites the same way? Seams like that are where I'd use AI first, and Amy Grant may belong on the call. Dave, would 8:30am on Friday, or 1:30 on Saturday work for twenty minutes? No cost to RRBB. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 26. Botwinick & Company LLC (C-pulse)

To: steveb@botwinick.com  
Subject: After the merger

```
Steve,

My September voicemail went unanswered. With Abrams & McKeever in Rochelle Park and Boca open, it's a good moment to ask. I'm studying how NJ accounting firms use AI. Are Botwinick staff using it? Which tax season task drains the most hours? Anything tried and dropped? Every firm that answers gets the findings. Or Steve, a free AI call, 20 minutes, Saturday 3:30 or Friday noon. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 27. Leslie J. Garfield & Co (A-nar-rci-12)

To: jhg@lesliegarfield.com  
Subject: Townhouse closings

Fact source: https://www.nar.realtor/sites/default/files/2026-08/2026-07-realtors-confidence-index-08-11-2026.pdf (read 2026-10-20)

```
Jed,

NAR's July Realtors Confidence Index put delayed settlements at 12% of contracts over the past three months. On a Manhattan townhouse, one late document can push a closing. Where does a Garfield deal usually stall between contract and close? AI can keep those files moving. Jed, could you give me a free 20 minutes on AI for Garfield, Friday at 9:30am, otherwise Saturday at 2? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 28. Coleman Real Estate (C-pulse)

To: matt@colemanrealestate.com  
Subject: Luxury and AI

```
Matt,

Coleman posted the top median sale price among NYC independents in The Real Deal's ranking. I'm collecting answers from Manhattan brokerages on AI. Are your agents leaning on it yet? On a $7 million deal, what part soaks up the hours? Anything shelved? I'll send the summary your way. Or Matt, I'll talk AI with you for twenty minutes, free, Saturday around 12:30, or Friday around 8am.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 29. Group Twenty Six LLC (B-second-office)

To: info@grouptwentysix.com  
Subject: The new Hudson office

```
Richard,

Your offices page lists a new Hudson County location coming, on top of the four you run now. When it opens, will it share admin and transaction staff with Edgewater or have its own? Spreading one back office over five locations is where I'd use AI first. Richard, free for twenty minutes Friday at 5:30pm, or Saturday at 10:30? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 30. BSG Management Company (B-work-orders)

To: info@bsgmanagement.com  
Subject: 700 units of requests

```
Raymond,

BSG manages more than 700 apartments plus commercial space across NY and NJ. When a tenant reports a leak at night, how does it get from them to a vendor, and who follows up? Work order intake at that size is usually where AI pays off first. Raymond, could I get twenty free minutes to hear how BSG runs it? Saturday at 4, or maybe Friday at 9am works. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 31. Michael Cervelli Real Estate LLC (North Bergen brokerage office) (C-pulse)

To: info@realestatenj.com  
Subject: 42 years in Hudson County

```
Michael,

After 42 years in Hudson County multifamily, you've seen every system come and go, from paper ledgers to today's software. I'm asking Hudson landlords how they use AI, for a Seton Hall study. Using it? Which North Bergen chore soaks up the most hours? Given up on a tool? You'll get the write up. Or Michael, AI talk for 20 free minutes, noon on Friday, or 1 on Saturday. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 32. Smart Realty Inc (A-nar-46)

To: info@smart-realty.com  
Subject: AI on the Gold Coast

Fact source: https://cms.nar.realtor/sites/default/files/2025-09/2025-realtors-technology-survey-report-09-18-2025.pdf (read 2026-10-20)

```
Lennard,

Nearly half of Realtors in NAR's 2025 tech survey, 46%, said AI made no real difference to their business. Working rentals from Weehawken to Jersey City, every town has its own rules, so any impact for Smart Realty would show up in the paperwork. Lennard, would Saturday at 2:30 or Friday at 6pm work for twenty free minutes on where AI fits there? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 33. R. Fiore Real Estate LLC (C-pulse)

To: info@rfiore.com  
Subject: AI at R. Fiore

```
Raymond,

I'm surveying Hoboken brokerages on AI for a research project. Is anyone at R. Fiore using it yet? On Washington Street, what job takes up most of your week? Have you tried a tool that flopped? One line per question is plenty, and I'll mail you the findings. If a call is easier, Raymond, I'll spend twenty minutes on AI with you, free, Friday around 8:30am, or Saturday around 11.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 34. Elysian Realty (B-hoboken-registration)

To: elysianrealty@gmail.com  
Subject: Hoboken registrations

```
Robert,

Hoboken's rent registration is due June 30 every year. If Elysian manages or rents units for owners in town, who pulls that filing together, and from where? I ask because dated, repeat paperwork is where AI does well. Robert, is Saturday at 3, or maybe Friday at 9:30am good for twenty minutes on it? There's no fee.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 35. Scarpato Real Estate (A-nar-rci-12)

To: info@scarpatorealestate.com  
Subject: Delayed closings

Fact source: https://www.nar.realtor/sites/default/files/2026-08/2026-07-realtors-confidence-index-08-11-2026.pdf (read 2026-10-20)

```
Salvatore,

One in eight contracts, 12% in NAR's latest confidence index, ran into a delayed settlement over the last three months. Appraisal trouble, the only cause NAR measures, explains a small share. On Bergenline, what usually holds your deals up? AI could catch a stuck file sooner. Salvatore, any chance you're free for 20 minutes, no charge, Friday noon or Saturday 4? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 36. AFRM Title & Abstract LLC (B-clearance-tracking)

To: cooper@afrmtitle.com  
Subject: Your clearance desk

```
Carrie,

You run clearance and orders at AFRM, the busiest desk in most title shops. When a commitment comes back with exceptions, how do you track what's still open across files, in a spreadsheet or inside the production system? Tracking like that is something AI does well. Carrie, could we spend twenty minutes on where it fits at AFRM, 1:30 on Saturday, or 8am on Friday? Free.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 37. Passaic Valley Title Service Inc (A-alta-59)

To: davep@pvts.com  
Subject: Seller fraud at PVTS

Fact source: https://alta.org/file/Seller-Impersonation-Fraud-Study-Report.pdf (read 2026-10-20)

```
Dave,

In ALTA's September study, 59% of firms had at least one seller impersonation try last year; in 2024 it was 28%. When a seller looks off at Passaic Valley, does your team verify by phone or with a tool? AI can compare the seller against the record and raise a hand before closing. Dave, is 5:30pm on Friday, or noon on Saturday open? Twenty minutes, free. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 38. Title Agency of New Jersey Inc (C-pulse)

To: mail@taofnj.net  
Subject: AI at your agency

```
Patrick,

Taking over a 30 year agency from its founder is when old habits get a second look. I'm studying how NJ title agencies use AI. Is anyone in your Clifton office using it? Which part of a file eats the most hours? Anything dropped? Every agency that answers gets the summary. Or Patrick, a free twenty minute AI call, 10:30 on Saturday, or 9am on Friday.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 39. Zona Properties (B-after-hours-leasing)

To: dick.zona@zonaproperties.com  
Subject: The after hours call

```
Richard,

Zona has managed small buildings and single family homes since 1984, and I hear you still answer the phone yourself. When someone calls about a vacancy at 9 at night, does it ring your cell? An AI line that answers and books the showing is the first thing I'd set up for Zona. Richard, twenty free minutes Friday 6pm or Saturday 2:30? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 40. HomeQuest Realty Group, LLC (B-manual-ai-to-automated)

To: rachelejeanlouis@homequestgrp.com  
Subject: Thirty hours a week

```
Rachele,

When I called in August, I heard you use ChatGPT and Claude by hand for property research and bookkeeping, with nothing automated yet. If manual use saves 30 hours a week, wiring a couple of steps together could save more. Which one would you most like off your plate? Rachele, I'd show you the AI side on a free 20 minute call, 11:30 on Saturday, or noon on Friday. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 41. Foya Hospitality Group (C-pulse)

To: development@foyagroup.us  
Subject: After the NJRHA summit

```
Adenah,

You were on the speaker list for NJRHA's Hospitality Innovation Summit, and I missed you by phone in September. I'm studying how NJ operators use AI. Are your IHOP locations using it yet? What takes up the most manager hours? Anything piloted and dropped? Each operator who answers gets the results. Or Adenah, twenty free minutes on AI for the restaurants, Friday at 8:30am, otherwise Saturday at 3.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 42. Triumph Group Real Estate (C-pulse)

To: info@triumphbrokerage.com  
Subject: AI at Triumph

```
Mohamed,

Triumph runs a rental desk alongside sales in Jersey City, and rentals carry the most repeat work. I'm running a survey on how JC brokerages use AI. Are you or your agents using it? Which rental task costs Triumph the most hours? Anything that didn't stick? I'll send you the findings. Or Mohamed, a free twenty minute call on AI, Saturday at 1, otherwise Friday at 9:30am.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 43. San Philip Real Estate Agency Inc (A-nar-46)

To: info@sanphiliprealtors.com  
Subject: AI and Bayonne brokers

Fact source: https://cms.nar.realtor/sites/default/files/2025-09/2025-realtors-technology-survey-report-09-18-2025.pdf (read 2026-10-20)

```
Tony,

46% of Realtors told NAR in its 2025 tech survey that AI hadn't noticeably changed their business. For a family firm like San Philip, I'd bet the gap is the paperwork behind each deal, which no chatbot touches. I'm curious how your Avenue C office runs that. Tony, could I have twenty minutes on AI, free, 8am on Friday, or 4 on Saturday? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 44. Riverfront Realty Corp (B-condo-docs)

To: info@riverfrontrealty.com  
Subject: Galaxy Towers closings

```
Carolyn,

You specialize in Galaxy Towers, so nearly every sale runs through the condo association. How long does the association paperwork take to come back, and who chases it? AI can track that waiting for you. I write these tools myself. Carolyn, would a free 20 minutes on Riverfront's setup work Saturday noon or Friday 5:30pm? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 45. Twill Realty LLC (C-pulse)

To: info@twillrealty.com  
Subject: Union City and AI

```
George,

Twill has worked the Paterson Plank Road corridor a long time, and I'm curious how a firm like yours sees AI. I'm running a study of Hudson brokerages. Is anyone at Twill using it yet? What Union City chore takes the most hours? Anything faded? Short answers are fine, and Twill gets the summary. Or George, a free AI call, 20 minutes, Friday around 9am, or Saturday around 2.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 46. Independence Search & Abstract Co. Inc. (B-search-turnaround)

To: independenceabst@aol.com  
Subject: Your 48 hour turnaround

```
Sanal,

Turning searches in 24 to 48 hours across all 21 counties is a hard promise to keep. Where does a search usually stall, at the county records or in the write up? AI can do a first pass so the searcher only checks it. Sanal, is 3:30 on Saturday, or 8:30am on Friday free for twenty minutes? No charge. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 47. Nicholas Real Estate Agency (C-pulse)

To: nick@nicholasrealestate.com  
Subject: 46 years in Clifton

```
Nick,

After 46 years in Clifton, your office has outlasted plenty of software. For a study at Seton Hall I'm asking Passaic County brokers about AI. Has Nicholas tried it yet? Which Clifton task chews up the most time? Ditched a tool before? Results go back to every office that replies. Or Nick, phone me for a free twenty minute AI chat Friday noon or Saturday 10:30. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 48. Petra Best Realty LLC (B-ops-staff-load)

To: ehernandez@petrabestrealty.com  
Subject: Two offices, one back office

```
Enrique,

I tried calling in August and missed you. Petra Best has two people on operations supporting 35 agents across Perth Amboy and Hopelawn. What fills most of their week? If it's chasing documents and updating files, AI can take a lot of that. Enrique, could we go over where it fits Saturday around 1:30, or Friday around 6pm? Twenty minutes, no charge. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 49. DBD Investment Bank (C-pulse)

To: iliya@dbdinvestmentbank.com  
Subject: AI at DBD

```
Iliya,

I called in September and couldn't reach you. DBD has two operations analysts on a 15 person team. For a study of boutique banks, I'd like to know: is DBD using AI on anything? What eats your analysts' hours? Anything piloted and shelved? Findings come back to you anonymized. Or Iliya, twenty minutes on where AI fits at DBD, free, Friday 9:30am or Saturday 11.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 50. Bertelsen Realty & Management Co. (C-pulse)

To: info@bertelsenrealty.com  
Subject: AI at Bertelsen

```
Nils,

Bertelsen has run sales and rentals in Englewood since 1961. I'm studying how Bergen firms use AI and want a view from one that's seen many cycles. Does anyone in your office use it? On the rental side, what takes the most hours? Tried anything that faded? You'll get the summary. Or Nils, twenty minutes on AI for Bertelsen, no fee, Friday at 9am or Saturday at 11:30.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 51. HQM Loans (High Quality Mortgage) (B-lo-intake)

To: jfornino@hqmloans.com  
Subject: Intake with a growing team

```
John,

HQM has added several loan officers since 2015. Does each one collect the 1003 and chase documents their own way, or is there one intake process? Intake repeats on every loan, which makes it the best first job for AI in a mortgage shop. John, would Saturday at 2, otherwise Friday at 8am work for a free twenty minutes? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 52. Southern United Title Agency LLC (A-alta-59)

To: info@southernunitedtitle.com  
Subject: Seller impersonation in Marlton

Fact source: https://alta.org/file/Seller-Impersonation-Fraud-Study-Report.pdf (read 2026-10-20)

```
Rene't,

ALTA found that 59% of firms reported a seller impersonation attempt in the prior calendar year, up from 28% in 2024. Your reviews say clients love Southern United's turnaround, and that gets harder to protect as attempts climb. How does your team confirm a seller is real today? AI can check that step. Is Friday at noon, otherwise Saturday at 3:30 good for twenty free minutes?

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 53. Q Home Sales (B-manual-ai-to-automated)

To: kayla.wiederman@qhomesales.com  
Subject: Follow ups across four offices

```
Kayla,

When I called in August, I heard you've used ChatGPT and Claude for a year and a half on photo cleanup and follow ups. With four offices from Pomona to Spring Valley, does each follow up with leads the same way? Making that automatic with AI is the next step I'd look at. Kayla, do you have a free 20 minutes Saturday at 10:30, otherwise Friday at 9am? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 54. Briante Realty Group, LLC (C-pulse)

To: abriante@brianterealtygroup.com  
Subject: AI in Carmel

```
Angela,

Calling in August, I caught you busy, so here's a note. I'm gathering answers from Putnam County brokers about AI. Have your agents started using it? With Connecticut deals in the mix, what part of a sale takes longest? Tried something and quit? A line each is enough; I'll email back what everyone said. Or Angela, free for a 20 minute AI call Friday 5:30pm or Saturday 1? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 55. David Realty Group (B-speed-to-lead)

To: dbarbosa@davidrealtygroup.com  
Subject: Leads from Real Geeks

```
David,

I called in August and caught you on a busy day. Your site runs on Real Geeks, and you have 31 agents in Westfield. When a lead comes in through it, how long until an agent calls back, and does anyone check? Speed to lead is where AI helps a brokerage first. David, I'd show you 12:30 on Saturday, or 9:30am on Friday, twenty minutes, no charge. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 56. Aliano Real Estate (B-speed-to-lead)

To: naliano1@yahoo.com  
Subject: Miller Place night leads

```
Nicholas,

With 33 agents in Miller Place, a lot of leads land at once. When one comes in at night or on a weekend, who calls it back, and how fast? Speed to lead is usually the first place AI earns its keep at a brokerage. Nicholas, could we do twenty minutes on Aliano Friday 8:30am or Saturday 2:30? There's no fee. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 57. Leesa Byrnes Realty (B-second-office)

To: lbyrnes@leesabrealty.com  
Subject: The Hauppauge branch

```
Leesa,

When I called in August your office gave me this address, since you were out in the field. When did the Hauppauge branch open, and does it share a back office with Sayville? A second location is usually when the paperwork splits in two, and AI can hold it together. Leesa, I'd like twenty minutes with you, free, Saturday at 4, otherwise Friday at noon. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 58. Kerrigan Country Realty (C-pulse)

To: dee@kerriganrealty.com  
Subject: AI in Westhampton Beach

```
Dee,

I left a voicemail in August. I'm studying how East End brokerages use AI, and with JoAnne on staff you'd have a good view of where the hours go. Is anyone at Kerrigan using AI yet? What eats your Westhampton week? Tried anything that didn't last? The summary comes back to you. Or Dee, a free 20 minute AI call, Friday around 6pm, or Saturday around 11:30.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 59. Century 21 Semiao & Associates - Kearny (A-nar-rci-12)

To: oscar.alban@century21.com  
Subject: Late closings in Kearny

Fact source: https://www.nar.realtor/sites/default/files/2026-08/2026-07-realtors-confidence-index-08-11-2026.pdf (read 2026-10-20)

```
Oscar,

Delayed settlements hit 12% of contracts in the three months NAR covered in its July index. Appraisals explain only a sliver of those. At the Kearny office, what tends to hold a closing up? AI can watch every file and warn you before one goes late. Oscar, I'd walk you through it in twenty minutes, free. Saturday at 3, or Friday at 8am? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 60. Golden Mortgage Corporation (A-mba-10936)

To: tark@goldmortgage.com  
Subject: The $10,936 loan

Fact source: https://www.mba.org/news-and-research/newsroom/news/2026/08/18/imbs-production-profits-increase-in-second-quarter-of-2026 (read 2026-10-09)

```
Ted,

I called Golden in July and no one picked up. MBA's latest numbers put the cost to make one loan at $10,936, and lenders kept $973 of profit on it. Much of that cost is staff time on intake and chasing documents. For a broker that competes on speed, intake is where I'd use AI. Ted, a free 20 minutes Friday at 9am, otherwise Saturday at noon? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 61. AMS Mortgage Services Inc. (A-hmda-265)

To: mmorgado@amsmtg.com  
Subject: Withdrawn applications in NJ

Fact source: https://ffiec.cfpb.gov/data-browser/ (read 2026-10-08)

```
Manny,

I tried AMS in July and couldn't reach you. Federal HMDA data shows 26.5% of 2025 New Jersey purchase and refi applications ended up withdrawn or closed incomplete. With 51 loan officers in Newark, files dying at intake add up fast. How does AMS chase missing documents now? Manny, AI fits right there. Free, twenty minutes, Saturday at 1:30, or maybe Friday at 5:30pm? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 62. SPiRALNY (C-pulse)

To: info@spiralny.com  
Subject: AI at SPiRALNY

```
Marcel,

SPiRALNY trains its own agents and pitches technology, so your view matters. I'm studying how Staten Island brokerages use AI. What are your agents using it for today? Does FARE Act paperwork take the biggest share of hours? What got dropped? I'll send you the results. Or Marcel, I'll give SPiRALNY twenty minutes on AI at no cost, Friday at 8am, or maybe Saturday at 2.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 63. Investment Title (B-merger-systems)

To: info@investmenttitle.com  
Subject: After the Noble merger

```
Brian,

I called Investment Title in July and didn't reach anyone. You've said publicly that you want to keep merging with small and mid-size agencies. After Noble came in, did both sides end up on one production system? Probably not yet. AI can bridge that gap. Brian, could I hear how it went, free, twenty minutes, Saturday 11 or Friday 9:30am? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 64. Keller Williams Park Views (Secaucus MC) (B-compliance-review)

To: keith.duffy@kw.com  
Subject: Compliance at Park Views

```
Keith,

In August, Rosele said she'd pass my info along, so I'm following up by email. Park Views has a full time compliance coordinator, which tells me file review is real work there. How many files a week go through compliance by hand? AI can take a first pass at that review. Keith, is Friday at noon, or maybe Saturday at 4 free for twenty minutes? No cost. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 65. RE/MAX 1st Advantage - Dekanski Home Selling Team (A-nar-rci-12)

To: robert@dekanski.com  
Subject: Delays on a big team

Fact source: https://www.nar.realtor/sites/default/files/2026-08/2026-07-realtors-confidence-index-08-11-2026.pdf (read 2026-10-20)

```
Robert,

In NAR's July numbers, about one contract in eight, 12%, had its settlement delayed in the prior three months. At your team's volume across Hudson County, that's a lot of late files each quarter. Where does a Dekanski deal usually get stuck? AI can catch a stalled one early. Robert, Saturday at 1, or maybe Friday at 6pm, twenty minutes, free? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```

### 66. Great Realty (C-pulse)

To: info@greatrealty1.com  
Subject: AI at Great Realty

```
Fernando,

Great Realty handles sales and rentals in two languages, which is a lot of paperwork for one office. I'm studying how North Bergen brokerages use AI. Is anyone at Great Realty using it? Which job takes the most hours, rentals or loan modifications? Dropped a tool before? You'll get the summary. Or Fernando, call me for twenty minutes on AI, free, Friday 9am or Saturday 3:30.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 67. Platinum Abstract Company LLC (B-closing-status)

To: admin@platinumtitlenj.com  
Subject: Closing updates at Platinum

```
Marnie,

In July I left a message for you with your front desk. Your page says it plainly. Small, but you do it all. On a busy week, who keeps every buyer and agent updated on where each closing stands, and how many calls does that take? AI can do that status chasing without adding a person. Marnie, could you do twenty free minutes Saturday 2:30 or Friday 8:30am? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 68. Tarvin Realtors (C-pulse)

To: contact@tarvinrealtors.com  
Subject: AI in Ridgewood

```
Roy,

In July I was told email was the best way to reach you. For a Seton Hall research project, I'm asking Bergen brokers how AI shows up in their week. Has Tarvin started with it? With Ridgewood volume, which task takes the most hours? Any tool abandoned? I'll share the results. Or Roy, twenty minutes about AI at Tarvin, no charge, Friday at 5:30pm, otherwise Saturday at 12:30.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 69. Christina Gibbons Group (C-pulse)

To: christina@christinagibbonsgroup.com  
Subject: AI on a $240M team

```
Christina,

In July your office told me to email. A $240 million team has a lot running behind the agents. I'm studying how NJ teams use AI. Which tools does your team touch now? What part of that volume eats the hours? Anything parked? Respondents get the write up. Or Christina, a twenty minute call on AI for the team, free, Saturday 10:30 or Friday 9am.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 70. Lattimer Realty (C-pulse)

To: jeffreyslattimer@aol.com  
Subject: AI in Caldwell

```
Jeffrey,

Lattimer has been independent in Essex County since 1983. I'm doing a short study on how local brokerages use AI, and older firms are the ones I hear from least. Do you or your agents use it? What Caldwell job takes the most time? Tried something that didn't last? I'll send the results. Or Jeffrey, a free 20 minute AI call, Friday at 8am or Saturday at 1:30.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 71. R2M Realty, Inc. (Ready to Move) (B-multistate-forms)

To: info@ready2mov.com  
Subject: Four state licenses

```
Kenyatta,

In July your office said they'd pass my message to you. You're licensed in four states, and NJ now requires a written buyer agreement on every deal. How does your team keep each state's forms straight between Nyack and Pearl River? AI is good at that kind of checking. Kenyatta, could we take twenty minutes Saturday around 3, or Friday around noon? Free.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 72. Richmond Property Management (B-after-hours-leasing)

To: matthew@richmondpm.com  
Subject: Calls after six

```
Matthew,

I called Richmond in July and the voicemail box was full, which made me wonder about leasing calls too. When a prospect calls about a unit after six, who picks up? For a family run Staten Island manager, an AI that answers and books showings frees up a lot of evenings. Matthew, could I show you one in twenty free minutes, Friday at 9:30am or Saturday at 4? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 73. Driftwood Real Estate Group (C-pulse)

To: susanmontanti@gmail.com  
Subject: AI in Keyport

```
Susan,

Driftwood has Nina running the office for agents across nine shore towns. I'm studying how Monmouth County brokerages use AI. Has Driftwood tried it on anything? Which Keyport chore does Nina spend the most time on? What tool didn't survive a month? Each office that replies gets a copy. Or Susan, call me for a free AI chat, 20 minutes, Saturday at 11 or Friday at 6pm. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 74. Empire Valuation Consultants, LLC (B-esop-data-requests)

To: cpayne@empireval.com  
Subject: The ESOP calendar

```
Chris,

I left you a voicemail in September. ESOP valuations come due on the same calendar every year. When requests go out to each company, does someone build every data request and chase every missing file by hand? That repeat work is where AI fits first for a valuation firm. Chris, could Empire spare twenty minutes Friday 8:30am or Saturday noon? It's free.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 75. VSS Capital Partners (C-pulse)

To: jacobsj@vss.com  
Subject: Compliance and AI

```
Jackie,

In September I was told email works. You carry compliance and operations at VSS. I'm studying how New York funds use AI and what keeps compliance teams wary. Is anyone at VSS using it? Which task eats the most hours? Anything dropped? You'll get the results. Or Jackie, a no cost twenty minutes on AI and compliance, Saturday at 2 or Friday at 9am.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 76. Davis Realtors (Davis Realty Group) (C-pulse)

To: info@davisrealtors.net  
Subject: Following up for Johnathan

```
Stuart,

When we spoke in July you pointed me to Johnathan Benawit. I'm studying how NJ brokerages use AI, and Davis, with offices in both East Brunswick and Asbury Park, belongs in it. Using it yet? What eats the most time? Dropped a tool? Pass this to Johnathan if he's better placed. Repliers get the summary. Or Stuart, a free twenty minute AI call, Friday noon or Saturday 1. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 77. LeConte Realty Corporation (C-pulse)

To: sales@leconterealty.com  
Subject: AI in Hasbrouck Heights

```
Susan,

My August call to LeConte missed you. For a study of small Bergen brokerages and AI: have your 13 agents picked it up for listing copy or anything else? Which office chore eats your week? Did a tool ever disappoint you enough to quit it? Findings come back to you. Or Susan, a no cost call about AI at LeConte, twenty minutes, Saturday at 12:30 or Friday at 5:30pm.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=C

Kenneth Lionel
Auctus Systems & Ops
```

### 78. RVN Management LLC (B-work-orders)

To: info@rvnmanagement.com  
Subject: New units from RVN

```
Richard,

I called RVN in July and the line just rang. With RVN Enterprises building and RVN Management taking over the finished units, your door count keeps growing. How do work orders get from tenants to vendors today? That intake is where AI saves a property manager the most hours. Richard, I'd walk you through it at no charge, twenty minutes, 8am on Friday, or 2:30 on Saturday. Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=B

Kenneth Lionel
Auctus Systems & Ops
```

### 79. Quintessential Mortgage Group LLC (A-hmda-265)

To: aramos@qmgllc.com  
Subject: Clifton loan applications

Fact source: https://ffiec.cfpb.gov/data-browser/ (read 2026-10-08)

```
Ashley,

Your branch got my voicemail in July. HMDA data for 2025 shows 26.5% of New Jersey purchase and refinance applications ended withdrawn or closed as incomplete. With six loan officers in Clifton, some of that is files stalled on paperwork. How does Quintessential chase missing documents today? Ashley, twenty minutes on AI for that, Saturday at 4 or Friday at 9:30am, free? Thanks.

https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=email&utm_campaign=w43-followup&utm_content=A

Kenneth Lionel
Auctus Systems & Ops
```
