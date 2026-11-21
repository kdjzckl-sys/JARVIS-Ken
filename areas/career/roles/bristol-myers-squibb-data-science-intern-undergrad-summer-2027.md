---
employer: "Bristol Myers Squibb"
role: "Data Science Intern (Undergrad)-Summer 2027"
lane: "ai"
status: "open"
term: "Summer 2027 (Jun – Aug 2027, full-time internship)"
class_years: "stated: 'Currently in a quantitative sciences program ( Computer Science, Math, Computational Biology), and should not have graduated from the program before the end of internship (Aug 2027)'"
eligible: "yes"
location: "Remote - United States - US"
seat: "remote"
seat_note: "'Remote - United States - US'; workLocationOption remote_local"
housing: ""
housing_note: ""
work_mode: "remote"
pay: "paid"
pay_note: "stated: 'Compensation Overview: $24-$30/hour'"
opens: "2026-11-20"
closes: ""
date_confidence: "stated"
score: 70
score_note: "Eligibility 35/35: math program, graduating after Aug 2027. Edge 12/25: the resume has a Python predictive model (FOMC ordered-logit, walk-forward scored) and a shipped V1 web app with an LLM tool-calling layer, and the posting names 'agentic code/API/app creation workflows using Claude, Copilot'; no clinical, omics or biopharma data work. Vector 5/20: pharma data science, off the compass. Timing 8/10: posted 11-20, no close date. Logistics 10/10: remote, paid."
apply_url: "https://jobs.bms.com/careers/job/137484552114"
source_urls:
  - https://jobs.bms.com/api/pcsx/position_details?position_id=137484552114&domain=bms.com&hl=en
  - https://jobs.bms.com/careers/job/137484552114
lead_urls: []
crm_link: "areas/network/contacts/adam-warner.md"
packet: "drafted"
cv_variant: "AI FOUNDER"
ats: "pass (2026-11-21)"
reviewed: "2026-11-21"
sourced: "2026-11-21"
applied: ""
revisit: ""
program: "not-insight"
gate: "pass"
last_verified: 2026-11-21
---

# Bristol Myers Squibb — Data Science Intern (Undergrad)-Summer 2027

## Why this fits (or doesn't)
This is a remote, paid seat, and remote is the bucket the 50/25/25 split runs shortest on. That is the main reason it clears 70. The work is predictive modeling on "clinical, translational and real-world data". He has a Python predictive model, and the posting lists agentic Claude/Copilot workflows as a core competency. The page backs the agent-systems half of that, not coding with an AI assistant. It also asks for "Demonstrated passion for healthcare and/or biopharma", patient-data and omics experience, and deep-learning work. None of that is on the resume, and none of it may be claimed. It is a weak fit for the finance track, and his revealed pattern has never applied to this type. Treat it as the remote filler line, not a priority.

## Eligibility check
Verbatim: "Currently in a quantitative sciences program ( Computer Science, Math, Computational Biology), and should not have graduated from the program before the end of internship (Aug 2027)". BS Mathematical Finance is a math program, and he graduates May 2029. **Eligible this cycle.** Work authorization: "must be authorized to work in the US... visa sponsorship is not available". BMS also says "We hire for skills and capabilities, not just credentials... we encourage you to apply anyway."

## Referral path
One degree away: `areas/network/contacts/adam-warner.md`, Adam Warner, Seton Hall marketing lecturer, whose bio cites prior work at Bristol-Myers Squibb (status cold, next_touch 2026-12-01). He is faculty, not a BMS insider, so the path is weak. I am flagging it for extro; hunter drafts nothing. Extro is deep in drafts, so this is not worth a separate ask.

## Packet

### Header
**Bristol Myers Squibb · Data Science Intern (Undergrad)-Summer 2027 · req R1608665 · Remote - United States · close date: not stated** (posted 2026-11-20 per BMS's own Eightfold record). Pay stated: "$24-$30/hour". Term stated: "The full-time internship will take place in the summer of 2027 (Jun – Aug 2027)."
**Time to submit: ~15 min.** Workday wants a BMS candidate account (create or sign in), then a resume parse you correct by hand (education and dates), about six standard questions answered below, and an optional upload slot for the letter. No essay boxes are known. The form itself sits behind the Workday login and hasn't been read.

### Where to apply
https://bristolmyerssquibb.wd5.myworkdayjobs.com/BMS/job/Remote---United-States---US/Data-Science-Intern--Undergrad--Summer-2027_R1608665/apply
(The applyUrl from BMS's own position record. The public posting page is https://jobs.bms.com/careers/job/137484552114.)

### CV variant + ATS result
**Attach:** `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - AI FOUNDER.pdf` (built 2026-11-20 22:35). `cv_variant: AI FOUNDER` on this file (lane ai, profile.yml `resume.variants[ai]`).
**ATS 2026-11-21, exit 0:** "RESULT: hard checks pass. Soft warnings above are judgement calls." Text layer 5,542 chars on 1 page via pypdf; name, email, phone and LinkedIn all read; contact block first; sections intact (EDUCATION -> FOUNDED COMPANIES -> INTERNSHIPS -> LEADERSHIP -> PROJECTS -> SKILLS). Keyword coverage 16.7% of the top 30 terms (covered: data, data science, science, data analysis, models). The real misses are **clinical** and **machine learning**. Most of the rest is BMS boilerplate (Los Angeles County, Washington State, accommodations). That's a report, not an instruction: the page doesn't print "machine learning", scikit-learn, Spark, R, TensorFlow, SageMaker, deep learning, patient data or omics, so the packet claims none of them.

### Tailored resume bullets (all on the AI FOUNDER page; for any free-text "experience" box)
- Built and validated a predictive model of Federal Reserve policy decisions (ordered logit, dependency-free Python), fitted on 36 years of decisions and scored walk-forward across 233 scheduled meetings: 84.6% directional accuracy against a 68.7% always-hold baseline, 0.494 log loss, 6.76 bp mean absolute error.
- Closed the three leaks that inflate published Fed-prediction accuracy: point-in-time ALFRED vintages filtered on publication date, walk-forward refitting at every step, and baselines fixed before the result. Benchmarked it against the fed funds futures strip and published the loss: the market prices moves 18.5 points better at equal false-alarm cost.
- Calibrated a two-sided limit order book simulator, built in TypeScript, against 1.2 million messages of real NASDAQ data. The data falsified 5 parameters before the corrected model reached 59 of 60 stylized-fact checks.
- Built a deterministic evidence gate that scores and filters every lead before it can be contacted, plus an intent layer that ranks the pipeline on observed buying signals rather than static firmographics (Auctus Systems & Ops).
- Shipped an agent-orchestration layer with hybrid keyword and embedding retrieval, one of 8 working systems on Node, Python and Postgres backends; separately shipped Alt. Ego's V1 web app, whose LLM mentor runs a tool-calling layer that schedules focus blocks and regenerates a user's weekly plan.

### Cover letter (optional; upload as PDF in Workday's attachment slot if it offers one; 316 words, built to PLAYBOOK.md)
*PDF: `python os/career/cover-letters/build_pdf.py bristol-myers-squibb-data-science-intern-undergrad-summer-2027 --firm "Bristol Myers Squibb"`. Rebuilt 2026-11-21 after the claims sweep: `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Cover Letter - Bristol Myers Squibb.pdf` (11.5pt, text ends at 527 of 728pt). Preview `resume-2026-08\previews\bristol-myers-squibb-data-science-intern-undergrad-summer-2027.png` checked: one page, Garamond, white space, nothing clipped.*

> Dear Bristol Myers Squibb Recruiting Team,
>
> In September I built a statistical model of Federal Reserve decisions in Python, then published where it loses to the market. I study Mathematical Finance at Seton Hall's Stillman School of Business, and I'm applying for the Data Science Intern (Undergrad) role for Summer 2027.
>
> The model is an ordered logit fitted on 36 years of decisions. Scored walk-forward across 233 meetings, it reaches 84.6% directional accuracy against a 68.7% always-hold baseline. The validation is what makes that number usable. It runs on point-in-time ALFRED vintages filtered on publication date and refits at every step, with baselines fixed before any result. Benchmarked against the fed funds futures strip, it still loses: the market prices moves 18.5 points better at equal false-alarm cost. I published that loss.
>
> At Auctus Systems & Ops, the AI implementation consultancy I founded, I architected and shipped the outbound system, a multi-agent pipeline on Node and Postgres. A deterministic evidence gate scores and filters every lead before it can be contacted. Among the 8 systems shipped there is an agent-orchestration layer with hybrid keyword and embedding retrieval. At Alt. Ego, my second company, the V1 web app's LLM mentor runs a tool-calling layer.
>
> The posting centers on clinical and real-world data, and patient and omics data are new to me. What carries over is the rule the Fed model taught me: a model trained on longitudinal records is only as honest as its record of what was known when. BMS says it hires for skills, not just credentials, and validated predictive modeling is the one I can show today. On the biopharma side, at the Hall Street Fund I authored the thesis behind a 200-share allocation to Merck & Co.
>
> I'd welcome the chance to walk through the Fed model's validation design. I'm reachable at 917-703-1115 or lionelke@shu.edu. Thank you for your time.
>
> Best,
> Kenneth Lionel

### PLAYBOOK §8 pre-ship checklist
1. Firm name: "Bristol Myers Squibb" / "BMS" only. The other proper names are Seton Hall, the Federal Reserve, ALFRED, Auctus Systems & Ops, Alt. Ego, the Hall Street Fund and Merck & Co. (all PDF facts). No other employer is addressed. **Pass.**
2. Word count: 316 including salutation and sign-off (307 in the body). Default cap 320, and the posting sets none. **Pass.**
3. Hook in sentence 1 (the Fed model and where it loses to the market); identity in sentence 2 (Mathematical Finance, Seton Hall Stillman). **Pass.** Class year is left out because the AI FOUNDER page prints no graduation date.
4. Swap test, P4: built on the posting's own words, "clinical and real-world data" and BMS's "we hire for skills and capabilities, not just credentials", plus the point-in-time argument tied to longitudinal records. Another pharma data science posting could share the longitudinal-data sentence, and `os/career/firm-intel/` has no BMS dossier to sharpen it. **Partial pass.**
5. Numbers: 36 years, 233 meetings, 84.6%, 68.7%, 18.5 points, 8 systems, 200 shares all come from the AI FOUNDER PDF text. No Kenneth-stated facts are used (the availability line was removed in review). **Pass.**
6. Every claim is on the attached variant. Re-angles: "statistical model" for the PDF's "ordered-logit model", "I published that loss" for "published the loss". The tool-calling layer is credited to Alt. Ego and the retrieval layer to Auctus, matching the PDF. **Pass.**
7. Slop: `bin/slop/score.py` scored **0.0 [clean], TELLS none** (re-run on the 316-word text after the claims sweep) (one wordiness note, "there is", reported and not scored). Earlier drafts scored 65.6 (tricolon), 69.2 (tricolon) and 88.4 (anaphora). All three were fixed.
8. Close: thanks and contact. No availability line, because none is confirmed on file. **Pass.**
9. One page, Garamond: see the build line above. **Pass if the build line shows a path.**
10. Outside read: Kenneth's call.

### Short-answer bank
**Standard Workday questions (expected, not seen: the form is behind the login).** Answers from `areas/career/profile.yml`:
- Legally authorized to work in the US: **Yes**. Require sponsorship now or in the future: **No**. (The posting: "immigration or visa sponsorship is not available".)
- Currently in a quantitative sciences program: **Yes**, BS Mathematical Finance. Type "Mathematical Finance" if the field is free text. If it's a dropdown without it, profile.yml's `discipline_fallback` is "Mathematics", but the degree is Mathematical Finance in a business school, so choosing the nearest option is **Kenneth's call**. Never let a dropdown pick rewrite the degree name anywhere else.
- School: **Seton Hall University**. Degree: **Bachelor's Degree**. GPA: **3.9 / 4.0**. Expected graduation: **May 2029**. (Workday will ask; the AI FOUNDER page prints no date, so type it in by hand.)
- Available June through August 2027, full time: **Yes**, if that's still true (see What's missing).
- Previously employed by BMS: **No** (Kenneth confirms). How did you hear: **BMS careers site**.
- Voluntary self-identification: **Kenneth only.**

**Why Bristol Myers Squibb, and why this internship?**
> The seat is predictive modeling on clinical, translational and real-world data, and BMS says it hires for skills and capabilities, not just credentials. I don't have patient or omics data experience. The skill I can show is validated prediction: my Fed model was scored walk-forward across 233 meetings on point-in-time data, then benchmarked against the futures market, and I published where it lost. Longitudinal patient records carry the same trap that model was built to avoid, which is using information that wasn't available at the time. The other half of the posting, building agent systems, is what Auctus Systems & Ops does: custom software, automations and agent systems for operators.

*Kenneth: one sentence on why healthcare, in your own words, goes here. The page shows no healthcare interest beyond the Merck thesis, so the packet doesn't invent one.*

**Tell us about a predictive model you built and how you validated it.**
> An ordered-logit model of the Federal Reserve's reaction function, written in dependency-free Python and fitted on 36 years of decisions. I scored it walk-forward across 233 scheduled meetings: 84.6% directional accuracy against a 68.7% always-hold baseline, 0.494 log loss and 6.76 bp mean absolute error. The validation is what makes those numbers usable. I used point-in-time ALFRED vintages filtered on publication date, refit walk-forward at every step, and fixed the baselines before seeing the result. Then I benchmarked it against the fed funds futures strip rather than a baseline it could beat. The market prices moves 18.5 points better at equal false-alarm cost, and I published that.

**Describe your experience with AI/ML approaches.**
> Applied AI inside systems I've shipped, plus statistical modeling. At Auctus I built an agent-orchestration layer with hybrid keyword and embedding retrieval, and a multi-agent pipeline that sources, verifies and routes leads, with a deterministic gate that scores every lead before it can be contacted. Alt. Ego's V1 web app has an LLM mentor that runs a tool-calling layer: it schedules focus blocks and regenerates a user's weekly plan. On the statistical side, the Fed model is an ordered logit validated walk-forward.

*Kenneth: the page doesn't print scikit-learn, TensorFlow, Spark, R, SageMaker or any deep-learning work. If you've used any of them, add it; otherwise leave this as is.*

**Tell us about your experience with agentic code / API / app creation workflows.**
> At Auctus Systems & Ops I build custom software, automations and agent systems for operators. The outbound system is a multi-agent sourcing, verification and routing pipeline on Next.js, Node and Postgres that has produced 970+ verified targets and moved 210+ into active outreach. I've shipped 8 working systems there to date, including an M&A deal-origination platform, a real-estate distress-scoring engine and a client portal with Stripe billing. Technical skills: multi-agent LLM system design, prompt engineering and API integration.

*Kenneth: the posting means building code with AI coding assistants ("using Claude, Copilot, etc."). This answer covers building agent products, which the page backs. The page doesn't say you code with an AI assistant or name one, so the packet doesn't. If you do, one sentence naming the tool and how you use it is the strongest line you can add to this application.*

**Tell us about working with a large or complex dataset.**
> For Trading Floor, a two-sided limit order book simulator I built in TypeScript, I calibrated against 1.2 million messages of real NASDAQ data. The data falsified 5 of my parameters, and the corrected model reached 59 of 60 stylized-fact checks. For the Fed model, the hard part was the data's timing, not its size: I used point-in-time vintages filtered on publication date so no prediction used a number that hadn't been released yet.

**How do you present findings from data?**
> I put the result next to the comparison that could hurt it. The Fed model's 84.6% directional accuracy is reported against a 68.7% always-hold baseline, and next to the fact that the fed funds futures strip prices moves 18.5 points better at equal false-alarm cost, and I published the loss. At the Hall Street Fund I pitch investment ideas to the investment committee, and I authored the thesis behind a 200-share allocation to Merck & Co.

*Kenneth: the posting asks for "visually appealing" data stories. The page doesn't show charts, dashboards or a visualization tool, so this answer doesn't claim one. If the Fed model or HSF pitches had charts you made, say so here.*

**Why healthcare / biopharma?** *(the posting lists "Demonstrated passion for healthcare and/or biopharma")*
> **Kenneth writes this one.** The only biopharma fact on the page is the Merck & Co. thesis at the Hall Street Fund. If the reason for that thesis, or anything else, is a real interest in healthcare, two sentences in your words. Don't stretch it. Merck is a BMS peer, so a line on what the thesis taught you about pharma reads better than the ticker alone.

### Referral path
CRM grep of `areas/network/contacts/` for "Bristol": 2 files.
- `adam-warner.md`: Adam Warner, Lecturer of Marketing and Director of the Market Research Center at Stillman. His file cites prior work at Bristol-Myers Squibb. Status cold, planned first touch 2026-12-01, email verified. The Market Research Center page lists that pharma background as "sales, market research, product management, messaging, positioning, and new product development", not data science, and he's faculty now rather than at BMS. At most he can point to a name.
- `muhammed-yonac.md`: false hit (the University of Bristol, UK). Not a path.
**No ask drafted.** Extro is saturated, and the role has no close date. If Kenneth meets Warner on 12-01 anyway, one line asking whether he still knows anyone in BMS data science is his edit.

### What's missing (Kenneth must supply)
1. **The submit click**, and a BMS Workday candidate account.
2. **Graduation date.** The AI FOUNDER page prints no graduation date. Workday will ask: **May 2029**.
3. **Summer 2027 availability.** The posting is full time, Jun–Aug 2027, remote. The letter makes no availability claim, because nothing on file confirms it. Confirm it doesn't collide with an in-person summer 2027 seat you'd take first, and answer the form's availability question accordingly.
4. **The healthcare answer.** "Demonstrated passion for healthcare and/or biopharma" is a listed qualification, and the page backs nothing beyond the Merck thesis. Write it yourself or leave it out.
5. **Tool claims only you can make:** scikit-learn, R, Spark, TensorFlow, SageMaker, deep learning, Claude/Copilot by name, charts or dashboards. None is on the page, so none is in the packet.
6. **Gaps the packet states, not hides:** patient/longitudinal data, omics/NGS, foundation models, deep learning. The letter names the patient and omics gap once and leans on the skills-not-credentials line from the posting. Nothing here closes them; that's the honest ceiling of this application (score 70, the remote filler line).
7. **Cover letter PDF:** built 2026-11-21 (path in the cover-letter section). Look at it once before uploading.

## Log
- 2026-11-21 — Verified first-party through BMS's Eightfold PCSX position_details API (R1608665, postedTs 2026-11-20 UTC, department Intern). Remote US, $24-$30/hr stated. No close date. Gate pass, score 70, open.
- 2026-11-21 — Packet drafted (packet mode): AI FOUNDER attached, ATS exit 0 (hard checks pass, 16.7% keyword coverage; machine learning and clinical are real misses, not claimed). Letter at 322 words, slop 0.0. Short-answer bank covers 6 expected Workday questions plus 7 answers; healthcare-interest answer left to Kenneth.
- 2026-11-21 — reviewer: (fresh-context checker) 3 refuted lines fixed: an unconfirmed availability sentence was cut from the letter; the opener said he "published the benchmark" (he published the loss); the presenting-findings answer claimed he leads with the futures loss, which his own resume ordering contradicts. "It's how I build" was cut because the page does not show he codes with AI assistants. The tool-calling layer was moved from Auctus to Alt. Ego to match the PDF, the evidence gate got its own bullet, and the Mathematics dropdown fallback is now Kenneth's call.
- 2026-11-21 — claims sweep against the AI FOUNDER PDF (pypdf): 8 lines restated to the page's words. Letter: "That loss went out with the model" implied the model was published (page: "published the loss"); "Auctus ... runs on an outbound system I built" became "I architected and shipped the outbound system"; "My one biopharma touchpoint so far" was an unsupported exclusivity claim, now "On the biopharma side". Why-BMS: "API integrations is what I do at Auctus" now quotes the Auctus line (custom software, automations, agent systems). Agentic answer: "build ... API integrations as products" cut; "8 working systems in total" back to "there to date" (the page scopes it to Auctus); "Most of that is multi-agent LLM system design..." (a proportion the page never states) now the skills line. Findings answer: "I published both" back to "I published the loss". score_note "LLM tool-calling apps" (plural) now the one V1 web app; "Why this fits" no longer says he has AI-assisted coding workflows. Letter 322 -> 316 words, slop 0.0, PDF rebuilt (old archived). Form answers checked against profile.yml.
