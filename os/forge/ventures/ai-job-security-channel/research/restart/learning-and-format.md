# Learning demand and teaching format (restart lane: learn + format)

**Researched:** 2026-11-06, for workflow `ajs-restart`. **Class:** B (public pages only, nothing signed in, nothing posted).
**Frame:** the corrected channel in `BRIEF.md` ("Correction 2026-11-06 PM"). Every episode teaches one skill at three levels: Level 1 by hand, Level 2 with AI while the viewer drives, Level 3 AI does most of it and the viewer maps its work back to the Level 1 steps. This file does not rank skills (that is `skills-exposure.md`). It answers two questions: what are people trying to learn, and how do the best channels teach a skill so people can follow it.

**Status tags.** FETCHED = I opened the primary page or file. SEARCH-ONLY = seen only in a search-result summary. MEASURED = computed by us with code, today, from public endpoints. The scripts and raw data for every MEASURED line are in `research/restart/data/learning-and-format/` (see the last section), so each number can be re-run.

---

## Answer first

1. **People search for the skill first and the AI version second, and the gap is closing.** On YouTube search in the US over the last 52 weeks, "pivot table" averaged 37.3 against 10.8 for "copilot excel" in the same Google Trends comparison. "Pivot table" fell 32% year on year and "copilot excel" rose 50%. On Google web search, "pivot table" (58.7) is still about 5 times "copilot excel" (12.4), which doubled (+106%). The audience is halfway through switching, and that is the moment a bridge format fits. (MEASURED, Google Trends)
2. **The fear query is close to zero next to the how-to query.** In the same YouTube comparison, "will ai take my job" scored 0.0 against 82.9 for "how to use ai". On Google web, "will ai take my job" and "jobs ai can't replace" both scored 0.0 and "ai proof jobs" 0.6, against 65.9 for "how to use ai". People do not search their way out of the fear. They search for how to do things. (MEASURED, Google Trends; 0 means under 1% of the top term in the set, not zero searches)
3. **The AI variant now exists for most work skills, but the plain "how to" still wins autocomplete.** For 18 of 30 work skills, the exact phrase "<skill> with ai" is itself a YouTube autocomplete suggestion, so enough people type it. For 25 of the 30 skills, none of the 10 suggestions for "how to <skill>" contains an AI word. Titles should lead with the skill and add the AI part second. (MEASURED, YouTube autocomplete)
4. **Copilot searches are work tasks. ChatGPT searches are mostly life, money and content.** Of 62 YouTube suggestions for "how to use copilot to ...", 73% are work tasks (analyze Excel data, answer emails, summarize a document). For "how to use chatgpt to ..." (174 suggestions), work tasks are 11%, job search 16%, money and trading 16%, and content and images 23%. A channel about skills at work should lean on Microsoft 365, Excel and Copilot vocabulary. (MEASURED, our keyword buckets)
5. **The 2025-2026 reports agree that checking AI output is now a core skill.** Microsoft's 2026 Work Trend Index surveyed 20,000 AI-using knowledge workers. The human skills they ranked as mattering more were "quality control of AI output" (50%) and critical thinking (46%), and 86% treat AI output as "a starting point, not a final answer". LinkedIn (Oct 2026): members who list AI literacy are 78% more likely to get hired, and postings that require it rose about 65% in a year. Coursera 2026: GenAI enrollments rose 234% and "AI proficiency is now essential for non-technical roles". (FETCHED)
6. **The learning research backs the three-level order, and it says how Level 2 must work.** In a field trial with about 1,000 students, plain ChatGPT raised practice scores 48% and then lowered exam scores 17%. A tutor version that gave hints instead of answers raised practice 127%, with no exam loss. Anthropic's 2026 trial found the same pattern: the AI group scored 50% on a mastery quiz against 67% for the group that coded by hand. Asking for explanations protected learning, and handing the whole task over hurt it. So Level 2 prompts must keep the viewer doing the steps (ask for a hint, a check, an explanation), and Level 3 delegation comes only after the viewer has done the task by hand. (FETCHED)
7. **Step-by-step tutorials are watched like a reference, not like a show.** In 6.9 million edX sessions, students watched only 2 to 3 minutes of each tutorial no matter how long it was. They re-watched tutorials more often than lectures, and they paused at step boundaries. The authors recommend bookmarks and big text signposts at transitions (Guo, Kim and Rubin 2014). For us that means one chapter per step, each step usable on its own, and a Level 3 map that links back to the Level 1 chapters. (FETCHED)
8. **What the top teaching channels do (20 videos measured).** The median video runs 13:11. 17 of 20 have chapters, with a median of 10 chapters and about 82 seconds per chapter. The median intro chapter lasts 40 seconds. 12 of 20 descriptions offer a practice file, download or template. The accounting hits (Accounting Stuff, LYFE Accounting) put "Step 1 ... Step 7" in their chapter titles. Jeff Su's "AI Agents, Clearly Explained" (5.6M views) is built as "Level 1 / Level 2 / Level 3", so a leveled structure already works for this audience. (MEASURED)
9. **The gap is real on what I could search.** Manual-skill channels moved their new uploads to AI. Kevin Stratvert titled 19 of his last 30 uploads with AI, but only 1 of his 30 most popular videos. Teacher's Tech: 24 of 30 against 1 of 30. Excel Campus: 11 of 30 against 0 of 30. The AI videos skip the manual skill: Kevin Stratvert's "VLOOKUP with Copilot" gives the manual way one 53-second chapter, "Why not do it manually". The big "Excel with AI" courses (4.3M and 2.5M views) put AI in one chapter near the end of a 9-hour course. The supervision videos that exist start from "the hidden danger of AI mistakes", which is v1's framing. In 16 YouTube searches I found no video that teaches a skill by hand, then with AI step by step, then delegated with a map back. Absence is not proven, because logged-out search shows about 10 results per query. (MEASURED)
10. **Monetization: the policy changed again in July 2026, and one new rule touches this channel directly.** The YPP page now lists four buckets: Generic or Repetitive Content (renamed "inauthentic content" on 15 July 2025), Reused content, Unsatisfying or Off-putting Content, and **AI Personas Related to Sensitive Topics**. The last covers channels that "use AI-generated personas to deliver information on sensitive topics", with examples like an AI "doctor", AI podcast hosts giving financial guidance, and AI personas giving legal advice. Enforcement is per channel; TechCrunch reports YouTube's Matt Halprin as saying any channel with "too much" of these content types "will not be able to monetize". The page says nothing about synthetic voices as such. Our finance, legal and health skills (bookkeeping, reconciliations, legal research, medical coding) sit next to this rule. The safe shape: never present the narrator as a human expert, teach a procedure on made-up data rather than give advice, and consider a human voice for those episodes. (FETCHED)

---

## Part A. What people are trying to learn

### A1. Google Trends, US, last five years (MEASURED 2026-11-06 17:55 and 17:57 local)

Values are relative (0-100) inside each comparison set, so compare across a row only within the same set. "Last 52w" is the mean weekly value for Nov 2025 to Nov 2026 and "prior 52w" the year before. The final week (Nov 1-7, 2026) is partial. "How to use ai" is a broad match, so it includes queries like "how to use ai to make videos".

**YouTube search property**

| Set | Term | Prior 52w | Last 52w | YoY |
|---|---|---|---|---|
| Skill vs AI (Excel) | pivot table | 55.0 | 37.3 | -32% |
| | copilot excel | 7.2 | 10.8 | +50% |
| | excel ai | 8.2 | 10.2 | +24% |
| | chatgpt excel | 1.8 | 0.9 | -49% |
| Skill vs AI (Excel) | excel formulas | 40.9 | 34.3 | -16% |
| | copilot excel | 17.7 | 26.6 | +50% |
| | excel ai | 20.5 | 25.3 | +23% |
| | chatgpt excel | 4.3 | 2.1 | -51% |
| Fear vs how-to | how to use ai | 69.6 | 82.9 | +19% |
| | learn ai | 15.8 | 19.0 | +20% |
| | ai skills | 2.5 | 9.0 | +263% |
| | will ai take my job | 0.0 | 0.0 | n/a |
| Which assistant | how to use ai | 69.6 | 82.9 | +19% |
| | how to use claude | 1.6 | 31.2 | from near 0 |
| | how to use chatgpt | 24.8 | 17.0 | -31% |
| | how to use gemini | 5.5 | 7.6 | +40% |
| | how to use copilot | 5.0 | 6.4 | +29% |
| Tutorials | ai tutorial | 36.4 | 48.2 | +33% |
| | excel tutorial | 7.2 | 7.4 | +3% |
| | sql tutorial | 3.7 | 4.9 | +33% |
| | chatgpt tutorial | 3.2 | 4.9 | +51% |
| | power bi tutorial | 4.5 | 3.3 | -26% |
| Writing a job document | cover letter | 40.4 | 33.6 | -17% |
| | ai cover letter / chatgpt cover letter | 0.0 | 0.0 | n/a |
| Accounting | bookkeeping | 35.7 | 38.4 | +8% |
| | quickbooks tutorial | 11.3 | 11.2 | -1% |
| | ai accounting | 0.7 | 3.1 | +371% |
| | ai bookkeeping | 0.0 | 0.2 | n/a |
| Concepts | claude code | 5.5 | 47.9 | +765% |
| | ai agents | 12.1 | 19.5 | +62% |
| | prompt engineering | 3.8 | 3.3 | -13% |

**Google web search**

| Set | Term | Prior 52w | Last 52w | YoY |
|---|---|---|---|---|
| Excel skill vs AI | pivot table | 67.3 | 58.7 | -13% |
| | vlookup | 45.2 | 35.9 | -21% |
| | xlookup | 17.2 | 16.5 | -4% |
| | copilot excel | 6.0 | 12.4 | +106% |
| | chatgpt excel | 11.6 | 11.2 | -3% |
| AI learning | ai course | 31.1 | 60.4 | +94% |
| | ai skills | 19.0 | 47.8 | +152% |
| | prompt engineering | 12.6 | 30.3 | +141% |
| | ai literacy | 3.9 | 12.9 | +229% |
| Fear vs how-to | how to use ai | 43.0 | 65.9 | +53% |
| | ai proof jobs | 0.2 | 0.6 | small base |
| | will ai take my job; jobs ai can't replace | 0.0 | 0.0 | n/a |
| Resume | resume | 76.7 | 72.2 | -6% |
| | ai resume | 3.5 | 3.9 | +12% |
| | chatgpt resume | 1.3 | 1.1 | -17% |

Read:
- Manual Excel queries are falling and the Copilot version is rising, but the manual queries are still 3 to 5 times larger. An episode titled with the skill name ("Pivot tables") catches the bigger stream. The AI half of the title ("...with Copilot") catches the faster-growing one.
- "ChatGPT" as a keyword is losing to generic "AI" and to "Claude" on YouTube. Name the skill and the job, not the brand, in titles. Mention the tool in the description and on screen.
- Resume and cover-letter searches barely have an AI variant on YouTube or Google. People search the document, not the tool.

### A2. YouTube autocomplete (MEASURED 2026-11-06 17:50, suggestqueries.google.com, ds=yt, hl=en, gl=us)

Autocomplete shows what people type, with no volume. I probed 30 work skills with five patterns ("how to X", "X", "X with ai", "X with chatgpt", "X with copilot") plus Google web, and expanded five stems from a to z.

**Skill-by-skill.** "How-to AI" = how many of the 10 "how to X" suggestions contain an AI word. "AI sugg" = unique YouTube suggestions across the four non-how-to probes that contain an AI word. "Exact" = "X with ai" is itself a suggestion.

| Skill | How-to AI | AI sugg | Exact | Example AI suggestions |
|---|---|---|---|---|
| power query / power bi | 0 | 25 | yes | power bi with copilot; power bi with claude ai |
| data analysis | 2 | 18 | yes | data analysis with ai claude; data analysis with ai agents |
| make a presentation | 0 | 18 | yes | create a presentation with ai; create presentation with ai canva |
| sql | 0 | 16 | yes | learn sql with chatgpt; sql github copilot |
| literature review | 2 | 15 | yes | literature review prompt chatgpt; lit review with ai |
| market research | 1 | 13 | yes | how to do market research with chatgpt; market research ai agent |
| excel dashboard | 3 | 11 | yes | create excel dashboard with ai; build dashboard in excel with ai |
| excel formulas | 0 | 9 | yes | excel formula copilot; excel formulas using ai |
| write a resume | 0 | 7 | yes | make a resume with ai; create a resume with claude ai |
| invoice | 0 | 7 | yes | create invoice with ai; invoice ai agent n8n |
| medical coding | 0 | 7 | yes | medical coding ai tools; **medical coding vs ai** |
| bank reconciliation | 0 | 5 | yes | bank reconciliation with copilot; bank reconciliation statement with ai |
| bookkeeping | 0 | 5 | yes | how to do bookkeeping with ai; bookkeeping ai agent |
| financial model | 1 | 5 | yes | financial modeling with chatgpt; build financial model with ai |
| clean data in excel | 0 | 4 | no | clean data with copilot in excel; data cleaning in excel using ai |
| write a report | 0 | 4 | no | how to write a report with chatgpt |
| screen resumes | 0 | 4 | no | ai for resume screening; resume screening using ai |
| write a proposal | 0 | 4 | no | how to write a business proposal with ai |
| pivot table | 0 | 3 | yes | pivot tables with copilot; pivot table excel with ai |
| vlookup | 0 | 3 | yes | vlookup copilot; vlookup chatgpt |
| write meeting minutes | 0 | 3 | no | meeting minutes with chatgpt; microsoft copilot meeting summary |
| content calendar | 0 | 2 | yes | content calendar with ai |
| legal research | 0 | 2 | yes | legal research with ai |
| write a cover letter | 0 | 2 | no | write a cover letter with chatgpt |
| xlookup | 0 | 1 | no | (only a vlookup suggestion) |
| project plan | 0 | 1 | no | (off-topic proposal suggestion) |
| budget in excel | 0 | 0 | no | none |
| write a business email | 0 | 0 | no | none |
| respond to customer complaints | 0 | 0 | no | none |
| write a press release | 0 | 0 | no | none |

Notes: the manual "how to" lists carry the work context, for example "how to bank reconciliation in quickbooks online / in excel / in xero / in tally". Many suggestions are in Indian languages ("...in tamil", "...in telugu"; 33 of 1,935 unique suggestions name an Indian language), so a large non-US audience learns these skills on YouTube.

**What people want AI to do** (alphabet expansion, first matching bucket wins; the buckets and regexes are ours, in `classify.py`):

| Stem | Unique | Job search | Work task | Study | Money / trading / business | Content / media | Other / personal |
|---|---|---|---|---|---|---|---|
| how to use chatgpt to ... | 174 | 16% | 11% | 12% | 16% | 23% | 22% |
| how to use ai to ... | 202 | 9% | 18% | 7% | 18% | 23% | 24% |
| how to use copilot to ... | 62 | 0% | 73% | 5% | 0% | 10% | 13% |

"chatgpt for ..." expands into about 40 roles and occupations by our count, among them finance roles (fp&a, taxes, small business owners), executive assistant, virtual assistants, hr professionals, recruiters, lawyers, nurses, physicians, clinicians, teachers, educators, project management, product managers, real estate agents, sales professionals, construction project management, contractors, electricians, network engineer, qa engineer, it professionals, journalists and writers. People search "AI for my job". This supports an episode title pattern that names the job ("...for bookkeepers") as well as the skill.

### A3. 2025-2026 reports on what workers are learning

| Report | What it says (exact where quoted) | Status / source |
|---|---|---|
| Microsoft Work Trend Index 2026, "Agents, human agency, and the opportunity for every organization" (May 5, 2026). Edelman DXI, 20,000 knowledge workers who use AI, 10 markets, fielded Feb 18 to Apr 7 2026 (a chart note says Apr 20) | Human skills that matter more as AI does work: "quality control of AI output (50%)" and "critical thinking ... (46%)". 86% treat "AI output as a starting point, not a final answer". "58% say they're producing work they couldn't have a year ago" (80% of "Frontier Professionals"). 53% of Frontier Professionals "intentionally pause before starting work to decide what should be done by AI versus a human" vs 33% of others | FETCHED https://www.microsoft.com/en-us/worklab/work-trend-index/agents-human-agency-and-the-opportunity-for-every-organization |
| Same index, regional cuts | 65% say AI skills are essential to compete (up from 50%); only 40% say they got enough AI training | SEARCH-ONLY (Ireland write-up) https://www.thinkbusiness.ie/articles/microsoft-ireland-work-trend-index-2026-ai-career-skills-workforce/ |
| LinkedIn release, Oct 27, 2026 | "members who list AI literacy skills are 78% more likely to get hired" and "11% more likely to receive a promotion". "The share of job postings requiring these skills has jumped roughly 65% in the last 12 months." Employers want AI skills in non-technical fields "including in marketing, design, project management, administration and writing" | FETCHED https://news.linkedin.com/2026/linkedin-data-shows-where-opportunity-is-emerging-as-work-changes . Method not published (noted by https://ppc.land/linkedin-members-with-ai-literacy-skills-78-more-likely-to-be-hired/ , FETCHED). The ppc.land piece words the growth differently ("65% in each of the past two years") than the primary; I use the primary |
| LinkedIn Skills on the Rise 2026 (Feb 24, 2026) | Ranks by growth in "skill acquisition and hiring success", Dec 1 2024 to Nov 30 2025 vs the prior year. Names Prompt Engineering, Large Language Models and AI Business Strategy among rising skills | FETCHED https://news.linkedin.com/2026/Skills-on-the-rise-2026 (the US ranked list was not on that page) |
| Same, US list order | "AI literacy" #1, then conflict mitigation, adaptability | SEARCH-ONLY, and possibly the 2025 list (syndicated local-news copies) |
| Coursera Job Skills Report 2026 (Jan 21, 2026). Nearly 6 million enterprise learners, 7,000+ institutions | GenAI enrollments "increased by 234% year-over-year"; "14 enrollments per minute"; "AI proficiency is now essential for non-technical roles". Data Quality +108% and Data Cleansing +103% YoY. Critical Thinking +168% (Data), +101% (Software & Product), +91% (IT). Within GenAI, Content Creation is the fastest-growing skill, Multimodal Prompts #8 | FETCHED https://blog.coursera.org/introducing-courseras-job-skills-report-2026-the-most-critical-skills-the-worlds-learners-need-this-year/ . Enterprise-learner sample, not the labor market |
| Udemy 2026 Global Learning & Skills Trends (released Sept 18, 2025). 17,000+ enterprise customers, Jul 2024 to Jun 2025 | Microsoft Copilot content consumption +3,400% YoY; GitHub Copilot +13,534%; adaptive skills +25%, critical thinking +37%, decision-making +38% | SEARCH-ONLY (Business Wire returned 403) https://www.businesswire.com/news/home/20250918925356/en |
| Pew, Feb 2025 (survey Oct 2024) | About a quarter of workers who had job training in the past year say it was AI-related | SEARCH-ONLY https://www.pewresearch.org/social-trends/2025/02/25/workers-exposure-to-ai/ |
| Pew, Oct 2025 (survey Sept 2025, 5,010 workers) | 21% of US workers say at least some of their work is done with AI | SEARCH-ONLY https://www.pewresearch.org/short-reads/2025/10/06/about-1-in-5-us-workers-now-use-ai-in-their-job-up-since-last-year/ |
| Pew, Nov 2018 (survey May 29 to June 11, 2018, 4,594 adults) | 51% of YouTube users say the site is "very important" for figuring out how to do things they haven't done before | FETCHED https://www.pewresearch.org/internet/2018/11/07/many-turn-to-youtube-for-childrens-content-news-how-to-lessons/ (old; cited only to show how-to is a core YouTube use) |

### A4. What this means for choosing and titling episodes

- **The best candidates combine large manual demand with a visible AI variant:** Excel analysis (pivot tables, formulas, dashboards, data cleaning), SQL and data analysis, presentations, bookkeeping and bank reconciliation, market and literature research, and resumes. Final ranking belongs to `skills-exposure.md`. This file only says these have learners searching for both halves.
- **Avoid leading with skills that have no AI search variant yet** (business email, complaint replies, press releases, budgets) unless the skills lane ranks them high for other reasons. They can still work, but the title must sell the skill alone.
- **Title shape the data supports:** skill first, AI second, job third when it fits. For example "Bank reconciliation by hand, with Copilot, and letting AI do it (for bookkeepers)". Do not build titles around "job security" or "will AI take my job"; v1 already found people do not search that phrase, and Trends now shows the fear queries near zero.
- **Tool vocabulary:** Copilot and Excel words match the work-task audience (73% work tasks in Copilot autocomplete; "copilot excel" +50% on YouTube). Claude is the fastest-rising assistant name on YouTube. ChatGPT is falling as a keyword on YouTube but still large on the web.

---

## Part B. How the best channels teach a skill

### B1. The channels (MEASURED 2026-11-06 17:56 from public channel pages; "latest 30" = the 30 most recent uploads, "popular 30" = the channel's Popular sort)

| Channel | Type | Subs | Latest-30 median length | Latest-30 median views (AI titles / other) | AI-titled: latest 30 / popular 30 | 30 uploads took |
|---|---|---|---|---|---|---|
| Kevin Stratvert | manual to AI | 4.49M | 9:24 | 66K / 36K | 19 / 1 | 2 months |
| Leila Gharani | manual (Excel, Office) | 3.09M | 10:31 | 65K / 162K | 5 / 2 | 1 year |
| Jeff Su | AI workflow | 1.94M | 13:34 | 317K / 196K | 25 / 10 | 1 year |
| Tina Huang | AI / learning | 1.37M | 20:24 | 253K / 134K | 21 / 10 | 1 year |
| ExcelIsFun | manual (Excel, faceless screen + voice) | 1.36M | 5:59 | none / 15K | 0 / 0 | 8 months |
| Teacher's Tech | manual to AI | 1.2M | 12:38 | 16.5K / 12.5K | 24 / 1 | 5 months |
| Matt Wolfe (mreflow) | AI news/tools | 1.03M | 29:31 | 129K / 116K | 25 / 25 | 3 months |
| Kenji Explains | manual (Excel) | 976K | 13:50 | 46K / 44K | 7 / 0 | 6 months |
| Futurepedia | AI tools / builds | 767K | 16:15 | 116.5K / 36K | 26 / 26 | 6 months |
| Simon Sez IT | manual courses (faceless screen + voice) | 731K | 7:28 | 1.8K / 1.9K | 11 / 0 | 1 month |
| Excel Campus (Jon Acampora) | manual (Excel) | 712K | 9:51 | 15K / 43K | 11 / 0 | 1 year |
| The AI Advantage | AI tools | 493K | 12:43 | 39.5K / 23K | 26 / 27 | 3 months |
| Skill Leap AI | AI tools | 343K | 14:33 | 43K / none | 30 / 12 | 6 months |

Caveats: views of recent uploads depend on age, so the AI-vs-other split is a rough signal, not a test. My regex flags titles that contain ai, chatgpt, copilot, gemini, claude, gpt, agent(s), llm, prompt(s), ollama or n8n. MyOnlineTrainingHub (883K) did not parse, and the "AndyStapleton" handle resolved to an unrelated 4-subscriber account, so both are excluded.

Read:
- **Every manual-skill channel's evergreen catalog is manual.** Their all-time hits are beginner skill tutorials: Excel Campus "Introduction to Pivot Tables, Charts, and Dashboards" 15.5M (2015), Teacher's Tech "Microsoft Excel Tutorial - Beginners Level 1" 13.6M, Kevin Stratvert "Excel Tutorial for Beginners" 7.8M, Leila Gharani "Excel Pivot Table EXPLAINED in 10 Minutes" 4.5M, Accounting Stuff "How To Do A Bank Reconciliation (EASY WAY)" 1.68M.
- **Their new uploads chase AI**, and for the two Excel-first teachers the AI titles earned less than their own manual titles (Leila 65K vs 162K, Excel Campus 15K vs 43K). That fits learners who come for the skill.
- **The AI-native channels' best videos explain a concept or teach a formula,** not a single tool: "AI Agents, Clearly Explained" (5.6M), "Master the Perfect ChatGPT Prompt Formula (in just 8 minutes)" (3.9M), "From Zero to Your First AI Agent in 25 Minutes" (4.5M).
- **Accounting skills have a manual audience and almost no AI teaching.** For "bank reconciliation manually vs ai", the AI results topped out at 6.1K views ("Claude Did My Bank Recs In 10 minutes"), and most were vendor demos. The same results page showed a manual tutorial at 1.68M. For "bookkeeping tutorial for beginners", the top results are all manual (LYFE Accounting 1.33M, Accounting Stuff 318K).

### B2. Inside the videos: structure of 20 high-performing tutorials (MEASURED from each watch page's description and metadata)

| Measure | Value |
|---|---|
| Median length | 13:11 |
| Videos with chapters | 17 of 20 |
| Median number of chapters | 10 |
| Median length of the first (intro) chapter | 40 s |
| Median seconds per chapter | ~82 s |
| Description offers a practice file, download, workbook, template or "follow along" | 12 of 20 |

Patterns worth copying, with examples:
- **Open on why and the result, then work.** Leila Gharani's pivot-table video opens with a "Why Use Excel Pivot Tables?" chapter (0:00 to 1:35), and every later chapter is one action: "Create a Pivot Table", "Add a Filter", "Refresh Pivot Tables". Kevin Stratvert's two AI videos in the sample end their intro chapter at 0:13 and 0:28.
- **Number the steps in the chapter titles.** Accounting Stuff spends about 5 minutes on what a reconciliation is and why, then runs "Step 1 - Get copies of the Bank Statement and Cash Book" through "Step 7 - Prepare the necessary Journal Entries". LYFE Accounting: "Step 1" to "Step 6 of the Bookkeeping Process". These numbers are what our Level 3 map points back to.
- **Leveled progressions already work.** Jeff Su "AI Agents, Clearly Explained" (5.6M): "Level 1: LLMs", "Level 2: AI Workflows", "Level 3: AI Agents", then "Real-world Example" and "Summary". Nate Herk "Every Level of Claude Explained in 21 Minutes" (323K): Level 1 to Level 5. Our Level 1/2/3 naming has precedent with this audience.
- **Show the prompt as an object, with good vs bad output.** Jeff Su's prompt-formula video gives each prompt part its own chapter (Task, Context, Exemplars, Persona, Format, Tone), then "Example using the Perfect Prompt Formula" and "Good vs. Bad Prompt Outputs". That is the model for our Level 2 prompt cards.
- **Give the file.** 12 of 20 descriptions offer a practice file or template. Leila Gharani's two beginner videos both do. Futurepedia's agent build (4.5M) ends with "Testing and Debugging" and "Possibilities From Here".
- **Signals of what to avoid.** The "with AI" mega-courses sell AI in the title and bolt it on at the end. Learn More's 9h48m course (2.5M views) has 30 chapters, and AI appears once, as "Excel with AI" at 8:32:40. Accounts Expert's 9h31m course (4.3M views) has 69 chapters, and AI appears once, as about 7 minutes of "Chat GPT + Formula" at 8:26:38. Satish Dhawale's 15-hour "Excel AI Masterclass 2026" (5.5M views) lists no chapters, so I could not check it.

### B3. What the learning research says, turned into design rules

| Finding | Source and status | Rule for this channel |
|---|---|---|
| In 6.9M edX sessions, median engagement was "at most 6 minutes, regardless of total video length". Students watched only "2 to 3 minutes of each tutorial video, regardless of the video's length", re-watched tutorials more than lectures, and paused at step boundaries. The authors recommend "hyperlink bookmarks or visual signposts ... such as big blocks of text to signify transitions". For tutorials, "length does not matter as much, but support re-watching and skimming." Students engaged more with faster, more enthusiastic speakers | Guo, Kim, Rubin, "How Video Production Affects Student Engagement", ACM L@S 2014. FETCHED (PDF, text extracted) https://www.cs.rochester.edu/hci/pubs/pdfs/edX-MOOC-video-production-and-engagement_LAS-2014.pdf . MOOC learners in 2013, not YouTube in 2026 | One chapter per step. A big on-screen step card ("Step 3 of 6: Match the deposits") at each boundary. Every step works on its own for someone who jumped to it. Level 3 map entries cite the Level 1 chapter time. Keep the narration brisk; do not slow the TTS down to sound careful |
| With plain GPT-4 ("GPT Base"), practice scores rose 48% but scores on an exam taken without AI fell 17% below control. A tutor that gave "hints rather than directly giving answers" ("GPT Tutor") raised practice 127% and left exam scores "about the same" as control. Nearly 1,000 Turkish high-school math students | Bastani et al., PNAS 2025. FETCHED via Wharton summary (Aug 27, 2024, of the working paper) https://knowledge.wharton.upenn.edu/article/without-guardrails-generative-ai-can-harm-education ; PNAS version SEARCH-ONLY https://econpapers.repec.org/RePEc:nas:journl:v:122:y:2025:p:e2422633122 . One school, one subject | **Level 2 is tutor-mode, not answer-mode.** The viewer does each Level 1 step, and the prompt asks AI to hint, explain, check or draft one piece. The prompt card shows what to do with the answer ("compare its list to your Step 3 ticks") |
| 52 mostly junior engineers learning a new async Python library: the AI group scored 50% on the quiz vs 67% for hand-coding ("17% lower"). The speed gain was not significant. High scorers used AI for "asking follow-up questions, requesting explanations, or posing conceptual questions while coding independently". Low scorers "wholly relied on AI" (delegation, progressive reliance, iterative AI debugging, averages under 40%) | Anthropic (Shen, Tamkin), "How AI assistance impacts the formation of coding skills", Jan 29, 2026. FETCHED https://www.anthropic.com/research/AI-assistance-coding-skills . Short-term quiz | Delegation (Level 3) comes after the viewer has done the task (Level 1) and been helped through it (Level 2). Level 3 includes asking the AI to explain what it did step by step ("generation-then-comprehension" was a high-scoring pattern), and the viewer checks that explanation against the Level 1 steps |
| 319 knowledge workers, 936 examples: "Higher confidence in GenAI is associated with less critical thinking", while "higher self-confidence is associated with more critical thinking". GenAI "shifts the nature of critical thinking toward information verification, response integration, and task stewardship" | Lee et al., CHI 2025 (Microsoft Research). FETCHED https://www.microsoft.com/en-us/research/?p=1135061 . Self-reported survey | Level 1 builds the self-confidence that predicts checking. Level 3 is "task stewardship": the viewer owns the result. Frame it that way, not as catching the AI out |
| After AI was introduced, the adenoma detection rate in colonoscopies done without AI fell from 28.4% to 22.4% (absolute -6.0%, 95% CI -10.5 to -1.6, p=0.0089), across 1,443 patients at four Polish centres | Budzyń et al., Lancet Gastroenterology & Hepatology 2025;10(10):896-903. FETCHED (abstract) https://wrap.warwick.ac.uk/id/eprint/191005 . Observational, short windows | A real, cited case for why Level 1 stays in every episode: people who stop doing the skill can lose it. Use once or twice in channel copy, carefully worded (observational) |
| Modern TTS voices matched a human voice on learning outcomes. Older TTS did worse. A 2022 study found human voices rated higher on persona and engagement, with no learning difference | Craig & Schroeder 2017 (Computers & Education 114:193-205) and 2019; Springer 2022 (Education and Information Technologies). SEARCH-ONLY https://doi.org/10.1016/j.compedu.2017.07.003 | An AI narrator is unlikely to cost learning but may cost perceived humanness and engagement, and YouTube ranks on watch behavior. That is one more reason to test a human voice (Part C) |
| Worked examples followed by gradual "fading" of support help novices move from studying to doing | Renkl & Atkinson line of work. SEARCH-ONLY (only secondary pages and a reference list found), e.g. https://faculty.engineering.asu.edu/mre/wp-content/uploads/sites/31/2020/02/Exp_Rev_LI06.pdf | Analogy only. Level 1 is the full worked example. Our progression then hands steps to the AI rather than to the learner, which is new, so do not claim a study proves our order |

### B4. What nobody does yet (as far as I could see)

I ran 16 logged-out YouTube searches in the US (in `search1.json` and `search2.json`), for example "excel manually vs with ai", "do it manually then with chatgpt", "pivot table manually and with copilot", "learn it manually first then use ai", "level 1 level 2 level 3 excel ai", "how to check ai work excel", "should i learn excel or just use ai", "bank reconciliation manually vs ai" and "how to supervise ai agent work". What came back fell into five groups:
1. **Manual tutorials** (Accounting Stuff, LYFE, Excel Campus, Teacher's Tech): no AI.
2. **AI-tool tutorials** (Kevin Stratvert, Teacher's Tech, Leila Gharani, Excel Campus, Elliot Gherardi): the AI does the task, and the manual skill gets a sentence or a chapter at most ("Why not do it manually", 53 s). Some argue against learning the skill at all ("Stop Learning Excel—Meet the AI Spreadsheet", 414K).
3. **"With AI" courses**: manual course plus an AI appendix (B2).
4. **Checking or "AI got it wrong" videos**: MyOnlineTrainingHub "Before You Send That AI Report, Run These Excel Checks" (Nov 3, 2026; 24K views) opens with "The hidden danger of AI mistakes". Excel University "I Let AI Build My Excel Model… Here's What Happened" (2.1K). Wall Street Prep "Can AI Replace an Analyst? We Tested the Top Excel AI Tools" (27K). This is the v1 framing Kenneth rejected, and it is also what the market already makes.
5. **Brain-drain commentary**: Justin Sung "How ChatGPT Slowly Destroys Your Brain" (1.1M) and The Diary Of A CEO "Watch This Before Using ChatGPT Again!" (3.5M). There is demand for "don't lose the skill", but it is served as commentary, not as teaching.

The open lane: **one skill, one practice file, done three ways in one video, with the third way explained against the first**, so the viewer leaves able to do it, to use AI on it, and to supervise AI doing it. Limits: YouTube search shows about 10 to 20 results per query, results are personalized and ranked, and I could not list every channel. Treat "nobody does it" as "not visible in the top results for 16 targeted queries".

### B5. Format rules for `FORMAT.md` (proposals, each tied to evidence above)

1. **Length 10-14 minutes**, built from step chapters of about 45-90 s each. Sample median 13:11 and about 82 s per chapter (B2); tutorial engagement is 2-3 min per sitting (B3), so the long video is really a set of jump-to-able steps.
2. **Cold open, 30-40 s, then work.** Show the finished deliverable (the reconciled sheet, the finished pivot) and say "by the end you'll be able to do this by hand, with AI, and by handing it to AI and checking what it did." YouTube's retention report measures the first 30 seconds and says that part should match the title and thumbnail ("The content in the first 30 seconds matched the viewer's expectation of the video's thumbnail and title.", FETCHED https://support.google.com/youtube/answer/9314415). Sample median intro chapter: 40 s.
3. **Chapters for every step.** YouTube's rules: first timestamp 00:00, at least three timestamps, each chapter at least 10 seconds; chapters "let you easily rewatch different parts of the video" (FETCHED https://support.google.com/youtube/answer/9884579). Name them "L1 Step 3: Match deposits", "L2 Step 3: Ask AI to list unmatched items", "L3: Delegate", "L3: What the AI did".
4. **Level 1 = numbered steps** with a step card on screen at each boundary (Guo's "big blocks of text to signify transitions"). Concept first if needed, as Accounting Stuff does, but cap it at about 60-90 s.
5. **Level 2 = tutor-mode prompt cards.** For each step: the exact prompt, the real AI answer (verbatim from a recorded run), and "what to do with this answer", tied to the Level 1 step. Prompts ask for hints, checks, explanations or one draft piece, never "do the whole thing" (Bastani; Anthropic).
6. **Level 3 = one delegation, then the map.** One prompt hands over the task. Then a "what the AI did, step by step" table: each AI action, the Level 1 step it corresponds to (with chapter time), and what the viewer looks at to confirm it. Ask the AI to explain its own steps and compare that against the map. Checking comes from this understanding; it is not a reveal or a gotcha.
7. **Practice file in every episode** (synthetic company, disclosed). 12 of 20 top tutorials offer one. Hosting the file is a later decision: nothing gets posted or uploaded now.
8. **Recap in 3 lines plus "try it tomorrow"**, and a one-line note of which level to use when (for example, "Level 3 when you've done Level 1 at least once on this kind of file").
9. **Shorts = one step each.** Each Level 1 step or Level 2 prompt card is a standalone clip. A viewer knows the task and the payoff in 5 seconds, which matches the pause-at-step-boundary behavior (B3).
10. **Titles: skill first, AI second, job when it fits.** Thumbnails show the deliverable, not a scared face. No "job security" or "will AI take your job" headlines (A1, A4).

---

## Part C. YouTube monetization: AI voice, faceless, inauthentic content (2025-2026)

### C1. The current official text (FETCHED 2026-11-06, https://support.google.com/youtube/answer/1311392; the fetch tool returns excerpts, so quotes are partial)

Section headings on the page now include: Generic or Repetitive Content; Reused content; **Unsatisfying or Off-putting Content**; **AI Personas Related to Sensitive Topics**; Creator responsibility; Creator integrity.

- **Rename, 15 July 2025:** "We are also renaming this policy from "repetitious content" to "inauthentic content."" "This type of content has always been ineligible for monetization under our existing policies." "There is no change to our reused content policy."
- **Generic or repetitive:** "Generic or repetitive content includes content that looks like it's made with a template, or that may feel repetitive to viewers after watching several videos in a row from the same channel." Allowed: "the substance of each video should be materially varied and deliver creative, educational, or other value"; "Same intro and outro for your videos, but the bulk of your content is different"; a series "in which each video has a distinct storyline, focus, or concept". Not allowed: "channels where content feels interchangeable from video to video"; "Image slideshows, templated storylines, or scrolling text with minimal or no narrative, commentary, or educational value"; "AI-generated content made with generic or unoriginal templates giving the impression of mass production".
- **Reused content:** "channels that repurpose content that's already on YouTube or another online source without adding significant original commentary, substantive modifications, or educational or entertainment value." Not allowed includes "Content that exclusively features readings of other materials you did not originally create."
- **Unsatisfying or off-putting (new):** allowed to monetize includes "using AI to edit your video scripts or generate a unique background visual for your content". Not allowed includes videos that "stitch together unrelated or inconsistent AI clips to surprise or shock viewers".
- **AI personas on sensitive topics (new):** "This policy refers to channels that use AI-generated personas to deliver information on sensitive topics." Examples: "An AI "doctor" providing medical diagnoses, health advice, or wellness remedies"; "AI-generated podcast hosts offering financial guidance, investment tips, or wealth management advice"; "AI personas giving legal advice or interpreting laws." No allowed examples are given.
- **No rule on synthetic voices as such.** The page does not mention text-to-speech, synthetic narration or AI voice.
- **When the new sections arrived:** TechCrunch, July 20, 2026: "The policy clarifications were rolled out on July 16 and impact all YouTube Partner Program members." TechCrunch, reporting Matt Halprin (YouTube trust and safety): "Any YouTube channel that has too much of any of these three types of content will not be able to monetize, Halprin said." (TechCrunch's sentence, not a direct Halprin quote.) FETCHED https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/
- **Disclosure label (separate from monetization):** "We require creators to disclose AI-generated or altered content that seems realistic." That covers content that "Makes a real person appear to say or do something they didn't do" or "Alters footage of a real event or place". Not required: "Production assistance, like using generative AI tools to create or improve a video outline, script". "Cloning one's own voice to create voice overs or dubs" is listed as minor. A synthetic narrator that is not a real person is not addressed. FETCHED https://support.google.com/youtube/answer/14328491

v1 (`demand-and-channels.md` section 3) covered the July 2025 rename and the January 2026 enforcement reports (secondary). It did not have the July 2026 AI-persona and off-putting sections.

### C2. What it means for this channel

- **The new AI-persona rule is the specific risk.** Several candidate skills sit in finance, legal or health: bookkeeping, bank reconciliation, financial models, legal research, medical coding. Whether a synthetic narrator teaching a procedure on made-up data counts as "AI-generated personas to deliver information on sensitive topics" is **unknown**; the examples are advice (diagnoses, investment tips, interpreting laws). Mitigations, all untested: no invented host name, face, credentials or "as an accountant, I..."; teach procedures, never advice ("this is how a reconciliation is done", not "what you should do with your money"); an on-screen line saying the narration is AI-generated and the data is synthetic; cite the rule source when a rule is stated (a GAAP or BLS page, say); and seriously consider a human voice for finance, legal and health episodes, or starting the channel on Excel and data skills instead.
- **The three-level skeleton is a template by design, which the policy allows if the substance varies.** The policy names "same intro and outro" and series "with a distinct storyline, focus, or concept" as allowed. What must differ each time is the skill, the practice file, the real screen work, the real AI runs and the narration about decisions. Avoid the forbidden look: slideshow plus scrolling text plus TTS with thin commentary.
- **Channel-level enforcement means volume discipline.** Do not cut 10 Shorts per long video and post them all at once. Keep Shorts as genuine single-step lessons.

### C3. What makes a faceless tutorial channel clearly original (checklist; inference from the policy text and the channels above, not a YouTube guarantee)

1. Real work on screen: the practice file being worked step by step, not stock footage. ExcelIsFun (1.36M subs, 3,800 videos) and Simon Sez IT (731K) have run faceless screen-plus-voice teaching for years. Both use human voices, so they are not proof for an AI voice.
2. Real AI runs recorded verbatim, with the date and the model or tool named on screen.
3. Each episode has its own skill, file, data story and decisions, so no two are interchangeable.
4. Narration that explains why, with the channel's own judgment ("I check this first because..."), not a reading of documentation ("Content that exclusively features readings of other materials" is not allowed).
5. Disclosed synthetic data and an AI-narration note. Never a fake human expert.
6. A practice file and chapters: signs of a teaching product, not a content farm.
7. Low, steady cadence. YouTube judges the channel's pattern of recent uploads.
8. Optional but strongest: a human voice, or a human on camera for the intro. v1 already recommended this; the 2026 persona rule makes it stronger for finance, legal and health topics.

Nothing here proves the channel would pass a YPP review. That stays untested until it applies.

---

## Corrections to v1 `research/demand-and-channels.md`

- Google Trends is now **obtained** (A1). v1 said it was not accessible.
- Jeff Su is at **1.94M** subscribers and 318 videos (MEASURED from the channel page today). v1 had about 1.8M and 309-310 from third-party trackers. "AI Agents, Clearly Explained" has **5.65M** views (v1: about 4.5M).
- Tina Huang at 1.37M and 383 videos **matches** v1.
- The fear head terms ("will ai take my job") are **near zero relative to "how to use ai"** on both YouTube and Google (A1). That confirms v1's advice not to build SEO around job-security language, and makes it stronger.
- YouTube's policy page gained **two new sections in July 2026** (unsatisfying or off-putting; AI personas on sensitive topics), which v1 did not have (C1).
- v1 framed the format's defence as "verification findings (where the AI was wrong) on screen as the episode's core". Under the corrected brief that framing is retired. The defence is teaching value: real skill, real file, real runs, and understanding instead of gotchas.

---

## Data and how to re-run (MEASURED items)

All in `research/restart/data/learning-and-format/`. Run with `py -3 -I <script> <outdir>`. Python only, no node, no `claude -p`.

- `ac.py` makes `ac_raw.json` (YouTube and Google autocomplete, 30 skills, 5 a-z stems, 2026-11-06 17:50). `strict.txt` is the per-skill table. `classify.py` produces `classify_out.txt` (the intent buckets).
- `trends.py` (and `trends.py <outdir> set2`) make `trends_raw*.json` (Google Trends explore endpoints, US, 5 years, weekly). `trends_sum.py` produces `trends_sum.txt` and `trends_sum2.txt`.
- `yt.py <outdir> <handles...>` makes `yt_raw_batch_LeilaGharani.json` and `yt_out.txt` (channel pages, latest and popular). `latest_ai_split.py` produces `latest_split.txt`.
- `ytwatch.py search ...` makes `search1.json` and `search2.json` (YouTube search results). `ytwatch.py watch ...` makes `watch1.json`/`.txt` and `watch2.json`/`.txt` (watch-page metadata and description chapters).

## Gaps

- Autocomplete has no volumes, and Trends is relative. "How to use ai" is a broad match that includes non-work queries. No absolute search counts anywhere.
- No retention data for any channel (YouTube Analytics is private). Retention advice rests on Guo et al. 2014 (MOOCs) and YouTube's help definitions, not on measured YouTube curves.
- The "nobody does the three-level progression" claim rests on 16 logged-out searches showing about 10 results each. It is not an exhaustive census. TikTok and Instagram were not studied.
- The AI-persona rule's reach to a synthetic narrator teaching finance, legal or health procedures is untested and has no official clarification. Treat it as an open risk for those episodes.
- SEARCH-ONLY items: Udemy figures, LinkedIn US rank order, the Pew training and AI-use figures, the Microsoft regional training figure, Bastani's PNAS version (the Wharton summary was fetched), the voice-effect studies, the worked-example fading literature.
- Recent-upload view comparisons (AI vs other titles) are confounded by upload age. MyOnlineTrainingHub's channel page did not parse.
- The Satish Dhawale 15-hour "Excel AI Masterclass" lists no chapters, so I could not check its AI share.
