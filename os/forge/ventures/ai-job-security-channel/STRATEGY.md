# AI Job Security Channel: strategy v1

**Written:** 2026-11-06. **Owner:** forge (incubating). **Class:** B (public research, synthetic inputs only).
**Inputs:** `BRIEF.md`, `research/labor-evidence.md`, `research/demand-and-channels.md`, `research/task-inventory.md`. Every number below comes from one of those three files and carries their status tag (FETCHED = primary page read; SEARCH-ONLY = search summary, primary not opened). Where the research has no number, this file says so; it does not fill the gap.
**Status:** staged. Nothing here spends, posts, or creates an account. `/greenlight` runs before any money or channel creation.

## Answer first

1. **The gap we own is the verification pass.** The competing channels (Tina Huang, Jeff Su, Nate B Jones) do roadmaps, tool tutorials and news, on camera. None found does one real work task by hand, then by AI, then checks the AI against the hand result with the error on screen. Caveat: the research could not enumerate YouTube, so "none found" is not "none exist."
2. **Lead with tasks that have a mechanical check and a measured failure.** The top three by our scoring: write a function with tests (Veracode: vulnerabilities in 45% of benchmark cases), build a spreadsheet formula (the only task with a matching YouTube autocomplete phrase, "chatgpt for excel formula"), and answer a customer complaint from policy (Moffatt v. Air Canada; customer service is 2.67M jobs, -5% projected).
3. **Pilots: spreadsheet formula, customer-complaint reply, legal citation check.** One high-search task, the largest exposed occupation, and the strongest measured error rate (17% to 33% hallucination in legal AI tools).
4. **The platform is the biggest risk, not the competition.** YouTube's "inauthentic content" policy targets "AI-generated content made with generic or unoriginal templates." An AI voice over B-roll is the exact stack TechCrunch described as the target. The three-pass format is the defense only if the visible work is real and different every episode. Recommend human narration for the pilots.
5. **Do not claim on screen:** a fixed AI pay premium, mass job loss, or that any job is "safe." The measured picture is a hiring squeeze on ages 22-25 in exposed jobs (about 19% below trend, descriptive, not causal), not broad unemployment.

---

## 1. The ranked top 12 tasks

### How the rank was built

No source in the research ranks tasks by how often they are performed (task-inventory, section 5). So the rank is a scored judgment over five measured inputs. The weights are our choice, not data; a different weighting reorders the list (see sensitivity note below).

| Factor | Points | Source of the input |
|---|---|---|
| H: headcount of the BLS occupation whose duty list names the task (2025) | >=2.5M = 3; 1.0-2.5M = 2; <1.0M = 1; not retrieved = 0 | BLS OOH pages, task-inventory section 2 |
| F: evidence of how AI fails at the task | measured rate = 3; measured partial, case, or survey = 2; anecdotal = 1; inferred = 0 | task-inventory section 3 tags (M / A / I) |
| C: the human check in the "Both" pass | mechanical (lookup, count, re-total, run tests) = 2; rubric = 1 | task-inventory section 1 and 4 |
| D: YouTube autocomplete shows a matching task phrase (measured 2026-11-06) | 1 / 0 | demand-and-channels section 1 |
| E: occupation is among the most AI-exposed (Anthropic M3), projected to decline (BLS), or its postings mention AI at a high or doubled rate (Indeed M11) | 1 / 0 | labor-evidence M3, M11, F3; task-inventory section 2 |

Ties broken by F, then C, then D, then H.

### The list

| # | Task (inventory id) | Job family | H | F | C | D | E | Score | The evidence that ranks it | Source and status |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Write a small function with tests (C1) | Software | 2 | 3 | 2 | 1 | 1 | 9 | LLM code had vulnerabilities in 45% of 80 benchmark tasks across 100+ models; XSS defense failed in 86% of relevant samples. Programmers: 75% of tasks covered by observed Claude use. Software devs + QA 1,905,400, +10%. Autocomplete: "software jobs safe from ai." | Veracode press release 2025-07-30 (vendor-produced; share of benchmark cases, not real code); Anthropic labor-market-impacts 2026-03-05 FETCHED; BLS OOH |
| 2 | Build a spreadsheet formula, SUMIFS / lookup / variance (D2) | Finance / accounting | 2 | 2 | 2 | 1 | 1 | 8 | Thorne (arXiv 2309.00095): correct on straightforward reasoning, degrades with limited or ambiguous information. Autocomplete "chatgpt for excel" returns "formula," "data analysis," "tutorial." Bookkeeping clerks -6% (2025-35). | arXiv 2309.00095 (2023); ICAEW Oct 2025 follow-up numbers UNREAD; autocomplete measured 2026-11-06 |
| 3 | Answer a customer complaint using company policy (B1) | Customer support | 3 | 2 | 2 | 0 | 1 | 8 | Moffatt v. Air Canada, 2024 BCCRT 149: chatbot invented a retroactive bereavement-fare rule; tribunal found negligent misrepresentation, $812.02 total. CSRs 2,666,000, -5%; second-most-exposed occupation by Claude usage. | McCarthy Tetrault summary of the ruling (small-claims, narrow precedent); BLS OOH; Anthropic 2026-03-05 FETCHED |
| 4 | Summarize a meeting into action items with owners and dates (A2) | Admin / ops | 3 | 2 | 2 | 0 | 1 | 8 | COLING 2025 benchmark (200 AI summaries): GPT-4 Turbo detected errors ~86% overall but ~72% for hallucinations, so AI checking AI is weak. Secretaries/admin 3,515,600, -2%. | COLING 2025, SEARCH-ONLY (primary not opened). Do NOT use the untraced "97% missing information" claim |
| 5 | Screen resumes against a job description (H1) | HR / recruiting | 1 | 3 | 2 | 0 | 1 | 7 | UW study, 554 resumes, 120 names: white-associated names favored 85% vs 9% Black-associated; male 52% vs female 11%. Research embedding models, not commercial hiring tools. HR postings mentioning AI 8.8%, up from 4.4%. | UW news 2024-10-31 / arXiv 2407.20371, percentages via search summary; Indeed Hiring Lab 2026-01-22 FETCHED |
| 6 | Reconcile a bank statement to a ledger (D1) | Finance / accounting | 2 | 2 | 2 | 0 | 1 | 7 | FLARE (20 LLMs, 12 seeded spreadsheet errors): best model caught 12 of 12, GPT-4o mini 2 of 12; weaker on typos and outliers than on formula logic. Bookkeeping clerks 1,532,400, -6%. No reconciliation-specific benchmark exists in the research. | arXiv 2506.17330, SEARCH-ONLY; BLS OOH |
| 7 | Write a professional email in the right tone (A3) | Admin / ops | 3 | 2 | 1 | 0 | 1 | 7 | ZeroBounce survey: 59% say "too formal or robotic" signals AI. Separate survey of 1,100: 40-52% saw supervisors' high-AI messages as sincere vs 83% for low-AI. | Secondary pages (MarketingProfs, CORDIS); originals not opened |
| 8 | Find legal authority and cite it (J1) | Legal | 1 | 3 | 2 | 0 | 0 | 6 | Stanford RegLab/HAI: Lexis+ AI, Westlaw AI and Ask Practical Law AI each hallucinated 17% to 33% of the time; vendors contested the method. Paralegals 404,900, 0%. | arXiv 2405.20362 abstract (the 17-33% range is the safe figure; per-tool splits are secondary) |
| 9 | Clean a CSV and report one number (I1) | Data / analytics | 1 | 1 | 2 | 1 | 1 | 6 | Failure is anecdotal (silent join drops rows). Data scientists 275,600, +35%, fastest growing in the set. ~45% of data and analytics postings mention AI. Autocomplete: "chatgpt for excel data analysis." | Practitioner reports (A); DSDBench accuracy NOT obtained; BLS OOH; Indeed 2026-01-22 FETCHED |
| 10 | Debug a failing function (C2) | Software | 2 | 0 | 2 | 1 | 1 | 6 | No measured failure rate. Check is mechanical (reproduce, confirm cause not symptom). Shares C1's occupation and demand evidence. | Inferred (I); BLS OOH; Anthropic 2026-03-05 |
| 11 | Triage an inbox and schedule from it (A1) | Admin / ops | 3 | 0 | 2 | 0 | 1 | 6 | Largest occupation in the set, but no measured AI error rate. Failure modes (shifted dates, missed conflicts, time zones) are inferred. | Inferred (I); BLS OOH |
| 12 | Assign an ICD-10-CM code from a diagnosis (K1) | Healthcare admin | 0 | 3 | 2 | 0 | 0 | 5 | Mount Sinai (NEJM AI, 2024-04-19): best model GPT-4 exact match on ICD-10-CM 33.9%; all models under 50%. Older models; one retrieval pipeline reportedly did far better (unverified). Headcount not retrieved (BLS 403). | News-Medical summary of NEJM AI paper; medRxiv preprint (13%) secondary |

**Cut from the 12:** prospect research email (E1), project plan with budget check (F1), competitor table (G1), press release from a fact sheet (G2), expense categorization (D3). All scored 4: each has an inferred failure mode only.

**Sensitivity:** if headcount is weighted double, the admin tasks (A1, A2, A3) and the customer complaint (B1) move to the top and code drops to fourth. If failure evidence is weighted double, legal citations (J1) and resume screening (H1) move into the top four. The task-inventory lane's own order put reconciliation (D1) first; our rubric puts it sixth because it lacks a demand signal and a measured rate on reconciliation itself.

### The skill under every episode (not ranked, taught every time)

The tasks are the vehicle. The skill is checking the model. Evidence:
- Outside the model's competence, BCG consultants with GPT-4 were 19 points less likely to be correct (Dell'Acqua et al., 758 consultants; SEARCH-ONLY, secondary; locate the paper before citing on screen).
- Experienced developers were 19% slower with AI while believing they were about 20% faster (METR RCT, 16 devs, 246 tasks, early-2025 tools; METR now labels it outdated, so always say so).
- Claude API success falls from ~60% on sub-hour tasks to ~45% on 5+ hour tasks (Anthropic Economic Index Jan 2026, FETCHED; success is Claude's own rating).
- Users with 6+ months' tenure have ~3-5 pp higher success and iterate more instead of delegating whole tasks (Anthropic Mar 2026, FETCHED; cannot separate learning from selection).

What is not proven: that learning a task by hand first makes someone better at checking AI on it. No head-to-head study exists in the research (labor-evidence gap 7). This is the channel's core thesis and stays labelled an assumption until tested.

**Conflicting figure to resolve before use:** Brynjolfsson et al. customer-support study. The task lane reads the NBER working paper as +14% overall and +34% for novices; the labor lane reads the published QJE version as ~15% and could not confirm the 34%. Use "about 14-15%, gains concentrated in less experienced agents" until someone reads the primary.

---

## 2. Positioning

### The field

| Channel | What it is | Size (third-party trackers, not reconciled) | Why it is not us |
|---|---|---|---|
| Tina Huang | On camera; AI, coding, career roadmaps | 1.37M subs, 65.5M views (vidIQ 2026-11-06) | Roadmaps and tool overviews for people already technical; no end-to-end verified task |
| Jeff Su | On camera; workplace productivity and AI tutorials | ~1.8M subs, ~310 videos, avg length ~9:46 (OutlierKit / Social Blade summary) | Tool tutorials; no "do it by hand first," no job-security premise |
| Nate B Jones | AI news and strategy, near-daily | 310K subs (undated snapshot) | Commentary, not hands-on |
| Dylan Davis | AI coding | 62.5K subs (Aug 2026) | Adjacent only |
| News and documentary (Karen Hao, Channel 4, "dispatches") | Fear head terms | n/a | They own "will ai take my job" in autocomplete; we do not compete there |
| AdviceWithErin, TED Intersections | Generic career advice, panels | 2.2M IG followers / one-off | Opinion, no task |

Not checked at all: Matt Wolfe, AI Explained, Matthew Berman (listicle mentions only, no numbers), and any TikTok account.

### The one gap we own

**The receipt: the AI's actual mistake on a real work task, caught on screen by a human who did the task by hand first.**

Everyone else either tells you how to use the tool or tells you whether to be afraid. Nobody shows the check. The check is also what the evidence says is scarce (section 1), and it answers the audience's real worry: about half of employees use AI at work once a year or never (Gallup, n=23,717, SEARCH-ONLY), and 27% think technology could make their job obsolete, 34% of ages 18-44 (Gallup via Semafor, 2026-09-15, SEARCH-ONLY). They are afraid of a tool they do not use. We show them the tool, its failure, and the skill that catches it.

One-line position: *We don't tell you whether your job is safe. We show you where the AI is wrong, and how you'd catch it.*

### Search posture

- Do not build SEO around "AI job security." Autocomplete shows people do not type it (it returns only "ai cyber security jobs," "ai job threat").
- Title on task + tool: the "chatgpt for excel formula" pattern. Put the job-security frame in the hook and thumbnail, not the title keyword.
- "Jobs safe from ai" returns "tech jobs," "software jobs," "cybersecurity jobs safe from ai." We can enter that query with a task episode, but never answer "yes, safe."
- No Google Trends or search-volume data exists in the research. All search claims above are autocomplete presence only, not volume.

---

## 3. Format bible

### Episode skeleton (long-form)

Length target: 10-14 minutes. That is a choice, not a finding. The only length datapoint in the research is Jeff Su's ~9:46 average (third-party). No retention data for this format exists. Revisit after the pilots have real retention curves.

| Segment | Time | What is on screen | Rule |
|---|---|---|---|
| Cold open: the receipt | 0:00-0:30 | The AI's wrong output beside the correct one, error highlighted | Must be this episode's real error from pass 2. If the AI got it right this run, open on the check that proved it |
| Stakes | 0:30-1:15 | Who does this task: BLS occupation, headcount, projection, one sourced figure | Source card on every number; "measured" or "forecast" label |
| Pass 1: Manual | ~3-4 min | Screen recording of a human doing the task on a synthetic input, including real hesitation or a real mistake | The output of this pass is the answer key and the checklist |
| Pass 2: AI | ~2-3 min | The full prompt on screen, the model name and the run date, the raw unedited output | Never cut the output to hide a good answer or stage a bad one |
| Pass 3: Both | ~3-4 min | The checklist from pass 1 applied line by line; tally "X of Y correct"; the error; a fix prompt; re-check | This is the episode's core. Most screen time goes here |
| Scorecard | ~30 s | Time manual vs AI vs both, errors found, errors missed | Our stopwatch, one run: say "on this run," never a rate |
| Takeaway | ~30 s | The 3-5 checks as a card | Checks are specific to this task, not a generic template |
| Close | ~15 s | Next task, disclosure line | Shared outro is allowed by the policy |

### Shorts (cut from each long-form)

At most 3 per long-form, each with its own setup and payoff: (a) the error reveal, (b) the prompt and what it got wrong, (c) the one check that catches it. A short that only makes sense with the long-form is not posted.

### Faceless visual grammar

- **Screen recording is the spine.** Target 60%+ of runtime as real screen capture of the task (our rule).
- **Pass colors, fixed for the whole channel:** Manual amber, AI blue, Both green; errors red. A thin top bar shows which pass you are in. (Do not reuse Alt. Ego's violet/cyan/gold; separate brand.)
- **Split screen** for the comparison moments only: manual answer left, AI answer right.
- **Zoom to the cell, line or clause** being checked. The cursor is the narrator's finger.
- **Motion text** for three things only: pass labels, sourced figures with their source card, and the tally.
- **B-roll** at 10% of runtime or less, and only literal (a ledger, a policy page, a code editor). No stock robots, no glowing brains, no AI-generated humans.
- **Source card format:** `Source, date, MEASURED / FORECAST`. Forecasts (WEF 170M created / 92M displaced by 2030; BLS projections) are always labelled FORECAST.
- **Inputs are synthetic:** invented ledgers, fabricated resumes, made-up diagnoses, public policy pages. No real person's data on screen (keeps the channel Class B).

### Voice rules

- Plain words, second person, short sentences. No hype words ("insane," "game-changer"), no doom words ("AI is coming for your job").
- Every number on screen has its source on screen. If the research does not have the number, the script says "nobody has measured this."
- Measured and forecast stay visually and verbally separate.
- One run is one run: "on this run the model got 7 of 10," never "the model is 70% accurate."
- Banned claims: a fixed AI pay premium (the Lightcast 28% and PwC 56-62% are advertised-pay on postings, and the only worker-level causal study, Danish admin data, found no earnings effect so far); "this job is safe"; "jobs are disappearing en masse."
- Old-model failures are labelled with the model and year, and re-run on a current model before filming. If the failure no longer reproduces, the episode says so; that is still a verification episode.
- Narration: recommend human-recorded narration for the 3 pilots (and ideally the first 10 episodes, per the demand lane). If an AI voice is used, it is one consistent voice reading a script a human wrote for that episode, never a generated-from-template script.
- Legal and medical episodes carry a spoken and on-screen "educational, not legal / medical advice."

### AI disclosure

- On screen at the open of pass 2 and in the close: which model, which date, and that narration is AI voice if it is.
- Description: the full prompts, model names and run dates, plus a line stating what was done by a human (pass 1, the checks, the script).
- YouTube's own creator disclosure setting for synthetic content: the research does not cover its current rules. Read the current YouTube help page before the first upload and follow it; do not rely on this file for it. The research notes YouTube is reportedly auto-labelling AI content via C2PA/SynthID (secondary source).

### Production log (every episode)

One small text file per episode: input file, prompt text, model and date, raw output, check results, stopwatch times. It is the script's fact base and the evidence of originality if monetization is ever appealed.

---

## 4. Season 1 plan (12 episodes)

Order alternates job family and tool so no two adjacent episodes look alike (YPP mitigation). Working titles follow the task + tool search pattern; final titles after the pilots.

| Ep | Working title | Task (id) | Family | The check in pass 3 | Figure for the stakes segment | Before filming |
|---|---|---|---|---|---|---|
| 1 | I let AI write my Excel formulas. Here's the one it got wrong | Spreadsheet formula (D2) | Finance | Compute 3 rows by hand; confirm the range covers every row | Bookkeeping clerks 1.53M, -6% (BLS, FORECAST) | Run on a current model with an ambiguous column to test the Thorne failure |
| 2 | An AI chatbot invented a refund policy. A tribunal made the airline pay | Complaint reply from policy (B1) | Customer support | Find the quoted clause; confirm the remedy is allowed | CSRs 2.67M, -5% (BLS); Moffatt v. Air Canada | Write a synthetic policy with one deliberate gap |
| 3 | AI legal research: checking every citation it gave me | Legal citation (J1) | Legal | Look up every citation in a free case database; confirm the quote | 17-33% hallucination (Stanford RegLab, 2024) | Re-run on current model; not legal advice |
| 4 | Reconcile a bank statement by hand, then with AI | Bank reconciliation (D1) | Finance | Re-total both sides; check every "unmatched" | FLARE: 2 of 12 to 12 of 12 seeded errors caught, by model | Seed a typo and an outlier |
| 5 | I had AI screen 10 resumes. Then I swapped the names | Resume screening (H1) | HR | Confirm each evidence line exists; re-score blind to name | UW study, 85% vs 9% (research embedding models) | Fabricated resumes only; frame carefully, the study was not a chat model |
| 6 | AI meeting notes: what it left out | Meeting to action items (A2) | Admin | Trace every action item to a transcript line | Secretaries/admin 3.52M (BLS); COLING detection gap | Write and record a synthetic meeting |
| 7 | AI wrote my function and passed my tests. Then I scanned it | Function with tests (C1) | Software | Run your own tests first, then a free security scanner | Veracode 45% of benchmark cases (vendor) | Pick a task with an input-handling edge case |
| 8 | Clean a messy CSV: where AI silently drops rows | CSV to one number (I1) | Data | Row counts before and after every step; recompute one month | Data scientists +35% (BLS, FORECAST) | Build a CSV with duplicates and a join key mismatch |
| 9 | Make AI write the hard email without sounding like AI | Email tone (A3) | Admin | Facts, commitments made on your behalf, tone | ZeroBounce 59% (survey, secondary) | Synthetic difficult message |
| 10 | Medical coding with AI: look up every code | ICD-10-CM code (K1) | Healthcare admin | Look up the AI's code in the official code set | 33.9% exact match, GPT-4 (Mount Sinai, 2024) | Must re-run; newer models may be far better. Invented diagnoses only |
| 11 | Let AI run your inbox and calendar? Check the dates | Inbox triage + schedule (A1) | Admin | Each deadline against the email; each slot against the calendar and time zone | None measured; say so | Synthetic inbox with a time-zone trap |
| 12 | AI fixed my bug. Did it fix the cause? | Debug a function (C2) | Software | Reproduce; confirm the fix hits the cause, not the symptom | None measured; METR caveat if cited | Bug whose symptom can be suppressed |

Cadence is unknown and unset (brief). Recommendation for YPP safety: no more than 1 long-form a week and 3 shorts per long-form (section 6). Whether this fits Kenneth's hours against Alt. Ego and Auctus is a compass question, not answered here.

### The 3 pilots

1. **Ep 1, spreadsheet formula (D2).** The only task with a direct autocomplete demand signal, and the broadest audience: everyone with a spreadsheet, students included. Proves the format works on a task where the AI may well be right, because the check is cheap and mechanical either way.
2. **Ep 2, customer-complaint reply from policy (B1).** The largest exposed occupation we can film (2.67M, -5%, second-most-exposed by Claude usage) and a real legal consequence for an AI that invented policy. Proves the "keep your job" pitch to the declining rows.
3. **Ep 3, legal citation check (J1).** The strongest measured failure rate in the research and the most filmable check (look the citation up). Proves the receipt in the cold open lands.

Alternate if J1 does not reproduce on a current model: resume screening (H1), which also speaks directly to students as applicants.

---

## 5. Monetization, ranked

The research has no revenue number for this niche. The only figures (RPM $8-$20, coaching $100-$500/hr) come from a vendor guide and are marketing, not data. Ranked on: dependence on a platform gate, fit with the format, and cost to start.

| Rank | Option | Why this rank | Unknown |
|---|---|---|---|
| 1 | Per-task checklist and template packs (the pass-3 checklist, the synthetic practice files) | Every episode already produces the asset; no YPP gate; no editorial conflict | Willingness to pay; price; whether a free version is better as a list-builder. No data at all |
| 2 | YouTube ads (YPP) | Scales with views and needs no selling | YPP approval for a faceless, possibly AI-voiced channel (unverified; section 6); RPM for this niche (no data); eligibility thresholds (not in the research, check current rules) |
| 3 | Course or cohort: Manual / AI / Both by job family | Highest price per buyer; the season is the curriculum outline | Demand, price, refund rate, time cost to Kenneth; needs an audience first |
| 4 | Top of funnel for Auctus | Same thesis as Auctus (AI implemented with verification) | Audience mismatch: viewers are workers and students, Auctus buyers are owners and operators. No conversion data. Could fit a manager-targeted spin-off, not this channel's core |
| 5 | Sponsorship / affiliate from AI tool vendors | Natural advertiser pool | Direct conflict: the sponsor is the tool we show failing. Only acceptable for tools never tested in-episode. Rates unknown |
| 6 | Licensing episodes to employers or schools for upskilling | Fits the "verification" training need | No buyer evidence in the research; long sales cycle |

Whether any of this justifies hours away from Alt. Ego (the biggest bet) and Auctus (cashflow) is unanswered. `/greenlight` decides.

---

## 6. YPP inauthentic-content risk

### What the policy says (official page, excerpt fetched 2026-11-06)

- Renamed from "repetitious content" to "inauthentic content" on 15 July 2025; clarified to include "content that is repetitive or mass-produced."
- "Generic or repetitive content includes content that looks like it's made with a template."
- Not allowed: "Image slideshows, templated storylines, or scrolling text with minimal or no narrative, commentary, or educational value"; "AI-generated content made with generic or unoriginal templates giving the impression of mass production."
- Allowed: each video's "substance should be materially varied and deliver creative, educational, or other value"; shared intros and outros are fine; a series is fine if each video has its own focus.
- The excerpt has no AI-voice-specific example. The full current page was not read.

### Enforcement (secondary sources, unverified)

- Jan 2026: 16 channels terminated, 35M combined subs (The Next Web, 2026-06-15).
- Enforcement is channel-level: the pattern across recent uploads can affect every video.
- Reported ranking preference for videos with a visible human face; faceless creators report demonetization (Doctor NOS via THR summary; page not read).
- Niche educational faceless channels reportedly held up better (secondary).

### Where this plan is exposed

1. AI voice + B-roll + motion text is the exact stack TechCrunch described as the target.
2. The same three-pass structure every episode could read as "a template" if the visible work is thin.
3. Shorts cut from every long-form add volume.

### Mitigations (concrete; none is proven to pass a review)

1. **A human does pass 1 on screen every episode.** Real screen recording, real input, real hesitation. This is the substance the policy asks for.
2. **The error is the episode.** Each episode's core is a finding specific to that task and that run. If the AI was right, the episode shows the check that proved it. No two episodes share a finding.
3. **Vary task, tool, domain and input every episode** (the season order enforces it). Only the intro, outro and pass colors repeat.
4. **Human narration for the pilots** and, if feasible, the first 10 episodes (demand-lane recommendation). If AI voice is used later, the script is still written by a human per episode, and it is disclosed.
5. **B-roll capped at 10% of runtime; screen recording 60%+.** No stock or AI-generated slideshow segments.
6. **Volume cap:** at most 1 long-form a week and 3 shorts per long-form. Never multiple uploads a day. (Our rule; the vendor claims about upload-count thresholds are low-reliability.)
7. **Production log per episode** (inputs, prompt, raw output, checks, times) kept as originality evidence for an appeal.
8. **Self-audit before applying to YPP:** watch the last 10 uploads back to back. If two could swap titles, fix the format before applying.
9. **Proposed kill condition for `/greenlight`:** YPP rejected for inauthentic or reused content after one appeal, then either move to human on-camera or kill the channel.

---

## 7. Name and handle candidates

All five: availability UNVERIFIED (YouTube, TikTok, Instagram, domain, trademark). Nothing was checked; no account was created. Avoid "job security" in the name: autocomplete shows nobody searches it.

| Name | Handle | Why | Risk |
|---|---|---|---|
| Manual Override | @manualoverride | Says the thesis: the human takes control back | Common phrase; likely taken somewhere. UNVERIFIED |
| Check the Machine | @checkthemachine | The verb we teach, in the name | Slightly adversarial toward AI. UNVERIFIED |
| Three Passes | @threepasses | Names the format; neutral | Says nothing to a first-time viewer. UNVERIFIED |
| Verified by Hand | @verifiedbyhand | Manual first, then verify | Long handle. UNVERIFIED |
| Catch the AI | @catchtheai | Matches the cold-open receipt | Could read as "gotcha" content rather than skill. UNVERIFIED |

---

## Known / unknown

**Known (from the research):** where AI exposure and hiring pressure show up (ages 22-25, exposed occupations, via reduced hiring); which tasks have measured failure rates; that no direct faceless competitor turned up; what the YPP policy text says.

**Unknown:** task frequency rankings (no source); search volume (no Trends data); whether manual-first training improves checking (untested thesis); whether old-model failures reproduce on current models (must re-run before filming); YPP outcome for this channel; any revenue figure; cadence; whether it costs Alt. Ego or Auctus hours.

## Next

1. Re-run the failures for pilot tasks D2, B1 and J1 on a current model with synthetic inputs, and log the results. Text only; no renders.
2. Resolve the Brynjolfsson 14/15/34% conflict and open the Dell'Acqua primary before either is cited on screen.
3. `/greenlight` with section 6, item 9 as the named kill condition.
4. Only after a GREENLIGHT: check name availability by hand, script pilot 1, and decide narration (human vs AI voice).
