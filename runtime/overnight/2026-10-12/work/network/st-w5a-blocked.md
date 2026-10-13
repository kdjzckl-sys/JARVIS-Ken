# st-w5a: regional broker-dealer S&T with published emails (2026-10-13 overnight, ~54 web/curl calls, 0 accepted)

Result: 0 accepted. st-w5a.json is an empty array. Nothing was relaxed to hit a count. Raw pages are in work/network/w5a/, and the probe script is w5aprobe.sh (curl -k).

## Near misses (an email or a bio, never both)
- Feltl and Company, Minneapolis (feltl.com/equity-capital-markets/institutional-sales-trading/): prints "Brad D. Hanson / Fixed Income Trader / 612.492.8869 / bdhanson@feltl.com" under Key Personnel, with no bio sentence, so gate 4 fails. The page looks stale: its market-maker list still carries delisted names (Buffalo Wild Wings, Arctic Cat), so the title may not be current either. /about/management/ prints emails for the CEO, President and CFO only, none of them S&T.
- J.W. Korth & Company, MI, 517 area code (jwkorth.com/index.php/contact): prints "Justin Dillon - Fixed Income Trading, jdillon@jwkorth.com" and "Pam Hipp - Institutional Services, Trading, phipp@jwkorth.com". Both titles are department labels and neither person has a bio, so gates 1 and 4 fail. This is the same failure as Moors & Cabot / Brad Currie.
- Paulson Investment Company (paulsoninvestment.com/trading/trading-team/): real bios. Examples: John Laresca, Senior Managing Director – Institutional Sales and Trading, head of the trading and market-making desk, ex-Drexel Burnham, Nash Weiss, Fleet, Buckman Buckman & Reid; Michelle Teitelbaum, VP Institutional Sales and Trading; plus 6 more. NO email anywhere in the HTML (0 mailto, 0 cfemail, 0 plain), so gate 3 fails. This is the best door here if an address ever surfaces. Several prior employers are NJ firms, but the team's location isn't printed and I didn't verify it.
- Pioneer Capital Markets, Albany NY (capitalmarkets.pioneerny.com/who-we-are/meet-the-team): long bios. Examples: Peter Brandel, President, ex-Zeus Financial / Nathan Hale Capital institutional muni trading; Robert Kursar, Managing Director, muni trading. Neither the team page nor the contact page prints an email (phone 518-730-3000 only), so gate 3 fails. It's a NY firm, so worth a re-check later.
- Wellington Shields, NYC (our-team): titles printed (Steve Portas, MD Head of Fixed Income Trading – Herbst Wealth Management unit; Ed March, Head Trader), but the only named email is a Shelburne Falls branch advisor. Gate 3 fails, and the seats are wealth-management adjacent.

## Wrong seat
- Frazer Lanier, Montgomery AL (frazerlanier.com/?page_id=*): Cloudflare-decoded per-person emails (e.g. a Birmingham banker), but every bio is public-finance investment banking. Gate 2 fails.
- Moors & Cabot directory: 18 mailtos, all retail "Investments" VPs, branch managers, or the already-rejected Brad Currie.
- Dorsey & Company (Metairie LA): wealth management, generic email only.
- First Tryon (firsttryon.com/about/people): municipal advisor, no emails.
- Cumberland Securities (TN): municipal advisor.

## No emails / no roster
- BOK Financial Securities: no public bios (one WebSearch confirmed, plus the homepage). Frost: no capital-markets team page (/commercial/capital-markets is a 404).
- Estrada Hinojosa: already in dedupe-firms (TRB Capital Markets line); estradahinojosa.com doesn't respond. Skipped.
- George K. Baum: gkbaum.com is now Baum Capital Partners, a PE firm, with no S&T. Ross Sinclaire (rsamuni.com/professionals): 0 emails. Kirlin: domain for sale.
- Northland Securities FI team: AEM content-search. The roster loads via POST /bin/fnbo/sitesearch.json, which returns 403 (probably CSRF), so emails still can't be reached. Don't retry without a browser.
- Bankers' banks (UBB investments team, TIB capital markets, Bankers' Bank WI investments, BBW, PCBB): no named emails, only desk aliases.
- Pickering Energy Partners (team/* bios): no email on the bio pages. Sisung Securities: info@ only. M.E. Allison (San Antonio): no roster or emails. Miller Tabak: contact page only. Alexander Capital: no mailto. C.L. King: skipped, already in dedupe-firms.
- Bond Market Association (ex-BDA, bondmarket.org/membership): no public member list. sifma.org member-list URLs return 404.
- Dead, parked or unreachable: estradahinojosa.com, robertsandryan.com, figpartners.com, jbhanauer.com, gardnyrmichael.com, martinnelson.com, huntleighsecurities.com, centralstatescm.com, brandistallman.com, sweneycartwright.com, tuohybrothers.com, kildarecapital.com, princetonsecuritiesgroup.com, citysecurities.com, carolinafinancialsecurities.com, popularsecurities.com, tejassecurities.com, cfsbonds.com, hartfieldtitus.com, seaboardsecurities.com, spencerclarke.com, zeusfinancial.com; 114-byte JS stubs: nathanhalecapital.com, northeastsecurities.com, monroefinancialpartners.com, bergencapital.com, andescapital.com, intercoastalcapitalmarkets.com; 403s: almfirst.com, iiifinancial.com; weedenco.com 404; wunderlich.com parked.

## Search surfaces
- 6 WebSearch queries (BDA-style team pages, Bond Buyer hires, Memphis bond desks, "[email protected]" Cloudflare text, bios with "joined the firm in"): they returned press releases, job posts and big-firm bios (Piper, Loomis), with no new first-party email rosters. Stop using WebSearch for discovery in this lane.

## Takeaway for the next pass
The regional-dealer email vein looks mined out: the firms that pair real bios with printed emails (Ziegler, Carty, SAMCO, Davenport, Wiley) are taken. The remaining live firms split two ways: bios with no email (Paulson, Pioneer, Stephens, Roth) or email with no bio (Feltl, J.W. Korth, Moors & Cabot). Better yield would come from either relaxing gate 4 for the email-only desks (Hanson, Dillon) with a flagged generic hook, or using an email-free channel (LinkedIn via extro) for Paulson and Pioneer. That's Kenneth's call; it wasn't applied here.
