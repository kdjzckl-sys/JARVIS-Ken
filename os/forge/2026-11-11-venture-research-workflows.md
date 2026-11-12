# Depth research on re-fund and ai-skills-college, 2026-11-11: resume point

Kenneth: "I want to research both of my ideas in two workflows launch different research agents with different objectives so we can understand the depth of these vague ideas"

**State:** BOTH LAUNCHED. re-fund run wf_f9ed5908-ef5 started at 1,903 MB free; ai-skills-college run wf_fa2e4e2a-d85 started at 1,576 MB. If this thread dies, resume each with `Workflow({scriptPath, resumeFromRunId})`, since completed agents come back cached. Earlier: HELD on the RAM guard. 203-1,042 MB free, commit 85-90%, floor 1,500. ram-floor.py guards Agent, Task AND Workflow. A background wait loop polls `ram-floor.py --check` and fires on 3 clean reads in a row. Nothing has launched yet. On Kenneth's "try now", the guard refused one Workflow launch at 254 MB (no retry).

**To launch (one call per venture, re-fund first):**
- `Workflow({scriptPath: "os/forge/research/depth/venture-depth-research.js", args: <JSON in os/forge/research/depth/re-fund.args.json>})`
- Then the same call with `ai-skills-college.args.json`. Pass args as a JSON object, not a string.

**This does not reopen either venture.** Both are parked on a 0-7 KILL. Reopening needs a new customer fact in a new PITCH.md, and desk research isn't one. The aim is depth: what each vague idea decomposes into, and which decisions only Kenneth can make.

Shape, the same for both workflows (7 agents each, under the medium guideline):
- 5 researchers, each with its own objective, run in waves of 3 then 2 (RAM)
- 1 fact-checker re-opens each file's 3 load-bearing claims
- 1 synthesizer writes DEPTH-MAP.md

Out dirs: `os/forge/ventures/<id>/research/2026-11-11/`.

Rules for every agent:
- Public web only. Contact no one; no sign-ups, forms or logins.
- Search queries hold topic terms only, never names or personal details.
- Every figure gets a URL and a date. A figure seen only in a search snippet is marked `(snippet)`; anything without a source is `UNSOURCED`.
- Write exactly one file. Facts and options, not a vote. Not legal or investment advice.

## re-fund
1. **paths**: zero-to-Fund-I vehicles for a no-record manager (single-deal syndication, SPV, co-invest like Sample Gates, independent sponsor, operator JV, blind pool), real first-raise stories, other student-run RE funds.
2. **theses**: 2026 US RE opportunity map, as 6-10 candidate property-type x submarket theses, emerging vs. established, with pricing, supply, debt and distress, and what $5-10MM buys.
3. **capital**: who backs first-time managers (angels, family offices, emerging-manager programs, alumni networks, platforms, GP-stake seeders), what each requires, and first-time-fund fundraising data for 2024-26.
4. **rules-economics**: Reg D, Form D, blue sky, ICA exemptions, Advisers Act / ERA / state, finder risk; costs, standard terms, timeline; Reg CF and Reg A+.
5. **edge-failure**: credible edges for small new managers (data sourcing, operator, niche), proptech evidence, failure post-mortems for 2022-26 and SEC actions, what LPs screen for.

## ai-skills-college
1. **models**: alternatives to college for 18-year-olds (42, UATX, Make School, Holberton, Praxis, Multiverse, Reach, WGU, bootcamps, creative schools), with price, payer, audited outcomes, and alive/dead and why.
2. **money**: paying without debt (cash, ISAs and their regulation, apprenticeship and WIOA, Workforce Pell's July 2026 rules, philanthropy, deferred and outcomes-based tuition); the Title IV / accreditation path; what families actually pay.
3. **jobs**: job-guarantee programs and their fine print or lawsuits, employer-partnership models, creative hiring under AI in 2024-26, which creative+AI roles are growing.
4. **learners**: survey data on Gen Z and parents (skepticism, willingness to pay), trade-school trend, evidence on engagement and completion (cohort vs. self-paced, PBL, gamification), where 18-year-olds decide.
5. **pedagogy-legal**: evidence on AI tutoring, open-curriculum outcomes, AI-era skills data, competency credentials; NJ/NY authorization to operate, accreditation options and timelines.
