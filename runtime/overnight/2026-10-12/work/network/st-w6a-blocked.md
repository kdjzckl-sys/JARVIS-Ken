# st-w6a: NY/NJ buy-side traders, blocked and skipped (2026-10-13)

0 accepted, about 50 calls used. st-w6a.json is an empty array. No gate was relaxed to reach a count. Raw pages are in work/network/w6a/. Helpers: w6acrawl.sh (the w5b crawler plus data-email and plain-@ counts) and w6actx.py (prints text context around a regex; keeps mailto and data-email values inline).

## Trader seat found, but no personal email printed (gate 3 fail)
- RiverPark Advisors (NYC, riverparkfunds.com/about.html): Jim Brophy, "Head Trader/Research", joined 2012, previously Head Trader and Partner at Arience Capital, and MD in global equity S&T at Canaccord Genuity. The only individual email on the page is the distribution head's (mkelly@). Best door here, but not via email.
- OnePoint BFG Wealth Partners (Fairfield NJ, formerly Bleakley; onepointbfg.com/team): Sjoerd Blankenstein, CFA, "Director of Trading & Unified Managed Accounts". Mailtos are printed for only 4 advisors, not for him.
- Compound Planning (NYC, compoundplanning.com/company/team): 6 trader mentions, 0 emails.
- Vontobel Asset Management NY (am.vontobel.com/en/people/david-anderson): David Anderson, Trader on the Global Execution Desk, joined 2000, University of Denver, previously at Fisher Francis Trees & Watts. No email on the profile. The firm is also large rather than small/mid.
- Systematic Financial Management (Teaneck NJ, sfmlp.com/our-team/): trader mentions, 0 emails.
- Bramshill Investments (NJ, bramshillinvestments.com/team/): traders and ex-traders in bios, 0 emails.

## Emails printed, but not for a trading seat (gate 2 fail)
- Schafer Cullen (NYC, cullenfunds.com): 14 data-email attributes, all for Managing Directors and VPs in regional sales/distribution. No trader on the people grid.
- Bourgeon Capital (NYC, bourgeoncapital.com/our-bourgeon-team): bios print emails. Spencer Mallozzi ("Partner, Financial Planner & Portfolio Manager", smallozzi@) spent 13 years as a hedge-fund trader at Accipiter, Iridian and Columbus Circle, but his current seat is planning/PM, not trading. Rejected under gate 2. If Kenneth accepts "ex-trader now PM", he's the one candidate on this list with an email, and the email was printed on the firm's own page.

## Loaded, but no trader with an email
Carret (info@ only), Matrix Asset Advisors (generic plus 3 PM addresses on a wpengine host, no trader), Value Line/EULAV (desk aliases only), Ridgewood Investments (info@), Beck Mack & Oliver (info@, no team page), M.D. Sass (WebFetch read of mdsass.com/our-team: 18 people, no trader, sassclientservices@ only), Summit Financial (WebFetch read of strategy-team: no trader, no emails), Modera Wealth, Joel Isaacson, RegentAtlantic, Stone Ridge, Pathstone, Wealthspire (team and bio pages: 0 emails), Cohen & Steers, Livian, Westchester Wealth Advisors, StoneCastle, Capital Growth Mgmt, Lebenthal (no trader), Teton Advisors (no team page), TimesSquare (tscmllc.com, no trader emails), Mutual of America.

## Unreachable from this box
- DNS does not resolve, so the domain was probably guessed wrong or is defunct: stralem.com, glickenhaus.com, hollowbrookwealth.com, steinbergasset.com, klingensteinfields.com, firstlongisland.com, ahlisanti.com, trellus.com, inverness-counsel.com, ehrenkrantz.com, trainerwortham.com, tsquarecm.com, dreman.com, kanen.com, ryanlabs.com, wrhuff.com, saxwealthadvisors.com, lourdcapital.com, hiltoncapital.com, johnhsucapital.com.
- Connection reset or blocked (curl and WebFetch both): evermoreglobal.com (Evermore Global, Summit NJ) and highmountcapital.com.
- cohenklingenstein.com: DNS resolves only via 8.8.8.8, and the fetch still failed.
- 403 WAF block (75,193-byte "403 - Forbidden" page, even with browser headers): paradigmasset.com (Paradigm Asset Mgmt). WebFetch on it failed TLS verification.
- JS-only shells with nothing to parse: gotham.com, tsbj.com, barrettasset.com, gersteinfisher.com, sontagadvisory.com, newamsterdampartners.com, domaniwealth.com.

## Search surfaces
7 WebSearch queries (NJ-town head trader, Westchester/LI trader, NYC "PM & Trader", vCard, muni SMA, NJ portfolio trader, NJ RIA trader bios) returned job boards and big-firm bios only. Confirms w5b: stop using WebSearch for discovery in this lane.

## Takeaway
The NY/NJ small-manager vein looks mined out for printed trader emails. The prior accepts (Tocqueville, Hamlin, Palisade, Navesink, Stembrook, Simon Quick, Hudson Edge, Belle Haven, CrossingBridge) took the obvious ones, and the remaining sites either hide emails or have no trading seat. Most of my guessed domains for small NYC/Westchester/LI firms were dead, so a firm list with verified URLs (e.g., Form ADV Schedule D websites) would beat guessing. The live doors without email are Brophy (RiverPark) and Blankenstein (OnePoint BFG). Reaching them would need an email-free channel (extro / LinkedIn, manual) and Kenneth's call.
