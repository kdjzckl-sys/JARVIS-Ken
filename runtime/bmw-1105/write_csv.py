import csv, io, os
ROOT = "C:/Users/lionelke/Downloads/JARVIS"
OUT = ROOT + "/JARVIS/wiki/raw/agents/bmw/2026-11-05-njny-ib-pe.csv"
H = ["company", "industry", "hq_city", "hq_state", "revenue_band", "headcount", "decision_maker_name", "title",
     "phone", "phone_confidence", "linkedin_url", "twitter", "instagram", "referral_intro_path", "referral_mutuals",
     "email", "email_pattern", "email_confidence", "sms_consent", "signal", "signal_source", "signal_date",
     "fit", "signal_score", "reachability", "notes"]
IB = "Investment Banking (boutique M&A advisory)"
PE = "Private Equity (lower-middle-market sponsor)"
R = [
    dict(company="TAG Financial Institutions Group", industry=IB, hq_city="New York", hq_state="NY", headcount="17 (team page; BrokerCheck 14 reps)",
         decision_maker_name="Steven Nigro", title="Managing Partner (BrokerCheck: CEO / FINOP)", phone="212-993-7430", phone_confidence="main-line",
         signal="FIG/insurance M&A tombstones dated Jul 2026 (Allied Trust; Taurus M&A) after May 2026 DPG/APCO; ~5 closes 2025 and 5+ in 2026 YTD on a 17-head team with no ops/finance/admin seat",
         signal_source="https://tagfingroup.com/transactions.html", signal_date="2026-07-01", fit="4", signal_score="3", reachability="4",
         notes="DM corroborated: team page + BrokerCheck directOwners (CRD 318850, legal name TAG Capital Partners LLC, 275 Madison Ave 30th Fl). Signal date is MONTH-LEVEL, derived from tombstone image filenames - say 'this summer', not a date. BrokerCheck main office number is 212-993-7400; the site prints 7430. Co-lead Kieran Pinney, Managing Partner. No ops seat on a 17-person roster = the DAK pattern (workflow pain has no owner). Site email is info@ only. Opener: Acquisition Network M&A-sourcing internship."),
    dict(company="Northern Edge Advisors", industry=IB, hq_city="New York", hq_state="NY", headcount="21 (team page; BrokerCheck 10 reps)",
         decision_maker_name="Paul Daitz", title="Founder and Chief Executive Officer", phone="212-520-8288", phone_confidence="main-line",
         signal="Named finalist in multiple categories, 2026 M&A Advisor Awards (11th straight year) - soft signal, not a deal or hire",
         signal_source="https://northernedgeadvisors.com/northern-edge-advisors-named-finalist-in-multiple-categories-at-2026-ma-advisor-awards/", signal_date="2026-10-05",
         fit="4", signal_score="2", reachability="4",
         notes="BrokerCheck: NORTHERN EDGE CAPITAL ADVISORS LLC, CRD 151615, 747 Third Ave 27th Fl. DM corroborated: team page + BrokerCheck (Daitz CEO; Goldsmith President). Better buyer is likely Philip Gavey, COO (NY; single-source team page); Lyn Culpepper, Senior Finance Manager, owns accounting/HR/office. An ops owner exists, so pitch execution tooling (CIM drafting, buyer lists, diligence tracker), not 'no owner'. Team spread NY / Fort Worth / Toronto / Ohio. Deal tiles undated - do NOT cite Burton Energy/Willdan. Alt lines 212-580-8000, 877-592-3343."),
    dict(company="Management Planning, Inc. (MPI)", industry="Investment Banking (ESOP/valuation advisory)", hq_city="Princeton", hq_state="NJ", headcount="25 (senior-team count on Our Firm page; total not stated)",
         decision_maker_name="Daniel M. Kerrigan, CFA, ASA", title="President", phone="212-390-8319", phone_confidence="verified",
         email="dkerrigan@mpival.com", email_confidence="verified",
         signal="MD William Murray named to Forbes Best-In-State CPAs 2026; Tax Notes article on QOF appraisals 2026-09-23 - recognition/publication, not a deal or hire",
         signal_source="https://mpival.com/resources/mpi-insights/", signal_date="2026-05-22", fit="3", signal_score="2", reachability="5",
         notes="HQ: 210 Carnegie Center Ste 103, Princeton NJ ('MPI Headquarters' on mpival.com/about-us/new-jersey/). Direct line + email are on Kerrigan's own bio page; the 212 number suggests he sits in the NYC office. Firm main line (609) 924-4200. DM is effectively single-source (first-party site; a ~2015 PRWeb 'MPI elects Kerrigan President' title seen, page 403). Not a BD or RIA - no SEC record. ESOP is NOT a listed service line (tax, financial-reporting, litigation valuation, fairness opinions, transaction advisory) - pitch valuation-report workflow automation. No COO/ops/admin seat listed. NJ alternates: Joseph Hassan MD (609) 955-5725 jhassan@mpival.com; Mark Lingerfield MD (609) 955-5738 mlingerfield@mpival.com."),
    dict(company="Safanad", industry=PE, hq_city="New York", hq_state="NY", headcount="31 (ADV Item 5.A)",
         decision_maker_name="Christopher Morris", title="Chief Financial Officer (finance, treasury, tax, operations, IT, HR)", phone="(212) 468-5600", phone_confidence="main-line",
         signal="New Operating Partner Gerry Lopez hired into the NY office to grow real estate, digital infrastructure and education platforms",
         signal_source="https://safanad.com/news/safanad-appoints-gerardo-gerry-lopez-as-a-new-operating-partner-further-enhancing-the-firms-investment-and-operational-capabilities", signal_date="2026-04-23",
         fit="3", signal_score="3", reachability="3",
         notes="ADV CRD 170969: NY principal office, ACTIVE, ADV filed 2026-10-28; Item 1-F(3) phone matches safanad.com/contact (505 Fifth Ave). DM SINGLE-SOURCE and CONTESTED: team page lists Morris as CFO, but theorg.com lists a different CFO ('Richard C.', since Feb 2022) - ask for the CFO by title first. Alternate: Gerry Lopez, Operating Partner (the signal itself). Shape caveat: multi-platform sponsor co-HQ New York + Riyadh incl. real estate, about 12 operating partners - upper end of the lane, not classic LMM."),
    dict(company="Four Points Capital Partners", industry=IB, hq_city="Ridgewood", hq_state="NJ", headcount="63 (BrokerCheck rep count, not payroll)",
         decision_maker_name="Michael C. Martino", title="Chief Executive Officer", phone="212-257-5240", phone_confidence="main-line",
         signal="name-only (no signal)", fit="3", signal_score="1", reachability="4",
         notes="BrokerCheck CRD 43149 main office 55A E. Ridgewood Ave, Ridgewood NJ (site also lists 99 Park Ave NYC as a main office - NJ/NY either way). Independent BD platform hosting affiliated banker teams (e.g. Urcan & Co.), not a single-team boutique. DM corroborated: BrokerCheck directOwners + 2018 press release. Dial the ops seat: Gene Ryan Murphy, Chief Operations Officer (BrokerCheck, single-source); also CFO John Gray, CCO Jeffrey Tooke. Pitch affiliate onboarding + deal tracking across a 63-rep platform. No 2026 deal or hire found."),
    dict(company="Delos Capital", industry=PE, hq_city="New York", hq_state="NY", headcount="12 (ADV Item 5.A, 2026-09-01 roster)",
         decision_maker_name="Matthew Constantino", title="Managing Partner", phone="(212) 257-4450", phone_confidence="main-line",
         signal="name-only (no signal)", fit="3", signal_score="1", reachability="3",
         notes="ADV CRD 170010: NY, ACTIVE, ADV filed 2026-03-31; site (120 Fifth Ave 3rd Fl) and ADV phone agree. DM corroborated: deloscap.com/team + Private Equity Wire (advisory-arm hires). Good shape: LMM control buyouts with add-ons (Le Sueur / LSI bought Craft Pattern & Mold Dec 2023; Onelife Fitness exit Oct 2024); Fund 2 raise mentioned undated. Day-to-day ops: Jillian Scheidler (no formal title) and accounting/tax: Eileen Kavanagh - neither in title family. Other MPs: Andrew Schweibold, Ari Lefkovits. At 12 heads the MP is the default buyer."),
]
buf = io.StringIO()
w = csv.DictWriter(buf, fieldnames=H, lineterminator="\n")
w.writeheader()
for r in R:
    assert r.get("company") and r.get("decision_maker_name") and r.get("phone") and r.get("hq_state") in ("NJ", "NY")
    w.writerow({k: r.get(k, "") for k in H})
tmp = OUT + ".part"
open(tmp, "w", encoding="utf-8", newline="").write(buf.getvalue())
os.replace(tmp, OUT)
back = list(csv.DictReader(open(OUT, encoding="utf-8")))
print("rows", len(back), "cols", len(back[0]), [(x["company"], x["hq_state"], x["phone"]) for x in back])
