# st-w7a: buy-side traders, Midwest / South / West. Blocked and skipped (2026-10-13)

3 accepted of 4 targeted, using about 40 calls across roughly 115 manager sites. No gate was relaxed to reach 4. Ranked:
1. Selena Gonzalez, Head Trader, Eagle Global Advisors (Houston). Email sgonzalez@eagleglobal.com is printed in plain text on https://www.eagleglobal.com/about-us/
2. Chris Pilecki, CFA, "Portfolio Manager, Trader and Quantitative Analyst", Gator Capital Management (Tampa). Email cp@gatorcapital.com is printed on https://www.gatorcapital.com/about. His is a hybrid PM/trader seat, but "Trader" is in the title and the bio makes trade execution an explicit duty.
3. Kory Kirshenbaum, "Managing Director, Head of Research and Trading", Mesirow Currency (Mesirow, HQ Chicago). A mailto is on https://www.mesirow.com/bio/kory-kirshenbaum. He is a senior MD at a larger diversified firm. His bio phone is 206 (a Seattle-area code), but no city is stated.

## Alternates at accepted firms (one person per firm)
- Eagle Global Advisors: Alicia Lee, Senior Trader (alee@eagleglobal.com). She was previously Trader and Portfolio Administrator at Davis, Hamilton, Jackson & Associates, and holds a BS in Psychology from the University of Houston.
- Mesirow Currency: Alex Foreman (SVP, Senior Trader), Pierce Jewitt-Wilkerson CFA (VP, Senior Trader), Luis Arroyo (VP, Trader), Nicola Smith (VP, Trader) and Ronald Palumbo Jr. (Trader). Their /bio/ pages exist but print NO email, so gate 3 fails for all five.

## Trader seat found, but no personal email printed (gate 3 fail)
- Chickasaw Capital Management (Memphis): Michael P. Donlon and Vickie Gardino, both "Managing Director, Trading". The page prints emails only for Kelly, Gammill, Delarosa and Lettieri, not for the traders.
- Smith Capital Investors (Denver): Zach Tucker (Head of Trading), William McCurdy ("Credit Analyst | Quantitative Analyst | Trader") and Bryan Owen ("Credit Analyst | Trader"). All 30 Cloudflare emails on the people page decode to info@ or compliance@. McCurdy and Owen are CU Boulder interns turned juniors, so they are good doors, but not by email.
- Cincinnati Asset Management (cambonds.com): Lisa Huff, "Manager – Trading, Operations & Control". The emails on the page belong to sales and client-service staff only.
- These firms have trader words in their team or bio pages but print no personal emails: Southeastern Asset Management (Memphis), Reinhart Partners (Mequon WI), Schwartz Investment Counsel (MI), Greenleaf Trust (Kalamazoo; the 90 person pages were crawled), Driehaus (Chicago; 19 bios), Barrow Hanley (Dallas; only a contactus@ address), Hotchkis & Wiley (LA; 24 bios), Oakmark/Harris (Chicago), Mar Vista Investment Partners (LA), Calamos (Naperville), Laffer Tengler, Ativo Capital (Chicago), Decatur Capital (GA), NXG/Cushing (Dallas), Advisory Research (Chicago), Geneva Capital (Milwaukee) and Truepoint (Cincinnati).

## Emails printed, but no trading seat (gate 2 fail)
- Bowersock Capital Partners (Lawrence KS / Houston): 10 Cloudflare emails, but no trader on staff. The Head Trader role is an open job posting.
- Ziegler (Chicago): bios print emails, but they are sell-side capital markets and public-finance bankers, not buy-side.
- Advisors Asset Management (Naperville IL): the emails are blog authors and desk aliases, and no trader title is listed.
- Renaissance Investment Management (Cincinnati), Dearborn Partners (Chicago), Brandes (San Diego), Thornburg (Santa Fe), Tolleson (Dallas), Wilshire, Seven Canyons (UT), Hennessy and Lombardia: they print emails, but none belongs to a trader.

## No team page parsed, JS shell, or unreachable
- No HTML returned or stub pages: hotchkisandwiley.com (use hwcm.com), bradfordmarzec.com, roxburycapital.com, winslowcap.com, fairportasset.com, goldencapital.com, hestercapital.com, linscomb-williams.com, rmbcap.com.
- 75,193-byte WAF page: diversifiedtrust.com, wasatchglobal.com.
- Loaded but no team links or persons parsed: payden, saturna, telemus, provtrust, sabaltrust, smithsalley, parnassus, seizertcapital, iconfunds, tcots, myfw, firstwesterntrust, atlcap, sirachcap, opuscap, oakvalue, tcoks, hoisingtonmgt, budrosruhlinroe, kempnercapital, moneta, gratuscapital, mckinleycapital, tealwoodasset, piedmontinvestment, hollandcap, sigmainvestment, tortoiseecofin, homrichberg, smithmoore, kayneanderson, landaas, nexpoint, dodgeandcox, matthewsasia, westpacwealth, lsvasset (team pages fetched, 0 emails), arnerichmassena, barescapital, davidson, dadavidson, herndoncap, commercetrustcompany, southernsunam, bokfinancial, sandhillglobaladvisors, peregrinecapital, swankcapital, mcmorgan, creativeplanning, lnw, nextcenturygrowth, jspartners, algertglobal, dginvestors, broadviewadvisors, monetta, swrwinvest, grieswealth, parkwoodllc, cornercap, whittiertrust, phocasfinancial, smithhayes, colonialtrust, cypresscapitalgroup.

## Search surfaces
Five WebSearch queries were tried: trader plus state, "Head Trader" "Email:", "Equity Trader" "Email", and STA affiliate boards. They returned job boards and big-firm bios only. The only useful lead was Bowersock, which turned out to have no trader in the seat. This confirms the w5b and w6a finding: WebSearch is not a discovery channel for this lane.

## Method note
The two new pattern hits were a single-page roster with a plain-text p.email on every card (Eagle Global; the same pattern as Crossmark and Navellier) and an "Email:" line on every About-page card (Gator). Mesirow is a third shape: per-person Webflow bios with an icon mailto, which only some people (here, the MD) get. The crawler is work/network/w7adeep.sh (the w6b depth-2 crawler, which also follows about/advisors/meet links). w7actx.py prints the context around trader words with mailto, Cloudflare and data-email values inlined, and w7a_add.py is the JSON appender. Raw pages are in work/network/w7a/. Most guessed domains for small regional RIAs either loaded nothing or had no parsable team page. A Form ADV-sourced list of websites would beat guessing.
