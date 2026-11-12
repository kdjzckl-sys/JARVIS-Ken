import csv

ROOT = "C:/Users/lionelke/Downloads/JARVIS"
OUT = ROOT + "/JARVIS/wiki/raw/agents/bmw/2026-11-12-njny-ib-pe.csv"
H = ["company", "industry", "hq_city", "hq_state", "revenue_band", "headcount", "decision_maker_name", "title",
     "phone", "phone_confidence", "linkedin_url", "twitter", "instagram", "referral_intro_path", "referral_mutuals",
     "email", "email_pattern", "email_confidence", "sms_consent", "signal", "signal_source", "signal_date",
     "fit", "signal_score", "reachability", "notes"]
IB = "Investment Banking (boutique M&A advisory)"
PE = "Private Equity (lower-middle-market sponsor)"
PLAT = "Private Equity (buy-and-build services platform, SEC exempt reporting adviser)"

R = [
    dict(company="Galaxy Service Partners Holdings LLC", industry=PLAT, hq_city="New York", hq_state="NY",
         headcount="14 corporate (leadership page, 2026-11-12) + 10 acquired door/gate operating companies; consolidated payroll not published",
         decision_maker_name="Michael Aft", title="Chief Executive Officer", phone="201-566-7793", phone_confidence="main-line",
         signal="Acquired Central Door Solutions (WI) - 10th acquisition since 2025 launch and 4th of 2026 (AM/PM Door 2026-02-23, Sylvester's 2026-03-03, RCI Doors 2026-03-05); ServiceTitan named as the stack it integrates every new partner onto (2025-10-14)",
         signal_source="https://pulse2.com/galaxy-service-partners-acquires-central-door-solutions-in-10th-deal-since-launch/",
         signal_date="2026-09-08", fit="4", signal_score="4", reachability="3",
         notes="SEC ERA CRD 337230 / 802-134121, ERA-Active, principal office 450 Park Ave 25th Fl NY 10022 (adviserinfo API + 2026-11 ERA roster). Phone = ERA roster Main Office Telephone (ADV Item 1-F(3)), 201 area code although the office is NYC - ask for Aft or the ops seat by title. DM 2 sources: galaxyservicepartners.com/leadership + CEO quote in the Central Door release. Ops buyers on the same page: Brian Walker (CFO), Austin Keeley (VP of Operations), Kaitlyn Francis (VP of M&A), Chad Wolf (VP & Corporate Controller); co-founders Joe Delaney, Jordan Dubin, Sean Slazyk. Pitch = post-close integration + back-office consolidation across 10 owner-retained brands (site: 'we'll take care of the back-office work'). ServiceTitan is their field-service stack, not an AI team. No email/LinkedIn seen -> bosch. Opener: Acquisition Network M&A-sourcing internship."),
    dict(company="Brenton Point Capital Partners, LLC", industry=PE, hq_city="New York", hq_state="NY",
         headcount="12 (firm press: grew 7 to 12 in 2026; single source)",
         decision_maker_name="Gregory Martinsen", title="Chief Operating Officer, Chief Financial Officer & Chief Compliance Officer",
         phone="646-701-5000", phone_confidence="main-line",
         signal="2026 leadership build-out: Martinsen (COO/CFO/CCO, Schedule A from 02/2026), Evan Weinstein as Partner (2026-03-04), Jake Margolis VP Business Development to lead sourcing (2026-03-31); headcount 7 to 12. Add-on-led LMM control buyouts (Bobcat of Connecticut 2025-10, Continental Fuel Group, Merit Restorations, Easton Select)",
         signal_source="https://salestechstar.com/?p=260459", signal_date="2026-03-31", fit="4", signal_score="3", reachability="3",
         notes="SEC ERA CRD 332485 (802-131178), ADV filed 2026-05-08: Item 1-F(1) 12 East 49th St Ste 2216 NY 10017, Item 1-F(3) 646-701-5000 (Mon-Fri 9-5 ET). DM 2 sources: ADV Schedule A + themiddlemarket.com leadership-expansion headline (page 403, headline only). Fallback DM Timothy Hall, Managing Partner & Managing Member (Schedule A, 07/2024). Martinsen holds every ops hat in one seat on a 12-person sponsor - that is the buyer. Signal is Q1 2026, not H2; five-hire release is undated (search summary only). No email/LinkedIn seen -> bosch."),
    dict(company="Berenson & Company, LLC", industry=IB, hq_city="New York", hq_state="NY",
         headcount="17 BrokerCheck registered reps, 2 branches (CRD 28016); rep count not payroll",
         decision_maker_name="Jeffrey Berenson", title="Founder & Chief Executive Officer", phone="212-935-7676", phone_confidence="main-line",
         signal="Raymond James tech and services IB co-heads Brendan Ryan and Jon Steele reported joining as co-leaders with a ~50% stake to build out tech M&A advisory (Reuters, anonymous sources); arrival announced ~Aug 2026 - origination being added ahead of execution capacity",
         signal_source="https://whbl.com/2026/06/16/top-raymond-james-tech-bankers-jumping-to-merchant-bank-berenson-sources-say/",
         signal_date="2026-06-16", fit="4", signal_score="3", reachability="3",
         notes="HQ 667 Madison Ave NY 10065; phone on berensonco.com AND BrokerCheck main office (ACTIVE). Firm site lists no leadership, so DM rests on Reuters (founder) + Mergr (CEO) - aggregator-grade second source. Ops-seat alternate Michael Lewis (CFO/CCO per Mergr only - unconfirmed); Mohammed Ansari listed as President on Mergr - unconfirmed. Mergr direct dials not used (aggregator). Ownership is shifting to the incoming co-leaders - ask who owns ops before pitching. Pitch: CIM / buyer-list / tracker capacity as the tech practice scales. No email/LinkedIn seen -> bosch."),
]

with open(OUT, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=H)
    w.writeheader()
    for r in R:
        w.writerow({k: r.get(k, "") for k in H})
print("wrote", len(R), "rows ->", OUT)
