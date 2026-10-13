# st-w6b: buy-side traders outside NY/NJ, blocked and skipped (2026-10-13)

6 accepted in st-w6b.json, using about 45 calls across roughly 110 manager sites. In ranked order:
1. Nico Hasty (Crossmark, Houston): junior, strongest.
2. Tyler Jaglowski (Becker, Portland OR)
3. Gracie C. Matsuda (Clifford Swan, Pasadena)
4. Jonathan D. Smith (Buckhead, Atlanta)
5. Pete Koelewyn (Navellier, Reno)
6. Jim McCourt (Meeder, Dublin OH): weakest, an advisory seat whose bio includes trading.

Before using these, note that none of the 6 is in PA, CT, MA, MD or VA. Every manager crawled in those states either printed no trader email or was already in the w5b skip list.

## Trader seat found, but no personal email printed (gate 3 fail)
- Weitz Investment Management (Omaha): emails are printed for client and sales staff only. No trader-titled person is listed.
- Ranger Investments (Dallas): Brian Busby (Head Trader) and Tucker Norris (Associate Trader) have bios. Only crteam@ and info@ are printed.
- Bailard (Foster City, CA): Glenn (SVP / Head Trader), Matt (VP, Trading and Operations) and Tom (VP, Trader, ex-Pzena) have bios. Emails are printed only for 2 wealth advisors.
- Meeder Public Funds (Dublin, OH): David Meserve, Amisha Kaus and Andrew Musselman (Portfolio Managers whose bios mention trading and execution) print no email. Only the Advisory Services directors print Cloudflare emails.
- Diamond Hill (Columbus), Kopernik (Tampa), Sands Capital (Arlington VA), Polen (Boca Raton), Foster & Motley (Cincinnati), Bartlett (Cincinnati), Martingale (Boston) and GPA Fixed Income (Portland OR): their per-person bios mention trading but print no email.
- Granahan (Waltham MA), Zazove (Chicago), Zevenbergen (Seattle), Hood River (Portland), Chautauqua, Riverbridge (MN), Channing (Chicago), Congress Asset (Boston), NEAM (CT), Ferguson Wellman, Wedgewood, Smead, Ariel, Moody Lynn & Lieberman (Boston), Badgley Phelps (Seattle), Heritage Investors (MD), Sarofim (Houston), Causeway and PFM Asset Management: trader titles appear, but no personal emails are printed.

## Gate 2 fail (email printed, but the seat doesn't trade now)
- Coldstream (Bellevue WA): James Walsh, Senior Portfolio Manager (james.walsh@). Equity trading was only his first job, in 1998.
- Clifford Swan: Jesse Cortes, Operations Specialist and "backup trader" (jcortes@). His is an operations seat. Not used, under the one-per-firm rule.

## Alternates at accepted firms (one per firm)
- Becker Capital: Isaac Bamer and Shelby Walker (both equity traders, titled "Director", with emails ibamer@ and swalker@ but thin bios). Also Miles Lewis (mlewis@), who was a Senior Trader at Aldrich Wealth; his current Becker duties aren't stated.
- Crossmark: Scott Mui (Head Trader) and Gina M. Garcia (Senior Trader). Their cards in the HTML show no email, while the Hasty card does.

## No team page, no emails, or unreachable
- Stubs or no HTML: kanawhacapital.com (114 bytes), sawgrassasset.com (114 bytes), zcmadvisors.com, dupontcapital.com, kornitzercapital.com, segallbryant.com, punchandassociates.com, intrepidcapital.net, foundrypartnersllc.com, tcva.com, sswadvisors.com.
- Loaded but no trader with an email: C.S. McKee, ICM (icomd), Snow Capital, Johnson Investment Counsel, Philadelphia Trust, Argent, Bridges, Great Lakes Advisors, Kirr Marbach, Robinson Capital, Anchor Capital, Brown Capital, Crawford, Nuance, Hahn, Osterweis, Scharf, Leuthold, Clarkston, Kovitz, Montag, Dana, Cortland, Pugh, Columbia Partners, Hefren-Tillotson, Tributary, Vaughan Nelson, Thompson IM, Polaris, Cove Street, Grandeur Peak, LKCM, Sterling Capital, Smith Group, Jensen, Kanaly, Welch & Forbes, Loring Wolcott & Coolidge, Cardinal Capital, Bowen Hanes, Aldrich, Cutler, Wilbanks Smith & Thomas, Thompson Davis, Grimes, Leavell, Kistler-Tiffany, Lawson Kroeker, Parsec, DHJA, Copeland, Kalmar, Pacific Income, Galliard, Boston Common, Trillium, Freestone, EARNEST, FPA, Bragg, Cortina, Public Trust Advisors, Columbia Capital, Hillman, Weatherly, Ballentine, Mondrian, WestEnd, GIA.

## Method note
The hits were small RIAs that put a mailto on each person's own bio page (Buckhead, Becker and Clifford Swan, at /team/<name> or /people/<name>), plus single-page rosters with an email on every card (Crossmark, Navellier). The depth-2 crawler is work/network/w6bdeep.sh, and w6bscan.py, w6bnear.py and w6b_add.py are the helpers. Raw pages are in work/network/w6b/ and in w6b/deep*. Windows Git Bash is slow: grep loops over hundreds of files time out, so scan with Python. Avoid `.{0,N}` greps on single-line HTML.
