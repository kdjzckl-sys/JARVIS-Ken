# st-eq: surfaces tried and blockers (2026-10-12 overnight)

Accepted: 3 of 12 target (Penserra, A.G.P., Bancroft). Budget (~60 web calls) spent.

- Penserra (penserra.com): ACCEPTED Kevin McLaverty. Equity-trading services page prints 2 desk emails; leadership page has titles and bios.
- A.G.P./Alliance Global Partners (allianceg.com/our-firm/team): ACCEPTED Alex Yelensky. The team page embeds JSON with an email for every staffer. Junior "Institutional Trader" seats (NY; Rochelle Park, NJ) print emails but have no bio, so they fail the hook gate.
- Bancroft Capital (bancroft4vets.com/team-member/*): ACCEPTED Bill Mingione. Bios print emails. Other S&T-relevant staff are muni/FI/syndicate, which belongs to the FI worker's lane.
- Roth Capital / MKM (roth.com/team): huge S&T roster with bios (sales traders, derivatives, event-driven), but the profile "Contact" block is blank. No emails.
- Lake Street Capital Markets (lakestreetcapitalmarkets.com): bios print a phone only, no email. Also Minneapolis.
- Telsey Advisory Group (telseygroup.com/services/trading/team): the team list isn't in the static HTML (JS-rendered). Only sales@ is printed.
- ThinkEquity (think-equity.com/team/*): bios have no email.
- D.A. Davidson (S&T page): Cloudflare JS challenge ("Just a moment"). Unreadable by curl.
- Wedbush (wedbush.com/ibcm/equity-sales-trading, leadership/*): bios have no email.
- Siebert Williams Shank (leadership-team): no emails.
- Revere Securities: team is leadership/IB only, no traders.
- Dawson James: no team roster, info@ only.
- Compass Point (leadership-team): no emails.
- Cabrera Capital: leadership page has no emails. Global equities page 404.
- Cohen & Company Capital Markets (our-team): no person emails in the HTML.
- Boenning & Scattergood: Cloudflare-blocked, and now wealth-only content.
- Chardan, Maxim, Northcoast, WallachBeth, Abel Noser, R.F. Lafferty, D. Boral: no team roster in static HTML, or generic info@ only.
- Northland Securities: only a fixed-income team page (FI lane, skipped).
- Benchmark: redirects to StoneX (StoneX is in the dedupe firms list).
- Seaport Research Partners, Monness Crespi, Oscar Gruss: JS redirect stub (114 bytes) or dead domain.
- Cuttone, Cheevers, Vandham, Lake Street old domain (lakestreetcm.com), STAC Chicago, Tribal CM: DNS/connection failure (curl 000).
- CAPIS, Amplify ETFs, Amerex, Starsupply: HTTP 403.
- Karbone, Evolution Markets (Xpansiv), Liquidity Energy (energy/environmental brokers): no person emails.
- Network 1 Financial: hosting suspended. Wall Street Access: redirects to SEC.
- State Street SPDR Capital Markets Team page: prints named emails, but State Street is already in the dedupe firms list. Skipped.
- VanEck capital-markets contacts: Europe only.
- WebSearch for "head trader" / "equity trader" + email (NJ RIAs, STA affiliates, ETF capital-markets pages): returned job boards and directories, with no first-party email surfaces.
- Not tried (ideas for the next pass): Janney (500 on guessed URL), Stephens (404 on guessed URL), Dougherty, Imperial, Spartan/Joseph Gunnar (retail-heavy), Chicago options/prop firms (no emails historically), Starsupply via a browser.
