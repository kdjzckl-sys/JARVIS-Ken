# Task inventory: Manual -> AI -> Both (lane "tasks")

Researched 2026-11-06. Class B (public web only). Source access date for every URL below: 2026-11-06.

## Answer first

1. **Start with seven tasks that sit in the largest occupations and have a documented AI failure mode you can film.** In order: (1) reconcile a bank statement to a ledger, (2) answer a customer complaint with a policy-grounded reply, (3) triage an inbox and schedule from it (admin), (4) clean and analyze a CSV, (5) screen resumes against a job description, (6) legal/policy research with citations, (7) summarize a meeting into action items. Each has a measured error rate or a court/tribunal consequence in section 3.
2. **"Common" is proxied by employment size of the occupation, not by task frequency.** No free source gave a ranked list of tasks by how often they are done. BLS gives headcount per occupation; I ranked job families by headcount and picked the canonical task from the BLS duty list (section 2). Treat the rank as a prior, not a measurement.
3. **The headcount is big where the "verify" skill is most teachable.** Secretaries/admin assistants 3.52M, customer service reps 2.67M, software developers (+QA) 1.91M, accountants/auditors 1.60M, wholesale/manufacturing sales reps 1.57M, bookkeeping clerks 1.53M (BLS OOH, 2025 data; URLs in section 2).
4. **Projected change splits the audience.** Declining: bookkeeping clerks -6%, customer service -5%, secretaries/admin -2% (2025-35). Growing: data scientists +35%, software +10%, project management +7%, market research +7%, HR specialists +6%, accountants +5%. The "keep your job" pitch lands hardest on the declining rows; the "get a better job" pitch lands on the growing rows.
5. **Evidence that AI errors are real but task-specific.** Legal research tools hallucinated 17% to 33% of the time in a Stanford test; GPT-4 got ICD-10-CM codes exactly right only 33.9% of the time in a Mount Sinai test; AI-generated code failed security tests in 45% of Veracode's cases. These are the cleanest "Both" pass hooks because the human check is concrete (look up the citation, look up the code, run the scanner).
6. **The thesis has support from one RCT and one field study, with caveats.** AI helped novice support agents +34% but experienced ones little (NBER, 2023); AI made experienced open-source developers 19% slower in METR's 2025 study, which METR itself now calls outdated. Do not cite either as current without the caveat.
7. **Unverified or missing:** task-level frequency, healthcare admin headcounts (BLS pages returned 403), Excel's rank in job postings, sales/marketing AI error rates. See section 5.

## 1. Format fit test used

A task qualifies if: (a) a beginner can do it by hand in under 20 minutes on screen, (b) there is an objectively checkable correct answer or a clear rubric, (c) AI can attempt it from a pasted input with no account sign-in or private data, (d) there is a documented way AI fails. Tasks with no checkable output (strategy, "brainstorming") are excluded.

## 2. Occupation headcount (the ranking input)

All BLS Occupational Outlook Handbook pages; the pages currently show **2025** employment and **2025-35** projections (not 2024-34). Accessed 2026-11-06. Pay is May 2025 median.

| Rank | Job family | BLS occupation | Employment 2025 | Change 2025-35 | Median pay | Source |
|---|---|---|---|---|---|---|
| 1 | Admin/ops | Secretaries and administrative assistants | 3,515,600 | -2% | $48,310 | https://www.bls.gov/ooh/office-and-administrative-support/secretaries-and-administrative-assistants.htm |
| 2 | Customer support | Customer service representatives | 2,666,000 | -5% | $44,770 | https://www.bls.gov/ooh/office-and-administrative-support/customer-service-representatives.htm |
| 3 | Software | Software developers + QA/testers | 1,905,400 | +10% | $134,040 | https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm |
| 4 | Finance/accounting | Accountants and auditors | 1,595,200 | +5% | $83,680 | https://www.bls.gov/ooh/business-and-financial/accountants-and-auditors.htm |
| 5 | Sales | Wholesale and manufacturing sales reps | 1,571,400 | 0% | $76,460 | https://www.bls.gov/ooh/sales/wholesale-and-manufacturing-sales-representatives.htm |
| 6 | Finance/accounting | Bookkeeping, accounting, auditing clerks | 1,532,400 | -6% | $50,670 | https://www.bls.gov/ooh/office-and-administrative-support/bookkeeping-accounting-and-auditing-clerks.htm |
| 7 | Project mgmt | Project management specialists | 1,094,300 | +7% | $102,320 | https://www.bls.gov/ooh/business-and-financial/project-management-specialists.htm |
| 8 | Marketing | Market research analysts | 952,700 | +7% | $78,760 | https://www.bls.gov/ooh/business-and-financial/market-research-analysts.htm |
| 9 | HR/recruiting | Human resources specialists | 939,700 | +6% | $75,940 | https://www.bls.gov/ooh/business-and-financial/human-resources-specialists.htm |
| 10 | Legal | Paralegals and legal assistants | 404,900 | 0% | $62,890 | https://www.bls.gov/ooh/legal/paralegals-and-legal-assistants.htm |
| 11 | Marketing/comms | Public relations specialists | 314,500 | +2% | $74,750 | https://www.bls.gov/ooh/media-and-communication/public-relations-specialists.htm |
| 12 | Data/analytics | Data scientists | 275,600 | +35% | $120,230 | https://www.bls.gov/ooh/math/data-scientists.htm |
| n/a | Healthcare admin | Medical secretaries; medical records specialists | not retrieved (BLS returned 403) | n/a | n/a | https://www.bls.gov/ooh/office-and-administrative-support/medical-secretaries-and-administrative-assistants.htm ; https://www.bls.gov/ooh/healthcare/medical-records-specialists.htm |

Caveats: headcount is a proxy for how often a task is done, not a measure of it. An earlier search snippet quoted customer service reps at 2.8M for 2024; the BLS page now shows 2.67M for 2025, so the 2.8M figure is from the prior edition. Marketing as a family is under-counted here (no marketing manager, advertising, or content roles pulled).

Where AI is actually used at work (cross-check on what to cover):
- Anthropic Economic Index, Sept 2025 report, Claude.ai data from Aug 2025: computer/math tasks 36% of conversations, educational instruction 12%, business and financial operations 3%, management 3%; directive (hand-off-whole-task) use rose from 27% to 39%. https://www.anthropic.com/research/anthropic-economic-index-september-2025-report (measured on Claude.ai sample; Claude.ai users skew technical, so this over-represents coding).
- Microsoft Copilot Chat study (arXiv 2605.23958, submitted 2026-05-11, about 5.5M sessions): writing is the most common use, then information retrieval, analysis, decision-making, and evaluating/diagnosing programs. No per-category percentages were visible in the abstract. https://arxiv.org/abs/2605.23958

Job-posting demand (skills, not tasks):
- Lightcast + America Succeeds, July 2025, over 75 million postings: 76% request at least one durable skill, 47% request three or more. https://lightcast.io/resources/blog/growing-demand-for-durable-skills
- Lightcast count of desirable skills in US postings: communication 173,832, management 131,852. This figure came via a search summary of a secondary page and was not checked against Lightcast directly; flagged unverified.
- Lightcast, July 2025: AI-skill postings carry a 28% salary premium (headline only, not opened). https://lightcast.io/resources/blog/beyond-the-buzz-press-release-2025-07-23

## 3. The inventory

Ordered by the rank in section 2, then evidence strength. "Fail evidence" says whether the way AI goes wrong is measured (M), anecdotal (A), or inferred (I).

### A. Admin/ops (rank 1, 3.52M)

**A1. Triage an inbox and schedule from it.**
- Manual: sort 20 emails into act/reply/delegate/file; build the calendar with conflicts resolved. BLS duty basis: booking appointments, keeping calendars current.
- AI approach: paste anonymized emails and the calendar as text; prompt for a prioritized list with deadlines and proposed slots.
- Human check: re-read each email's actual deadline against the AI's date; check each proposed slot against the real calendar, time zones included.
- Usual failure: invented or shifted dates, missed conflicts, wrong time zone. Fail evidence: I (no measured rate found).
- Source for duties: https://www.bls.gov/ooh/office-and-administrative-support/secretaries-and-administrative-assistants.htm

**A2. Summarize a meeting into action items with owners and dates.**
- Manual: listen to a 15-minute recording, write decisions, owners, due dates.
- AI approach: paste the transcript; ask for decisions, owners, deadlines, and "quote the line each came from."
- Human check: every action item must trace to a transcript line; check names and dates.
- Usual failure: omitted items, invented details, wrong speaker. Fail evidence: M, partial. COLING 2025 meeting-summary benchmark (200 AI summaries): GPT-4 Turbo identified errors about 86% overall but only about 76% for partial omissions and about 72% for hallucinations, which means error detection itself is weak. Via search summary; primary paper at https://aclanthology.org/2025.coling-main.143.pdf not opened. A vendor-blog figure of 11-13% speaker-attribution error is unverified. A "97% of summaries missing information" claim could not be traced and should not be used.

**A3. Write a professional email in the right tone.**
- Manual: draft a reply to a difficult message in your own words.
- AI approach: give context, recipient, goal, and tone constraints.
- Human check: facts, commitments the email makes on your behalf, tone fit.
- Usual failure: too formal or robotic; commits to things you did not agree to. Fail evidence: M, survey only. ZeroBounce survey (750 employees, 250 managers): 59% say "too formal or robotic" signals AI. A separate survey of 1,100 professionals found only 40-52% of employees saw supervisors using high AI assistance as sincere vs 83% for low assistance. Both from secondary pages, originals not opened. https://www.marketingprofs.com/charts/2025/53844/how-ai-is-used-for-workplace-emails-study-zerobounce ; https://cordis.europa.eu/article/id/461081-should-ai-write-your-work-emails

### B. Customer support (rank 2, 2.67M)

**B1. Answer a customer complaint using the company policy.**
- Manual: read the policy page, identify the rule that applies, write the reply with the correct remedy. BLS duty basis: process returns and complaints.
- AI approach: paste the policy and the complaint, instruct "answer only from the policy, quote the clause, say 'escalate' if not covered."
- Human check: find the clause the AI quoted; confirm the remedy is allowed.
- Usual failure: invents policy. Fail evidence: M (case). Moffatt v. Air Canada, 2024 BCCRT 149, decided 2024-02-14: chatbot told a customer he could claim a bereavement fare retroactively; the tribunal found negligent misrepresentation and awarded $650.88 plus $36.14 interest and $125 fees ($812.02 total). Small-claims tribunal, so narrow precedent. https://www.mccarthy.ca/en/insights/blogs/techlex/moffatt-v-air-canada-misrepresentation-ai-chatbot
- Productivity context: Brynjolfsson, Li, Raymond, "Generative AI at Work," NBER w31161 (April 2023, rev. Nov 2023): AI assistant raised issues resolved per hour about 14% across 5,179 agents, 34% for novices, minimal for experienced. https://www.nber.org/papers/w31161
- Source for duties: https://www.bls.gov/ooh/office-and-administrative-support/customer-service-representatives.htm

### C. Software (rank 3, 1.91M)

**C1. Write a small function with tests.**
- Manual: write and test a function (for example parse dates) yourself.
- AI approach: spec with examples; ask for code plus tests.
- Human check: run the tests you wrote first; read for edge cases; run a security scan.
- Usual failure: insecure or subtly wrong code that passes happy-path tests. Fail evidence: M. Veracode GenAI Code Security Report (2025-07-30): across 80 tasks and over 100 models, LLM code had vulnerabilities in 45% of test cases; Java over 70%; Python/C#/JS 38-45%; XSS defense failed in 86% of relevant samples. The 45% is a share of benchmark cases, not of real code. Vendor-produced. https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/
- Productivity caveat: METR RCT (16 experienced developers, 246 issues, early-2025 tools): 19% slower with AI, while developers believed they were about 20% faster. METR now labels this outdated (Feb 2026 update). https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/

**C2. Debug a failing function.** Manual: read the stack trace, bisect. AI: paste error and code. Check: reproduce, confirm the fix addresses the cause, not the symptom. Failure: patches that hide the error. Fail evidence: I.

### D. Finance/accounting (ranks 4 and 6, 1.60M and 1.53M)

**D1. Reconcile a bank statement to a ledger.**
- Manual: tick each line, list unmatched items, explain the difference. BLS duty basis: reconcile records and report discrepancies.
- AI approach: paste both tables as CSV; ask for matches, unmatched items, and a one-line reason each.
- Human check: re-total both sides; spot-check 5 matches and every "unmatched."
- Usual failure: misses amount typos or outliers; wrong ranges in formulas. Fail evidence: M, partial. FLARE benchmark (arXiv 2506.17330, 20 LLMs, spreadsheet with 12 seeded errors): Gemini 2.5 Pro caught 12 of 12, GPT-4o mini 2 of 12; models were weaker on surface data issues (outliers, typos) than on formula logic. Found via search summary. No reconciliation-specific benchmark found. https://arxiv.org/pdf/2506.17330
- Source for duties: https://www.bls.gov/ooh/office-and-administrative-support/bookkeeping-accounting-and-auditing-clerks.htm

**D2. Build a spreadsheet formula (lookup, SUMIFS, variance).**
- Manual: write the formula, test on three known rows.
- AI approach: describe the columns and the question; ask for the formula and an explanation.
- Human check: compute three rows by hand; compare; check the range covers all rows.
- Usual failure: wrong ranges, breaks when information is limited or the problem is complex. Fail evidence: M, partial. Thorne (arXiv 2309.00095, 2023): correct on straightforward reasoning, degrades with limited or ambiguous information. ICAEW covered a newer Oct 2025 Thorne study but the page body would not load, so its numbers are unread. https://arxiv.org/abs/2309.00095 ; https://www.icaew.com/insights/viewpoints-on-the-news/2025/oct-2025/the-best-and-worst-genais-for-spreadsheets

**D3. Categorize 50 expenses into the right accounts.** Manual: assign each to a chart of accounts. AI: paste the chart and the list. Check: audit a sample, check anything ambiguous (meals vs entertainment). Failure: confident wrong category for ambiguous items. Fail evidence: I.

### E. Sales (rank 5, 1.57M)

**E1. Research a prospect and write a first-touch email.**
- Manual: find the company's size, recent news, and a real reason to write; draft 5 sentences. BLS duty basis: find prospective customers; contact customers about needs.
- AI approach: paste a public company page; ask for three facts with the source line and a short email.
- Human check: verify each fact against the page; delete any claim without a line behind it; check the email makes no promise you cannot keep.
- Usual failure: invented facts, generic flattery. Fail evidence: I/A. No measured rate found. Use only public company pages in videos.
- Source for duties: https://www.bls.gov/ooh/sales/wholesale-and-manufacturing-sales-representatives.htm

### F. Project management (rank 7, 1.09M)

**F1. Turn a vague request into a plan with milestones and a budget check.**
- Manual: list deliverables, dependencies, durations, and total cost.
- AI approach: give the request and constraints; ask for a task list with dependencies and durations.
- Human check: sum durations along the critical path; sum the budget; check for missing dependencies.
- Usual failure: arithmetic errors, optimistic durations, missing dependencies. Fail evidence: I.
- Source for duties: https://www.bls.gov/ooh/business-and-financial/project-management-specialists.htm

### G. Marketing / market research (ranks 8 and 11, 0.95M and 0.31M)

**G1. Summarize competitor positioning from public pages.** Manual: read three competitor sites, fill a comparison table. AI: paste the three pages; ask for a table with quoted evidence. Check: confirm each cell against the page. Failure: blends competitors, fills empty cells. Fail evidence: I. Duty basis: gather data on competitors and market conditions (BLS market research analysts: https://www.bls.gov/ooh/business-and-financial/market-research-analysts.htm).

**G2. Write a press release or product description from facts.** Manual: write from a fact sheet. AI: give the fact sheet. Check: every claim maps to a fact; no invented quotes or statistics. Failure: invented quote or stat. Fail evidence: I. Duty basis: https://www.bls.gov/ooh/media-and-communication/public-relations-specialists.htm

### H. HR / recruiting (rank 9, 0.94M)

**H1. Screen resumes against a job description.**
- Manual: write 4-5 must-have criteria first, then score each resume against them.
- AI approach: give the criteria and the resumes (synthetic ones for the video); ask for a score with evidence lines.
- Human check: confirm each evidence line exists on the resume; re-score blind to name; check for criteria the AI added.
- Usual failure: name-based bias. Fail evidence: M. University of Washington study (presented 2024-10-22, AAAI/ACM AIES; arXiv 2407.20371): three open-source embedding models, 554 resumes, 571 job descriptions, 120 names. White-associated names favored 85% of the time vs 9% for Black-associated; male-associated 52% vs female-associated 11%. Models were research models, not commercial hiring products. Percentages from a search summary; GeekWire page returned 403. https://www.washington.edu/news/2024/10/31/ai-bias-resume-screening-race-gender/ ; https://www.arxiv.org/pdf/2407.20371
- Source for duties: https://www.bls.gov/ooh/business-and-financial/human-resources-specialists.htm
- Production note: use fabricated resumes only; no real candidate data on screen.

### I. Data / analytics (rank 12 by size, fastest growing, 275,600, +35%)

**I1. Clean a CSV and report one number (for example average order value by month).**
- Manual: remove duplicates, fix types, pivot, compute.
- AI approach: paste or upload the CSV; ask for the cleaning steps and the number.
- Human check: row counts before and after each step; recompute one month by hand; check filters and joins.
- Usual failure: silent error, such as an inner join that drops rows or a shifted dataframe, with a clean-looking result. Fail evidence: A (practitioner reports). DSDBench (EMNLP 2025; 1,117 examples, 357 pandas) measures bug-finding in data-science code, but I did not obtain an accuracy figure. https://aclanthology.org/anthology-files/pdf/emnlp/2025.emnlp-main.878.pdf
- Source for duties: https://www.bls.gov/ooh/math/data-scientists.htm

### J. Legal / paralegal (rank 10, 0.40M)

**J1. Find authority for a legal question and cite it.**
- Manual: use a free case database, find the statute or case, read it, quote the relevant line. BLS duty basis: research relevant laws and legal articles.
- AI approach: ask the model for the rule and citations.
- Human check: look up every citation; confirm the quote and that the case is still good law.
- Usual failure: fabricated or misattributed authority. Fail evidence: M. Stanford RegLab/HAI preprint "Hallucination-Free?" (arXiv 2405.20362, submitted 2024-05-30): Lexis+ AI and Westlaw AI-Assisted Research and Ask Practical Law AI each hallucinated between 17% and 33% of the time (revised version: Westlaw about 33-34%, Lexis+ AI about 17%, GPT-4 about 43% per secondary coverage; vendors contested the method). Lexis accuracy 65%, Westlaw 42% per secondary coverage. https://arxiv.org/abs/2405.20362 ; https://hai.stanford.edu/news/ai-trial-legal-models-hallucinate-1-out-6-queries (page text would not load) ; https://www.lawnext.com/2024/06/in-redo-of-its-study-stanford-finds-westlaws-ai-hallucinates-at-double-the-rate-of-lexisnexis.html
- Source for duties: https://www.bls.gov/ooh/legal/paralegals-and-legal-assistants.htm
- Production note: educational content, not legal advice; say so.

### K. Healthcare admin (headcount not retrieved)

**K1. Assign an ICD-10-CM code from a diagnosis description.**
- Manual: look up the term in the code index, confirm in the tabular list, check required digits.
- AI approach: ask for the code.
- Human check: look up the AI's code in the official code set; compare the description word for word.
- Usual failure: plausible but wrong code, often near-miss. Fail evidence: M. Mount Sinai study (NEJM AI, online 2024-04-19): best model GPT-4 exact match ICD-9-CM 45.9%, ICD-10-CM 33.9%, CPT 49.8%; all models under 50%. https://www.news-medical.net/news/20240422/AI-models-fall-short-in-medical-coding-accuracy.aspx . A medRxiv preprint on 100 random codes found GPT-4 exact match of 13% for ICD-10-CM (secondary summary): https://www.medrxiv.org/content/10.1101/2023.07.07.23292391.full.pdf . These tested older models (GPT-4 era); newer models and retrieval pipelines do better (one retrieve-rank test reported 100% on 100 simple single-term diagnoses vs 6% for plain GPT-3.5, per search summary, not verified). Re-run the test on a current model before filming.
- Production note: use public code sets and invented diagnoses only; no patient data.

## 4. Production implications

- **Pick tasks where the check is a lookup, count, or re-total.** D1, J1, K1, C1, I1 have a mechanical check, so the "Both" pass is demonstrable on screen in under two minutes.
- **Re-run every failure live on the current model before filming.** Most measured error rates above come from 2023-2025 models. A video showing a failure that no longer reproduces is the fastest way to lose credibility with this audience, and it is also the "templated content" risk the brief already flags.
- **Fabricated inputs only.** Synthetic resumes, invented diagnoses, mock ledgers. Keeps the channel Class B.
- **Do not claim a job-loss number.** This lane did not research displacement; the BLS projections above are the only forward-looking figures and they are occupation-level, not AI-attributed.

## 5. Gaps and unverified items

- No source ranked tasks by how often they are performed. O*NET task statements and importance scores were not pulled (a search did not return a verified ranking; a third-party figure of 3.84/5 mean importance for one activity is unverified).
- BLS OEWS May 2024 national table is a zip download; not parsed. Occupation rank is from OOH pages instead, and only for the 12 occupations I chose. Occupations like retail salespersons, cashiers, and general office clerks were not checked, and may outrank some of the above.
- Healthcare admin (medical secretaries, medical records specialists) headcounts: BLS pages returned 403.
- No job-posting source naming Excel, SQL, or specific tasks with counts. Lightcast communication/management counts are secondary.
- No measured AI error rate for sales research, project planning, PR/marketing copy, inbox triage, or expense categorization. Those rows are marked I (inferred).
- Primary papers not opened (only abstracts or search summaries): FLARE, COLING 2025 meeting summaries, Thorne 2025 (ICAEW page truncated), Stanford legal figures other than the 17%-33% abstract line, medRxiv ICD paper, DSDBench.
- Anthropic Economic Index figures are for Claude.ai conversations and skew to coding; they do not describe the labor market.
- Many studies use 2023-2025 models; current-model performance is unmeasured here.
- YPP "inauthentic content" risk for a faceless AI-voice channel remains unverified (carried from BRIEF.md).
