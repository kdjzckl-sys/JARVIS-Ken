# st-w5b: buy-side traders, blocked and skipped (2026-10-13)

5 accepted of 8 targeted, using about 50 calls. Most small and mid-size managers do NOT print individual emails. Out of roughly 90 firm sites crawled, only Chartwell, TSW, Tocqueville, Bradley Foster & Sargent and Cumberland printed a trader's own address.

## Trader seat found, but no personal email printed (gate 3 fail)
- Mount Lucas Management (Newtown, PA): Matthew Ennis, Head Trader. Only clientservice@ is printed. Note: his bio says "graduated from The College of New Jersey".
- NorthCoast Asset Management (Greenwich, CT): Josh Losonci, Portfolio Trader. No email on the team page or his profile.
- Logan Capital Management (Ardmore, PA): Helene Darga, Trader, and Paul H. Miglino, Director, Trading. Only careers@ and loganemaillist@ are printed.
- Douglass Winthrop (NYC): Cody West, VP (trader, ex-Rosenblatt NYSE floor, Maryland Smith). No emails on the team page.
- Pinnacle Associates (NYC): Edgar Perez, Head Fixed Income Trader, and George Oberndorfer, Trader. The profiles carry only the generic sbrown@pinnacle-ny.com contact. The Perez bio also calls him "Senior Fixed Income Trader", which conflicts with his title.
- Hardman Johnston (Stamford, CT): John Hufcut, CMT, Head Trader. The page's mailtos belong to client/marketing contacts, not him.
- Cooke & Bieler (Philadelphia): Frank X. Kinsella, Partner, Head Trader. The page's mailtos belong to client contacts only.
- Penn Capital (Philadelphia): Joshua B. Cohen, Senior Equity Trader. No emails.
- Spears Abacus (NYC): Brian Gholston, Joseph J. Gutierrez (Traders) and Paul Vella (Trader & Portfolio Analyst). The bios are in JS lightboxes and no emails are in the HTML.
- Royce Investment Partners (NYC): Dan O'Byrne (Head of Trading) plus several Traders. The Cloudflare emails decode to the placeholder name@domain.com.
- D.F. Dent (Baltimore): Dawn Pfaff and Melissa Heathcote, Portfolio Administrator & Trader. Personal emails not printed.
- Appleton Partners (Boston): James Quealy (Head of Municipal Trading) and Loretta Sullivan (Fixed Income Trader). The only Cloudflare email is info@.
- Muzinich: no trader seats with emails.

## Gate 4 or title-mismatch skips at accepted firms (one per firm anyway)
- Bradley Foster & Sargent: Genevieve L. Wujek (Securities Trader, gwujek@) has a duties-only bio with no career-path sentence. Michele L. Matzinger is listed as Securities Trader on the grid but as Portfolio Manager on her profile.
- Tocqueville: Roberto Ollervides (Junior Trader, ex-GS equity derivatives, rollervides@) is a strong alternate, not used because of the one-per-firm rule.
- Chartwell: Jason Teti (Equity Trader) and Shawn Connor (Head of Equity Trading) also print emails. Not used (one per firm, preferred the junior).
- TSW: Chip Coleman (Director of Trading), Memori Oatman and W. Ryan Norwood also print emails. Not used.

## No team page reachable, or no trader listed
These sites failed to load (no HTML returned): Prospector Partners, Schneider Capital, Roosevelt Investments, Sound Shore, Advisors Capital Mgmt, Swarthmore Group, Wright Investors' Service, DGHM, Kahn Brothers Group, Ironsides, Smith Graham, The London Company, Huber, Chilton Trust.
These sites loaded but had no trader-with-email: Boyar, Conestoga, Fenimore, Shenkman, SGA, Edgewood, Tweedy Browne, Haverford, Clark Capital, CRM, Lyrical, Hirtle Callaghan, Fort Pitt, Penn Mutual AM, Eagle/Carillon, ClariVest, One Oak, Beacon Trust, Emerald, Ancora, Bahl & Gaynor, Kennedy, Rice Hall James, Asset Preservation, Sage, Boston Trust Walden, Fiduciary Mgmt, Westwood, W.H. Reaves, Harding Loevner, Westchester Capital, Horizon Kinetics, Sanders, Glenmede, Pitcairn, Wexford, Gramercy, Boyd Watterson, Garcia Hamilton, River Road, Sequoia/Ruane, Edgar Lomax, Wedge, Cambiar, Atalanta Sosnoff, Alger, Epoch, Chevy Chase Trust, Fort Washington, DSM, Hodges, Heartland, Mairs & Power, Westfield, Aristotle, Nicholas, Ramirez, NewSquare, Breckinridge, GW&K, IR+M, Madison, Chandler, Sit, Agincourt, Greenwich Advisors, 1919 Investment Counsel.

## Method note
The productive pattern was small RIAs with per-person profile pages (bfsinvest.com/team/<name>, cumber.com/team/<name>, chartwellip.com bio?_=) or data-email attributes on a people grid (Tocqueville). WebSearch was nearly useless for finding emails. Crawl helper: work/network/w5bcrawl.sh. Raw pages: work/network/w5b/.
