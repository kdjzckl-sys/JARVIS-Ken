import csv
H = "company,industry,hq_city,hq_state,revenue_band,headcount,decision_maker_name,title,phone,phone_confidence,linkedin_url,twitter,instagram,referral_intro_path,referral_mutuals,email_pattern,email_confidence,sms_consent,signal,signal_source,fit,signal_score,reachability,notes,signal_date".split(",")
rows = [
 dict(company="Presti & Naegele Accounting & Advisory Services", industry="Accounting", hq_city="New York", hq_state="NY",
  revenue_band="(inference) $8M-$12M from headcount", headcount="60+ ('60+ skilled professionals', pntax.com; 56 named on team + leadership pages)",
  decision_maker_name="Andrew Presti", title="Founder & Senior Managing Partner", phone="(212) 736-0055", phone_confidence="main-line",
  sms_consent="no",
  signal="Posted 'Manager of Practice Operations' ($90-135k) on 2026-10-08: firm-wide capacity planning, KPI dashboards in Power BI, automation, and 'explore how AI can be used across current workflows'",
  signal_source="https://www.linkedin.com/jobs/view/manager-of-practice-operations-at-presti-naegele-accounting-and-advisory-services-4477194280",
  fit="4", signal_score="5", reachability="3", signal_date="2026-10-08",
  notes="OPS BUYER = Jennifer Seagrave Presti, Chief Operating Officer (joined 2023; single-source, pntax.com/our-leadership) - the new practice-ops hire likely reports to her; ask for her by name. Andrew Presti corroborated by pntax.com/our-leadership + RocketReach (third-party). Offices: 225 W 35th St NYC (HQ), Syosset LI (same main line), Stamford CT (203) 356-1061. Est. 1982. Attest work sits in sister firm PGRW PLLC (same address, owned by the CPA partners) = alternative-practice structure, not a sponsor; acquired/merger/PE search 0 hits. In-house IT Manager (Gaetano Saladino) + Sys Admin, no AI team - the posting is them starting one. Hook: pitch the diagnostic as the new hire's first 90 days, before the hire lands. No email or /in/ found - left for bosch."),
 dict(company="EOS Accountants LLP", industry="Accounting", hq_city="Teaneck", hq_state="NJ",
  revenue_band="(inference) $25M-$45M from headcount", headcount="~170-190 (firm homepage ~170; firm outline page ~190 across 8 offices; LinkedIn 51-200)",
  decision_maker_name="Masanobu Tsuchiya", title="Co-Lead Managing Partner", phone="(201) 836-3710", phone_confidence="main-line",
  sms_consent="no",
  signal="ADP req 1107 'Talent Acquisition Manager - Teaneck' ($80-90k, management) posted ~2026-10-01 (ADP '14 days ago' on 2026-10-15): 'design efficient recruiting processes', 'review vendor contracts and recruitment tools'; one of 7 open reqs across offices",
  signal_source="https://workforcenow.adp.com/mascsr/default/mdf/recruitment/recruitment.html?cid=718bf70e-995a-4c45-a33d-223661851172&ccId=19000101_000001&type=JS&lang=en_US&jobId=596700",
  fit="3", signal_score="3", reachability="3", signal_date="2026-10-01",
  notes="SIGNAL DATE APPROXIMATE (ADP relative date). Signal is a talent-acquisition seat, not ops/IT - graded medium. Co-Lead MP Shinji Koyama (tax) is the second DM (single-source); Tsuchiya (audit) corroborated by eosllp.com/about-eos/staff-list/ + outline page + Crunchbase snippet. HQ 500 Frank W. Burr Blvd, Teaneck (eosllp.com/about-eos/office/); alt line (201) 836-5873. 8 offices (NJ HQ, Atlanta, Novi MI, Rolling Meadows IL, Houston, Santa Clara, Torrance, Honolulu) + Tokyo member company. Independent partnership: 2020-11-30 alliance with ES Next Audit / ESN Tax (Japan) states all three stay independent; no PE/merger hit. Niche = Japanese-owned US subsidiaries, bilingual staff hiring across all offices. No COO/IT seat on 34-person management list; recruiting reports to an unnamed HR Director - ask for HR Director as the operating buyer. Hook: recruiting + client intake automation across 8 offices. No email or /in/ found."),
 dict(company="Schultheis & Panettieri, LLP", industry="Accounting", hq_city="Hauppauge", hq_state="NY",
  revenue_band="(inference) $8M-$15M from headcount", headcount="36+ partners/directors/managers named on snpcpa.com/people/ (total staff not published; posting says 'growing midsize CPA firm')",
  decision_maker_name="Vincent F. Panettieri", title="Co-Managing Partner", phone="(631) 273-4778", phone_confidence="main-line",
  sms_consent="no",
  signal="Two staff reqs posted the same day 2026-10-14 (Accountant-Tax/Audit, Hauppauge; Auditor-Accountant, Floral Park) for a 'growing midsize CPA firm' across 3 offices - capacity strain, staff-level only",
  signal_source="https://www.linkedin.com/jobs/view/accountant-tax-audit-at-schultheis-panettieri-llp-4479585418",
  fit="3", signal_score="2", reachability="3", signal_date="2026-10-14",
  notes="WEAK SIGNAL (staff hiring, not an ops seat). DMs single-source: Co-Managing Partners Vincent F. Panettieri and Peter M. Murray (snpcpa.com/people/). Offices Hauppauge NY (HQ), Floral Park NY, Iselin NJ. Niche: payroll-compliance audits for labor unions and their benefit funds - heavy document intake. Runs an in-house IT arm (snpitg.com: Sage ERP, managed IT, software dev; IT director Justin Katulka) - not an AI seller, but pitch AI-assisted audit document intake as an add-on to their IT shop, not infrastructure. No PE/merger hit. Second Floral Park req: linkedin.com/jobs/view/4479595005. No email or /in/ found."),
 dict(company="BKC, CPAs, PC", industry="Accounting", hq_city="Flemington", hq_state="NJ",
  revenue_band="not found", headcount="50-249 (NJBIZ 2026 Best Places to Work Medium category; LeadIQ ~76, scraped; 38 exec+manager names on bkc-cpa.com/about-bkc/team/)",
  decision_maker_name="Joseph M. Carducci", title="President", phone="(908) 782-7900", phone_confidence="main-line",
  sms_consent="no",
  signal="(inference) Paro posted a Senior Tax Accountant role 2026-08-26 (earlier copy 2026-07-23) for an unnamed 'Top 400' firm, Flemington preferred / Woodstown considered, 'currently expanding its tax practice' - the office pair matches only BKC; tax-production hire, not ops",
  signal_source="https://www.purpose.jobs/discover/companies/paro-2/jobs/91242843-senior-tax-accountant",
  fit="4", signal_score="2", reachability="3", signal_date="2026-08-26",
  notes="Carried from the 2026-10-14 first pass; signal upgraded from none to a weak, INFERRED hiring signal (client not named in the posting). SINGLE-SOURCE + DATED TITLE: Carducci listed first on the Executive Team page (no titles printed); 'President' comes from the Dec 2021 Hodakowski merger release (pr.com/press-release/850667) - confirm on the call. Careers page also lists Tax Manager + Senior Accountant (undated); recruiting contact Emily Carducci. Woodstown office (856) 769-0707. Serial small acquirer (Colantano; Hodakowski & Hodakowski 2021); BDO Alliance = referral alliance, not ownership; no PE. In-house IT services line - pitch tax workflow capacity, not infrastructure. No email (obfuscated) or /in/ - left for bosch."),
]
with open("JARVIS/wiki/raw/agents/bmw/2026-10-14-njny-accounting.csv","w",newline="",encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=H); w.writeheader()
    for r in rows: w.writerow({k: r.get(k,"") for k in H})
print("ok", len(rows))
