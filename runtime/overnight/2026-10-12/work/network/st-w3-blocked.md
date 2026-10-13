# st-w3 — surfaces tried and blockers (2026-10-13 overnight)

Result: 1 accepted (Keener Billups, Wiley Bros.-Aintree Capital). ~50 web calls spent.

Box note: many dealer sites fail plain `curl` with schannel SEC_E_CERT_EXPIRED / WRONG_PRINCIPAL (likely box clock vs cert validity); `curl -k` (read-only, public pages) got through. Fordham needs a cookie jar (`-c/-b`) or it loops 50 redirects.

## Surface 1 — trading associations
- STANY (stany.org/page/BoardofDirectors 404; stany.starchapter.com home): no board roster or emails exposed publicly; member area login-walled.
- STA national (securitytraders.org): only newsletter mentions of board chair; no roster with emails found.
- STA Philadelphia affiliate: operates as "Investment Traders Association of Philadelphia" per old SEC letter; no current roster page found.
- Bond Dealers of America: rebranded to Bond Market Association (bondmarket.org); old /about/board-of-directors URL 404s; only CEO email (mnicholas@bondmarket.org) printed — staff, not S&T seat.
- Not reached for budget: Municipal Forum of NY, FIA committees, Women in Listed Derivatives, Fixed Income Analysts Society. Association pages generally do not print member emails.

## Surface 2 — regional dealers / bank capital-markets desks
- Wiley Bros.-Aintree Capital (Nashville): ACCEPTED Keener Billups; Josh Embry (Principal Taxable Fixed Income, jembry@wileybros.com) also printed but one-per-firm, and his staff page carries no bio.
- Roosevelt & Cross (NYC muni; Warren NJ office = BCP site only): departments page names traders (John M. Farawell EVP, Stephen M. Guarente SVP) and sales reps, but prints NO individual emails — only contact@roosevelt-cross.com. Good NJ-adjacent door if an email ever surfaces.
- CAVU Securities: emails printed (gparsons@, tmullaney@, ymiller@) but seats are CEO / "Cash Solutions" (money-fund distribution) / community — not S&T. Skipped.
- Northland Securities (incl. ex-Country Club Bank Capital Markets staff): team pages JS-rendered, no emails in HTML; old ccbfinancial.com bios 302 to fnbo.com.
- Isaak Bond Investments: titles printed (David J. Isaak EVP Municipal Bond Trading; John T. Isaak SVP Corporate Bond Trading) but no emails, no bios.
- Duncan-Williams: now redirects into SouthState Securities; no team/emails in static HTML.
- First Bankers' Banc Securities: no first-party trader email found (only a 2016 OBA listing; third-party pattern sites ignored per rules).
- Baker Group, Ross Sinclaire (rsamuni.com/professionals): no emails in HTML.
- Dead/parked/unreachable: firstempire.com (parked lander), rcross.com (parked), Vining Sparks (now FHN — excluded), Great Pacific, Shay Financial, Rice Financial, Stoever Glass (5 KB stub), Hutchinson Shockey Erley, Dougherty, Cuttone, Dinosaur, Mountainside — all empty or TLS-failed even with -k.
- Clearwater Advisors (Dennis Klimes, SVP Institutional Sales): asset-manager distribution, not S&T; bio URL now resolves to firm page only.
- Already in CRM / excluded (skipped on dedupe): R. Seelaus, Drexel Hamilton, Brownstone, CastleOak, Seaport, Mischler, Blaylock Van, Brean, AmeriVet, Odeon, Academy, Tradeweb, StoneX, SAMCO, Peapack, PNC, M&T, Piper, Stifel, Oppenheimer.

## Surface 3 — university practitioner pages
- Rutgers Business School: trading-background faculty (Fred Hoffman, Jeremy Vogelmann, Joseph Shatz) are full-time professors of practice, NOT current S&T seats. Fail gate 2.
- Stevens: faculty directory gives names only, no current employer titles.
- Fordham Gabelli adjunct directory: titles printed, no emails; no current S&T seat (closest: RedTail Capital Markets founder, ESG Financial "Head of Capital Markets and Credit" — not desk seats).
- Columbia (Mark Zurack): teaches S&T but no email printed and not a current desk seat.
- Not reached for budget: Baruch adjunct directory, NYU SPS faculty pages, NJIT, Montclair.

## Next run, highest-yield leads
- Roosevelt & Cross traders: look for a per-person page or a press release printing an address.
- Wiley Bros. Josh Embry is the fallback if Billups is unusable.
- WordPress-built small dealers print mailto on contact/team pages; JS-rendered (AEM) sites like Northland never will. Filter by stack before spending calls.
