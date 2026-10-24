# Call Sheet — SATURDAY 2026-10-24

_Built by lambo on 2026-10-23 (evening) for Saturday 10-24 dials. This replaces the "Daily board regen + W43 call sheet" dispatch, which died on a cp1252 encode error before it wrote anything. board.md was already regenerated tonight (1,410 deals) and was not touched again. 30 dials, ranked. Nothing here sends anything. Kenneth dials by hand._

---

## Read this first

- **No Friday dials are logged.** log.csv has no `call` rows dated 10-23, so all 11 A-tier rows from `warm-250/2026-10-23-fri-am.md` roll into Saturday. If you did reach any of them Friday, cross them off and log the call before you start.
- **How every call closes.** Name two specific slots: **"next Friday 10/30 at 12:00, or Saturday 10/31 at 11:00?"** Saturday 10/31 is open 10:30-16:30, so any Saturday time in that window is safe. Friday 10/30 at 12:00 is the only Friday time confirmed so far. Check the Calendly page before you offer any other Friday time. **Never say "today."** The minimum-notice setting hides same-day slots, so they can't book a 10-24 time from the link. Link: https://calendly.com/kenneth-lionel73/free-20-minute-call
- **The 10-20 emails offered *this* Saturday.** Those Saturday times are today now. If someone says "Saturday at 11 works," answer: "That one's gone. Can we do Saturday the 31st at 11?"
- **E&V caveat.** The Engel & Volkers email went out with the old `strategy-call` link. If Lisa says she tried to book, give her the new link.
- **Lette, Del Forno and MIG never got their email.** The send failed on 10-20 (`email-send-failed`). Don't say "I emailed you." Call them phone-first.
- **Phones.** Every row is labeled. `dyno-verified` means a direct line that dyno checked. `published main` means a firm line from deals.json or the bosch sidecar that dyno has not checked. `unverified` means dyno has not cleared it. No number on this sheet was made up. Each one comes from deals.json or `dial-sheet-2026-10-19.csv`.
- **Saturday reality.** Brokerages and property managers usually staff Saturdays. PE funds, title agencies, PR agencies and contractors usually don't. Those rows are marked **(weekday office)**. Give each one dial. If nobody answers, don't leave a number. Move it to Fri 10/30.
- **Gatekeepers.** Don't leave your number: 0 of 29 gatekeeper calls got through, and 17 of the 29 left a number. Ask "When is [name] usually in?" and log the time.
- **Unsent email overlap.** Davis, HomeQuest, Q Home, VSS and Dekanski each have an unsent follow-up in `cruise/2026-10-20-w43-followup/outbox.json`. If you connect, log the call the same day so that email gets pulled before the next run.
- **Qualify on every connect (0-6, `bin/auctus/qualify.py`).** Ask three things: (1) what the business is and who runs it, (2) roughly how many people, (3) one workflow they repeat every week, and how often. A score under 3 is a polite no.
- **Off the sheet.** EFK Group and Brown Harris Stevens are closed-lost and marked red. The ten stale PE/industrial rows from the 10-22 "decide, don't dial" tier are also off. Those still need a close decision, not another dial.
- Calendly MCP returned 401 tonight, so I couldn't check whether anything is booked on 10-24 or 10-31. Look at your Calendly before 10:00.

---

## FIRST 5 AT 10:00

1. **Stevens Property Management**: Bruce Stevens, 845-520-9577. The office said he's in after 10.
2. **HomeQuest Realty Group**: Rachele Jeanlouis, 908-392-4644
3. **Q Home Sales**: Kayla Wiederman, 845-709-0818
4. **Lette Management Group**: Nicolette Viscusi, 518-952-0991 (alt 518-362-7883)
5. **Davis Realtors**: ask for Johnathan Benawit, 732-254-6700

---

## A. WARM: prior two-way exchange, rolled from Friday (1-11)

### 1. Stevens Property Management (New Paltz, NY): 845-520-9577 (unverified), Bruce Stevens
- On record: 7/15, Jeremy said Bruce is in the office after 10am. Founder/CEO since 2003. Hudson Valley SFR and multifamily, tenant placement.
- **Opener:** "Jeremy told me back in July you're usually in after ten, so I waited. You do a lot of tenant placement. Which part of leasing eats the most phone time?"
- **Qualify:** Budget and Timeline are open. Authority is fine (founder). Signal is name-only, so get the weekly workflow on the record.

### 2. HomeQuest Realty Group (West Orange, NJ): 908-392-4644 (published main; listed as her direct on the firm roster, not dyno-checked), Rachele Jeanlouis
- On record: 8/19, she uses ChatGPT, Claude and Lovable by hand with no automation, says it saves 30+ hrs/week across property research, accounting and bookkeeping, and wants to try Perplexity.
- **Opener:** "You told me in August you run ChatGPT and Claude by hand for research and bookkeeping. That's exactly what I wire together so it runs on its own. Which one do you repeat most?"
- **Qualify:** Budget and Timeline. Also confirm whether Todd Seward is part of the firm (he's tied to it through NCJAR only, so that's single-source).

### 3. Q Home Sales (Pomona, NY): 845-709-0818 (unverified), Kayla Wiederman
- On record: 8/28, "call back later, busy." She has used ChatGPT/Claude for about 1.5 years for photo cleanup and follow-up. Four Rockland offices plus Cortlandt Manor.
- **Opener:** "You said to call back when you weren't slammed. You're already using Claude for follow-up. I'd look at whether that can run without you touching it."
- **Qualify:** Budget and Timeline. The principal broker isn't settled (Hedva Dahan per NY DOS). Ask who signs.

### 4. Lette Management Group (Rotterdam, NY): 518-952-0991, alt 518-362-7883 (unverified). PHONE-FIRST: the email failed, Nicolette Viscusi
- On record: 7/14 and 8/19, she was in a meeting both times and said "send email or call back." Leasing-first PM: ads, lead evaluation, showings, screening.
- **Opener:** "You asked me to call back in August. Sorry it's taken this long. You run leasing in house end to end. What happens when someone asks about a unit at 10pm?" (This is the after-hours angle from the email that never landed. Don't say you emailed.)
- **Qualify:** Budget and Timeline. Confirm how many doors and how many leasing inquiries come in per week.

### 5. Davis Realtors (East Brunswick, NJ): 732-254-6700 (unverified office line). **Ask for Johnathan Benawit.**
- On record: 7/15, Kenneth was pointed to Johnathan Benawit. Kenneth's note says Stuart did the pointing. The mined tape says it was a gatekeeper.
- **Opener:** "Back in July I was told Johnathan's the person to talk to about how the office runs. Is he in?" Don't pitch Stuart again.
- **Qualify:** Find out what Johnathan actually owns. Budget and Timeline are open. Signal is name-only (cold band, 36).

### 6. RE/MAX 1st Advantage, Dekanski Home Selling Team (Hoboken, NJ): 800-691-0485 (unverified, toll-free, so expect a front desk), Robert Dekanski
- On record: 7/8 note, "send email to robertdekanski@remax.com." High-volume team covering Hudson County (Guttenberg, Harrison, Kearny, Secaucus, Weehawken).
- **Opener:** Ask for Robert by name. Then: "Your team covers half of Hudson County. With buyer-rep agreements on every deal, who's chasing the paperwork?"
- **Qualify:** Budget. Is the team its own P&L or under the franchise? Cold band (38). Tier A rests only on a "send email" note.

### 7. Thompson & Bender (Briarcliff Manor, NY): (914) 762-1900 (unverified), Geoff Thompson **(weekday office)**
- On record: on 9/1 Kenneth spoke with **Debbie**, not Geoff (tape note: "[email], takes weeks"). The firm is in the first cohort of the Business Council of Westchester's AI Intensive 2026. **Correction to the Friday sheet:** its line "we talked on September 1st" to Geoff isn't supported. You talked to Debbie.
- **Opener:** "I spoke with Debbie on September 1st. You're in the Westchester AI Intensive, so you've already picked the workflows. I'll look at one of them with you for 20 minutes."
- **Qualify:** Budget and Timeline. Three principals, so ask which one decides.

### 8. Tompkins Excavating (Putnam Valley, NY): (845) 528-8513 (unverified), Stacey Tompkins **(weekday office)**
- On record: 8/28 note, "jessica@... send email." Also in the Westchester AI Intensive. Kevin Tompkins (GM and chief estimator) owns estimating.
- **Opener:** "You're in the Westchester AI Intensive. For an excavation shop, estimating and bid takeoff is where I'd start." If Stacey points to Kevin, ask for him.
- **Qualify:** Budget and Timeline. Bids per month.

### 9. Homestead Title Agency (Woodbury, NJ): 856-848-3330 (unverified), Sean O'Donnell **(weekday office)**
- On record: 7/8 note, "send email to sean@homesteadtitleagency.com." Closings run 7am-7pm across 7 South Jersey counties.
- **Opener:** "Seven counties and closings from 7 to 7. That's a lot of 'where's my file' calls. Who handles them today?"
- **Qualify:** Budget and Timeline. Closings per month.

### 10. VSS Capital Partners (NYC): 212.935.4990 (unverified), Jackie Jacobs, Chief Compliance & Operations Officer **(weekday office)**
- On record: 9/18, "call back tomorrow or send an email." She covers compliance, ops and HR across 8 funds and 41 people. The firm has a CTO (Randy Lehman).
- **Opener:** "You told me in September to call back. You're carrying compliance, ops and HR across eight funds. Where does the paperwork pile up?" Lead with ops, not AI.
- **Qualify:** Budget. Probe early whether the CTO owns any outside build.

### 11. InTandem Capital Partners (NYC): (646) 930-1530 (unverified), Chris Latino, CFO and CCO **(weekday office)**
- On record: 9/8 note, "send an email." He covers fund accounting and compliance with a Controller and an Assistant Controller under him.
- **Opener:** "You're running fund accounting and the compliance function with two people under you. Which monthly close step takes the longest?"
- **Qualify:** Budget and Timeline. Warm-ish only: tier A rests on a "send email" note.

---

## B. EMAIL FOLLOW-UPS: cite the 10-20 email angle (12-20)

### 12. Hauss & Dwell Real Estate (Hoboken, NJ): 201-877-5815 (**dyno-verified**), Julio Gallardo
- Email 10-20 (`C-pulse`): his agent job post says AI lead generation. The email asked which tools they run and what eats agents' hours.
- **Opener:** "I emailed Tuesday about your job post. You're one of the few Hoboken brokers who says AI lead gen out loud. What does that actually look like day to day?"
- **Qualify:** Budget and Timeline. Agent headcount.

### 13. EXIT Realty Urban Living (Jersey City, NJ): 201-954-0292 (**dyno-verified**, owner cell), Sunil Chillar
- Email 10-20 (`C-pulse`): two recruiting funnels mean a growing back office. The email asked which admin task costs the most hours.
- **Opener:** "I wrote Tuesday about your two recruiting funnels. Every agent you add lands on the back office. Which admin task grows fastest when you onboard?"
- **Qualify:** Budget and Timeline. Agents added per quarter.

### 14. Mid-Realty Inc (Kearny, NJ): 201-991-5719 (**dyno-verified**), Jarlynn Hyde
- Email 10-20 (`A-nar-46`): 46% of Realtors said AI had a neutral or no noticeable impact (NAR 2025 tech survey). 50 agents. The email guessed onboarding new hires eats her week.
- **Opener:** "I emailed you that NAR stat, 46% saying AI did nothing for them. My guess was onboarding is what eats your week at 50 agents. Was I right?"
- **Qualify:** Budget and Timeline. Hires per month.

### 15. Costanza Realtors (Bayonne, NJ): 201-339-1300 (published main, unverified), Ben Costanza
- Email 10-20 (`B-lease-up`): when B22 and Prospect Crossing start leasing, will the same team take every showing request and application?
- **Opener:** "I wrote Tuesday about B22 and Prospect Crossing. When lease-up starts, who takes the showing requests, the same people already running your buildings?"
- **Qualify:** Budget and Timeline (when leasing opens). Susan Costanza is VP/Broker, so ask who decides.

### 16. Engel & Volkers Hoboken / Jersey City: (201) 792-8300 (published main from the bosch sidecar, not dyno-verified), Lisa Troyano-Ascolese
- Email 10-20 (`B-second-office`): will the new Jersey City office's closing files run through Hoboken's back office or stay separate? Note from 10/19: the gatekeeper already knew he was a salesperson.
- **Opener:** Ask for Lisa by name. "I emailed Lisa Tuesday about the Jersey City office, whether closing files run through Hoboken or stay separate. Is she in today?" If the gatekeeper blocks, ask when she's usually in. Don't leave a number.
- **Qualify:** Budget only. Authority, Need and Timeline are already checked.

### 17. DeFino Realtors (Wyckoff, NJ): 201-693-0103 (unverified; main line 201-891-2022), Adam DeFino
- Email 10-20 (`C-pulse`): in August Kenneth heard DeFino isn't using AI yet but wants to. 1.9% listing commission.
- **Opener:** "In August you said you're not on AI yet but want to be. At 1.9% commission, every hour matters. What eats the most of them?"
- **Qualify:** Budget and Timeline. 16 agents.

### 18. Hudson Digs Realty (West New York, NJ): **201-749-2056** (dyno-verified 2026-10-03; deals.json's 703-217-1659 is a known data fault, so don't dial it), Michael Dibi
- Email 10-20 (`B-crm-double-entry`): their posting asks for CRM/MLS skills and they run Lofty. The email asked how much of each listing gets typed twice.
- **Opener:** "I emailed about Lofty and the MLS. How much of a new listing still gets typed in twice?"
- **Qualify:** Budget. Listings per month.

### 19. Joseph A. Del Forno, Inc. (Jersey City, NJ): 201-432-7000 (unverified). PHONE-FIRST: the email failed, Paul Del Forno
- From notes: the management arm has worked Jersey City since 1962. The JC March 3 landlord registration includes an insurance attestation (Tyler portal). The ordinance sets a $100/unit/day minimum penalty.
- **Opener:** "You've managed in Jersey City since '62, so you know the March registration. Does your staff still key every building into the city portal by hand?" Don't say you emailed.
- **Qualify:** Budget and Timeline. Number of managed buildings.

### 20. MIG Real Estate (Newark, NJ): 973-771-5170 (unverified). PHONE-FIRST: the email failed, Anthony Marin (the DM name is single-source, so confirm it on the call)
- From notes: Newark requires every rental unit to be registered, and no rent increase is approved for a non-compliant landlord. MIG bills itself as "technology-forward" Ironbound multifamily.
- **Opener:** "Newark now wants every rental unit registered before any increase goes through. You call yourselves technology-forward. Is registration handled by software or by people?"
- **Qualify:** Confirm Anthony is the owner. Budget and Timeline. Unit count.

---

## C. OVERDUE next_touch (21-25)

### 21. Ed Ryan Real Estate Group (West Islip, NY): 631-647-4100 (unverified), entry is Paige Ryan. **32 days overdue (9/22).**
- The highest score on the sheet: 89 hot (fit 44 / intent 45). Paige was elected LIBOR 2027 Secretary/Treasurer, announced 6/24. The firm has no website. Her title at the firm is unconfirmed, and the broker of record may be Ed Ryan.
- **Opener:** "Congratulations on the LIBOR board seat. I work with Long Island brokerages your size on the back office. Who there decides how the office runs?"
- **Qualify:** Find the signer first. Then Budget and Timeline.

### 22. TKR Property Services (Brooklyn, NY): (718) 788-7900 (unverified; 2nd line 718-788-7880), Howard Mandel. next_touch was 10/23.
- One touch so far: an email to howard@tkrmgmt.com on 10/19. HPD lists TKR as managing agent on 90 buildings, and 16 of those registrations expired more than a year ago. Under MDL s.325, an unregistered building can't recover rent in a nonpayment case until it re-registers.
- **Opener:** "I emailed you last Monday. HPD shows 16 of your 90 registrations lapsed over a year. Under 325 those buildings can't collect in housing court until they re-register. Who tracks renewals?"
- **Qualify:** Budget and Timeline. A search snippet names Marc Kurs as President, so confirm Howard is the decision-maker.

### 23. Carollo Management (Glendale, NY): 718-366-6636 (unverified), Anthony Carollo. **8 days overdue (10/16).**
- From notes: ex-NYPD founder, family firm, two offices (Glendale and Whitestone), residential PM across Queens, Brooklyn, Bronx, Nassau and Suffolk since 2003. Signal is name-only. Deals.json holds **no** HPD lapse data for Carollo, so don't claim any lapses.
- **Opener:** "Two offices covering five counties since 2003. That's a lot of tenant calls landing on a family team. Who picks up after hours?"
- **Qualify:** Budget and Timeline. Number of doors. Cold band (36).

### 24. Librett Real Estate Group (New Rochelle, NY): 914-636-6100 (published main), Steve Librett. **46 days overdue (9/8).**
- From notes: the NYS Lead Rental Registry final regs were published 4/8/26 and cover pre-1980 rentals with 2+ units in ZIP 10801, which is Librett's HQ ZIP and the core of a 3,000-unit book. Re-certification every 3 years.
- **Opener:** "The lead rental registry covers 10801, which is your core book. Across 3,000 units, who's running the certificates and re-certs?"
- **Qualify:** Budget and Timeline. The signal window was flagged as decaying on 9/8, but the DM is solid (confirmed by 3 sources).

### 25. KeyVest LLC (NJ): 732-597-1840 (his own agent line per keyvestre.com, not dyno-verified; firm main 877-662-7540), Thomas Santoro Jr. **46 days overdue (9/8).**
- From notes: Long Branch, a published KeyVest service town, adopted Ord. O-16-26 on 7/22. It rewrites the CO process for 1-4 family dwellings and bars rentals shorter than 60 days.
- **Opener:** "Long Branch's July ordinance changed the CO process and banned short-term rentals under 60 days. How many of your doors does that touch?"
- **Qualify:** Budget and Timeline. Offices are in Burlington, Brielle and Palmyra.

---

## D. OWNER-DIRECT, dyno-verified (from dial-sheet-2026-10-19.csv) (26-30)

I chose these over the dial sheet's never-touched rows. Those carry name-only signals (qual 34-38), so they leave nothing real to open on. Each row below has a dyno-verified direct line and a dated or specific signal. No call outcome is on record for any of them.

### 26. Harper Management (East Orange, NJ): 973-674-5700 (**dyno-verified**; the main line reaches Bob), Bob Harper
- From notes: East Orange Ch. 218 caps increases at 5% and allows none without a current rent roll on file (annual Sept 1 filing). He also has buildings in Paterson, another rent-control town.
- **Opener:** "East Orange won't approve an increase without the September rent roll on file, and you're in Paterson too. Who puts those filings together?"
- **Qualify:** Budget and Timeline. About 4 named buildings, so confirm the size before pitching.

### 27. D'Amario Management (Paterson, NJ): 973-345-7117 (**dyno-verified**), Gina D'Amario-Aubin
- From notes: long-running family PM at 200 E 25th St. Paterson has an active rent-leveling ordinance with a registration and leveling board.
- **Opener:** "Paterson's rent-leveling board means registration paperwork on every building. Is that you doing it, or someone on staff?"
- **Qualify:** Budget and Timeline. Number of doors.

### 28. JCity Realty (Jersey City, NJ): 201-714-7777 (**dyno-verified**; alt 201-241-3676), Natalie Miniard (co-owner Eyal Shuster is also a DM)
- From notes: a live careers page recruiting agents, plus a dedicated developers vertical, as a downtown JC full-service shop.
- **Opener:** "You're recruiting agents and running a developers vertical out of one downtown office. Which side of that creates more admin?"
- **Qualify:** Budget. Ask whether Natalie or Eyal decides.

### 29. Rosa Agency (Neno-Rosa) (Kearny, NJ): 201-997-7860 (**dyno-verified**), Augie Neno
- From notes: a 45-year office doing residential, commercial, multifamily, short sale and foreclosure, and actively recruiting (careers page plus Dec 2025 listings).
- **Opener:** "Five deal types under one roof and you're still hiring. Is the paperwork the same for all of them, or does each one have its own process?"
- **Qualify:** Budget. Agent count and deals per month.

### 30. Salmon Real Estate (Staten Island, NY): 917-417-9450 (**dyno-verified** direct; office 718-273-1200), Christine DeHart
- From notes: the NYC FARE Act took effect 6/11/25. She ran a 52-unit rent-stabilized building herself, so she knows landlord ops.
- **Opener:** "You've run a 52-unit stabilized building, so you know landlord paperwork. Since the FARE Act, who handles the fee disclosures on your rentals?"
- **Qualify:** Budget. Rental volume per month.

---

## After the block

- Log every dial in `log.csv` the same day, event `call`. A connect also needs the matching unsent cruise email pulled.
- A booked call moves the deal to `meeting` in deals.json, with next_touch set to the booked date. Then run `python bin/lambo-board.py` (set PYTHONIOENCODING=utf-8).
- Any "stop calling" or "remove me" goes straight to dyno's suppression list, not just a note.
