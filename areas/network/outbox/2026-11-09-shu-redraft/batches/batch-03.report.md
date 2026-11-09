# batch-03 report (2026-11-09)

| id | to | subject | hook | MASS | Kenneth must know |
|---|---|---|---|---|---|
| joe-gomes | jgomes@noblecapitalmarkets.com | Covering the whole market from Noble | Cornell ag econ, 25-yr generalist | 0 | Second Noble person in scope (same_firm 2): one door per firm, order by seniority. |
| jonathan-d-smith | jsmith@buckheadcapital.com | Invesco managed accounts to Buckhead's desk | Invesco trader to Buckhead trader | 2 | Page title says "Head Equity Trader & CCO", heading says "Portfolio Manager, Research Analyst"; draft uses bio wording (equity trader). Page also says he referees soccer; not used. |
| joseph-saluzzi | jsaluzzi@ThemisTrading.com | From Instinet's desk to Broken Markets | Instinet desk head, Broken Markets | 2 | Body 81 words. |
| justin-dillon | jdillon@jwkorth.com | Corporates and munis at J W Korth | Corporates and munis desk listing | 0 | SEAT NOT RE-VERIFIED TODAY: jwkorth.com is behind a Sucuri JS challenge (WebFetch 307, curl stub). Desk listing rests on the 10-22 Playwright read in the CRM. A third-party site calls him an investment adviser rep in Lansing. Glance at the page in a browser before sending. |
| justin-parker | jparker@investdavenport.com | From a startup to Davenport's muni desk | Austin venture startup to munis | 3 | Re-verified today. |
| keener-billups | kbillups@wileybros.com | Tennessee utility bonds at Wiley Bros. | Firm: 80+ yrs Tennessee utility bonds | 0 | No personal bio anywhere; hook is the firm and desk, not his path. |
| kevin-mclaverty | kevin.mclaverty@penserra.com | Susquehanna to Penserra's agency desk | SIG special situations to agency head | 2 | Re-verified today. |
| kevin-mcpartland | kevin@kevinonthestreet.com | Computer science to market structure research | RPI CS degree, Dodd-Frank testimony | 3 | Address is his personal site, printed on the homepage (re-fetched today). Greenwich page has an advisory board line that never names the school; not used. |
| kiernan-mccloskey | Kiernan.M.McCloskey@chartwellip.com | Real estate advisory to Chartwell's bond desk | Duff & Phelps to bond trader | 3 | Re-verified today. |
| kimberly-unger | kimu@stany.org | From NASD to leading STANY | NASD attorney to running STANY | 0 | OLD HUMAN UPTIONS HOOK DROPPED: the Human UPtions about page fetched today never mentions Unger or any school list. Address decoded today from the Cloudflare cfemail on stany.org/contact.php. |
| kory-kirshenbaum | kory.kirshenbaum@mesirow.com | Berkeley data science to a currency desk | Varian capstone, pollution deep learning | 0 | Re-verified today. |
| kyle-collazo | kyle.collazo@tocqueville.com | Rollins to Tocqueville's trading desk | Straight from Rollins to the desk | 2 | Address confirmed in the people-page HTML (data-email). Tocqueville's Head of Trading, Keith Collazo, shares his surname; not mentioned in the draft. |
| laurie-mcmullen | Laurie.McMullen@clking.com | RE: Siena, First Albany, C.L. King - the whole career in one region | Siena, First Albany, 25 years of bonds | 5 | Follow-up to the 10-22 note, 44 words. Address printed on the syndicate page (re-fetched today). |

All scored with `os/career/outreach/cli.py score --stdin`; no FATAL, no CLICHE flagged; the ANCHOR line was ignored per the brief.

What I could not verify: Justin Dillon's current desk listing (blocked, see above). Several fetch summaries paraphrased bios instead of quoting them (Saluzzi, McLaverty, McPartland, Unger), so `evidence` for those is marked as paraphrased fetch text; the underlying facts (Instinet 9+ years, Broken Markets, SIG, RPI CS degree, Senate testimony, NASD to STANY) were all stated on the first-party pages. Billups has no personal bio, so the hook is the firm.
