---
area: career
owner: hunter
last_pass: 2026-10-08
last_verified: 2026-10-08
next_pass: 2026-10-09
board_status: live
roles_total: 167
queue_live: 5
queue_method: bin/career/queue_query.py --check PASS 2026-10-08 (manifest = top-5 query); bin/career/undated.py --check PASS (19 roles). Overdue revisits 0.
sweep_status: 2026-10-08 14:20 sweep read first. 65 "net-new" -> 0 entered the board (~19 already tracked; rest PhD/eng/full-time/class-of-2028). Drift - Bain 404 = closed (deadline passed); Future Founders 403 = bot wall (200 with browser UA), stays watch. cv REVIEW x3 all deliberate.
---

# Career - opportunity board

Hunter owns openings. Extro owns people. `belfort` owns interview prep once something converts.

---

# 0. THE ONLY NUMBER THAT MATTERS: **0 SUBMITTED**

**Blackstone Future Leaders and Piper Sandler Equity S&T both close TOMORROW, 10-09 (1 day).** NEA 10-16 (8), William
Blair 10-18 (10), Houlihan Lokey 10-19 (11). Five live items, every packet already built and reviewed.

Bain (10-05) and Deutsche Bank (10-07) closed this week with `applied:` empty. Before them: Goldman 10-04, Point72 10-01,
Amex 09-30, NY Fed 09-28. That is fourteen unactioned expiries. The board is not short of inventory.

---

# 1. BOARD

| Status | Count | Change today |
|---|---|---|
| Live queue (dated, <=5) | **5** | -Bain, -DB (closed); +William Blair (77), +Houlihan Lokey (82) |
| `open` | **37** | -2 (Bain, DB -> closed) |
| Deferred, dated, above cap | **7** | PGIM 10-21, Moelis 10-22, Citi 10-23 (no packet, blocked), TD 10-28, Evercore x2 11-15, KP 2027-01-31 |
| `watch` | **62** | Thrive revisit re-dated 10-22 (2027 cycle not posted) |
| `killed` | **31** | none new as files; sweep kills recorded below |
| `closed` | **26** | +Bain, +DB |
| `unverified` | 10 | - |
| `applied` | 1 | (Jane Street Bridge, a notification signup) |

**167 role files. 0 net-new entered the board this pass.**

## By lane, net of this pass (2026-10-08)
- **s-and-t:** Piper Eq S&T (83, 1 day) is the one compass-line application live. Blackstone (86) is a general sophomore
  programme. **Citi Early ID**: a Corporate Banking NY req posted today with "Applications close on October 23rd at 11:59 PM
  ET"; the Markets-track req still has not. Packet stays blocked to protect the 2-application cap.
- **ai:** nothing new. Every AI posting in the sweep is PhD, engineering, or new-grad.
- **pe-vc / founder-edge:** NEA (82, 10-16) in the queue. Thrive's 2027 cycle is still not posted (page shows the
  12-01-2025 deadline). DRW VC Analyst Intern stays killed: "graduating between December 2027 and June 2028".
- **sales / corp-dev:** empty. One web search found no dated sophomore corp-dev or sales programme. Nothing to add.

## Sweep kill list, 2026-10-08 (no role files; recorded so no pass re-sources them)
- **Already on board (not net-new):** DRW x6 (cohort killed 09-14), Point72 2027 Investment Services, Academy Coffee Chats
  2029, Micro-Intern IAP, Scale HFC fellows x5, Stripe Data Analyst Intern.
- **Class of 2028 (stated grad window) -> kill / revisit with the 2028 cycle:** IMC Quantitative Trader Intern + QR Intern
  (BS/MS) Summer 2027 ("graduating between September 2027 and July 2028"); DRW Quant Research ("December 2027 and August
  2028"); Databricks PM Intern Summer 2027 ("graduating in Fall 2027 or Spring 2028", CS/eng degree).
- **Experienced / graduated:** Point72 Fundamental Research Fellow, Canvas ("Undergraduate degree conferred in 2025 or
  2026"); Point72 AI Instructor (2+ yrs); Point72 Academy Experienced Professionals.
- **PhD / research / engineering:** Databricks PhD GenAI; IMC Deep Learning, Hardware, ML Eng, Quant Perf Eng, SWE, PhD QR,
  PhD Talent Community; Jump AI Research Eng x4, Data Eng, PhD QR, Systems x2, SWE, UI SWE; Point72 ML/QR interns x5; HRT
  FPGA + talent community; Stripe SWE intern/new-grad x6; Scale SWE new-grad/intern x5; Databricks SWE Winter.
- **Jump Campus Quantitative Trader (Intern) / QR UG/MS (Intern):** no class year stated; programme converts to full-time,
  brainteaser-heavy, edge fit low. ~45 -> not tracked as a file. Re-check if a sophomore track appears.
- IMC 2027 US Chess Academy Interest Form: an interest form, not a posting with a window (the ANZ edition is tracked separately in imc-chess-academy-anz-2026.md). Not tracked.

---

# 2. What this pass did

- Read `leads/latest.md` first. Fetched the 11 plausible net-new postings first-party (Greenhouse API); zero survived the
  class-year read.
- **Re-verified first-party:** Blackstone (10-09, Workday body), Piper Eq (10-09, Workday CXS endDate), William Blair (10-18,
  Greenhouse), HL (10-19, Workday CXS), PGIM Credit (10-21, Workday CXS), Moelis (page 200; 10-22 read stands), Citi (10-23,
  now stated in the Corporate Banking req body). NEA not re-read (client-rendered). Bain and DB -> `closed`.
- Re-dated 5 overdue revisits (BCG, Future Founders, Richmond Fed, Santander, SF Fed). `workday.py scan`: Santander
  "Sophomore" still 0.
- `cv_route.py check`: ok 45 / **0 MISSING** / 2 REVIEW (both deliberate). `claims`: 3 stale (Citi Markets SA - now
  `drafted-stale`, T. Rowe, Verition - Stillman citation). `prose`: 0 disagree.
- Queue rebuilt from role-file packets verbatim; `queue_query --check` PASS, `undated --check` PASS.

---

# Next pass - in priority order

1. **Did Blackstone / Piper get submitted on 10-09?** Set `applied:` or close them on 10-10.
2. **Citi Early ID:** re-check Citi Workday (site `2`, search "Early ID Program") daily for the Markets req; packet it the
   day it posts. Decision point ~10-16: if still absent, packet Corporate Banking NY instead.
3. **PGIM Credit** and **Moelis** take the two slots freed on 10-10.
4. NEA re-read (Airtable) before 10-16. Kleiner Perkins Bay Area yes/no.
5. Rebuild T. Rowe, Verition and Citi Markets SA without the Stillman citation only once something is submitted.
