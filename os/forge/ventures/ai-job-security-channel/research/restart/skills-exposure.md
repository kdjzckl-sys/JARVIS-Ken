# Skills exposure: which work skills AI is changing most (restart research)

**Venture:** ai-job-security-channel. **Class:** B (public sources only; no client or personal data). **Written:** 2026-11-06 by the restart workflow (`ajs-restart`), research step.
**Lens:** where AI is changing how a skill is done, for how many workers, and whether a beginner can learn it on screen. The v1 lens ("how often does AI fail") is dropped; see section 1.
**Status tags:** FETCHED = I opened the primary page or file this run. SEARCH-ONLY = seen only in search results; primary not opened (usually HTTP 403). MEASURED = computed by us with code from FETCHED data (scripts in `data/scripts/`). JUDGMENT = our call, not data. Every number carries a source key from section 8 and a tag.

---

## Answer first

1. **The skills AI is changing for the most workers are office-information skills, not coding.** At the top of our ranking: writing a clear work email or memo (7.62M workers in the occupations that do it), answering a customer from a written policy (3.61M), building a spreadsheet summary (7.57M), cleaning a messy list (3.76M), meeting minutes (6.12M), prospect research plus a sales email (4.37M), and a SQL query for a report (2.41M). Headcounts come from BLSX (FETCHED), and the sums and ranking are ours (MEASURED). Section 3 has all 22 ranked skills.
2. **Customer service is where the evidence agrees most.** Customer service representatives have the highest observed AI exposure of any occupation with more than 1M workers: 0.701 (AEIJ, MEASURED). The occupation has 2,666.0k workers and a projected 2025-35 change of -5.3% (BLSX, FETCHED). BLS names AI as the reason for that decline (BLSF, FETCHED). In Copilot data, "respond to customer problems or inquiries" is the #3 user goal at 8.79% and 15.65% of AI actions (MSD, MEASURED). An assistant raised novice support agents' output 34%, against 14% on average (BLR, FETCHED).
3. **BLS now publishes AI exposure for every occupation.** 206 occupations with 53.2M workers, 31.3% of employment, are rated "Very high". BLS projects them to grow +2.0% over 2025-35, against +3.5% for all occupations (BLSX, MEASURED). The steepest drops among Very-high occupations with at least 100k workers: data entry keyers -25.5%, payroll clerks -15.9%, interviewers and bill collectors -10.4% each, computer programmers -7.3%, general office clerks and secretaries -6.0% each (BLSX, FETCHED; ordering MEASURED). The fastest growth in the same group: data scientists +34.6%, information security analysts +21.0%, logisticians +17.6%, computer and information systems managers +15.8% (BLSX, FETCHED; ordering MEASURED). Software developers (+10.2%) and customer service reps (-5.3%) sit inside the same category. Exposure cuts both ways, so the channel can pitch both "keep your job" and "get a better one".
4. **AI is weaker at spreadsheets and data than at writing, so the by-hand level matters most there.** Excel Agent Mode scored 57.2% on SpreadsheetBench (SSB, FETCHED). The human average is reported at 71.3% (SEARCH-ONLY). The best text-to-SQL system scores 83.40 on BIRD, against 92.96 for humans (BIRD, FETCHED). In 2024 Copilot data, "calculate financial data" was completed 66% of the time and "analyze ... data" 52%, against 94% for "edit written materials" (MSD, MEASURED). These are the skills where a viewer who can do Level 1 can actually supervise Level 3.
5. **v1's #1 task, bank reconciliation, ranks last under this lens.** All 16 O*NET task statements containing "reconcil" show 0 observed Claude usage (AEIT, MEASURED). That includes the bank-statement, cash-receipt and daily-balance tasks. "Reconcile financial data" is 0.01% of Copilot user activity, rank 253 (MSD, MEASURED). BLS attributes the bookkeeping decline to "automated bookkeeping software", not to AI by name (BLSF, FETCHED). It is still a useful skill to teach, but AI is not visibly changing it yet.
6. **The labor-market signal sits at entry level, which is this audience.** Employment of 22-25-year-olds in the most AI-exposed jobs is about 19% below trend, with no comparable gap for experienced workers (CAN, FETCHED). There is no systematic rise in unemployment among exposed workers (ALMI, FETCHED). Danish administrative data rule out effects on earnings above 2% two years in (HV, FETCHED). Do not tell viewers "AI will take your job". Do tell them the entry rung is thinner.
7. **The evidence supports "understand what the AI did", not "catch the AI".** In GDPval, the best model matched or beat experts on 47.6% of deliverables. But "try once, then an expert fixes it" was only about 1.1x faster than the expert alone for GPT-5 (GDPV, FETCHED). The time goes into review, and review needs the Level-1 skill. The Danish study also finds new "AI oversight" tasks are widespread (HV, FETCHED).

---

## 1. Lens and rubric (and why v1's ranking is dropped)

v1 scored tasks partly on how often AI fails, a factor it called F. That is the "gotcha" lens Kenneth rejected in BRIEF.md (correction of 2026-11-06 PM). This run ranks skills by four things a teaching channel needs:

| Factor | What it measures | Points | Source and tag |
|---|---|---|---|
| R, reach | 2025 employment summed over the occupations that do the skill | at least 5M: 3; 2-5M: 2; 0.5-2M: 1; less: 0 | BLSX, FETCHED; sums MEASURED |
| X, exposure | Employment-weighted Anthropic observed exposure of those occupations | at least 0.50: 3; at least 0.35: 2; at least 0.20: 1; less: 0 | AEIJ, MEASURED |
| K, task-level signal | The highest Anthropic penetration among the matching O*NET task statements (0.8 or more: 2; above 0: 1; 0: 0), plus 1 if a primary study, benchmark or usage-telemetry source measures AI on this exact task. Capped at 3. | 0-3 | AEIT, MEASURED; external sources in section 3 |
| B, BLS names AI | 1 if a BLS 2025-35 projection factor for one of the occupations names AI explicitly | 0-1 | BLSF, FETCHED |
| T, teachable | Can a beginner learn the by-hand version in about 20 minutes on screen, from synthetic inputs, ending in a deliverable someone can check? Y = 0; Partial = -1; N = excluded | -1 to 0 | JUDGMENT |

Score = R + X + K + B + T (maximum 10). Ties are broken by "exposure-weighted headcount" (employment x observed exposure, MEASURED). The weights are ours. Section 3.2 shows the ranking is broadly stable when you order by exposure-weighted headcount alone.

**What "observed exposure" means.** Anthropic counts a task as covered when it is theoretically feasible for an LLM (Eloundou et al.'s β above 0) and has sufficient work-related Claude usage. Automated use gets full weight and augmentative use gets half. Tasks are weighted by time share within the occupation (ALMI, FETCHED). The task file (`task_penetration.csv`) has no documentation, so I read a value of 0 as "not observed at Anthropic's threshold" (inference).

---

## 2. Evidence base: where AI is changing work

### 2.1 Occupations: three measures, side by side

The three measures differ in kind. BLS "Relative AI exposure" is a 4-level category built from 5 sources, 3 theoretical and 2 observed (BLSX/BLS page, FETCHED). Anthropic observed exposure is the share of an occupation's tasks seen in Claude usage, from August and November 2025 data (ALMI, FETCHED). The Microsoft AI applicability score comes from about 200k Bing Copilot conversations from January to September 2024 (MSW, FETCHED). BLS itself now uses the Anthropic and Microsoft measures as inputs (BLS page, FETCHED; MSW footnote 3, FETCHED).

The 15 largest occupations by exposure-weighted headcount (2025 employment x Anthropic observed exposure):

| Occupation | 2025 employment | 2025-35 change | BLS exposure | Anthropic observed exposure | Microsoft score | Exposure-weighted headcount |
|---|---|---|---|---|---|---|
| Customer service representatives | 2,666.0k | -5.3% | Very high | 0.701 | 0.408 | 1,869k |
| Retail salespersons | 3,998.1k | -0.3% | Very high | 0.322 | 0.299 | 1,288k |
| Office clerks, general | 2,600.0k | -6.0% | Very high | 0.450 | 0.242 | 1,171k |
| Secretaries and admin assistants (exc. legal, medical, executive) | 1,889.8k | -6.0% | Very high | 0.453 | 0.256 | 856k |
| Sales reps, wholesale and manufacturing (non-technical) | 1,279.4k | -0.9% | Very high | 0.628 | 0.305 | 803k |
| Market research analysts and marketing specialists | 952.7k | +7.0% | Very high | 0.648 | 0.350 | 618k |
| Accountants and auditors | 1,595.2k | +5.0% | Very high | 0.348 | 0.195 | 555k |
| General and operations managers | 3,599.0k | +5.0% | High | 0.138 | 0.110 | 496k |
| Software developers | 1,717.8k | +10.2% | Very high | 0.288 | 0.278 | 495k |
| Bookkeeping, accounting and auditing clerks | 1,532.4k | -5.6% | Very high | 0.310 | 0.244 | 476k |
| Receptionists and information clerks | 947.5k | -1.7% | Very high | 0.434 | 0.241 | 411k |
| Human resources specialists | 939.7k | +6.4% | Very high | 0.403 | 0.201 | 379k |
| First-line supervisors of retail sales | 1,419.8k | -3.7% | High | 0.263 | 0.130 | 373k |
| Medical secretaries and admin assistants | 979.0k | +4.8% | Very high | 0.362 | 0.182 | 355k |
| Computer user support specialists | 750.6k | -3.5% | Very high | 0.469 | 0.334 | 352k |

Tags for this table: employment, change and BLS category are BLSX (FETCHED). Anthropic exposure is AEIJ (MEASURED from the published CSV). Microsoft score is MSD (MEASURED from the published CSV). Exposure-weighted headcount is MEASURED. The full 831-occupation join is in `data/occupation-merge.csv`.

The highest observed exposure among occupations with at least 50k workers: computer programmers 0.745, customer service reps 0.701, data entry keyers 0.671, medical records specialists 0.667, market research analysts 0.648, non-technical wholesale sales reps 0.628, database architects 0.579, financial and investment analysts 0.572 (AEIJ, MEASURED). Anthropic's own write-up names programmers at 75% and data entry keyers at 67%, which matches the CSV (ALMI, FETCHED).

Microsoft's top occupations by applicability: interpreters and translators 0.492, historians 0.462, writers and authors 0.454, sales reps of services 0.449, CNC tool programmers 0.419, broadcast announcers 0.409, customer service reps 0.408 (MSW Table L.4, FETCHED). By major group, the top three are Computer and Mathematical (0.29, 5.18M workers), Sales (0.29, 13.27M) and Office and Administrative Support (0.26, 18.16M). The lowest is Healthcare Support (0.05) (MSW Table L.3, FETCHED; 2023 OEWS employment). Applicability barely correlates with wage (employment-weighted r = 0.13) (MSW, FETCHED). AI is not only a high-wage white-collar story.

How the measures aggregate:
- BLS categories, with 2025 employment and projected 2025-35 change (BLSX, MEASURED): Very high 206 occupations, 53.2M workers, +1.99%. High 206, 42.1M, +3.14%. Moderate 206, 44.7M, +6.21%. Low 213, 30.3M, +2.51%. All 831, 170.3M, +3.48%.
- The employment-weighted mean Anthropic observed exposure is 0.129 across the 154.2M BLS-2025 workers in the 755 occupations I could match. 39.8% of that matched employment has 0 observed exposure (AEIJ + BLSX, MEASURED). Anthropic itself reports about 30% of workers with zero coverage, but with different weights (ALMI, FETCHED).
- ILO, worldwide: 25% of employment is in occupations with some generative-AI exposure, 3.3% in the highest gradient (4.7% of women's employment, 2.4% of men's). In high-income countries, 34% of employment is exposed. Clerical occupations are the most exposed (ILO, FETCHED).

### 2.2 Activities: what people actually use AI for at work

- **Enterprise (Microsoft 365 Copilot Chat, February 2026, 105k conversations):** "Edit written materials or documents" is the top user goal at a 0.22 share, and writing plus editing exceed 20% of activity. Information inquiry and content refinement together are almost 60% of prompts. Summarization, planning and meeting-related use is about 7%. Excel data analysis is 1.5% (M365, FETCHED). Content refinement rose from under 22% to 28.5% between June and September 2025 (M365, FETCHED).
- **Consumer Copilot (2024):** Learning, communicating, teaching and explaining, and writing dominate. Copilot "performs worse at image generation and data analysis tasks" (MSW, FETCHED). Completion rates (MSD, MEASURED): edit written materials 0.94; respond to customer inquiries 0.88; program computer systems 0.86; calculate financial data 0.66; analyze applied data with math 0.52.
- **Claude, November 2025:** 52% of conversations augment work and 45% automate it. About three-quarters of API traffic is automation. The single most common task is fixing software errors: 6% of Claude.ai and about 1 in 10 API records. Educational instruction is 15% of Claude.ai conversations, up from 9% in January 2025. Office and administrative support is 13% of API transcripts (AEI1, FETCHED).
- **Claude, February 2026:** The top 10 tasks fell from 24% to 19% of conversations, so use is spreading out. Management tasks rose from 3% to 5%. Business sales and outreach automation (lead qualification research, cold-email drafting) at least doubled its share of API traffic (AEI3, FETCHED).
- **Claude, April to June 2026:** Work conversations most often produce documents and reports (20%), explanations (9%), email drafts (7%), and analyses and summaries (6%). In a survey of about 9,700 users, 10% rated their own job loss likely or very likely, 68% said they learn more with AI, and 57% said AI made their skills more valuable. These users are not a representative sample (AEI6, FETCHED).
- **ChatGPT:** "Writing dominates work-related tasks." Practical guidance, seeking information and writing together make up nearly 80% of conversations (CHATGPT, FETCHED).
- **Indeed skill index (2,884 skills, 53.5M US postings):** 46% of the skills in a typical posting face hybrid or full GenAI transformation, and only 1% of all skills face full transformation. 26% of postings face high transformation. In software development, 81% of the skills in a typical posting face hybrid transformation. Medical coding and proofreading are examples of hybrid skills; basic math and image classification are examples of full ones (IND25, FETCHED). The ratings were produced by GPT-4.1 and Claude Sonnet 4, so treat them as a model's opinion, not observed use.

### 2.3 Labor-market outcomes (measured, not forecast)

| Finding | Source and tag |
|---|---|
| Employment of 22-25-year-olds in the most AI-exposed occupations is about 19% below its trend relative to less-exposed peers (June 2026). The gap was 15% at the July 2025 vintage. Hiring falls; separations do not rise. The decline concentrates where AI use is automating rather than augmenting. Experienced workers show no comparable gap. The authors call this descriptive, not causal. | CAN, FETCHED |
| ADP payroll sample, November 2022 to June 2026: overall employment +6%, most-exposed quintile +4%. "Claims of economy-wide AI-driven job losses are not visible." | CAN PDF, FETCHED |
| No systematic increase in unemployment for highly exposed workers since late 2022. Young workers' job-finding rate into exposed occupations is about 14% lower, "barely" significant. | ALMI, FETCHED |
| Denmark: precise null effects on earnings and hours. Effects above 2% are ruled out two years after ChatGPT. New AI-related tasks (content generation, AI oversight, AI integration) are widespread. | HV, FETCHED (revised March 2026) |
| Customer support: 5,179 agents, +14% issues resolved per hour, +34% for novices, minimal effect for the most experienced. | BLR, FETCHED |
| Writing tasks: 453 professionals, time -40%, quality +18%, and inequality between workers narrowed. | NZ, FETCHED |
| Email: 7,137 workers at 66 firms. Active users spent about 2 fewer hours per week on email. No detectable change in the quantity or mix of tasks. | DJIS, FETCHED |
| Coding: Copilot users built an HTTP server 55.8% faster (2023). METR's early-2025 study found experienced developers 19% slower (CI +2% to +39%). METR's February 2026 rerun found -18% for returning developers (CI -38% to +9%) and -4% for new ones (CI -15% to +9%); METR calls this "very weak evidence". | PENG, METR25, METR26, all FETCHED |
| Job applications: algorithmic resume writing help got jobseekers hired 8% more often, with no drop in employer satisfaction (about 500k jobseekers). On Freelancer.com, employers stopped paying more for customized applications after LLMs arrived. In the counterfactual, top-quintile workers are hired 19% less often. | WMH, GS, both FETCHED |

### 2.4 Forecasts (label as forecasts on screen)

- **WEF Future of Jobs 2025** (survey of over 1,000 employers): by 2030, 170M jobs created and 92M displaced, net +78M. 39% of core skills change. Analytical thinking is a core skill for 69% of employers. AI and big data is the fastest-growing skill, followed by networks and cybersecurity and technological literacy. Reading, writing and mathematics show a small expected net decline in demand. The fastest-declining jobs include postal clerks, bank tellers, data entry clerks, cashiers, administrative assistants and executive secretaries, accounting, bookkeeping and payroll clerks, claims adjusters, legal secretaries, and telemarketers. 40% of employers expect to cut staff where AI can automate tasks. Today 47% of work tasks are done mainly by humans, 22% mainly by technology and 30% by both. Employers expect a roughly even three-way split by 2030 (WEF, FETCHED; PDF downloaded, text extracted).
- **BLS 2025-35:** BLS applies AI adjustments "conservatively, where there is convincing evidence", and calls the uncertainty "very high" (BLSFS, FETCHED). Occupations whose projection factor names AI include customer service reps, receptionists, all four secretary and admin assistant occupations, general office clerks, data entry keyers, insurance claims clerks, claims adjusters, sales reps (three occupations), insurance sales agents, computer programmers, software QA testers, web developers, computer user support, network administrators, paralegals, public relations specialists, technical writers, writers, graphic designers, tutors and medical transcriptionists. Medical records specialists are partly offset. Training and development specialists grow because of AI (BLSF, FETCHED).

### 2.5 Demand for AI skills in job postings

- **Indeed AI tracker (US share of postings that mention AI or ML keywords):** 1.93% on 2020-02-01, 3.71% on 2025-09-30, 4.44% on 2025-12-31, 7.34% on 2026-09-30 (INDT, MEASURED from Hiring Lab's CSV). That is +98% in a year. Hiring Lab's January 2026 post gave 4.2% for late December 2025, so the series has been revised. Cite the CSV with its date.
- **Lightcast:** Postings that ask for AI skills advertise 28% (about $18,000) higher pay. In 2024, 51% of postings that ask for AI skills were outside IT. Growth outside tech: HR +66%, marketing and PR +50% (8% of their postings ask for AI skills), finance +40%, education generative AI +200%. Generative-AI roles in non-tech industries are up 800% since 2022 (LC25, FETCHED). As of March 2026, over 56% of AI jobs are outside tech (LC26, FETCHED). These are advertised salaries, not realized pay.
- **PwC 2026 AI Jobs Barometer** (1B+ postings, 27 countries): "professionalised" roles grew jobs at 2x the rate and salaries 42% faster than "democratised" roles. The AI-skill wage premium is reported as 62% and also as 56%; the sources conflict (PWC, SEARCH-ONLY, all PwC pages and the PDF returned 403). Do not put it on screen.

---

## 3. The ranked skills

### 3.1 Ranking table

How to read the columns. Headcount sums 2025 employment across the listed occupations; individual figures are BLSX (FETCHED) and sums are MEASURED. The change column is the employment-weighted BLS 2025-35 change (MEASURED). "Exp." is the employment-weighted Anthropic observed exposure (MEASURED). R/X/K/B/T are the section 1 rubric points (MEASURED, except T, which is JUDGMENT). Full numbers are in `data/skills-scored.csv`.

| # | Skill: the deliverable | Who does it (2025 headcount) | Change 2025-35 | Exp. | R X K B T | Score |
|---|---|---|---|---|---|---|
| 1 | **Turn rough notes into a clear work email or memo** | Secretaries and admin assistants, office clerks, admin supervisors (7,622k) | -3.0% | 0.364 | 3 2 3 1 Y | 9 |
| 2 | **Answer a customer complaint from the written policy** | Customer service reps, receptionists (3,614k) | -4.4% | 0.631 | 2 3 3 1 Y | 9 |
| 3 | **Build a spreadsheet summary (formulas + pivot table) from raw sales rows** | Accountants, bookkeeping clerks, analysts, business ops specialists, financial managers (7,572k) | +4.3% | 0.354 | 3 2 3 0 Y | 8 |
| 4 | **Clean a messy customer list (dedupe, standardize, flag gaps)** | Data entry keyers, office clerks, marketing specialists, database admins (3,760k) | -3.3% | 0.506 | 2 3 2 1 Y | 8 |
| 5 | **Turn a meeting transcript into minutes and an action-item list** | Secretaries (all four types), project management specialists, admin supervisors (6,116k) | 0.0% | 0.319 | 3 1 3 1 Y | 8 |
| 6 | **Research a prospect and write a first-touch sales email** | Sales reps (wholesale, services), insurance, securities and real estate agents (4,375k) | +1.4% | 0.458 | 2 2 3 1 Y | 8 |
| 7 | **Write a SQL query that answers a report question** | Data scientists, systems analysts, database admins and architects, financial, market research and operations research analysts (2,408k) | +10.5% | 0.508 | 2 3 3 0 Y | 8 |
| 8 | **Build a conflict-free weekly schedule from a stack of requests** | Secretaries, executive and medical assistants, receptionists (4,306k) | -1.9% | 0.403 | 2 2 2 1 Y | 7 |
| 9 | **Analyze survey or sales data and write a one-page findings memo** | Market research, management, financial and operations research analysts, data scientists (2,796k) | +11.1% | 0.455 | 2 2 3 0 Y | 7 |
| 10 | **Write marketing copy or a press release from a fact sheet** | Marketing specialists, PR specialists, marketing managers, writers, advertising managers (1,862k) | +5.4% | 0.502 | 1 3 2 1 Y | 7 |
| 11 | **Write a budget-vs-actual variance analysis** | Financial and investment analysts, financial managers, accountants, budget analysts (2,903k) | +6.7% | 0.385 | 2 2 2 0 Y | 6 |
| 12 | **Build a lesson plan or training handout** | K-12 teachers, training and development specialists, tutors (3,818k) | +1.1% | 0.227 | 2 1 2 1 Y | 6 |
| 13 | **Key invoices or forms into a structured table** | Data entry, billing, bookkeeping, insurance claims and payroll clerks, medical records specialists (2,682k) | -5.0% | 0.306 | 2 1 2 1 Y | 6 |
| 14 | **Write a small script (with tests) that automates a chore** | Software developers, programmers, QA testers, web developers (2,104k) | +8.6% | 0.341 | 2 1 3 1 P | 6 |
| 15 | **Assign diagnosis billing codes from a visit note** | Medical records specialists, medical secretaries (1,180k) | +5.3% | 0.414 | 1 2 3 1 P | 6 |
| 16 | **Resolve an IT help-desk ticket and write the fix-it note** | Computer user support, network support, network and systems admins (1,227k) | -3.1% | 0.411 | 1 2 2 1 P | 5 |
| 17 | **Turn a vague request into a project plan and status report** | Project management specialists, general and operations managers (4,693k) | +5.4% | 0.138* | 2 0 2 0 Y | 4 |
| 18 | **Screen resumes against a job's must-have criteria** | HR specialists, HR assistants, HR managers (1,261k) | +5.3% | 0.332 | 1 1 2 0 Y | 4 |
| 19 | **Find and cite the rule for a legal question (research memo)** | Paralegals, legal secretaries, lawyers (1,426k) | +2.2% | 0.184 | 1 0 3 1 P | 4 |
| 20 | **Check an insurance claim against the policy and write the decision** | Claims adjusters, insurance claims and policy clerks (615k) | -4.1% | 0.107 | 1 0 2 1 Y | 4 |
| 21 | **Write a job-ready resume bullet set and a tailored cover letter** | Every job seeker: 17,461k openings per year (BLSX, MEASURED) | n/a | n/a | 3 0 1 0 Y | 4 |
| 22 | **Reconcile a bank statement to the books** | Bookkeeping clerks, accountants (3,128k) | -0.2% | 0.329 | 2 1 0 0 Y | 3 |
| excl. | Translate and localize a short document | Interpreters and translators (74k, +2.0%) | | 0.430 | needs a second language | N |

\* Project management specialists (SOC 13-1082) are missing from Anthropic's file. The 0.138 is general and operations managers alone, so X understates this skill (gap 4).

### 3.2 Robustness check

Ordered by exposure-weighted headcount alone, with no rubric (MEASURED): email/memo 2,775k; spreadsheet summary 2,683k; customer reply 2,280k; clean a list 1,902k; schedule 1,736k; minutes 1,604k; prospect email 1,420k; data memo 1,271k; SQL 1,224k; variance 1,118k; reconciliation 1,031k; marketing copy 935k. The same seven skills lead either way. The one big mover is reconciliation: its occupations are exposed (11th by this measure), but the task itself shows 0 observed AI use (rubric K = 0). That gap between the occupation and the task is the reason it drops to last.

### 3.3 Each skill: who does it, how AI is changing it, can a beginner learn it

Each "How AI is changing it" line cites only what the source measures. "Beginner" is JUDGMENT. The "maps back" note says what the Level-1 steps give the viewer to read the AI's Level-3 work with. It is a teaching hook, not an episode design.

**#1 Turn rough notes into a clear work email or memo.** Deliverable: a sendable email or one-page memo.
- Who (BLSX, FETCHED): secretaries and admin assistants (exc. legal, medical, executive) 1,889.8k (-6.0%); executive secretaries 489.3k (0.0%); medical secretaries 979.0k (+4.8%); legal secretaries 157.6k (-5.2%); general office clerks 2,600.0k (-6.0%); first-line supervisors of office workers 1,506.1k (+0.1%). Most professionals also write email; they are not counted.
- How AI is changing it:
  - Editing written material is the #1 user goal in enterprise Copilot, at a 0.22 share (M365, FETCHED).
  - Writing "dominates" work use of ChatGPT (CHATGPT, FETCHED).
  - Time -40% and quality +18% in an RCT (NZ, FETCHED).
  - About 2 fewer email hours per week (DJIS, FETCHED).
  - The task "...composing correspondence" has 0.907 penetration (AEIT, MEASURED).
  - BLS says AI "assists workers" in secretary roles (BLSF, FETCHED).
  - Counterweight: WEF expects a small net decline in demand for reading, writing and math skills (WEF, FETCHED).
- Beginner: Y. Maps back: audience, the one ask, facts, commitments, tone. The viewer checks the AI draft against each of these.

**#2 Answer a customer complaint from the written policy.** Deliverable: a reply that cites the clause, or a named escalation.
- Who (BLSX, FETCHED): customer service reps 2,666.0k (-5.3%); receptionists and information clerks 947.5k (-1.7%).
- How AI is changing it:
  - Observed exposure 0.701, the highest of any occupation with more than 1M workers (AEIJ, MEASURED).
  - Microsoft applicability 0.408, #7 of all occupations (MSW, FETCHED).
  - "Respond to customer problems or inquiries" is 8.79% of Copilot user goals and 15.65% of AI actions (MSD, MEASURED).
  - BLS: "advances in speech and language processing and in AI allow computers" to handle the work (BLSF, FETCHED).
  - +14% overall and +34% for novices (BLR, FETCHED).
  - Customer service reps are a GDPval occupation (GDPV, FETCHED) and a case-study occupation in the young-worker data (CAN, FETCHED; figures only).
- Beginner: Y. Maps back: find the rule, apply it to the facts, choose the remedy, then tone. Can the viewer see which clause the AI used?

**#3 Build a spreadsheet summary (formulas + pivot table) from raw sales rows.** Deliverable: a summary tab with totals by region or month and one chart.
- Who (BLSX, FETCHED): accountants 1,595.2k (+5.0%); bookkeeping clerks 1,532.4k (-5.6%); management analysts 1,077.1k (+10.1%); business operations specialists 1,157.6k (+3.9%); market research analysts 952.7k (+7.0%); financial managers 879.7k (+9.7%); financial analysts 377.2k (+7.2%).
- How AI is changing it:
  - Excel Agent Mode 57.2% on 912 SpreadsheetBench tasks; the benchmark does not test PivotTables, charts or formatting (SSB, FETCHED). Human 71.3% (SEARCH-ONLY).
  - Excel data analysis is 1.5% of enterprise Copilot prompts (M365, FETCHED).
  - "Calculate financial data" is completed 0.66 of the time in Copilot (MSD, MEASURED).
  - Data and spreadsheets is the one area where chat and Cowork autonomy beats Claude Code, 3.09 vs 2.74 (AEI6, FETCHED).
  - Tasks "create business intelligence tools ... spreadsheets" 0.922 and "draw charts and graphs, using computer spreadsheets" 0.863 (AEIT, MEASURED).
- Beginner: Y. Maps back: which rows went in, which grouping, which filter, and whether the total ties to the raw sum.

**#4 Clean a messy customer list.** Deliverable: a deduped, standardized list plus a log of what changed.
- Who (BLSX, FETCHED): data entry keyers 131.8k (-25.5%, the steepest decline among Very-high occupations with at least 100k workers, MEASURED); general office clerks 2,600.0k (-6.0%); marketing specialists 952.7k (+7.0%); database administrators 75.0k (-0.1%).
- How AI is changing it:
  - Data entry keyers' observed exposure is 0.671 (AEIJ, MEASURED).
  - The BLS factor for data entry names "AI, machine learning (ML), mobile data capture" (BLSF, FETCHED).
  - WEF ranks data entry clerks among the 3 fastest-declining jobs (WEF, FETCHED).
  - Tasks "...data entry and cleaning" 0.933 and "check data input ... to detect errors" 0.903 (AEIT, MEASURED).
  - No benchmark on this exact task found (gap 6).
- Beginner: Y. Maps back: row counts before and after, the rule for each merge, what counts as a duplicate.

**#5 Turn a meeting transcript into minutes and an action-item list.** Deliverable: decisions, owners and dates, each traceable to a transcript line.
- Who (BLSX, FETCHED): the four secretary and admin assistant occupations (3,515.7k combined); project management specialists 1,094.3k (+6.7%); admin supervisors 1,506.1k.
- How AI is changing it:
  - "Record and edit the minutes of meetings" has 0.894 penetration (AEIT, MEASURED).
  - Summarization, planning and meeting-related use is about 7% of enterprise Copilot prompts (M365, FETCHED).
  - The field experiment tool was built into email, meetings and writing apps; no meeting-time figure is in the abstract (DJIS, FETCHED).
  - BLS secretary factors name AI (BLSF, FETCHED).
- Beginner: Y. Maps back: decision vs discussion, owner, date. Can every item point to a line?

**#6 Research a prospect and write a first-touch sales email.** Deliverable: three sourced facts and a five-sentence email.
- Who (BLSX, FETCHED): non-technical wholesale sales reps 1,279.4k (-0.9%); technical 292.0k (+1.2%); sales reps of services 1,272.7k (+2.7%); insurance agents 572.6k (+3.3%); securities agents 531.0k (+1.4%); real estate agents 427.0k (+1.7%).
- How AI is changing it:
  - Non-technical wholesale reps' observed exposure is 0.628 (AEIJ, MEASURED).
  - Sales reps of services rank #4 of all occupations on Microsoft applicability, 0.449 (MSW, FETCHED).
  - BLS, for all three sales rep occupations: "generative AI is integrated into the sales process" (BLSF, FETCHED).
  - Sales and outreach automation at least doubled its share of Claude API traffic (AEI3, FETCHED).
  - "Obtain and study information about clients' products, needs..." has 0.984 penetration (AEIT, MEASURED).
- Beginner: Y. Maps back: the reason to write, the fact behind each claim, the ask.

**#7 Write a SQL query that answers a report question.** Deliverable: a query and a result table that answers "revenue by month for repeat customers".
- Who (BLSX, FETCHED): data scientists 275.6k (+34.6%); computer systems analysts 544.4k (+7.9%); market research analysts 952.7k; financial analysts 377.2k; operations research analysts 113.1k (+11.9%); database architects 69.5k (+9.4%); database admins 75.0k.
- How AI is changing it:
  - BIRD: the best system scores 83.40 execution accuracy against 92.96 for humans, on 12,751 question-SQL pairs across 95 databases (BIRD, FETCHED).
  - "Write computer programs or scripts to be used in querying databases" has 0.941 penetration (AEIT, MEASURED).
  - Big data specialists are WEF's fastest-growing job (WEF, FETCHED).
- Beginner: Y, for one table with SELECT, WHERE and GROUP BY. Maps back: which table, which join, which filter, which grouping. Does the row count make sense?

**#8 Build a conflict-free weekly schedule from a stack of requests.** Deliverable: a calendar with every request placed or declined, with reasons.
- Who (BLSX, FETCHED): secretaries 1,889.8k, executive 489.3k, medical 979.0k; receptionists 947.5k.
- How AI is changing it:
  - "Complete work schedules, manage calendars, and arrange appointments" and "arrange conference, meeting, or travel reservations" both have 1.000 penetration (AEIT, MEASURED).
  - But "schedule appointments" is only 0.05% of Copilot user goals (MSD, MEASURED), so it is rare in consumer chat.
  - The BLS receptionist factor names AI-enhanced software (BLSF, FETCHED).
  - WEF: administrative assistants and executive secretaries show among the largest absolute declines (WEF, FETCHED).
- Beginner: Y. Maps back: hard constraints first, then priorities, then time zones.

**#9 Analyze survey or sales data and write a one-page findings memo.** Deliverable: three findings, each with its number and a chart.
- Who (BLSX, FETCHED): management analysts 1,077.1k (+10.1%); market research analysts 952.7k; financial analysts 377.2k; data scientists 275.6k; operations research analysts 113.1k.
- How AI is changing it:
  - "Prepare and present summaries and analyses of survey data" has 0.976 penetration and "report results of statistical analyses" 0.945 (AEIT, MEASURED).
  - Copilot's completion rate on "analyze ... data using mathematical principles" is 0.52, against 0.94 for editing (MSD, MEASURED).
  - In enterprise Copilot data, "evaluating the quality or accuracy of data" falls far below its share of the work in banking (M365, FETCHED).
- Beginner: Y. Maps back: which rows, which comparison, whether the "so what" follows from the number.

**#10 Write marketing copy or a press release from a fact sheet.** Deliverable: a release where every claim maps to the fact sheet.
- Who (BLSX, FETCHED): marketing specialists 952.7k (+7.0%); marketing managers 421.6k (+6.9%); PR specialists 314.5k (+1.8%); writers 140.3k (-0.3%); advertising managers 33.2k (-3.7%).
- How AI is changing it:
  - Market research analysts and marketing specialists' observed exposure is 0.648 (AEIJ, MEASURED).
  - BLS: PR specialists "increasingly use AI tools for social media content", and for writers "more written works are generated by AI tools" (BLSF, FETCHED).
  - Content generation is 15% of Marketing and Advertising use of enterprise Copilot (M365, FETCHED).
  - Marketing and PR AI-skill postings: 8% of postings, growing 50% a year (LC25, FETCHED).
  - Press-release tasks have 0.726-0.741 penetration (AEIT, MEASURED).
- Beginner: Y. Maps back: lead, proof points, quote, call to action; each tied to a fact.

**#11 Write a budget-vs-actual variance analysis.** Deliverable: a variance table and three explained drivers.
- Who (BLSX, FETCHED): accountants 1,595.2k; financial managers 879.7k (+9.7%); financial analysts 377.2k (+7.2%); budget analysts 50.4k (+1.9%).
- How AI is changing it:
  - Financial and investment analysts' observed exposure is 0.572 (AEIJ, MEASURED).
  - The tasks "prepare ... financial position forecasts, annual budgets" (0.920) and "analyze expenditures..." (0.870) are covered (AEIT, MEASURED).
  - Financial analysts, financial managers and accountants are GDPval occupations (GDPV, FETCHED).
  - Finance AI-skill postings +40% (LC25, FETCHED).
- Beginner: Y. Maps back: variance = actual minus budget, the sign convention, what is material, the driver.

**#12 Build a lesson plan or training handout.** Deliverable: objective, activities, check for understanding.
- Who (BLSX, FETCHED): elementary teachers 1,419.3k (-0.4%); middle school 630.1k (-0.4%); secondary 1,087.5k (-0.2%); training and development specialists 472.5k (+10.8%); tutors 208.4k (-0.2%).
- How AI is changing it:
  - Educational instruction is 15% of Claude.ai conversations (AEI1, FETCHED).
  - Lesson-plan tasks have 0.866-0.878 penetration (AEIT, MEASURED).
  - BLS: tutors decline because of "digital tutors utilizing generative AI", while training and development specialists grow because of AI (BLSF, FETCHED).
  - Education generative-AI postings +200% (LC25, FETCHED).
- Beginner: Y. Maps back: objective, then activity, then check. Does each activity serve the objective?

**#13 Key invoices or forms into a structured table.** Deliverable: a table of vendor, date, amount and line items, with totals tied out.
- Who (BLSX, FETCHED): bookkeeping clerks 1,532.4k; billing and posting clerks 418.0k (-0.1%); insurance claims clerks 239.1k (-1.9%); medical records specialists 200.7k; payroll clerks 159.6k (-15.9%); data entry keyers 131.8k (-25.5%).
- How AI is changing it:
  - "Read source documents ... enter data in specific data fields" and "keep records of invoices" both have 1.000 penetration (AEIT, MEASURED).
  - The BLS factor for insurance claims clerks names AI. For billing it is "automated billing software" (BLSF, FETCHED).
  - WEF lists accounting, bookkeeping and payroll clerks among the fastest-declining jobs (WEF, FETCHED).
- Beginner: Y. Maps back: field definitions and the tie-out total.

**#14 Write a small script (with tests) that automates a chore.** Deliverable: a script that renames, merges or reformats files, plus three tests.
- Who (BLSX, FETCHED): software developers 1,717.8k (+10.2%); QA testers 187.6k (+5.7%); programmers 110.8k (-7.3%); web developers 87.4k (+3.8%).
- How AI is changing it:
  - Programmers have the highest observed exposure of any occupation, 0.745 (AEIJ, MEASURED).
  - Fixing software errors is the #1 Claude task (AEI1, FETCHED).
  - 81% of the skills in a typical software development posting face hybrid transformation (IND25, FETCHED).
  - BLS factors for programmers, QA testers and web developers name AI (BLSF, FETCHED).
  - Productivity evidence is mixed: +55.8% (PENG); -19%, then weak evidence of a speedup (METR25/26); all FETCHED.
- Beginner: Partial. Coding from zero does not fit one episode; a tiny chore script does. Maps back: input, steps, output, tests.

**#15 Assign diagnosis billing codes from a visit note.** Deliverable: codes plus the index-to-tabular lookup trail. Synthetic notes only.
- Who (BLSX, FETCHED): medical records specialists 200.7k (+7.8%); medical secretaries 979.0k (+4.8%).
- How AI is changing it:
  - Medical records specialists' observed exposure is 0.667 (AEIJ, MEASURED).
  - "Identify, compile, abstract, and code patient data, using standard classification systems" has 0.978 penetration (AEIT, MEASURED).
  - Medical coding is a "hybrid" skill (IND25, FETCHED).
  - BLS: growth in medical records specialists is "partially offset by the use of AI-based tools" (BLSF, FETCHED).
  - 2024 study: GPT-4 exact match was 33.9% on ICD-10-CM and 49.8% on CPT (MSINAI, FETCHED from a secondary news page; NEJM AI returned 403; an older model).
- Beginner: Partial. Use one narrow code family. Maps back: look up the term, confirm in the tabular list, check the required characters.

**#16 Resolve an IT help-desk ticket and write the fix-it note.** Deliverable: a diagnosis, the steps taken, and a knowledge-base note.
- Who (BLSX, FETCHED): computer user support 750.6k (-3.5%); network and systems admins 323.6k (-4.1%); network support 152.5k (+1.2%).
- How AI is changing it:
  - Computer user support's observed exposure is 0.469 (AEIJ, MEASURED), and it is in Microsoft's top 40 at 0.334 (MSW, FETCHED).
  - BLS: users "solve computer troubleshooting needs using generative AI" (BLSF, FETCHED).
  - Troubleshooting tasks have 0.887-0.957 penetration (AEIT, MEASURED).
- Beginner: Partial. It needs a staged system or synthetic logs. Maps back: reproduce, isolate, fix, verify.

**#17 Turn a vague request into a project plan and status report.** Deliverable: a task list with owners and dates, and a one-paragraph status.
- Who (BLSX, FETCHED): general and operations managers 3,599.0k (+5.0%); project management specialists 1,094.3k (+6.7%, Very high).
- How AI is changing it:
  - "Assign or schedule tasks..." and "prepare activity reports..." both have 1.000 penetration (AEIT, MEASURED).
  - Project management specialists and general and operations managers are GDPval occupations (GDPV, FETCHED).
  - Management tasks rose from 3% to 5% of Claude.ai use (AEI3, FETCHED).
  - Occupation-level exposure is understated (gap 4).
- Beginner: Y. Maps back: deliverables, then dependencies, then dates, then risks.

**#18 Screen resumes against a job's must-have criteria.** Deliverable: a scorecard with an evidence line per criterion. Synthetic resumes only.
- Who (BLSX, FETCHED): HR specialists 939.7k (+6.4%); HR managers 224.9k (+5.5%); HR assistants 96.5k (-6.2%).
- How AI is changing it:
  - HR specialists' observed exposure is 0.403 (AEIJ, MEASURED).
  - Microsoft places HR specialists among the occupations where AI performs more than it assists: 53rd percentile on user goals, 86th on AI actions (MSW Table L.6, FETCHED).
  - "Analyze job requirements ... to establish criteria for ... selection" has 1.000 penetration (AEIT, MEASURED).
  - HR AI-skill postings +66%, the highest of any sector (LC25, FETCHED).
- Beginner: Y. Maps back: write the criteria before reading any resume, then find evidence per criterion.

**#19 Find and cite the rule for a legal question.** Deliverable: a research memo with the statute or case quoted. Educational, not legal advice.
- Who (BLSX, FETCHED): lawyers 863.7k (+4.7%); paralegals 404.9k (-0.3%); legal secretaries 157.6k (-5.2%).
- How AI is changing it:
  - The measures disagree: paralegals score 0.293 on Anthropic (AEIJ, MEASURED) but 0.057 on Microsoft (MSD, MEASURED).
  - BLS: paralegal work is "increasingly automated via technology including AI" (BLSF, FETCHED).
  - "Gather and analyze research data, such as statutes, decisions..." has 0.937 penetration (AEIT, MEASURED).
  - Legal AI tools hallucinated 17-33% of the time in 2024 (STLEG, FETCHED).
- Beginner: Partial. Maps back: issue, rule, where it is written, whether it applies.

**#20 Check an insurance claim against the policy and write the decision.** Deliverable: covered or not covered, citing the clause.
- Who (BLSX, FETCHED): claims adjusters 376.1k (-5.5%); claims and policy clerks 239.1k (-1.9%).
- How AI is changing it:
  - BLS: "computer software and AI will make claims adjustment processes more efficient" (BLSF, FETCHED).
  - WEF lists claims adjusters among the fastest-declining jobs (WEF, FETCHED).
  - Claims tasks have 0.994-0.996 penetration (AEIT, MEASURED).
  - Occupation-level observed exposure is low, 0.082 and 0.147 (AEIJ, MEASURED). The change probably runs through insurers' own systems (inference).
- Beginner: Y. It has the same structure as #2.

**#21 Write a job-ready resume bullet set and a tailored cover letter.** Deliverable: five bullets in the form action, number, result, plus a letter aimed at one posting.
- Who: every job seeker. BLS projects 17,460.7k openings per year over 2025-35 (BLSX, MEASURED). Not tied to one occupation, so X = 0 by construction.
- How AI is changing it:
  - Algorithmic resume help got jobseekers hired 8% more often (WMH, FETCHED).
  - After LLMs, employers stopped paying a premium for customized applications. In the counterfactual, top-quintile workers are hired 19% less often and bottom-quintile 14% more (GS, FETCHED).
  - Inference: polish is now cheap, so specific, checkable evidence is what still signals.
- Beginner: Y. Maps back: does each bullet name what the viewer actually did, with a number they can defend in an interview?
- The occupational lens undersells this skill for this audience (section 5).

**#22 Reconcile a bank statement to the books.** Deliverable: matched items, outstanding items and an explained difference.
- Who (BLSX, FETCHED): bookkeeping clerks 1,532.4k (-5.6%); accountants 1,595.2k (+5.0%).
- How AI is changing it:
  - 0 observed Claude penetration on all 16 task statements containing "reconcil", including "compare previously prepared bank statements with canceled checks and reconcile discrepancies" (AEIT, MEASURED).
  - 0.01% of Copilot activity (MSD, MEASURED).
  - BLS attributes the bookkeeping decline to "automated bookkeeping software" (BLSF, FETCHED). The change is software automation, not chat AI (inference).
- Beginner: Y. Ranked last here; it was v1's #1.

**Considered, not ranked:**
- Translation (interpreters and translators are Microsoft's #1 occupation at 0.492 (MSW, FETCHED), with 73.9k workers (BLSX, FETCHED)). Excluded because it needs a second language.
- Retail product advice (retail salespersons are the largest Very-high occupation at 3,998.1k (BLSX, FETCHED), with observed exposure 0.322 (AEIJ, MEASURED)). The skill is conversational and in-person, a poor fit for screen teaching.

---

## 4. Re-verification of v1 research

| v1 item | v1 status | Now | Note |
|---|---|---|---|
| Stanford young-worker gap of about 19% (M1) | FETCHED | Re-FETCHED, confirmed | The paper adds +6% overall vs +4% for the most-exposed quintile (CAN PDF) |
| Anthropic labor-market impacts: no unemployment rise, programmers 75%, data entry 67% (M2, M3) | FETCHED | Re-FETCHED; the CSV confirms 0.745 and 0.671 | Zero-coverage share: Anthropic says ~30%; with BLS-2025 weights we get 39.8% (MEASURED) |
| Anthropic January 2026: 52% augmentation / 45% automation; success 67% on Claude.ai, 49% on the API (M4) | FETCHED | Re-FETCHED, confirmed | Added: education is 15% of conversations; software error fixing is the #1 task |
| Anthropic March 2026: tenure effect (M6) | FETCHED | Re-FETCHED, confirmed (about 3-5 pp) | Added: sales outreach doubled on the API |
| Humlum and Vestergaard null result (M7) | SEARCH-ONLY | **FETCHED** (NBER, revised March 2026) | Rules out effects above 2%; new oversight tasks |
| Brynjolfsson et al. support agents (M8) | SEARCH-ONLY / conflicting | **FETCHED** NBER abstract: 14% overall, 34% novices | The QJE published figure is still unread |
| Dell'Acqua et al. consultants (M9) | SEARCH-ONLY | Still SEARCH-ONLY (HBS and INFORMS 403) | Not used in the ranking |
| METR 19% slower (M10) | SEARCH-ONLY | **FETCHED**, and **superseded** by the February 2026 update | Do not cite 19% without the update |
| Indeed AI share of postings (M11) | FETCHED (4.2%, December 2025) | **MEASURED** from the CSV: 7.34% on 2026-09-30 | The series was revised; December 2025 now reads 4.44% |
| Lightcast 28% premium (M12) | FETCHED | Re-FETCHED, confirmed | Added: sector growth rates and the March 2026 "56% outside tech" |
| PwC 56%/62% (M13) | SEARCH-ONLY | Still SEARCH-ONLY (403) | Keep off screen |
| WEF 170M/92M, 39% skills (F1, F2) | SEARCH-ONLY | **FETCHED** (PDF downloaded) | Analytical thinking at 69% is now confirmed |
| BLS 2024-34 projections (F3) | FETCHED | **Superseded** by 2025-35 (BLSX) | Customer service reps -5.3% (was -5.5%) |
| v1 task headcounts (OOH 2025) | FETCHED | Match BLSX 2025 exactly for the occupations checked | e.g., customer service reps 2,666.0k, secretaries 3,515.6k vs 3,515.7k (four-occupation sum, MEASURED) |
| Stanford legal AI 17-33% | SEARCH-ONLY / partly FETCHED | **FETCHED** (arXiv abstract) | Used as context, not as a ranking factor |
| Mount Sinai medical coding 33.9% | via a news page | Same news page FETCHED; NEJM AI 403 | GPT-4 era; rerun before any on-screen use |
| v1 ranking (reconciliation #1) | n/a | **Dropped** | Reconciliation is #22 under this lens |

---

## 5. What this means for what the channel teaches (inference, not data)

- **First slate, by the evidence:** #2 customer reply, #3 spreadsheet summary, #1 email/memo, #4 clean a list, #7 SQL query, #5 meeting minutes, plus #21 resume/cover letter as the audience anchor. Together these cover the largest exposed occupations: customer service, office clerks, secretaries, sales, analysts and accountants (section 2.1). They also split between declining-occupation skills ("keep your job": #2, #4, #5) and growing-occupation skills ("get a better job": #3, #7, #9).
- **Teach Level 1 hardest where AI is weakest.** Spreadsheets, SQL and data analysis show the lowest AI completion and benchmark scores (section 2.2, #3, #7, #9). A viewer who can do these by hand can read what the AI did at Level 3. Writing and customer replies are where AI completes most often, so there Level 3's value is understanding the steps (which clause, which commitment), not catching errors.
- **The novice angle is real.** Gains concentrate in less-experienced workers (BLR, NZ), and the hiring squeeze concentrates in 22-25-year-olds (CAN). The audience is both of those groups.
- **Do not claim:** that any skill is safe; that jobs will vanish; any wage premium as realized pay; METR's 19% without the update; PwC's figures.

---

## 6. Gaps

1. **Task frequency per worker is not measured.** Headcount counts everyone in an occupation, not how often each person does the task. The skills also overlap: secretaries appear in #1, #5 and #8. Treat R as an upper bound on reach.
2. **Anthropic's `task_penetration.csv` has no documentation.** I read 0 as "below Anthropic's usage threshold". Only 7.5% of its 17,998 tasks are nonzero (AEIT, MEASURED), so a 0 can mean "rare in Claude" rather than "AI not used".
3. **The usage data comes from AI vendors' own users.** Claude users skew technical: Computer and Math are about 30% of survey respondents against 4% of US employment (AEI6, FETCHED). The Microsoft occupation data is 2024 consumer Bing Copilot. Neither sample is representative of workers.
4. **Two SOC codes are missing from Anthropic's file:** project management specialists (13-1082) and buyers and purchasing agents (13-1020). Skill #17's exposure is understated.
5. **Still unread at the primary source:** PwC 2026 (403); Dell'Acqua et al. (403); NEJM AI medical coding (403); openai.com GDPval page (403, though the arXiv HTML was read); SpreadsheetBench's human 71.3% baseline (SEARCH-ONLY); the occupation list in ILO gradient 4 (PDF not opened); Lightcast 2026 charts (images); Canaries occupation-level numbers (figures only).
6. **No measured AI-on-task evidence** for #4 list cleaning, #8 scheduling, #11 variance analysis, #13 invoice keying, #16 help-desk tickets, #18 resume screening (bias study SEARCH-ONLY in v1), or #20 claims. Their K score rests on Anthropic task penetration alone.
7. **The BLS factor table was read through a summarizer, in three chunks.** An AI mention could have been missed. Spot-check the table before quoting BLS on screen.
8. **Teachability (T) is judgment.** It needs a pilot: time a by-hand run of the top 3 with a real beginner.
9. **The core thesis is untested.** No study found tests whether learning a skill by hand first makes people better at understanding or supervising AI on it. Carried over from v1 gap 7.
10. **No newer GDPval results.** Only the October 2025 paper (Claude Opus 4.1 and GPT-5 era) was read.

---

## 7. Method and reproducibility

All computation is Class C: Python only, no model calls, run from the session scratchpad. Copies are in `data/`:
- `data/inputs/bls-ai-exposure-categories-2025-35.xlsx`: the BLS XLSX (FETCHED via WebFetch; curl got 403).
- `data/inputs/anthropic-job_exposure.csv` and `data/inputs/msft-ai_applicability_scores.csv`: as published. The task file (1.9 MB) is not copied. URL: https://huggingface.co/datasets/Anthropic/EconomicIndex/resolve/main/labor_market_impacts/task_penetration.csv
- `data/scripts/merge.py` joins the three on SOC code and writes `data/occupation-merge.csv`, 831 rows. `bls_ai.py` builds the category aggregates. `skills.py` holds the rubric and the skill-to-SOC/task mapping and writes `data/skills-scored.csv`. `showtasks.py` and `tasks.py` print the O*NET tasks each skill matched. `lookup.py` handles occupation and IWA lookups.
- Microsoft IWA metrics: https://raw.githubusercontent.com/microsoft/working-with-ai/main/iwa_metrics.csv. Indeed tracker: https://raw.githubusercontent.com/hiring-lab/ai-tracker/main/AI_posting.csv. WEF PDF: downloaded with curl and text extracted with pdftotext.

---

## 8. Sources (keys used above)

| Key | Source | Date | Status |
|---|---|---|---|
| BLSX | BLS, "AI exposure categories and 2025-35 employment projections" (XLSX) https://www.bls.gov/emp/ind-occ-matrix/ai-exposure-categories.xlsx ; page https://www.bls.gov/emp/publications/ai-exposure-categories.htm | page modified 2026-08-27 | FETCHED; aggregates MEASURED |
| BLSF | BLS Table 1.12, factors affecting occupational utilization, 2025-35 https://www.bls.gov/emp/tables/factors-affecting-occupational-utilization.htm | 2026 | FETCHED |
| BLSFS | BLS factsheet, AI impacts in the projections https://www.bls.gov/emp/factsheets/ai-impacts.htm | 2026-08-27 | FETCHED |
| ALMI | Massenkoff and McCrory, "Labor market impacts of AI," Anthropic https://www.anthropic.com/research/labor-market-impacts | 2026-03-05 | FETCHED |
| AEIJ | Anthropic EconomicIndex `labor_market_impacts/job_exposure.csv` https://huggingface.co/datasets/Anthropic/EconomicIndex/tree/main/labor_market_impacts | 2026-03 | MEASURED |
| AEIT | Anthropic EconomicIndex `labor_market_impacts/task_penetration.csv` (same folder) | 2026-03 | MEASURED |
| AEI1 | Anthropic Economic Index report, "Economic primitives" https://www.anthropic.com/research/anthropic-economic-index-january-2026-report | 2026-01-15 | FETCHED |
| AEI3 | Anthropic Economic Index report, "Learning curves" https://www.anthropic.com/research/economic-index-march-2026-report | 2026-03-24 | FETCHED |
| AEI6 | Anthropic Economic Index report, "Cadences" https://www.anthropic.com/research/economic-index-june-2026-report | 2026-06-26 | FETCHED |
| MSW | Tomlinson, Jaffe, Wang, Counts, Suri, "Working with AI," arXiv 2507.07935v7 https://arxiv.org/abs/2507.07935 | v7 2026-10-23 (NeurIPS 2026) | FETCHED (PDF text extracted) |
| MSD | Microsoft working-with-ai data (`ai_applicability_scores.csv`, `iwa_metrics.csv`) https://github.com/microsoft/working-with-ai | 2025-2026 | MEASURED |
| M365 | Counts et al., "AI in the enterprise: How people use M365 Copilot Chat," arXiv 2605.23958 https://arxiv.org/abs/2605.23958 | 2026-05 | FETCHED |
| GDPV | Patwardhan et al., "GDPval," arXiv 2510.04374 https://arxiv.org/abs/2510.04374 | 2025-10-05 | FETCHED (HTML) |
| CAN | Brynjolfsson, Chandar, Chen, "Canaries in the Coal Mine?" https://digitaleconomy.stanford.edu/news/canariesaug26/ ; PDF https://digitaleconomy.stanford.edu/app/uploads/2026/08/Canaries_August2026.pdf | 2026-08-12 | FETCHED |
| HV | Humlum and Vestergaard, NBER w33777 https://www.nber.org/papers/w33777 | 2025-05, revised 2026-03 | FETCHED |
| WEF | WEF, Future of Jobs Report 2025 https://reports.weforum.org/docs/WEF_Future_of_Jobs_Report_2025.pdf | 2025-01 | FETCHED |
| ILO | Gmyrek et al., ILO Working Paper 140 https://www.ilo.org/node/706766 | 2025-05-20 | FETCHED |
| IND25 | Hering and Rojas, Indeed "AI at Work Report 2025" https://hiringlab.indeed.com/2025/09/23/ai-at-work-report-2025-how-genai-is-rewiring-the-dna-of-jobs/ | 2025-09-23 | FETCHED |
| INDT | Indeed Hiring Lab AI tracker data https://github.com/hiring-lab/ai-tracker | through 2026-09-30 | MEASURED |
| LC25 | Lightcast, "Beyond the Buzz" https://lightcast.io/resources/blog/beyond-the-buzz-press-release-2025-07-23 | 2025-07-23 | FETCHED |
| LC26 | Lightcast, "Tech for Non-Tech Workers" https://lightcast.io/resources/blog/tech-for-non-tech-workers | 2026-03-24 | FETCHED |
| PWC | PwC 2026 Global AI Jobs Barometer https://pwc.com/gx/en/news-room/press-releases/2026/pwc-2026-ai-jobs-barometer.html | 2026-06-15 | SEARCH-ONLY |
| BLR | Brynjolfsson, Li, Raymond, "Generative AI at Work," NBER w31161 https://www.nber.org/papers/w31161 | 2023-04, revised 2023-11 | FETCHED |
| NZ | Noy and Zhang, Science 381 (2023) https://scale.stanford.edu/publications/experimental-evidence-productivity-effects-generative-artificial-intelligence | 2023-07 | FETCHED (abstract page; science.org 403) |
| DJIS | Dillon, Jaffe, Immorlica, Stanton, NBER w33795 https://www.nber.org/papers/w33795 | 2025-05, revised 2025-11 | FETCHED |
| CHATGPT | Chatterji et al., "How People Use ChatGPT," NBER w34255 https://www.nber.org/papers/w34255 | 2025-09 | FETCHED |
| WMH | Wiles, Munyikwa, Horton, NBER w30886 https://www.nber.org/papers/w30886 | 2023; Management Science 2025 | FETCHED |
| GS | Galdin and Silbert, "Making Talk Cheap," arXiv 2511.08785 https://arxiv.org/abs/2511.08785 | 2025-11-11 | FETCHED |
| SSB | Microsoft Excel blog, "Building Agent Mode in Excel" https://techcommunity.microsoft.com/blog/excelblog/building-agent-mode-in-excel/4457320 | 2025-09-29, updated 2025-10-23 | FETCHED (human 71.3%: SEARCH-ONLY, via https://www.theregister.com/2025/09/29/microsoft_vibe_working_office/) |
| BIRD | BIRD text-to-SQL leaderboard https://bird-bench.github.io/ | read 2026-11-06 (top entry dated 2026-10-22) | FETCHED |
| PENG | Peng et al., arXiv 2302.06590 https://arxiv.org/abs/2302.06590 | 2023-02 | FETCHED |
| METR25 | METR early-2025 developer study https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ | 2025-07-10 (marked out of date) | FETCHED |
| METR26 | METR uplift update https://metr.org/blog/2026-02-24-uplift-update/ | 2026-02-24 | FETCHED |
| STLEG | Magesh et al., "Hallucination-Free?" arXiv 2405.20362 https://arxiv.org/abs/2405.20362 | 2024-05-30 | FETCHED |
| MSINAI | News-Medical on Soroush et al., NEJM AI https://www.news-medical.net/news/20240422/AI-models-fall-short-in-medical-coding-accuracy.aspx | 2024-04-22 | FETCHED (secondary; primary 403) |
