import csv, sys
sys.stdout.reconfigure(encoding='utf-8')
H = "company,industry,hq_city,hq_state,revenue_band,headcount,decision_maker_name,title,phone,phone_confidence,linkedin_url,twitter,instagram,referral_intro_path,referral_mutuals,email_pattern,email_confidence,sms_consent,signal,signal_source,fit,signal_score,reachability,notes,signal_date".split(',')
IB = "Investment Banking (boutique M&A advisory)"
rows = [
 ["Berkshire Global Advisors", IB, "New York", "NY", "not disclosed",
  "26 (firm team page berkshireglobal.com/team; 4 offices NY/SF/London/Sydney)",
  "Julie Mitchell", "Chief Operating Officer", "+1 212 207 1000", "main-line", "", "", "", "", "", "", "", "",
  "Six exclusive-advisor mandates posted in-window: Spire Investment Partners 2026-10-01, Ironbark Financial 2026-09-28, ORIX USA 2026-09-24, Bennelong Funds 2026-09-16, Spire Partners + Venturi Private Wealth 2026-07-09. Asset/wealth-mgmt M&A velocity with a 26-person team = CIM/buyer-list/diligence-tracker load.",
  "https://berkshireglobal.com/transactions/berkshire-global-advisors-acted-as-exclusive-financial-advisor-to-spire-investment-partners/ ; https://berkshireglobal.com/transactions/berkshire-global-advisors-acted-as-exclusive-financial-advisor-to-ironbark-financial-group/ ; https://berkshireglobal.com/transactions/berkshire-global-advisors-acted-as-exclusive-financial-advisor-to-orix-usa/",
  5, 5, 4,
  "HQ 527 Madison Ave 3rd Fl NY 10022 (team page footer) = FINRA BrokerCheck main office (Berkshire Global Advisors LP, CRD 124180, 212-207-1000). DM single-source (firm team page, 'Operations' filter); no second source found. Alternates: Caleb Burchenal (Partner & Chief Accounting Officer), Rudy Sang (CTO), Maria Suarez (VP Business Development). Dates are the firm's own transaction-post dates. FINRA fined the BD $100k in Jan 2025 for supervision of outside accounts (context only). (no email found)",
  "2026-10-01"],
 ["Republic Capital Group", IB, "New York", "NY", "not disclosed",
  "22 (firm team page republiccg.com/team incl. 3 analysts + 1 associate; offices NY/Dallas/Chicago/Winter Park/Houston)",
  "Allie Mazzapica", "Vice President of Operations", "212-862-5050", "main-line", "", "", "", "", "", "", "", "",
  "Served as financial advisor to E.A. Buck Financial Services on a strategic minority investment from LNC Partners (PR Newswire, 2026-10-14). Same-quarter growth: Inc. 5000 2026, new Winter Park FL office led by Larry Goff, and a free virtual investment-banking internship program launched (firm press page).",
  "https://www.prnewswire.com/news-releases/republic-capital-group-advises-ea-buck-financial-services-on-strategic-minority-investment-from-lnc-partners-302909013.html ; https://republiccg.com/team/ ; https://republiccg.com/press/",
  5, 4, 4,
  "HQ 50 Rockefeller Plaza Ste 1250 NY 10020 (contact page; release dateline NEW YORK; BrokerCheck main office 50 Rockefeller Plaza, CRD 334963). Phone from firm site; BrokerCheck lists 832-980-3500 (Houston) as the BD business line. DM corroborated by 2 sources but title differs: team page = VP of Operations, the 10-14 release media contact = VP, Communications. Alternate: John Langston, Founder & CEO (team page + release quote). Firm email info@republiccg.com only. The virtual internship is a natural student opener. (no email found for DM)",
  "2026-10-14"],
 ["AEC Advisors", IB, "New York", "NY", "not disclosed",
  "29 (firm people page aecadvisors.com/about/people; NYC HQ + Miami Beach office)",
  "Tom Pomponio", "Chief Financial Officer", "917-547-3459", "verified", "https://www.linkedin.com/in/tpomponio/", "", "", "", "",
  "tpomponio@aecadvisors.com (first-initial+last @aecadvisors.com)", "verified", "",
  "Co-financial advisor (with BGL) to ENTACT on J.F. Lehman's sale of ENTACT to Ridgemont Equity Partners, announced 2026-08-04; firm deals page also lists 2026 lead sell-side role on Clearlake's acquisition of Qualus from New Mountain ($500M+). AEC-industry M&A + stock valuations + internal ownership transitions = valuation/ESOP-adjacent workflow.",
  "https://www.prnewswire.com/news-releases/jf-lehman--company-completes-sale-of-entact-302842697.html ; https://www.aecadvisors.com/investment-banking ; https://www.aecadvisors.com/team/tom-pomponio",
  5, 4, 5,
  "HQ 28 West 44th St Ste 815 NY 10036 (site footer) = BrokerCheck main office of AEC Transaction Services LLC (CRD 327839), whose BD line is 917-828-5498 (main-line alternate). DM direct line and email are published on the firm's own people page; LinkedIn linked from his bio page. CFO bio: 'overseeing and scaling the firm's financial operations, reporting'. Alternate: Joe Smetona, Co-Founder & Managing Partner, 917-547-3236, jsmetona@aecadvisors.com, linkedin.com/in/joseph-smetona-25645319/. Rosalba Ragusa = CCO & FINOP. DM single-source (firm site).",
  "2026-08-04"],
 ["MTS Health Partners", IB, "New York", "NY", "not disclosed",
  "73 (firm team endpoint: 14 partners/advisors, 46 bankers incl. 18 analysts + 12 associates, 13 operations)",
  "Dennis Conroy", "Partner, CFO, COO", "(212) 887-2100", "main-line", "", "", "", "", "", "", "", "",
  "Advised Santen on the divestiture of Advanced Vision Science to SpyGlass Pharma (closed 2026-10-01) and JCR on its JR-141 license with Italfarmaco (2026-10-02); the firm's 2026 transactions page lists 9 mandates, including Knox Lane / Cross Country Healthcare and CleanSlate / Spero Health.",
  "https://www.mtspartners.com/news-insights/spyglass-pharma-acquires-advanced-vision-science-inc-avs-securing-scalable-commercial-iol-supply-and-accelerating-lens-portfolio-expansion-capability/ ; https://www.mtspartners.com/transactions/ ; https://www.mtspartners.com/who-we-are/our-team/",
  4, 5, 4,
  "HQ 623 Fifth Ave 14th Fl NY 10022 (site) = BrokerCheck main office of MTS Securities LLC (CRD 104059, (212) 887-2100). Conroy's employment is corroborated by MarketScreener (MD at MTS since 2013); the CFO/COO title is firm-site only. Alternate ops seat: Kim Berlowitz, VP of Operations. Healthcare/life-sciences boutique with a built-out ops bench (13), so the pitch is analyst-capacity tooling, not an empty seat. (no email found)",
  "2026-10-01"],
]
w = csv.writer(open('cleared.csv', 'w', newline='', encoding='utf-8'), quoting=csv.QUOTE_ALL)
w.writerow(H)
for r in rows:
    assert len(r) == len(H), (r[0], len(r))
    w.writerow(r)
print(open('cleared.csv', encoding='utf-8').read())
