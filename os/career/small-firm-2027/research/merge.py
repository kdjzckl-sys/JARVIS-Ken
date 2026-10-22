# Merge the six research files into research/firms-in.json for rank.py.
# Deterministic: dedupe by firm, fold ADV, drop >500, attach r/d/p from the CLASS table below.
# Usage: py -3 merge.py   (writes firms-in.json and firms-dropped.json next to this file)
#
# CLASSIFICATION RULES (applied by hand once, recorded per firm in CLASS so they can be audited):
#   r  = best reachability class among the firm's doors, taken from its own s2027_status,
#        postings and eligibility text. EXPECTED programs: expected_open only when the fields show
#        no class gate (or a sophomore track); expected_2028 only when they show a class-of-2028 gate;
#        otherwise unknown. Pure-SWE and PhD-only seats are not doors (BRIEF scope). A firm whose
#        only live seats are out of scope gets `out`.
#   d  = every asset class named in the firm's desks field, mapped literally:
#        equities/equity S&T/DMM/buybacks -> cash_eq; options/vol/equity derivatives -> eq_deriv;
#        ETF/ETP/program/equity index -> delta_one; govts/agency/repo/'fixed income' -> rates;
#        energy/power/gas/metals/ag/carbon/freight -> commod; corporates/HY/distressed/loans/CLO/
#        structured/munis/converts/cap-structure -> credit; currencies -> fx; named discretionary
#        macro -> macro; a firm or seat described as systematic/quant/stat-arb/ML/HFT without a
#        market-making desk in a named asset class -> systematic; digital assets -> crypto;
#        prediction markets -> pred; anything else -> other; desks not itemized -> unknown.
#   p  = where the door that sets r sits. A posted seat or named program: its stated location.
#        A door with no posted seat (none_program/unknown/expected without a location): HQ in NYC ->
#        nyc, NJ -> nj, CT -> ct; HQ elsewhere with an office in the NY/NJ/CT commuting area ->
#        ny_office; Chicago only -> chicago; other US -> us_other; no US office -> non_us.
#   When two doors compete, the one with the higher R x P wins.
import json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
# fi-desks.json (2026-10-22, hunter FI sweep): its records carry their own r/d/p/s27/elig/loc, so they need no CLASS row.
FILES = ["prop-ny.json", "prop-chi.json", "hedge.json", "commodity.json", "bd.json", "ai.json", "fi-desks.json"]
SELF_CLASSED = {"fi-desks.json"}
BUCKET_NAME = {"a": "prop / market maker", "b": "hedge fund", "c": "commodity merchant",
               "d": "boutique broker-dealer", "e": "AI / ML trading",
               "f": "FI asset manager", "g": "rates/derivatives advisory, IDB or FI platform"}

ALIAS = {
    "DV Trading (DV Group)": "DV Trading", "DV Trading (successor to seed #7 Allston)": "DV Trading",
    "XTX Markets (added)": "XTX Markets", "Vatic Labs (added)": "Vatic Labs",
    "Aquatic Capital Management (added)": "Aquatic Capital Management",
    "Flow Traders (additional, checked)": "Flow Traders",
    "Ansatz Capital (additional, checked)": "Ansatz Capital",
    "Samuel A. Ramirez & Co. (ADDITIONAL)": "Samuel A. Ramirez & Co.",
    "Maxim Group (ADDITIONAL)": "Maxim Group", "Wolfe Research (ADDITIONAL)": "Wolfe Research",
}

# Over the 500 cap, each on its own record's evidence.
DROP_OVER_500 = {
    "DV Trading": "'more than 600 people' (own Greenhouse posting 4702083005); own site 'over 500 traders and staff'",
    "Allston Trading": "business sold to DV Group in Dec 2021 (first-party press release); DV is over 600",
    "Chicago Trading Company (CTC)": "'over 600' US payroll (own posting 4723117005)",
    "Flow Traders": "635 FTE (Annual Report 2025)",
    "Hartree Partners": "4,500+ incl. affiliates; 600+ front office (own site)",
    "Freepoint Commodities": "600+ (own site, who-we-are)",
    "Castleton Commodities International (CCI)": "'500+' (own careers page); a floor, file marked OUT",
    "Amherst Pierpont Securities": "BrokerCheck firmSize Large (500+ registered persons); part of Banco Santander",
    "The Benchmark Company": "no longer independent: inside StoneX Group (BrokerCheck + domain redirect); parent size not sourced in this run",
}
REMOVED = {
    "Hap Trading": "defunct on its own record: FINRA BrokerCheck BD 'Terminated 02/16/2026'; haptrading.com redirects to an unrelated food company",
    "TrailStone Group": "absorbed by Engelhart (Aug 2024, ectp.com/about); merged into the Engelhart row",
    "Prism (unidentified)": "firm never identified (one search, no match); needs a URL or legal name from Kenneth",
}

# r / d / p, plus the short strings the table needs. why = the field evidence for r.
CLASS = {
 # ---- bucket a: prop / market makers
 "Volant Trading": dict(r="none_program", d=["eq_deriv", "cash_eq"], p="non_us",
    s27="NO FORMAL PROGRAM (HK email-only)", elig="n/a: no program; HK only", loc="Hong Kong only; no NY office"),
 "GTS (Global Trading Systems)": dict(r="none_program", d=["cash_eq", "delta_one", "systematic"], p="nyc",
    s27="NO INTERN PROGRAM (QT 2027-grad FT only)", elig="n/a: no intern program; FT QT is May-2027 grads", loc="NYC HQ (625 Sixth Ave / 40 Wall)"),
 "Teza Technologies": dict(r="unknown", d=["systematic"], p="ny_office",
    s27="UNKNOWN (internship page 404)", elig="unknown", loc="Chicago HQ; NY office 521 Fifth Ave"),
 "Vatic Labs": dict(r="none_program", d=["systematic"], p="nyc",
    s27="NO FORMAL PROGRAM (7 FT roles, 0 intern)", elig="n/a: no program; PhD-heavy", loc="NYC Midtown HQ"),
 "Five Rings": dict(r="prog_yes", d=["unknown"], p="nyc",
    s27="LIVE: LINK 2027 sophomore week; QT intern class-2028", elig="YES: LINK (current sophomores). QT intern NO (grad Winter 2027-Summer 2028)", loc="NYC (Brookfield Place)"),
 "Maven Securities": dict(r="expected_open", d=["eq_deriv", "systematic", "other"], p="chicago",
    s27="Spring Week expected (not live); Chicago summer intern LIVE, penultimate-year", elig="Spring Week YES by text ('second year of a four-year course'); summer intern NO (penultimate year)", loc="London HQ; US trading in CHICAGO (relocation); NY = PM only"),
 "XTX Markets": dict(r="none_program", d=["cash_eq", "rates", "fx", "commod", "crypto"], p="ny_office",
    s27="NO FORMAL PROGRAM (0 intern, 0 US roles)", elig="n/a: no program", loc="London HQ; NY office 50 Hudson Yards"),
 "Old Mission": dict(r="live_no", d=["cash_eq", "eq_deriv", "delta_one", "rates", "fx", "systematic"], p="chicago",
    s27="LIVE: Jan micro-internship (QT) + SWE June", elig="NO: grad Dec 2027 or May 2028", loc="CHICAGO seats (relocation); NY office 120 Broadway"),
 "Akuna Capital": dict(r="live_no", d=["eq_deriv"], p="chicago",
    s27="LIVE: Trading Sneak Peek Weeks (replaced summer QT)", elig="NO: grad Dec 2027-Aug 2028", loc="CHICAGO only (relocation)"),
 "Ansatz Capital": dict(r="none_program", d=["systematic"], p="nyc",
    s27="NO PROGRAM ('no intern program at this time'; resume on file)", elig="n/a: resume-on-file only", loc="NYC downtown"),
 "Wolverine Trading": dict(r="unknown", d=["eq_deriv", "delta_one"], p="ny_office",
    s27="UNKNOWN (paused 2025; no 2027 posting)", elig="unknown", loc="Chicago HQ; NY sales office"),
 "Group One Trading": dict(r="live_yes", d=["eq_deriv"], p="chicago",
    s27="LIVE: Trading Analyst Intern, until filled", elig="YES: 'active college student during Fall 2027', no grad window", loc="CHICAGO seat (relocation); NY office 28 Liberty St"),
 "Eagle Seven": dict(r="none_program", d=["commod", "systematic", "other"], p="chicago",
    s27="NO FORMAL PROGRAM (Workable, no intern)", elig="n/a: no program", loc="CHICAGO only (relocation)"),
 "Headlands Technologies": dict(r="unknown", d=["systematic"], p="ny_office",
    s27="UNKNOWN (no intern postings; new-grad only)", elig="unknown", loc="Chicago HQ; NY office 520 5th Ave"),
 "Radix Trading": dict(r="unknown", d=["systematic"], p="ny_office",
    s27="UNKNOWN (only C++ intern posted)", elig="unknown", loc="Chicago HQ; NY office"),
 "XR Trading": dict(r="unknown", d=["unknown"], p="chicago",
    s27="UNKNOWN (no trading intern on Paylocity)", elig="unknown", loc="CHICAGO (NY only per Built In)"),
 "Hehmeyer": dict(r="unknown", d=["commod"], p="chicago",
    s27="UNREACHABLE (domain parked)", elig="unknown", loc="CHICAGO (unverified)"),
 "Simplex Trading": dict(r="none_program", d=["eq_deriv"], p="chicago",
    s27="NO FORMAL PROGRAM (5 experienced roles)", elig="n/a: no program", loc="CHICAGO only (relocation)"),
 "Valkyrie Trading": dict(r="unknown", d=["unknown"], p="chicago",
    s27="NO INTERNSHIPS 2026-27 (stated); Boot Camp date unknown", elig="no internship this year; Boot Camp unknown", loc="CHICAGO only (relocation)"),
 "Belvedere Trading": dict(r="live_no", d=["eq_deriv", "delta_one", "rates", "commod"], p="chicago",
    s27="LIVE: QT intern Summer + Winter 2027, rolling", elig="NO: grad Dec 2027/Spring 2028", loc="CHICAGO seats (relocation); NY office"),
 "Geneva Trading": dict(r="live_no", d=["commod", "rates", "fx", "delta_one", "crypto"], p="chicago",
    s27="LIVE: QT internship, closes 2026-12-23 (expected)", elig="NO: grad Dec 2027-Jun 2028", loc="CHICAGO only (relocation)"),
 "Gelber Group": dict(r="live_unclear", d=["cash_eq", "eq_deriv", "rates", "commod", "fx", "macro"], p="chicago",
    s27="LIVE: Discretionary Trading Internship", elig="UNCLEAR: 'rising junior' fits, 'graduating 2027 or 2028' does not", loc="CHICAGO seat (relocation); NY office White Plains"),
 "TransMarket Group (TMG)": dict(r="live_no", d=["systematic", "commod", "credit", "fx", "rates"], p="chicago",
    s27="LIVE: Algo Trader + QT intern, rolling", elig="NO: grad Dec 2027-Spring 2028", loc="CHICAGO only (relocation)"),
 # ---- bucket b: hedge funds
 "Graham Capital Management": dict(r="live_yes", d=["macro", "systematic"], p="nyc",
    s27="LIVE: 2027 Summer Internship CT/NYC", elig="YES: 2 completed undergrad years by start; GPA 3.5+", loc="NYC or Rowayton CT (HQ)"),
 "Tudor Investment Corporation": dict(r="expected_open", d=["cash_eq", "rates", "fx", "commod", "systematic"], p="ct",
    s27="EXPECTED: opens Q4 2026 (own careers page)", elig="likely YES: 2026 gate was 2 completed years (aggregator only, unconfirmed)", loc="Stamford CT HQ; NY office"),
 "Hudson Bay Capital": dict(r="none_program", d=["credit", "other"], p="ct",
    s27="NO FORMAL PROGRAM (email only)", elig="n/a: no program", loc="Stamford CT HQ; NY office"),
 "Caxton Associates": dict(r="unknown", d=["macro", "cash_eq", "systematic"], p="ny_office",
    s27="EXPECTED: 2027 programme 'will open in early 2027'", elig="unknown: gate and location not stated", loc="London HQ; NY office 280 Park Ave"),
 "Alphadyne Asset Management": dict(r="unknown", d=["rates", "macro"], p="nyc",
    s27="UNREACHABLE (site 401)", elig="unknown", loc="NYC HQ (17 State St)"),
 "Silver Point Capital": dict(r="none_program", d=["credit"], p="ct",
    s27="NO FORMAL PROGRAM (experienced only)", elig="n/a: no program", loc="Greenwich CT HQ; no NY office"),
 "Diameter Capital Partners": dict(r="none_program", d=["credit"], p="nyc",
    s27="NO FORMAL PROGRAM (careers@ email)", elig="n/a: no program", loc="NYC HQ (50 Hudson Yards)"),
 "Element Capital Management": dict(r="none_program", d=["macro"], p="nyc",
    s27="NO FORMAL PROGRAM (no careers page)", elig="n/a: no program", loc="NYC HQ (520 Madison)"),
 "Kepos Capital": dict(r="none_program", d=["systematic"], p="nyc",
    s27="NO FORMAL PROGRAM (info@ only)", elig="n/a: no program", loc="NYC HQ (11 Times Sq)"),
 "Pharo Management": dict(r="none_program", d=["fx", "credit", "rates", "commod", "macro"], p="nyc",
    s27="NO INTERN PROGRAM (FT Trading Assistant 0-3 yrs live)", elig="n/a: no intern program", loc="NYC (395 9th Ave)"),
 "Crabel Capital Management": dict(r="none_program", d=["systematic"], p="ny_office",
    s27="NO FORMAL PROGRAM", elig="n/a: no program", loc="LA HQ; Southport CT branch"),
 "Rokos Capital Management": dict(r="unknown", d=["macro"], p="ny_office",
    s27="UNREACHABLE (careers page client-rendered)", elig="unknown", loc="London HQ; NY office 645 Fifth Ave"),
 "Bracebridge Capital": dict(r="prog_yes", d=["rates"], p="us_other",
    s27="LIVE: 2027 Sophomore Winternship, CLOSES 2026-10-16 12PM ET", elig="YES: written for sophomores", loc="BOSTON (one week, housing support)"),
 "Sculptor Capital": dict(r="unknown", d=["credit", "other"], p="nyc",
    s27="EXPECTED: January 2027 (Investing Teams timing unstated)", elig="unknown: gate not stated", loc="NYC HQ"),
 "Brigade Capital Management": dict(r="none_program", d=["credit"], p="nyc",
    s27="NO FORMAL PROGRAM (resume by mail)", elig="n/a: no program", loc="NYC HQ (399 Park)"),
 "Ellington Management Group": dict(r="none_program", d=["credit", "rates"], p="ct",
    s27="NO FORMAL PROGRAM", elig="n/a: no program", loc="Old Greenwich CT HQ; NY office"),
 "Kirkoswald": dict(r="none_program", d=["rates", "fx", "credit", "commod", "cash_eq", "macro"], p="nyc",
    s27="NO FORMAL PROGRAM (contact page)", elig="n/a: no program", loc="NYC (520 Madison) / London"),
 "Garda Capital Partners": dict(r="live_unclear", d=["rates", "credit"], p="nyc",
    s27="LIVE: Trading Analyst Intern Rates / Credit / Mortgages, rolling", elig="YES on paper: no class year stated ('pursuing a Bachelor's')", loc="NYC seats (on-site); HQ Wayzata MN"),
 # ---- bucket c: commodity merchants
 "Engelhart Commodities Trading Partners": dict(r="none_program", d=["commod"], p="ny_office",
    s27="NO FORMAL PROGRAM (5 experienced roles)", elig="n/a: no program", loc="London first; US desks Stamford CT + Houston"),
 "Paragon Global Markets": dict(r="none_program", d=["fx", "other"], p="nyc",
    s27="NO FORMAL PROGRAM (recruits brokers)", elig="n/a: no program", loc="NYC HQ (61 9th Ave)"),
 "Gerald Group (Gerald Metals)": dict(r="none_program", d=["commod"], p="ny_office",
    s27="NO FORMAL PROGRAM (careers@ email)", elig="n/a: no program", loc="London HQ; main trading office Stamford CT"),
 "Traxys North America": dict(r="none_program", d=["commod"], p="ny_office",
    s27="NO VACANCIES (stated)", elig="n/a: no program", loc="NYC (299 Park) + Stamford CT; group HQ Europe"),
 "Concord Resources": dict(r="none_program", d=["commod"], p="ny_office",
    s27="NO FORMAL PROGRAM (CV upload)", elig="n/a: no program", loc="London HQ; Greenwich CT office"),
 "Twin Eagle Resource Management": dict(r="none_program", d=["commod"], p="us_other",
    s27="NO OPEN POSITIONS (JazzHR)", elig="n/a: no program", loc="HOUSTON only (relocation)"),
 # ---- bucket d: boutique broker-dealers
 "R. Seelaus & Co.": dict(r="none_program", d=["cash_eq", "rates", "credit"], p="nj",
    s27="NO FORMAL PROGRAM (general application)", elig="n/a: no program", loc="Chatham NJ HQ (~30 min)"),
 "Academy Securities": dict(r="expected_open", d=["cash_eq", "delta_one", "credit", "rates"], p="nyc",
    s27="STANDING internship applicant form (rolling, undated)", elig="likely YES: 'all interested candidates'", loc="NYC HQ"),
 "Odeon Capital Group": dict(r="none_program", d=["cash_eq", "eq_deriv", "rates", "credit", "fx"], p="nyc",
    s27="NO FORMAL PROGRAM (3 experienced roles)", elig="n/a: no program", loc="NYC HQ (750 Lexington)"),
 "Seaport Global": dict(r="none_program", d=["credit", "eq_deriv", "cash_eq"], p="nyc",
    s27="NO FORMAL PROGRAM (7 Lever roles, no intern)", elig="n/a: no program", loc="NYC HQ"),
 "Brean Capital": dict(r="none_program", d=["rates", "credit"], p="nyc",
    s27="NO CAREERS PAGE", elig="n/a: no program", loc="NYC HQ; Summit NJ + Darien CT offices"),
 "CastleOak Securities": dict(r="expected_open", d=["cash_eq", "rates", "credit"], p="nyc",
    s27="EXPECTED: annual S&T/banking internship (no 2027 req yet)", elig="likely YES: 'undergraduate and graduate students'", loc="NYC HQ (200 Vesey)"),
 "Drexel Hamilton": dict(r="none_program", d=["rates", "credit"], p="nyc",
    s27="NO PROGRAM for non-veterans", elig="n/a: program is veterans only", loc="NYC HQ"),
 "Brownstone Investment Group": dict(r="expected_open", d=["cash_eq", "delta_one", "rates", "credit"], p="nyc",
    s27="ROLLING: interns@ inbox", elig="likely YES: 'current student'", loc="NYC HQ (505 Fifth)"),
 "JonesTrading": dict(r="none_program", d=["cash_eq", "rates", "other"], p="ny_office",
    s27="NO FORMAL PROGRAM (commission-paid, experienced)", elig="n/a: no program", loc="CA HQ; NY office 325 Hudson St"),
 "Needham & Company": dict(r="none_program", d=["cash_eq"], p="nyc",
    s27="NO FORMAL PROGRAM (2 experienced roles)", elig="n/a: no program", loc="NYC HQ"),
 "Penserra Securities": dict(r="none_program", d=["cash_eq", "delta_one", "rates", "credit"], p="ny_office",
    s27="NO FORMAL PROGRAM", elig="n/a: no program", loc="Orinda CA HQ; NY office 530 Seventh Ave"),
 "Rosenblatt Securities": dict(r="none_program", d=["cash_eq"], p="nyc",
    s27="NO FORMAL PROGRAM ('Internships' label, no content)", elig="n/a: no program", loc="NYC HQ (40 Wall); NYSE floor"),
 "Siebert Williams Shank": dict(r="expected_open", d=["cash_eq", "delta_one", "rates", "credit"], p="nyc",
    s27="EXPECTED: internship track (no 2027 posting)", elig="likely YES: student track open to all", loc="NYC HQ (dual with Oakland)"),
 "Loop Capital Markets": dict(r="live_yes", d=["rates", "credit"], p="nyc",
    s27="LIVE: Taxable S&T + Municipal S&T 2027 Summer Intern", elig="YES: 'rising college Junior or Senior in Summer of 2027'", loc="NYC seats; Chicago HQ"),
 "Mischler Financial Group": dict(r="none_program", d=["cash_eq", "delta_one", "rates", "credit", "fx"], p="ny_office",
    s27="NO FORMAL PROGRAM (HY trader roles only)", elig="n/a: no program", loc="Irvine CA HQ; Stamford CT + NY desks"),
 "Samuel A. Ramirez & Co.": dict(r="unknown", d=["cash_eq", "rates", "credit"], p="nyc",
    s27="EXPECTED: 2027 cycle not open (2026 closed)", elig="unknown: gate not stated", loc="NYC HQ"),
 "Maxim Group": dict(r="live_unclear", d=["cash_eq", "other"], p="nyc",
    s27="POSTED, NOT OPEN: Summer 2027 rotational, apps through December", elig="CONDITIONAL: rising juniors 'may be considered', seniors first", loc="NYC Midtown HQ"),
 "Wolfe Research": dict(r="expected_open", d=["cash_eq"], p="nyc",
    s27="EXPECTED: summer internship + Ascend (sophomores) + Jan onsite", elig="likely YES: 'open to all undergraduate students'", loc="NYC HQ"),
 # ---- bucket e: AI / ML trading
 "Engineers Gate": dict(r="live_unclear", d=["systematic"], p="non_us",
    s27="LIVE: QR intern HK (undergrad OK); NY seat Master's/PhD", elig="HK seat: undergrads admitted, no year stated. NY seat NO (graduate degree)", loc="NYC HQ; the open undergrad seat is HONG KONG"),
 "PDT Partners": dict(r="out", d=["systematic"], p="nyc",
    s27="LIVE, none in scope (PhD QR; pure SWE/systems)", elig="NO in-scope seat", loc="NYC HQ"),
 "Quantbot": dict(r="unknown", d=["systematic"], p="nyc",
    s27="EXPECTED, OVERDUE ('check back in August')", elig="unknown: gate not published", loc="NYC HQ; Holmdel NJ + Greenwich CT"),
 "Voleon": dict(r="out", d=["systematic"], p="ny_office",
    s27="LIVE, none in scope (SWE grad 2028; PhD London)", elig="NO in-scope seat", loc="Berkeley HQ; NYC Voleon Securities"),
 "Numerai": dict(r="unknown", d=["systematic"], p="us_other",
    s27="UNREACHABLE (Wellfound 403)", elig="unknown", loc="San Francisco"),
 "Rebellion Research": dict(r="none_program", d=["other"], p="nyc",
    s27="NO FORMAL PROGRAM; not a trading desk", elig="n/a: no program", loc="NYC"),
 "Graviton Research Capital": dict(r="none_program", d=["systematic"], p="non_us",
    s27="NO US PROGRAM (India/SG grad roles)", elig="n/a: no intern program", loc="Gurugram HQ; NY claim uncorroborated"),
 "Qraft Technologies": dict(r="unknown", d=["systematic"], p="non_us",
    s27="UNKNOWN (Seoul board JS-only); no US program", elig="unknown", loc="Seoul only"),
 "GSR": dict(r="unknown", d=["crypto"], p="ny_office",
    s27="UNKNOWN (no intern; JS site)", elig="unknown", loc="London/SG/Zug; NY legal office"),
 "Wintermute": dict(r="none_program", d=["crypto"], p="ny_office",
    s27="NO INTERN PROGRAM (Graduate Algo Trader 2027, FT)", elig="n/a: grad role is 2027 grads", loc="London HQ; NY office (2025)"),
 "Keyrock": dict(r="unknown", d=["crypto"], p="ny_office",
    s27="UNKNOWN (no intern among 10 roles)", elig="unknown", loc="Brussels HQ; NY roles"),
 "Flowdesk": dict(r="unknown", d=["crypto"], p="ny_office",
    s27="Early Talent Program names NY, no NY seat posted; Paris algo intern LIVE", elig="unknown for NY; Paris seat states no year", loc="Paris HQ; NY via Early Talent Program"),
 "B2C2": dict(r="unknown", d=["crypto"], p="ny_office",
    s27="UNKNOWN (careers 404, no intern)", elig="unknown", loc="London HQ; NY sales office"),
 "Kalshi": dict(r="none_program", d=["pred"], p="nyc",
    s27="NO TRADING INTERN (Kalshi Trading LLC FT only)", elig="n/a: no trading intern", loc="NYC HQ"),
 "Polymarket": dict(r="unknown", d=["pred"], p="nyc",
    s27="UNKNOWN (no intern among 63 roles)", elig="unknown", loc="NYC HQ"),
 "Aquatic Capital Management": dict(r="live_no", d=["systematic"], p="chicago",
    s27="LIVE: QR intern Summer 2027", elig="NO: grad Fall 2027-Summer 2028", loc="CHICAGO / London (relocation)"),
}

# Garda's research object did not survive the stall. Rebuilt from this run's own records:
# adv1.json (Item 5.A) and the four role files re-verified first-party 2026-10-09.
GARDA = {
    "firm": "Garda Capital Partners", "legal_name": "GARDA CAPITAL PARTNERS (CRD 282439)", "bucket": "b",
    "hq": "Wayzata, MN (Form ADV)", "ny_presence": "NY on-site trading-analyst intern seats (role files)",
    "headcount": 224, "headcount_scope": "SEC-registered adviser entity, Form ADV Part 1A Item 5.A",
    "headcount_source_url": "https://reports.adviserinfo.sec.gov/reports/ADV/282439/PDF/282439.pdf",
    "headcount_quote": "Item 5.A: 224 employees (Annual Amendment, 2026-03-27)", "headcount_confidence": "high",
    "tier": "B", "desks": "Fixed-income relative value: Rates, Credit and Mortgages trading-analyst intern seats; Trading Assistant intern (Wayzata)",
    "ml_heavy": False, "ml_evidence": "", "careers_url": "https://job-boards.greenhouse.io/gardacp",
    "ats": "Greenhouse (gardacp)", "s2027_status": "LIVE",
    "postings": [
        {"title": "Trading Analyst Intern, Rates", "url": "https://job-boards.greenhouse.io/gardacp/jobs/4934006004", "req_id": "4934006004", "location": "New York (on-site)", "close": "rolling", "eligibility_verbatim": "Pursuing a Bachelor's or Master's Degree in finance, economics, etc.", "notes": "role file garda-rates-trading-analyst-intern-s2027.md, packet drafted"},
        {"title": "Trading Analyst Intern, Credit", "url": "https://job-boards.greenhouse.io/gardacp/jobs/6163540004", "req_id": "6163540004", "location": "New York (on-site)", "close": "rolling", "eligibility_verbatim": "Pursuing a Bachelor's or Master's Degree in finance, economics, etc.", "notes": "role file garda-credit-trading-analyst-intern-s2027.md, packet drafted"},
        {"title": "Trading Analyst Intern, Mortgages", "url": "https://job-boards.greenhouse.io/gardacp/jobs/6179468004", "req_id": "6179468004", "location": "New York (on-site)", "close": "rolling", "eligibility_verbatim": "stated: none", "notes": "role file garda-mortgages-trading-analyst-intern-s2027.md, watch by choice"},
        {"title": "Trading Assistant Intern", "url": "https://job-boards.greenhouse.io/gardacp/jobs/4308947004", "req_id": "4308947004", "location": "Wayzata, MN", "close": "", "eligibility_verbatim": "Pursuing or completed a Bachelor's degree in Finance, Economics, Business, or related field", "notes": "role file garda-trading-assistant-intern-s2027.md, watch"},
    ],
    "sophomore_programs": "none found", "hiring_model": "Greenhouse intern seats by desk, rolling",
    "notes": "Rebuilt: the research object for Garda was lost in the 600s stall. Every field here comes from adv1.json and the role files (re-verified first-party 2026-10-09).",
    "source_files": ["adv1.json", "areas/career/roles/garda-*.md"],
}

# ADV adds -> research firm. 'use' means the ADV figure is the firm's figure (already folded or to
# fold); 'scope' means a different entity of the same group (do not replace); 'false' = name collision.
ADV_MAP = {
    ("adv1.json", "Graham"): ("Graham Capital Management", "use"), ("adv1.json", "Tudor"): ("Tudor Investment Corporation", "use"),
    ("adv1.json", "Hudson Bay"): ("Hudson Bay Capital", "use"), ("adv1.json", "Caxton"): ("Caxton Associates", "use"),
    ("adv1.json", "Alphadyne"): ("Alphadyne Asset Management", "use"), ("adv1.json", "Silver Point"): ("Silver Point Capital", "use"),
    ("adv1.json", "Diameter"): ("Diameter Capital Partners", "use"), ("adv1.json", "Element"): ("Element Capital Management", "use"),
    ("adv1.json", "Kepos"): ("Kepos Capital", "use"), ("adv1.json", "Pharo"): ("Pharo Management", "use"),
    ("adv1.json", "Crabel"): ("Crabel Capital Management", "use"), ("adv1.json", "Engineers Gate"): ("Engineers Gate", "use"),
    ("adv1.json", "PDT"): ("PDT Partners", "use"), ("adv1.json", "Quantbot"): ("Quantbot", "use"),
    ("adv1.json", "Voleon"): ("Voleon", "use"), ("adv1.json", "Numerai"): ("Numerai", "use"),
    ("adv1.json", "Rebellion"): ("Rebellion Research", "use"), ("adv1.json", "Teza"): ("Teza Technologies", "use"),
    ("adv1.json", "Rokos"): ("Rokos Capital Management", "use"), ("adv1.json", "Garda"): ("Garda Capital Partners", "use"),
    ("adv3.json", "Garda ok"): ("Garda Capital Partners", "use"), ("adv3.json", "Caxton USA"): ("Caxton Associates", "use"),
    ("adv3.json", "Wolverine"): ("Wolverine Trading", "scope"), ("adv2.json", "Old Mission"): ("Old Mission", "scope"),
    ("adv2.json", "Headlands"): ("Headlands Technologies", "false"), ("adv2.json", "Radix"): ("Radix Trading", "false"),
    ("adv2.json", "Castleton"): ("Castleton Commodities International (CCI)", "false"),
    ("adv2.json", "Seven Eight"): (None, "false"),
    ("adv-ai-adds.json", "Aquatic"): ("Aquatic Capital Management", "use"), ("adv-ai-adds.json", "Vatic"): ("Vatic Labs", "inactive"),
    ("adv-hf-adds.json", "Brigade"): ("Brigade Capital Management", "use"), ("adv-hf-adds.json", "Kirkoswald"): ("Kirkoswald", "use"),
    ("adv-hf-adds.json", "Bracebridge"): ("Bracebridge Capital", "use"), ("adv-hf-adds2.json", "Ellington"): ("Ellington Management Group", "use"),
    ("adv-hf-adds2.json", "KirkoswaldUK"): ("Kirkoswald", "use"), ("adv-hf-adds3.json", "Sculptor"): ("Sculptor Capital", "use"),
}

def canon(n): return ALIAS.get(n, n)

def conf_label(f):
    src = (f.get("headcount_source_url") or "")
    c = str(f.get("headcount_confidence") or "").lower()
    if f["firm"] == "Vatic Labs": return "ADV 2024, registration inactive"
    if "adviserinfo.sec.gov" in src: return "ADV 5A" if c in ("high", "stated") else "ADV 5A, partial scope"
    if c in ("stated", "high"): return "stated (own site)"
    if c in ("estimated", "medium"): return "estimated"
    return "unsourced"

def main():
    merged, order = {}, []
    for fn in FILES:
        for rec in json.load(open(os.path.join(HERE, fn), encoding="utf-8")):
            key = canon(rec["firm"])
            if key not in merged:
                rec = dict(rec); rec["firm"] = key; rec["source_files"] = [fn]; rec["also_in"] = []
                merged[key] = rec; order.append(key)
            else:
                prim = merged[key]
                prim["source_files"].append(fn)
                prim["also_in"].append({"file": fn, "bucket": rec.get("bucket"), "s2027_status": rec.get("s2027_status"),
                                        "headcount": rec.get("headcount"), "headcount_confidence": rec.get("headcount_confidence"),
                                        "careers_url": rec.get("careers_url"), "notes": rec.get("notes")})
                seen = {(p.get("req_id") or p.get("url")) for p in prim.get("postings") or []}
                for p in rec.get("postings") or []:
                    if (p.get("req_id") or p.get("url")) not in seen:
                        prim.setdefault("postings", []).append(p)
    merged["Garda Capital Partners"] = GARDA; order.append("Garda Capital Partners")

    # ADV fold-in: record every ADV hit against its research firm; replace a headcount only when the
    # ADV covers the same entity AND the research figure is not already ADV-sourced.
    adv_log = []
    for (fn, k), (firm, kind) in ADV_MAP.items():
        a = json.load(open(os.path.join(HERE, fn), encoding="utf-8")).get(k, {})
        line = {"adv_file": fn, "adv_key": k, "adv_name": a.get("name"), "employees_5A": a.get("employees_5A"),
                "scope_status": a.get("scope"), "pdf": a.get("pdf"), "firm": firm, "kind": kind}
        adv_log.append(line)
        if firm in merged:
            f = merged[firm]
            f.setdefault("adv_checks", []).append(line)
            already = "adviserinfo.sec.gov" in (f.get("headcount_source_url") or "")
            if kind == "use" and not already and a.get("employees_5A"):
                f["headcount_prior"] = f.get("headcount"); f["headcount"] = int(a["employees_5A"])
                f["headcount_source_url"] = a["pdf"]; f["headcount_confidence"] = "high"
                f["headcount_quote"] = "Item 5.A: %s (%s)" % (a["employees_5A"], a.get("filing_stamp"))
                line["replaced"] = True
    # Vatic: the only ADV is an inactive 2024 registration -> keep 40 but mark it stale.
    merged["Vatic Labs"]["headcount_confidence"] = "estimated"

    dropped, removed, firms = [], [], []
    for key in order:
        f = merged[key]
        if key in DROP_OVER_500:
            dropped.append({"firm": key, "bucket": f.get("bucket"), "headcount": f.get("headcount"), "reason": DROP_OVER_500[key],
                            "source_url": f.get("headcount_source_url"), "note": f.get("notes")}); continue
        if key in REMOVED:
            removed.append({"firm": key, "bucket": f.get("bucket"), "reason": REMOVED[key], "source_url": f.get("headcount_source_url") or f.get("careers_url")}); continue
        c = CLASS.get(key) or (f if set(f.get("source_files", [])) & SELF_CLASSED else CLASS[key])
        f.update(r=c["r"], d=c["d"], p=c["p"], s27=c["s27"], elig=c["elig"], loc=c["loc"])
        f["tier_norm"] = {"A": "A", "B": "B"}.get(str(f.get("tier")), "?")
        f["conf_norm"] = conf_label(f)
        f["bucket_name"] = BUCKET_NAME[f["bucket"]]
        firms.append(f)
    missing = [k for k in CLASS if k not in {f["firm"] for f in firms}]
    assert not missing, missing
    json.dump(firms, open(os.path.join(HERE, "firms-in.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    json.dump({"dropped_over_500": dropped, "removed": removed, "adv_log": adv_log},
              open(os.path.join(HERE, "firms-dropped.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("firms in:", len(firms), "| dropped >500:", len(dropped), "| removed:", len(removed))
    print("ADV replacements:", [l["firm"] for l in adv_log if l.get("replaced")] or "none")

if __name__ == "__main__":
    main()
