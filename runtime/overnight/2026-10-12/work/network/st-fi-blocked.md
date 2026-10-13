# st-fi surfaces tried, 2026-10-12 overnight (FI S&T sourcing)

Accepted: 4 (Ziegler, Carty Harding & Hearn, SAMCO, Davenport). Everything below was tried and blocked. One line each.

## No email on bios / roster only
- Bancroft Capital (bancroft4vets.com/team-member/*): bios print title + text, no email (mailto 0, cfemail 0).
- Mesirow (mesirow.com/bio/*, institutional-sales-and-trading): bios have no email or vCard.
- Loop Capital (loopcapital.com/people/*): bios print title only; the only email is information@loopcapital.com.
- HJ Sims (hjsims.com/team/*): Cloudflare blocks curl; via WebFetch the bio has phone numbers only (Labon McCoy, EVP Head of Trading). The only cf-email is the generic "EMAIL US" link.
- Roosevelt & Cross (roosevelt-cross.com/about/departments/): name/title roster with no bios and no emails; only contact@roosevelt-cross.com.
- Crews & Associates (crewsfs.com/fixed-income-sales-and-trading): no team page or emails.
- Wall Street Access (wsaccess.com/team/*): bios exist but the mailto is empty.
- InspereX (insperex.com/Our_Team/Fixed_Income.aspx): long bios, no emails.
- NatAlliance Securities (natalliance.com/our-team/): no emails.
- Penserra (penserra.com/values/leadership/): leadership only, no bios or emails.
- Cabrera Capital (cabreracapital.com/about-us/leadership): no emails.
- Rockfleet Financial (leadership.html): management only, and it's municipal advisory/WM, not S&T; no emails.
- Siebert Williams Shank (siebertwilliams.com/leadership-team): Wix page, no individual emails.
- Tigress Financial Partners (tigressfp.com/cgi-bin/careers/team.pl): careers page only, careers@ address.
- Cohen & Company / JVB (cohenandcompany.com): curl gets 403; via WebFetch it's a management-team anchor list with no bios or emails.
- Northland Securities (northlandsecurities.com/fixed-income/meet-the-team): the roster is JS-rendered and no names are in the HTML.
- SouthState Securities, formerly Duncan-Williams (duncanwilliams.com has an expired cert and redirects to southstatesecurities.com): bond S&T page has no team or emails.
- Moors & Cabot (moorscabot.com/directory, /profile/bcurrie): Brad Currie has a published email, but the "title" is a department label ("Fixed Income Sales, Trading & Underwriting") and the profile has no bio sentence. Fails gate 4.

## Wrong seat (not S&T)
- Boenning (boenninginc.com/our_people/*): bios do print emails, but the domain is now wealth management (financial advisors). No institutional FI desk found.
- Bernardi Securities (our-team): retail muni "investment specialists", not an institutional desk.
- ACBB, Atlantic Community Bankers Bank (acbb.com/.../our-team/): bank executives, no S&T seat.
- Commerce Street (commercestreetholdings.com/our-team): bank M&A/IB team, not S&T. Not opened further.
- SAMCO other bios checked (Jacob Thompson = FIG IB; DeJuan Green = public finance): not S&T. SAMCO yielded one accept (Phillip Price).

## Blocked / dead site
- Performance Trust (performancetrust.com): Cloudflare "Just a moment" challenge.
- D.A. Davidson (dadavidson.com): Cloudflare challenge.
- Hilltop Securities (hilltopsecurities.com): Incapsula bot wall.
- Samuel A. Ramirez & Co. (ramirezco.com): CloudFront 403.
- Stern Brothers (sternbrothers.com): /our-team/ is a 404 and /sales-trading/ returns 403.
- Janney (janney.com/capital-markets/fixed-income): 75-byte block response.
- First Kentucky Securities: Access Denied.
- Amherst Pierpont (apsec.com): no people links. Firm is now Santander, which is in the dedupe list.
- Parked or for sale: stormharbour.com, firstempire.com (both JS "/lander" parks), kpinvest.com, toussaintcapital.com, mrbeal.com (casino spam), tribalcapitalmarkets.com (Squarespace expired), ifssecurities.com (spam).
- No response or DNS fail: greatpacificsecurities.com (greatpac.com is live but has no team page), mfrsecurities.com, bonwickcapital.com / bonwick.com (UK redirect stub), rooseveltcross.com, ricefinancial.com, coastalsecurities.com, glenrauch.com, dinosaursecurities.com, hsemuni.com, kirlinsecurities.com, fbbsinc.com, shayfinancial.com, stoeverglass.com, gkbaum.com, rossinclaire.com, wellsnelson.com, raffertycapital.com, htdllc.com, chapdelaine.com, powellcapitalmarkets.com, hapoalimsecurities.com, jacksonsecurities.com, backstrommccarley.com.
- SPA with no server-rendered content: maximgrp.com.
- Isaak Bond (isaakbond.com/our-team/): 404.
- Wiley Bros.-Aintree (wileybros.com/our-team): 404.
- ICBA Securities (icbasecurities.com/contact-us): no response; homepage has only info@ addresses.
- The Baker Group (gobaker.com/fixed-income-sales-and-trading/): no team or bio links. Not pursued further (budget).
- Country Club Bank capital markets: URL now redirects to FNBO consumer site.

## Search surfaces
- 3 WebSearch queries for FI team pages with "Email:"/"Direct:": returned only news and job posts, no first-party rosters. Low yield; don't repeat.

## Same-firm alternates (one door per house, not taken)
- Ziegler: Ed Jones, VP Sales & Trading NY, ejones@ziegler.com (B.A. Stockton University NJ, NJ tie). The page also has ~12 more S&T emails (Chicago/NY).
- Davenport: Robbie Gragnani (SVP, taxable trader), Marion Kastenbaum (First VP), Joe Paucke (SVP, muni trading). Emails are cf-decoded on the same page.
- SAMCO: Reid Patten, Will Osborne (ex-D.A. Davidson muni trader/underwriter, CFA), Quentin Boyd (Institutional Sales Manager). All emails are on their bios.
- Carty: the other traders (Chris Cornell, Bo Campbell) have no email printed.
