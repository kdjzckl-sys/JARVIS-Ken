import csv
H = "company,industry,hq_city,hq_state,revenue_band,headcount,decision_maker_name,title,phone,phone_confidence,linkedin_url,twitter,instagram,referral_intro_path,referral_mutuals,email_pattern,email_confidence,sms_consent,signal,signal_source,fit,signal_score,reachability,notes,signal_date".split(",")
PE = "Private Equity (lower-middle-market sponsor)"
BL = ["", "", "", "", "", ""]  # twitter, instagram, referral_intro_path, referral_mutuals, email_pattern, email_confidence
R = [
 ["LoneTree Capital", PE, "New York", "NY", "~$229M private-fund gross assets (ADV)", "12 (ADV Item 5A, 2026-09-01 roster)", "Matt Koven", "Managing Partner", "(212) 844-9150", "verified", "https://www.linkedin.com/in/matt-koven-94b01037/"] + BL + [""] +
 ["Named Gerald Castaldo (ex-H.I.G.) Partner on 2026-01-07 while preparing a second fund after deploying ~70% of the $200M LoneTree I across 7 platforms.",
  "https://www.businesswire.com/news/home/20260107179403/en/LoneTree-Welcomes-Gerald-Castaldo-as-Partner ; https://pulse2.com/lonetree-capital-names-gerald-castaldo-partner-as-firm-prepares-for-next-growth-phase", 4, 4, 5,
  "DM corroborated: lonetreecap.com team page + BusinessWire/Pulse2 name Koven as Managing Partner. Phone (212) 844-9150 = ADV Item 1-F and Koven's direct line published on the team page (site main line is 212-844-9589; differs from ADV). 320 Park Ave 34th Fl, NY 10022 (site privacy page says ZIP 10023). li: team-page. Alt: Robyn Drost (Director, Operations; outside title family). Fit: 7 platforms and fund II prep on a 3-person ops bench = integration tracking and LP reporting need. Signal date read from YYYYMMDD in the BusinessWire URL (page 403s). (no email found)",
  "2026-01-07"],
 ["Astara Capital Partners", PE, "New York", "NY", "~$780M private-fund gross assets (ADV)", "19 (ADV Item 5A, 2026-09-01 roster)", "Chris Curti", "Operating Partner", "(917) 331-7013", "main-line", ""] + BL + [""] +
 ["Acquired Dynatec Systems (industrial wastewater platform) on 2026-08-13 and expanded its operating-partner bench (Human Capital Operating Partner, two operations associates) on 2026-03-10.",
  "https://www.themiddlemarket.com/latest-news/astara-capital-partners-acquires-dynatec-systems-2 ; https://pulse2.com/astara-capital-partners-expands-operating-partner-team-with-human-capital-hire-and-operations-associates/amp/", 5, 5, 3,
  "DM corroborated: astaracapital.com/team + Pulse2 2026-03-10 names Curti Operating Partner. Phone (917) 331-7013 = ADV Item 1-F only; site contact page lists only (609) 529-0199 under Jeffrey Gerdes (Head of BD, new deals inquiries): MISMATCH and not a main line. 550 Fifth Ave 10th Fl, NY 10036 (matches ADV). Dynatec date from Middle Market headline/Fundz (page 403s; some feeds show 2026-08-17, day unconfirmed). li: none (team page links none). Alt: Athos Zakou (CFO/CCO/COO), Chad Barton (Operating Partner), Tej Dhond (VP, Portfolio Operations). Fit: ops-led model with a dedicated portfolio-ops bench and a fresh platform just closed. (no email found)",
  "2026-08-13"],
 ["Dominus Capital", PE, "New York", "NY", "~$1.7B private-fund gross assets (ADV)", "14 (ADV Item 5A, 2026-09-01 roster)", "E. Mac Bridger", "Operating Partner", "(212) 784-5440", "main-line", ""] + BL + [""] +
 ["Closed oversubscribed Fund IV at over $640M on 2026-04-13 (firm now ~$1.9B AUM).",
  "https://www.vcaonline.com/news/2026041322/dominus-capital-closes-oversubscribed-fund-iv/", 4, 5, 4,
  "DM corroborated weakly: dominuscap.com/our-team/ plus third-party profiles (Mergr, ZoomInfo, Zonebourse list Bridger as Dominus Operating Partner); no press release naming him. Phone (212) 784-5440 = ADV Item 1-F and site team page (match). 1325 Ave of the Americas 26th Fl, NY 10019 (aggregators show old 135 W 50th St). li: none. Alt: Lynn J. Horn (CFO); Kent M. Stemper and Bobby Brennan (Operating Partners; Brennan not on fetched team page). Scale is upper end of lower-middle-market. Fit: fresh $640M fund, 5+ operating partners, 2026 deployment cycle. (no email found)",
  "2026-04-13"],
 ["Bridge Growth Partners", PE, "New York", "NY", "~$407M private-fund gross assets (ADV)", "11 (ADV Item 5A, 2026-09-01 roster)", "Alison Catchpole", "Chief Financial Officer and Chief Compliance Officer", "(212) 560-1170", "main-line", ""] + BL + [""] +
 ["Closed a $790M single-asset continuation vehicle for Solace on 2026-05-05 (first investment of new flagship Bridge Growth Partners III) and named Prosper Vignone Senior Principal on 2026-07-07 (sourcing, execution, portfolio oversight).",
  "https://pulse2.com/bridge-growth-partners-closes-790-million-continuation-vehicle-for-solace/amp/ ; https://www.willkie.com/news/2026/05/willkie-advises-bridge-growth-partners-on-790-million-continuation-vehicle-for-solace ; https://www.vcaonline.com/news/2026070721/bridge-growth-partners-expands-investment-team-with-addition-of-prosper-vignone-as-senior-principal/", 4, 4, 4,
  "single-source (bridgegrowthpartners.com/people lists CFO/CCO; Wikipedia repeats the title, not independent). No ops-partner seat on team page. Phone (212) 560-1170 = ADV Item 1-F and site contact page (match). 250 W 55th St Ste 1604, NY 10019 (press-release address 510 Madison is stale). Team page 19 incl. 6 Executive Partners. li: none. Alt: Tom Manley (Partner), Alok Singh (CEO/CIO). Technology sponsor, not a classic LMM buyout shop. Fit: new Fund III, growing deal team, CV-heavy so LP reporting load is high. Signal date for hire read from YYYYMMDD in VCA URL. (no email found)",
  "2026-07-07"],
 ["CCMP Growth Advisors", PE, "New York", "NY", "~$819M private-fund gross assets (ADV)", "14 (ADV Item 5A, 2026-09-01 roster)", "Greg Feig", "Managing Director & Chief Financial Officer", "(212) 600-9600", "main-line", ""] + BL + [""] +
 ["Portfolio company Airo Mechanical acquired Legrande's Enterprises in August 2026 (first add-on with CCMP Growth); Decks & Docks add-ons in March and June 2026 (MONTH-ONLY dates).",
  "https://www.ccmpgrowth.com/news", 3, 3, 4,
  "single-source (ccmpgrowth.com/team + ccmpcapital.com bio; MarketScreener lists him but is not independent). No ops partner on team page; CFO is ops-adjacent and handles investor reporting. Phone (212) 600-9600 = ADV Item 1-F (both CCMP registrants) and site contact page. 1 Rockefeller Plaza 16th Fl, NY 10020. Signal is month-only (August 2026), stored as 2026-08-01. li: none (WebSearch returned no linkedin.com/in hit). Alt: Mark McFadden and Joe Scharfenberger (Co-Managing Partners). Sister registrant CCMP Capital Advisors ($2.2B, 13 emp) not listed separately. Fit: roll-up portfolio (Decks & Docks, Airo, Omnia) with repeated add-ons. (no email found)",
  "2026-08-01"],
 ["Cartesian Capital Group", PE, "New York", "NY", "~$863M private-fund gross assets (ADV)", "24 (ADV Item 5A, 2026-09-01 roster)", "Peter Yu", "Managing Partner", "(212) 461-6363", "main-line", ""] + BL + [""] +
 ["Invested in UK nail-salon chain Townhouse at a GBP 130M valuation (reported 2026-03-17).",
  "https://beautymatter.com/articles/townhouse-will-fuel-starbucks-style-expansion-with-new-investment ; https://britbrief.co.uk/business/acquisitions/townhouse-nail-salons-get-130m-investment-for-expansion.html", 3, 3, 4,
  "DM corroborated: cartesiangroup.com/about + AlTi Global people page and 2022 BusinessWire call Yu founder and Managing Partner. No ops/CFO/COO seat on team page. Phone (212) 461-6363 = ADV Item 1-F and site (labeled Main; match). 505 Fifth Ave 15th Fl, NY 10017; offices abroad (Shanghai, Sao Paulo, Vienna, Warsaw, Bucharest, Bermuda) but HQ is NY. Cross-border emerging-markets control sponsor, NOT classic US LMM; weakest fit of the set. Press attributes the deal to 'Cartesian Capital'; no Cartesian release found. li: none. Alt: Beth Michelson (Partner), Nam Trinh (MD). (no email found)",
  "2026-03-17"],
]
# column order: ...,phone_confidence,linkedin_url, twitter, instagram, referral_intro_path, referral_mutuals, email_pattern, email_confidence, sms_consent, signal...
# BL has 6 blanks (twitter..email_pattern?) -> need 7 blanks: twitter,instagram,intro,mutuals,email_pattern,email_confidence,sms_consent
with open(r"C:\Users\lionelke\Downloads\JARVIS\runtime\bmw-r1\B.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(H)
    for r in R:
        assert len(r) == len(H), (r[0], len(r))
        w.writerow(r)
open(r"C:\Users\lionelke\Downloads\JARVIS\runtime\bmw-r1\B.csv", "rb").read().decode("ascii")
print("ok", len(R))
