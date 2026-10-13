# st-w7b: ETF capital markets / ETF trading blockers (2026-10-13 overnight, about 37 web/curl calls, 0 accepted)

The pattern behind the zero: every US ETF issuer that publishes a capital-markets contact uses a desk alias, not a person's email. Where an issuer names its head of capital markets, it does so on a bio or video page with no email. The "issuer capital-markets page with individual emails" pattern exists for State Street (in dedupe) and for non-US issuers and exchanges (VanEck Europe, HKEX, Athens). It did not hold for any US issuer tried tonight.

## Skipped because the firm is in dedupe-firms.txt
WisdomTree, State Street/SPDR, Nasdaq, Cboe, MIAX, Fidelity, JPM (all variants), Nuveen, Principal, T. Rowe Price, Vanguard, BlackRock/iShares, Dimensional, BMO.

## Issuer surfaces: alias only, or no email at all
- ProShares /about/capital-markets: only capitalmarkets@proshares.com, no names.
- Invesco capital-markets (redirects to /financial-professional/contact-us.html): phone and capitalmarkets@ alias, no names.
- Xtrackers/DWS etf.dws.com/en-us/about-us/capital-markets: desk description with no names. Emails are the Institutionaltradingdesk@dstsystems.com and Service@dws.com aliases. DWS was also borderline on dedupe (Deutsche Bank parent).
- Global X /contact: info@ plus a media contact (Lisa Tibbitts, ltibbitts@): a media seat, so it fails gate 2. /capital-markets is a 404.
- Direxion /contact: info@ only; /capital-markets is a 404.
- First Trust (ftportfolios.com): guessed capital-markets URL 404; contact page has feedback@ only.
- Pacer: capital-markets 404; contact page has Cloudflare-decoded info@ only.
- Innovator: /capital-markets/ is a 404 page; portfoliosolutions@ and info@ only.
- Roundhill: /capital-markets redirects to 404; about-us has etfs@ and info@ only.
- Defiance: contact has info@ only. Tidal: contact@ and media@ only (Cloudflare-decoded). AdvisorShares contact and executive-team: info@ only.
- Simplify: investment-team and client-solutions-team have no emails. Cambria: /team 404, info@ only. Alpha Architect /about/team: info@ only. ETF Architect /team: info@ only.
- Exchange Traded Concepts: home, /about, /contact and the "outsourced trading desk" post have no emails.
- VanEck US: /us/en/capital-markets/ redirects to a cookie wall or a product page. The US investment-professionals page names James Kim as Head of ETF Capital Markets, with no email (from a search snippet only, not verified on-page).
- Strive: capital-markets 404. Teucrium /about-us and AXS /team: 404.
- Vident (videntam.com/our-people): lists traders (Tamara Bright, Marc Larson, Trader; Dylan Spruyt, Tyler Kasten, Reid Purinton, Portfolio Analyst/Trader) with no emails. contact@ only.
- From search snippets (no first-party email): KraneShares (James Maund, Head of Capital Markets; regional aliases), Schwab (Patrick Cassidy), John Hancock (Ryan W. Wellman, Head of U.S. ETF Capital Markets), Janus Henderson (US uses a contact form; EMEA alias), Matthews (ETFCapitalMarkets@ alias), Harbor (Bryan Moore, named on an NYSE event page).
- Amplify: 403 earlier, not retried.

## Exchange-side surfaces
- NYSE ETP page (nyse.com/products/exchange-traded-products): only the ListingManager@nyse.com alias.
- CME Group equities pages: HTTP 403 to curl; WebFetch timed out.
- BOX Exchange: /about/box-exchange-team/ has no emails; /contact has only the boxmoc@ and boxmrc@ aliases.
- MEMX /contact: aliases only (members@, mops@, press@...).
- TXSE /about: 404.
- Montreal Exchange (m-x.ca/en/contact): aliases only. Its "Interest Rate Options: Broker Contact Information" page may list dealer brokers. It wasn't opened: it's the exchange's page, not the employer's, so it fails gates 1 and 3 as written.

## Canadian ETF issuers (fallback, nothing found)
Global X Canada /capital-markets: 404. Mackenzie: 403. CI: 400. TD: 404. Purpose: 429. Hamilton, Harvest, Evolve: info@ only.

## Ideas for the next pass (not attempted)
- Non-US issuers and exchanges that do print named capital-markets emails (HANetf, Amundi, Euronext/Deutsche Boerse ETF teams, the HKEX issuer table). These seats are outside NY, so it's Kenneth's call whether they count.
- Hartford Funds, Franklin Templeton and Northern Trust FlexShares capital-markets pages: not reached by search tonight.
- The issuers' named heads of capital markets (KraneShares, John Hancock, Harbor, VanEck US) are LinkedIn-only targets. Out of scope for this lane.
