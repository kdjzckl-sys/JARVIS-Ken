import json
lead={"company":"ResinTech, Inc.","industry":"Ion-exchange resin manufacturing / water-treatment (family-owned operator, NMTC-funded)","hq_city":"Camden","hq_state":"NJ","revenue_band":"unknown (est. $50M-$150M; not sourced)","headcount":"~400 employees (Environment+Energy Leader, Mar 2025); 259 existing jobs retained + 100 new FT (NJCC Oct 2026)","decision_maker_name":"Jeffrey Gottlieb","title":"CEO","phone":"856-768-9600","phone_confidence":"main-line","phone_source":"https://www.resintech.com/contact-us/ (also Labcompare corporate profile)","linkedin_url":"","email":"","email_confidence":"","signal":"NJ Community Capital closed $15M New Markets Tax Credit financing 2026-10-22 for a 34,500 sf Camden plant addition: retain 259 jobs, add 100 FT positions","signal_date":"2026-10-22","signal_source":"https://igrownews.com/resintech-latest-news/","dm_sources":["https://igrownews.com/resintech-latest-news/","https://informedinfrastructure.com/post/resintech-inc-strengthens-executive-leadership-team-with-three-key-appointments"],"fit":4,"signal_score":4,"reachability":3,"notes":"Non-VC funded operator. DM title nuance: Larry Gottlieb is named President/chief technologist (2025 release, speaker bio) and may be the ops-side contact; founder Michael Gottlieb. Jeffrey = CEO in 2025 and Oct-2026 coverage. NMTC coalition page names Adam Zell CFO. Main-line only, gatekeeper likely. Headcount ~400 near the 500 cap. Dedupe CLEAR. Mfg expansion = scheduling/QA/inventory/dispatch ops fit."}
cuts=[
{"company":"Ascendia Pharmaceutical Solutions (NJEDA lease amendment, Oct 22 board book)","reason":"DUPE in dedupe corpus"},
{"company":"Hidden Gift Health / Nightingale NJ (Somerville)","reason":"7 employees, below 10 floor (NJEDA Sept delegated memo)"},
{"company":"JLD Tax & Accounting / JLD Tax Resolution (Union, NJ)","reason":"10 employees at floor, ops-light accounting practice; owner Jonathan Donenfeld single-source; phones found belong to related entities in Jersey City/Union City, not the NJEDA-memo entity; unverified"},
{"company":"Hm Fitness3 / The Exercise Coach Paramus; Shoreline Dance","reason":"4 and 1 employees, below floor"},
{"company":"Amneal Pharmaceuticals","reason":"enterprise, 840+ NJ employees"},
{"company":"Cranium AI, Elligint Health, Sena Health, AstraNu, TangGene, Princeton Critical Minerals, Urologic Health (NJIEF Oct 16 batch)","reason":"software/AI/biotech/medtech startups, in-house engineering or R&D, anti-ICP"},
{"company":"ChorusRx / GalenusCare (Mount Laurel)","reason":"no named DM, only a California PR number, sells proprietary medication-risk tech; Rittenhouse link unconfirmed"},
{"company":"Trenton Corrugated Products","reason":"signal is 2019, stale"},
{"company":"Reckitt Nutley","reason":"enterprise; Sept 16 signal"},
{"company":"Topspin Consumer Partners; FemHealth Ventures; 1435 Capital","reason":"firm-side signals outside window (Apr 2026, Dec 2025, Feb 2026), no named operating partner verified"},
{"company":"Novo Marble, Made Scientific, Source Wood, MCSC, Eve Nexus","reason":"near-miss rechecks not done; no in-window evidence found, budget spent on primary sweep"},
{"company":"fairlife / ESD pasta producer","reason":"fairlife is Coca-Cola owned enterprise; pasta producer unnamed in snippet, May 2026"}]
src=[
{"source":"NJEDA Oct 22 2026 board meeting book","url":"https://www.njeda.gov/october-22-2026-eda-board-meeting-book/","result":"1.27M-char PDF parsed; board items are bonds/tax credits/enterprise; delegated-authority memo had only micro-loans (1-10 emp). Ascendia (DUPE) only mid-size operator."},
{"source":"NJEDA Nov 16 2026 board book","url":"https://www.njeda.gov/board","result":"Not yet posted (meeting 11-16, after window)"},
{"source":"NJEDA press releases Oct10-Nov14","url":"https://www.njeda.gov/press-room/","result":"dry: Amneal, NJIEF startups, Lucy the Elephant, Aspire only"},
{"source":"ROI-NJ NJIEF startups Oct 19","url":"https://www.roi-nj.com/2026/10/19/politics/new-jersey-economic-development-authority-invests-16-5m-to-support-8-startups/","result":"8 startups, all software/biotech/medtech: dry"},
{"source":"NJ Community Capital / iGrow News (NMTC)","url":"https://igrownews.com/resintech-latest-news/","result":"1 lead: ResinTech"},
{"source":"ESD / governor.ny.gov Excelsior","url":"https://www.governor.ny.gov/","result":"no small-operator awards found in window; mostly May-Sep, enterprise"},
{"source":"AlleyWatch (one pass)","url":"https://alleywatch.com/","result":"dry: Oct 2026 top rounds fintech/AI/robotics/biotech; no Nov report found"},
{"source":"Firm side (VC fund closes / operating partner)","url":"https://www.vcaonline.com/","result":"dry in window"}]
json.dump({"leads":[lead],"cuts":cuts,"sources_swept":src},open("leads.json","w"),indent=1)
