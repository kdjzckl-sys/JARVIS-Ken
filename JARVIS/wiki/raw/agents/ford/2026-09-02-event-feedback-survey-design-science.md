---
agent: ford
query: Design science of post-event feedback surveys for a small, invite-scarce, in-person student networking breakfast (~60 people) — length, scales, order, open-ends, timing, response-rate levers, measuring connection, and biases to design against
date: 2026-09-02
mode: litreview
top_finding: A 60-person room cannot produce a statistically precise satisfaction number (±3%/95% would need 55 of 60 responses), so the instrument's job is behavioral capture and diagnosis, not measurement — and the single largest lever available is administering it in the room before people leave (+23pp over emailed, per Nulty 2008).
connects_to: [unity-brands-management, trendsetters-foundation, prospect-theory, goal-setting, psychology, kenneth]
---

# Design science of event feedback surveys — SHU × Unity "The Journey"

## Mode

**litreview** — 22 sources across survey methodology, higher-ed evaluation, and behavior-change meta-analysis, because the question spans eight sub-literatures that mostly don't cite each other, and the prior sweep on this lane found the published event-specific material is almost entirely content marketing. Confirmed: it is.

## Answer

The evidence answers seven of your eight questions well and one badly. Design to **8–12 items, under 8 minutes**, on **5- or 7-point fully-word-labeled scales with a midpoint**, **zero agree/disagree items**, **overall-value item first, demographics last**, **one or two open-ends with a motivating stem**, and **QR administration in the room before anyone leaves**, followed by three rewritten email reminders. Skip NPS — Keiningham et al. (2007) failed to replicate its superiority in the *Journal of Marketing*, and it correlates with plain satisfaction up to r = .97, so it's redundant, not wrong [1][2].

The hard numbers that should govern the build: for n = 60, Nulty's application of Dillman's formula requires **18 respondents (31%) for ±10% at 80% confidence, and 55 respondents (92%) for ±3% at 95%** [3]. You will not get 92%. So the satisfaction mean is decorative — the survey's real output is names, counts, and commitments. **Room administration is worth roughly +23 percentage points** over emailed collection (33% online vs 56% paper-in-class across eight institutional comparisons) [3]. **First-name personalization raises response odds 48%; a small-chance/large-prize lottery raises them 30%; rewriting each reminder raises them 36%; day of week and hour of day do nothing** (n > 24,000, 25 randomized conditions) [4].

On question 7 — measuring connection — there is no good event-specific literature. The usable evidence comes from behavior-change psychology instead, and it's better than what the events field offers: intention items overpredict behavior (**d = .36 behavior change from d = .66 intention change**, 47 experimental tests [5]), while implementation-intention items (*who, by when*) both predict and **cause** the behavior (**d = .65**, 94 tests, 8,000+ participants [6]).

---

## PATTERNS

### 1. The 60-person room defeats percentage benchmarks

**Observation.** Applying Dillman's sample-size formula, Nulty (2008) tabulates required response rates by population size. For a population of 60: **18 respondents (31%)** under liberal conditions (10% sampling error, 80% confidence, assuming the known 70:30 skew in student ratings); **55 respondents (92%)** under stringent conditions (3% sampling error, 95% confidence). For a population of 20 it's 12 (58%) liberal and 19 (97%) stringent. Nulty's own conclusion: typical online response rates (~20–47%) "are only adequate when class sizes are above (approximately) 30" and only under liberal assumptions [3].

**Why it matters.** Every "a good post-event response rate is 10–20%" benchmark you'll find online is drawn from conferences with 500–5,000 attendees, where 15% is 75–750 people. At n = 60, 15% is nine responses. Nine responses cannot support a claim about "what students thought." This reframes the entire instrument: stop trying to produce a defensible average and start trying to produce a census of behavior. The target is not a percentage, it's an integer — get 40+ of 60.

**Source.** Nulty, D.D. (2008), *Assessment & Evaluation in Higher Education* 33(3):301–314, Table 3, applying Dillman (2000). Primary, full text retrieved. **Confidence: high.**

---

### 2. Length is governed by minutes, not question count — and the published question-count "cliffs" are vendor fiction

**Observation.** Peer-reviewed evidence: Galesic & Bosnjak (2009) randomized *stated* length at 10, 20, and 30 minutes and found the longer the stated length, the fewer respondents both started and completed [7]. Revilla & Ochoa (2017) asked respondents directly (Netquest panel, Mexico): **ideal median 10 minutes, maximum 20 minutes** [8]. Revilla & Höhne (2020), two German panels including a probability-based one: **ideal 10–15 minutes, maximum 20–28 minutes**, with stated and observed lengths differing by less than two minutes [9]. Liu & Wronski (2018), analyzing **25,080 real-world web surveys**, found a negative relationship between completion rate and both length and question difficulty — and, counterintuitively, that surveys *without* progress bars completed at higher rates than those with them [10].

The widely-circulated numbers — "abandonment spikes 20% past the 7–8 minute mark," "10 questions = 89% completion, 40 questions = 79%," "one-question micro-surveys complete at 85.7%" — trace to SurveyMonkey, Survicate, Cint and Zoho content marketing with no disclosed methodology [11][12]. Directionally consistent with the academic work; the specific thresholds are not verifiable.

**Why it matters.** Design to a stopwatch, not a question count, and *state the time in the invitation* — the stated length is itself the treatment variable in Galesic & Bosnjak. "3 minutes" in the subject line is a design decision, not copy. And drop the progress bar: it's the one common "best practice" the largest dataset actively contradicts.

**Source.** Galesic & Bosnjak 2009 *POQ* 73(2):349–360 (abstract, primary); Revilla & Ochoa 2017 *IJMR*; Revilla & Höhne 2020 *IJMR* (full preprint text retrieved); Liu & Wronski 2018 *SSCR* 36(1):116–124. Vendor claims flagged. **Confidence: high on direction and the 10–20 minute band; low on any specific question-count cliff.**

---

### 3. Serial position degrades the answers, not just the completion rate

**Observation.** Galesic & Bosnjak found that answers to questions placed later in a questionnaire were, compared to identical questions placed earlier: **faster, shorter, higher in item-nonresponse, and less variable in grids** — i.e. more straightlined [7]. Krosnick & Presser corroborate across multiple experiments (Johnson et al. 1974; Kraut et al. 1975; Herzog & Bachman 1981; Backor et al. 2007) and note that **most of the studies finding these fatigue effects involved self-administered questionnaires**; the two that found little effect were interviewer-administered [1]. Acquiescence also rises with fatigue [1].

**Why it matters.** A question doesn't just risk going unanswered when placed late — it gets a *worse* answer from the people who do answer it. The item you care about most has to be near the top, and any open-ended you actually want to read cannot be item 11 of 12. This is the strongest argument against the default club-survey shape (demographics → satisfaction grid → "any other comments?" at the bottom).

**Source.** Galesic & Bosnjak 2009 *POQ*; Krosnick & Presser 2010, *Handbook of Survey Research* 2e, "Question and Questionnaire Design" (full text retrieved). Primary. **Confidence: high.**

---

### 4. 5 or 7 points — but the verbal labels matter more than the count, and there's a genuine disagreement here

**Observation.** Krosnick & Presser's review: "Overall, our review suggests that **7-point scales are probably optimal in many instances**" [1]. Krosnick & Fabrigar (1997) found 5–7 points correlated most strongly with conceptually related variables [13]. On labeling, the evidence is more one-sided: **reliability is higher when all points are labeled with words than when only some are** (Krosnick & Berent 1993), respondents express greater satisfaction with more labeled points (Dickinson & Zellinger 1980), and numeric-only labels force respondents to invent a verbal definition for each point before answering — an extra cognitive step [1]. Beyond seven points, "point meanings may become considerably less clear"; on a 101-point thermometer, "what exactly do 76, 77, and 78 mean?" [1].

**The disagreement is real and I'm not averaging it away.** Alwin (2007), analyzing 300+ repeated survey questions, found *no linear relationship* between scale length and reliability — 2-point scales highest, 4- and 5-point strong, 6- and 7-point *lower* [13]. Krosnick & Presser preemptively dismiss this class of meta-analysis as confounded: those studies "mixed together measures of subjective judgments with measurements of objective constructs" and "routinely involved strong confounds between number of scale points and other item characteristics" [1]. Saris & Gallhofer (2007) argue up to 11 points can be optimal with fixed verbal reference points at the ends [13].

**Verdict:** the point count is contested between 4 and 7; the full verbal labeling is not contested. Take 5 points, label all five, and spend the argument elsewhere.

**Why it matters.** Most club surveys ship a bare 1–10 numeric row. That's the one configuration every camp in this literature agrees is worst: too many points to define, no words to anchor them, and maximum inter-respondent drift in what "7" means.

**Source.** Krosnick & Presser 2010 (primary, full text); Survey Practice, "How Many Scale Points Should I Include for Attitudinal Questions?" summarizing Krosnick & Fabrigar 1997, Alwin 2007, Saris & Gallhofer 2007 (secondary scholarship). **Confidence: high on labeling; medium on the specific point count.**

---

### 5. Keep the midpoint

**Observation.** O'Muircheartaigh, Krosnick & Helic (1999) found that **adding midpoints to rating scales improved both reliability and validity**. Structural equation modeling of the error structures showed that omitting the middle alternative caused respondents to **randomly select one of the two moderate points closest to where a midpoint would appear** — injecting pure noise. Krosnick & Presser's verdict: "This suggests that offering midpoints is desirable" [1]. The counterargument is live: a midpoint is a satisficing cue for low-motivation respondents, and including a neutral point raises acquiescence while lowering extreme responding [14]. Stember & Hyman (1949/50) also found that interviewer-opinion contamination of dichotomous questions **disappeared** once a middle alternative was offered [1].

**Why it matters.** Forced-choice scales feel more decisive and are the common club instinct ("make them pick a side"). The SEM evidence says you're not extracting a hidden opinion, you're manufacturing a coin flip. Given that this room is heavily selected and will skew positive anyway (Pattern 14), noise in the middle is noise you can't afford at n = 60.

**Source.** O'Muircheartaigh, Krosnick & Helic 1999, via Krosnick & Presser 2010 (primary chapter; underlying paper not directly retrieved — flag for next-pass verification). Counterargument via Springer *Quality & Quantity* literature review on response-scale characteristics. **Confidence: medium-high.**

---

### 6. Delete every agree/disagree item — acquiescence runs about 10 percentage points

**Observation.** Krosnick & Presser aggregate the evidence four ways [1]:
- Across **10 studies**, **52%** of people agreed with an assertion while only **42%** disagreed with its opposite.
- Across **8 studies** comparing agree/disagree to forced-choice versions of the same view, **14% more people agreed** in the agree/disagree format.
- Across **7 studies**, **22%** of respondents agreed with both a statement *and its reversal*, while only **10%** disagreed with both.
- Across 41 studies, the correlation between mutually exclusive statement pairs averaged only **−0.22** (should approach −1.0).

Taken together: "these methods suggest an **acquiescence effect averaging about 10%**." The tendency is a stable individual trait (cross-sectional reliability 0.65 across 29 studies) and is strongest among respondents with less education, lower status, when the question is difficult, and **when respondents have become fatigued by answering many prior questions**. The fix is not reverse-worded items (negations are cognitively burdensome and error-laden) — it's to **avoid agree/disagree, true/false and yes/no formats altogether** and ask about the underlying dimension directly, because those formats are "less valid and less reliable than answers to the 'same' questions expressed in a format that offers competing points of view" [1].

**Why it matters.** This is the highest-yield single edit available. "The panel was valuable — Strongly disagree → Strongly agree" becomes "How valuable was the panel? Not at all valuable → Extremely valuable." Same information, ~10 points less inflation, and it stacks with the gratitude bias in Pattern 14 rather than compounding it. Note the interaction with Pattern 3: acquiescence gets *worse* the later the item sits.

**Source.** Krosnick & Presser 2010, summarizing Krosnick & Fabrigar (forthcoming) meta-analytic aggregation. Primary, full text retrieved. **Confidence: high.**

---

### 7. NPS is redundant here, not wrong — and there's no growth outcome for it to predict

**Observation.** Keiningham, Cooil, Andreassen & Aksoy (2007, *Journal of Marketing*) used longitudinal data from **21 firms and 15,500+ interviews** from the Norwegian Customer Satisfaction Barometer and **failed to replicate** Reichheld's superiority claim. Reconstructing Reichheld's own exemplar-industry scatterplots, they found that **in 2 of the 3 industries they could replicate, the ACSI's R² with growth was higher than Net Promoter's** — and Reichheld himself concedes NPS wasn't the best predictor in 4 of 12 industries, implying it fails to be the best metric in roughly **50%** of the industries where it was examined [2].

The fair counterweight: Sauro's review of ~15 studies concludes NPS has been **"qualified, not discredited"** — Marsden et al. (2005) r = .48 with sales growth; van Doorn et al. (2013) r = .46; but NPS correlates with plain satisfaction as high as **r = .97**, and de Haan et al. (2015) found **top-two-box satisfaction (r = .184) slightly outperformed NPS (r = .170)** for two-year retention. Kristensen & Eskildsen (2011) found the 0–6/7–8/9–10 promoter-passive-detractor clusters don't empirically match Reichheld's designations [15].

**Why it matters.** Two independent problems for this event. First, NPS's entire evidentiary case is *predicting firm revenue growth* — a student breakfast has no revenue growth for it to predict, so you'd be importing a metric stripped of the only validation it has. Second, "would you recommend" is a hypothetical about a *third party's* attendance, which is a strictly worse question than "will you apply for the next one" — a first-person behavioral item you can actually verify against the next application list.

**Source.** Keiningham et al. 2007, *Journal of Marketing* 71(3):39–51 (primary, full text retrieved); Sauro, MeasuringU literature review (trade/secondary scholarship, well-cited, notes competing interests on both sides). **Confidence: high.**

---

### 8. Put the overall item first and demographics last — order effects are worth 8–25 points

**Observation.** The canonical experiment: Schwarz, Strack and colleagues asked marital satisfaction and general life satisfaction in both orders. When life satisfaction came first, the two correlated **r = .32**; reversing the order raised it to **r = .67** — the marital item made marriage-related information accessible and it got absorbed into the general judgment [16]. Pew's documented experiments: a contrast effect moved support for same-sex legal agreements from **37% to 45%** (8 points) depending on what preceded it; national dissatisfaction moved **78% → 88%** (10 points) after presidential-approval items; an assimilation effect moved a bipartisanship item **66% → 81%** (15 points). Question *wording* effects are even larger — adding "even if it meant thousands of U.S. casualties" dropped Iraq support **68% → 43%** (25 points) [17].

Krosnick & Presser: opening items "should usually bear a strong connection to the topic and purpose described in the survey introduction, engage respondent interest, and impose minimal respondent burden… **It is partly for this reason that background and demographic characteristics most often come at the end of questionnaires**" [1]. Two constraints on the panic: context effects "occur almost exclusively among items on the same or closely related topics" and are "almost always confined to contiguous items" [1].

**Why it matters.** Concretely: if you ask "rate the venue / rate the food / rate the moderator" and *then* ask "how valuable was this event," you've built an assimilation machine — the overall score becomes a weighted average of the logistics items you just made salient. Ask the overall/value item **first**, while it's still an unprimed global judgment. Ask year/major/how-you-heard **last**. And do not open with a demographic block, which is the default club-survey layout.

**Source.** Schwarz, Strack & Mai 1991 and Schwarz & Strack (1991, *POQ* 55(1):3–23) via secondary summary; Pew Research Center, "Writing Survey Questions" (primary methods documentation, retrieved); Krosnick & Presser 2010 (primary). **Confidence: high.**

---

### 9. One or two open-ends, early, with a motivating stem and a large box

**Observation.** Smyth, Dillman, Christian & McBride (2009, *POQ*), across three random-sample web surveys of WSU undergraduates, tested answer-box size and verbal instructions. **Including a clarifying/motivating introduction in the question stem increased response length, the number of distinct themes, and response time** — i.e. more usable text. **Increasing the answer box size had little effect on early responders but substantially improved response quality among late responders** [18]. Pew's open-vs-closed experiment shows how much format changes the answer: asked open-ended, only **35%** volunteered the economy as the top issue; offered as a listed choice, **58%** picked it — and open-ended formats surfaced **43%** unlisted responses versus **8%** in the closed version [17]. Krosnick & Presser add that later-placed open-ends draw shorter answers [1].

**On "what would you change" vs "what did you like": I could not find a controlled experiment comparing these two phrasings.** Directional only, and I'm flagging it rather than dressing up a guess: the two questions demonstrably retrieve different information (Pew's open/closed asymmetry shows how much the prompt determines the retrieval set), and a gratitude-loaded, selected room (Pattern 14) will supply praise unprompted while withholding criticism unless explicitly licensed. The defensible design is a **single, specifically-framed change question with a motivating stem** — e.g. "We're building the next one. Name one thing we should do differently — even something small. Your answer goes straight to the planning team." That stem is what the Smyth et al. evidence says does the work.

**Why it matters.** Blank open-end fields are the default failure. The evidence says the fix is the stem and the placement, not the box — and one well-framed open-end early beats three generic ones at the bottom.

**Source.** Smyth, Dillman, Christian & McBride 2009, *POQ* 73(2):325–337 (abstract + multiple secondary summaries; full text not retrieved — flag for next-pass); Pew Research Center methods; Krosnick & Presser 2010. **Confidence: medium-high on the stem effect; the change-vs-like phrasing comparison is unsourced, directional only.**

---

### 10. Timing: the reminder schedule dominates the send date — and the send date does nothing

**Observation.** Sauermann & Roach (2013, *Research Policy*), the strongest experiment on this question — **24,000+ scientists and engineers randomly assigned to 25 contact-design conditions**, four contacts each, 60-day field period [4]:
- **50% of responses arrived within 4 hours of a contact; 90% within 66 hours.**
- Each of the four contacts added, on average, **9.6, 7.7, 5.6 and 4.9 percentage points** — the third and fourth reminders together were worth more than the initial invitation was worth alone in some conditions.
- **Day of the week: no significant difference.** Time of day: no significant difference (Chi²(8) = 3.44, p = 0.90). Weekend invitations produced fewer *same-day* responses (42–45% vs 59–65% on weekdays, p < 0.001) but respondents simply deferred — final rates were unchanged.
- **Delay between contacts (tested 7 to 21 days): no significant effect**, linear or quadratic.
- Final response rates across conditions: **20.7% to 31.1%**; mean started 32.8%, finished 27.8%; **84.7% of those who clicked through finished**.

Every "send within 48 hours or lose 40% accuracy" and "best times are Tuesday 10am" claim I found traces to vendor blogs (i4a, Clootrack, ActionXM) with no disclosed data [19].

**Why it matters.** This inverts the usual advice. The obsessive question — "do we send same-day or next-morning?" — has an experimentally supported answer: **it doesn't matter.** What matters is that you send four times. A single perfectly-timed email is strictly worse than four mediocre ones. Note also the 4-hour/66-hour decay: the survey is effectively dead ~3 days after each contact, which is what actually justifies a fresh reminder rather than waiting.

*Caveat:* this sample is scientists and engineers on a career survey, not students on an event they just attended. Recall decay for event content is a separate axis I could not source with hard numbers (this pattern covers response rate, not memory accuracy) — the retrospective-memory literature establishes that event memory transforms over time but I found no study quantifying decay over 24h/48h/1 week for event evaluation specifically.

**Source.** Sauermann & Roach 2013, *Research Policy* 42(1):273–286 (primary, full text retrieved). Vendor timing claims explicitly flagged as unsourced. **Confidence: high on response-rate timing; the memory/recall-accuracy half of your question is unanswered by available evidence.**

---

### 11. The response-rate levers, with real effect sizes

**Observation.** From the same Sauermann & Roach experiment [4]:
- **First-name personalization increased the odds of responding by 48%. Full name (first + last) only 24%** (Chi²(1) = 3.73, p = 0.053). The authors' read: full-name personalization reads as *less* personal and raises confidentiality concerns.
- **Lottery structure matters more than lottery size.** Holding total payout constant at $500, the "no pay" and "100 × $5" conditions had the *lowest* response rates; the highest was **1 large prize / low chance of winning (+30% odds)**. The authors explain this via prospect theory's overweighting of small probabilities plus fixed transaction costs that swamp a $5 prize.
- **Rewriting the wording of each reminder raised response odds 36%**, despite identical informational content. The authors' interpretation: in an inbox full of zero-marginal-cost spam, visible effort signals a real human.

Mercer, Caporaso, Cantor & Townsend (2015, *POQ*) meta-analysis: **prepaid incentives produce response-rate improvements two to three times larger than equivalent promised incentives**, with a strongly nonlinear dose-response [20]. Cook, Heath & Thompson (2000) meta-analysis of web surveys ranked **number of contacts, personalized contacts, and pre-contacts as the top 3 of 15 tested variables** [21].

**Why it matters.** Ranked by leverage for a student club with no budget: (1) send four times, (2) rewrite each one, (3) use first names only, (4) if you're doing a raffle, make it **one good prize** — a $50 gift card beats ten $5 cards at the same cost. Dillman's tailored-design frame explains the whole set: raise perceived reward, cut perceived cost, build trust [22]. **"Pre-contact" is free here** — announce the survey from the front of the room during the program.

**Source.** Sauermann & Roach 2013 (primary); Mercer et al. 2015, *POQ* 79(1):105–129 (abstract); Cook, Heath & Thompson 2000, *Educational and Psychological Measurement* (via secondary summaries). **Confidence: high.**

---

### 12. In-room administration is the biggest single lever — worth roughly +23 points

**Observation.** Nulty (2008) compiled eight institutional comparisons: **online surveys averaged 33% response vs 56% for paper handed out in class — a 23-point gap** [3]. Dommeyer et al. (2004): online lower than paper in 14 of 16 cases (significantly in 10); overall **43% online vs 75% paper**. The exception is the most instructive result in the literature — when a trivial grade incentive was applied (0.25% added to the grade), **both modes hit ~87% (86.67% online, 86.99% paper)** [3].

Nulty's own diagnosis is that the driver is **face-to-face administration, not paper**: the one study where paper performed as badly as online (Watt et al. 2002: 33.3% paper vs 32.6% online) was a distance-education cohort where the paper forms were *mailed*, not handed out. He notes "the data clearly show that face-to-face administration results in higher response rates" and explicitly hypothesises that in-room online surveying would capture the same gain — while noting no one had tested it [3]. Separately, Guder et al. (Loyola Chicago) found that when faculty verbally emphasized the evaluation in class, undergraduates completing *all* their evaluations rose from **32% to 47%** (+15pp); graduate students 61% → 69% [23].

Device caveat: this will be answered on phones. Peterson (2012) found unintended mobile respondents **break off about twice as often and take 25–50% longer**; Couper & Peterson (2017) traced only ~one-fifth of the time penalty to transmission — the rest is within-page design, which you control. Mobile-optimized, breakoff falls to 3–7%, matching desktop [24].

**Why it matters.** This is the highest-leverage decision in the whole design and it is free. **QR codes on the tables, the moderator asks from the front before the room breaks, 90 seconds of program time surrendered to it.** A 60-person room with a captive audience and a two-hour program is exactly the setting where the +23pp applies; you have the "class time" that institutions with online evaluations gave up. Combined with Pattern 1: in-room gets you plausibly to 40+/60 (67%), which is above Nulty's liberal threshold. Emailed-only gets you to ~15–18, right at the floor.

**Source.** Nulty 2008 *AEHE* (primary, full text); Guder, Malliaris et al., "Online Course Evaluations Response Rates," ERIC EJ1054451 (primary, full text); Peterson 2012 / Couper & Peterson 2017 *SSCR* (secondary summaries). **Confidence: high on the gap; medium on whether in-room *digital* closes it, since Nulty flags this as untested — you'd be running the experiment.**

---

### 13. Measure commitments, not intentions — and the right item causes the behavior it measures

**Observation.** Three meta-analyses stack into one design instruction.
- **Intentions overpredict.** Webb & Sheeran (2006, *Psychological Bulletin*), **47 experimental tests**: a medium-to-large change in intention (**d = 0.66**) produces only a small-to-medium change in behavior (**d = 0.36**) [5].
- **Implementation intentions close the gap.** Gollwitzer & Sheeran (2006), **94 independent tests, 8,000+ participants**: specifying the *when, where and how* of goal striving in advance ("if situation Y, then I will do X") had a **medium-to-large effect, d = 0.65**, on goal attainment — via enhanced accessibility of the specified opportunity and automation of the response [6].
- **Merely asking moves behavior.** The question-behaviour effect: Wood et al. (2016), **116 published tests**, d = **0.24** (95% CI 0.18–0.30); Spangenberg et al. (2016) d = **0.28** (95% CI 0.24–0.32) [25].

**Why it matters.** "How likely are you to follow up with someone you met? (1–7)" is the worst of all worlds: it's a satisfaction-style item, it's inflated by gratitude, and per Webb & Sheeran the intention it captures decays to about half strength in behavior. Replace it with an implementation-intention item — **"Name one person from today you will contact, and the day you'll do it."** That single item (a) produces a verifiable outcome you can audit two weeks later, (b) sidesteps the intention-inflation problem by requiring specificity, and (c) per the QBE meta-analyses, *increases the follow-up rate by the act of asking*. The survey stops being a measurement instrument and becomes part of the Connection → Opportunity arc the event promises.

Corollary from network methodology: **ask for names and counts, not ratings**. The name-generator literature establishes that respondents systematically forget and under-report their contacts, and that recall aids (phone contacts, ICT prompts) materially raise the count [26]. Which is another argument for Pattern 12 — ask "how many people did you exchange contact info with?" *in the room, phone in hand*, not by email on Wednesday.

**Source.** Webb & Sheeran 2006 *Psych Bull* 132(2); Gollwitzer & Sheeran 2006, *Advances in Experimental Social Psychology* 38; Wood, Conner et al. 2016 *PSPR* / Spangenberg et al. 2016; name-generator recall literature (Marin & Hampton 2007; Eddens & Fagan 2014). **Confidence: high on the three meta-analyses; medium on the name-generator transfer to a two-hour event.**

---

### 14. The satisfaction item is pre-broken by ceiling, selection and gratitude — design for discrimination

**Observation.** Nulty reports, from **over 25,000 course surveys collected at one Australian university over eight years on a 1–5 scale, that 72% of students chose a 4 or 5** — a distribution so skewed he rebuilt his sample-size table around a 70:30 assumption rather than 50:50 [3]. Self-reported satisfaction is "invariably negatively skewed" with a documented positivity bias [27]. The fix that works is **scale-label loading**: Gasquet et al., revising an inpatient satisfaction instrument's response format, cut ceiling effects **from 25% to 4% on one subscale and from 61% to 8% on another**, and simultaneously improved the response rate [28]. Telemedicine research reached the same conclusion — loading more labels toward the positive end creates discrimination at the high end where the responses actually live [29].

Your event stacks three additional inflators on top of the base rate: **selection** (students applied and were chosen — a scarcity-selected group is pre-committed to valuing the thing), **gratitude** (free breakfast at Ludlow House, given not sold), and **in-group loyalty** (their own club threw it, and per Krosnick the acquiescence/deference mechanism is strongest exactly where respondents perceive a status or social obligation) [1]. Tourangeau & Yan (2007) establish that misreporting on socially loaded items is "largely situational" and driven by design features — meaning it's addressable, not fixed [30]. **Non-response bias runs the same direction**: the students who didn't respond are disproportionately the ones who didn't get value.

**Why it matters.** Predict it now: your mean will land above 4.5/5 and it will tell you nothing. Three counters, in order of value. (1) **Forced tradeoff instead of rating** — "Which one thing was most worth your time: the panel, the open conversation, or the room itself?" A ranking cannot ceiling out. (2) **Load the positive end** — anchors like *good / very good / excellent / outstanding* rather than a symmetric five, per Gasquet. (3) **Explicitly license criticism in the stem** — the room will not volunteer it. And treat the response *rate* itself as the honest satisfaction signal: at n = 60 with in-room administration, who bothered is more diagnostic than what they scored.

**Source.** Nulty 2008 (primary); Gasquet et al., *Health and Quality of Life Outcomes* (PMC2225402); telemedicine scale-label study (Agha et al., PubMed 25379838); Tourangeau & Yan 2007, *Psychological Bulletin* 133(5):859–883; Krosnick & Presser 2010. **Confidence: high on ceiling effects and the direction of the biases; medium on the specific magnitude of the label-loading fix transferring to this context.**

---

## What this composes into

Not a recommendation section, but the patterns constrain the design tightly enough that the shape is forced:

| Decision | Evidence-forced answer | Pattern |
|---|---|---|
| Where | QR in the room, moderator asks before the break | 12 |
| Target | 40+ of 60 responses, not a % | 1 |
| Length | ≤ 8 min, stated in the invitation, no progress bar | 2 |
| Item 1 | Overall value, unprimed | 3, 8 |
| Scale | 5-point, all points word-labeled, midpoint kept | 4, 5 |
| Format | Zero agree/disagree; construct-specific rating scales only | 6 |
| Core item | "Name one person you'll contact, and when" | 13 |
| Count item | Contacts exchanged — asked in-room, phone in hand | 13 |
| Open-end | One, early, motivating stem, licenses criticism | 9 |
| Demographics | Last | 8 |
| Skip | NPS 0–10 + promoter/detractor segmentation | 7 |
| Follow-up | 3 email reminders, each rewritten, first names only | 10, 11 |
| Send timing | Irrelevant — send four times | 10 |
| Reading the result | Expect >4.5/5; read the rankings and the names | 14 |

---

## How this connects to the wiki

- **Strengthens:** `[[prospect-theory]]` — the page already names "overweighting of small probabilities" as a core signature; Sauermann & Roach supply a clean field application at n > 24,000. One large prize at low odds beat many small prizes at high odds *at identical expected value and identical budget*. That's probability weighting showing up in a survey-design decision, and it's a better concrete instance than the MDP paper currently anchoring the page.
- **Strengthens:** `[[goal-setting]]` — the page is explicitly waiting on Locke & Latham and Wood/Neal to fill out the horizontal-development side. Gollwitzer & Sheeran's implementation-intention meta-analysis (d = .65, 94 tests) is the missing mechanism between a SMART goal and the behavior, and Webb & Sheeran's d = .36 quantifies exactly how much of a SMART goal leaks. Both belong on that page independent of this event.
- **Extends:** `[[unity-brands-management]]` / `[[trendsetters-foundation]]` — both are STUB, identity UNVERIFIED. "The Journey" (2026-09-14, Ludlow House) is the first observable output of the SHU chapter described in that stub. Whatever this survey returns is the first primary-source evidence about the entity that isn't Kenneth's own account.
- **Contradicts (mildly):** nothing in the wiki. But it contradicts the club-events lane's own working assumption — `ce-0002` benchmarks Instagram engagement against a 2.10% higher-ed median, which is the right move for a channel with thousands of impressions. Pattern 1 says **do not import that logic into the survey**: percentage benchmarks are meaningless at n = 60, and the club-events lane should carry a standing note that the two surfaces need different measurement regimes.
- **New page worth writing:** `[[survey-design-science]]` — a durable concept page covering scale construction, acquiescence, order effects, and the response/measurement tradeoff. This is reusable across Auctus client feedback, Alt. Ego's Astra assessment instruments (which are *literally* Likert-scale identity measurement and where Patterns 4, 5, 6 and 14 apply directly and load-bearingly), and any future club event. This brief is mostly that page already.
- **New page worth writing:** `[[implementation-intentions]]` — d = .65 across 94 tests, plus the question-behavior effect. Sits under `[[goal-setting]]`, connects to `[[identity-based-habits]]`, and is directly relevant to Alt. Ego's Higher-Self pathway, which is in the business of converting stated intention into action.
- **New page worth writing:** `[[net-promoter-score]]` — Kenneth will meet NPS in a finance/consulting context within a year and should already know the Keiningham replication failure and the r = .97 redundancy with satisfaction. Short page, high leverage in a room.

## Where we're uncertain

- **Recall accuracy over time is unanswered.** I found no study quantifying how event-evaluation accuracy decays at 24h vs 48h vs one week. The Sauermann & Roach numbers govern *response rate*, not *memory quality* — a survey sent a week later may get the same response rate and worse content. Every source asserting the "48-hour window" is a vendor blog with no data. This is the single largest gap in the brief.
- **"What would you change" vs "what did you like" has no controlled comparison** that I could locate. Pattern 9 gives you the motivating-stem evidence, which is solid, and a directional argument on the change-framing, which is not.
- **Nulty's Table 3 assumes random sampling**, which post-event respondents violate — he says so himself. The 31%/92% figures are a guide to *order of magnitude*, not a precise threshold. Directionally they are unarguable: precision at n = 60 is unattainable.
- **Whether in-room *digital* collection captures the paper-in-class premium is untested.** Nulty explicitly flags this as an open question with no study he could find (as of 2008; I found none since). You'd be running the experiment. Log the result — that would be a genuinely novel data point for the club-events lane and worth `ce-` numbering.
- **Three PDFs resisted WebFetch and were recovered via pdftotext** (Krosnick & Presser, Sauermann & Roach, Keiningham et al., Nulty, Revilla & Höhne — all read in full). Two remain unread in primary form: **Smyth et al. 2009** (POQ paywall — Pattern 9 rests on the abstract plus three consistent secondary summaries) and **O'Muircheartaigh, Krosnick & Helic 1999** (Pattern 5 rests on Krosnick & Presser's summary of it). Both flagged for next-pass verification.
- **The scale-point count is genuinely contested** (Pattern 4). Krosnick's dismissal of Alwin's meta-analyses is methodologically reasoned but he is also an interested party — he's defending his own experimental tradition against a competing method. I've weighted him because his critique of the confounds is specific and checkable, but a reader should know the field has not settled this.

## If Kenneth wants to push further

1. **Run Nulty's untested experiment.** Split the room: half get QR-in-room before the break, half get email-only 24h later. Same instrument. That yields a real number for whether digital-in-room captures the paper-in-class premium — a gap the published literature explicitly identifies and no one has filled. At n = 60 it's underpowered for publication but decisive for the club-events lane, and it's free.
2. **Audit the implementation-intention item against reality.** Whoever names a person and a date in the survey — check two weeks out whether the email was sent. That single follow-through rate is the only honest measure of whether "Access → Conversation → Connection → Opportunity" is a real arc or a tagline, and it converts Webb & Sheeran's d = .36 from a citation into your own number. It's also the metric that would justify the event to a sponsor or a venue in year two.
3. **Second-pass question worth a separate brief:** what does the mentoring literature (Kram, Ragins & Cotton, Allen et al.'s meta-analyses) say about what makes a *first contact* convert into a sustained mentoring relationship? That's the actual product of this event, it's a well-developed literature, and the design implications would reach the event format itself — not just the survey.

## Sources

Accessed 2026-09-02. Tiers: **primary** (original paper, filing, methods documentation, author-direct), **trade** (established journalism, secondary scholarship, credible practitioner review), **scraped** (aggregator / vendor / blog).

1. **Krosnick, J.A. & Presser, S. (2009/2010). "Question and Questionnaire Design," in *Handbook of Survey Research*, 2nd ed.** https://web.stanford.edu/dept/communication/faculty/krosnick/docs/2009/2009_handbook_krosnick.pdf — the backbone of Patterns 3, 4, 5, 6, 8; full text extracted. Tier: **primary**.
2. **Keiningham, T., Cooil, B., Andreassen, T.W. & Aksoy, L. (2007). "A Longitudinal Examination of Net Promoter and Firm Revenue Growth," *Journal of Marketing* 71(3).** https://www.deep-insight.com/wp-content/uploads/2018/12/Longitudinal-Examination-of-Net-Promoter-Journal-of-Marketing-Jul-2007.pdf — the NPS replication failure; 21 firms, 15,500+ NCSB interviews; full text extracted. Tier: **primary**.
3. **Nulty, D.D. (2008). "The adequacy of response rates to online and paper surveys: what can be done?" *Assessment & Evaluation in Higher Education* 33(3):301–314.** https://www.uaf.edu/uafgov/files/fsadmin-nulty5-19-10.pdf — Table 3 required-response-rates-by-population-size, the 33%/56% online-vs-paper gap, the 72%-rate-4-or-5 ceiling figure; full text extracted. Load-bearing for Patterns 1, 12, 14. Tier: **primary**.
4. **Sauermann, H. & Roach, M. (2013). "Increasing web survey response rates in innovation research," *Research Policy* 42(1):273–286.** https://michael-roach.com/wp-content/uploads/2022/01/sauermann-roach-respol-2013.pdf — n > 24,000, 25 randomized conditions; personalization/lottery/reminder/timing effect sizes; full text extracted. Load-bearing for Patterns 10, 11. Tier: **primary**.
5. **Webb, T.L. & Sheeran, P. (2006). "Does changing behavioral intentions engender behavior change? A meta-analysis of the experimental evidence," *Psychological Bulletin* 132(2).** https://pubmed.ncbi.nlm.nih.gov/16536643/ — 47 experimental tests; d = .66 intention → d = .36 behavior. Tier: **primary** (abstract).
6. **Gollwitzer, P.M. & Sheeran, P. (2006). "Implementation Intentions and Goal Achievement: A Meta-Analysis of Effects and Processes," *Advances in Experimental Social Psychology* 38.** https://www.sciencedirect.com/science/chapter/bookseries/abs/pii/S0065260106380021 — 94 tests, 8,000+ participants, d = .65. Tier: **primary** (abstract).
7. **Galesic, M. & Bosnjak, M. (2009). "Effects of Questionnaire Length on Participation and Indicators of Response Quality in a Web Survey," *POQ* 73(2):349–360.** https://academic.oup.com/poq/article-abstract/73/2/349/1939196 — stated-length manipulation (10/20/30 min) and serial-position quality decay. Tier: **primary** (abstract retrieved; full text paywalled).
8. **Revilla, M. & Ochoa, C. (2017). "Ideal and Maximum Length for a Web Survey," *International Journal of Market Research*.** https://journals.sagepub.com/doi/10.2501/IJMR-2017-039 — ideal median 10 min, max 20 min. Tier: **primary** (abstract).
9. **Revilla, M. & Höhne, J.K. (2020). "How long do respondents think online surveys should be?" *IJMR*.** https://jkhoehne.eu/wp-content/uploads/2022/02/revilla-hoehne-2020-online-survey-length-preprint.pdf — two German panels; ideal 10–15 min, max 20–28 min; stated vs observed within 2 min; full text extracted. Tier: **primary**.
10. **Liu, M. & Wronski, L. (2018). "Examining Completion Rates in Web Surveys via Over 25,000 Real-World Surveys," *Social Science Computer Review* 36(1):116–124.** https://journals.sagepub.com/doi/abs/10.1177/0894439317695581 — length/difficulty negative relation; progress bars reduce completion. Tier: **primary** (abstract). Note: SurveyMonkey-authored but peer-reviewed.
11. **SurveyMonkey, "Does Adding One More Question Impact Survey Completion Rate?"** https://www.surveymonkey.com/curiosity/survey_questions_and_completion_rates/ — source of the widely-copied 10-question/40-question completion figures. **Vendor content marketing — cited to identify provenance, not as evidence.** Tier: **scraped**.
12. **Survicate, "Is Survey Length Overrated? We Studied 21k Surveys"; Cint, "5 Critical Lessons from Your Survey Drop Rate"; Zoho Survey length guide.** **All vendor content marketing; no disclosed methodology. Flagged, not relied upon.** Tier: **scraped**.
13. **Survey Practice, "How Many Scale Points Should I Include for Attitudinal Questions?"** https://www.surveypractice.org/article/2950-how-many-scale-points-should-i-include-for-attitudinal-questions — summarizes Krosnick & Fabrigar 1997, Alwin 2007, Saris & Gallhofer 2007; source of the Pattern 4 disagreement. Tier: **trade** (peer-reviewed practitioner journal).
14. **Springer, *Quality & Quantity*, "A classification of response scale characteristics that affect data quality: a literature review."** https://link.springer.com/article/10.1007/s11135-017-0533-4 — midpoint counterarguments, acquiescence/extreme-responding tradeoff. Tier: **primary** (secondary scholarship).
15. **Sauro, J., "Has the Net Promoter Score Been Discredited in the Academic Literature?" MeasuringU.** https://measuringu.com/nps-discredited/ — reviews ~15 studies with correlations; the "qualified, not discredited" verdict; NPS-satisfaction r = .97; de Haan 2015 top-two-box comparison. Discloses competing interests on both sides. Tier: **trade**.
16. **Schwarz, N. & Strack, F. (1991). "Assimilation and Contrast Effects in Part-Whole Question Sequences," *POQ* 55(1):3–23**; Schwarz, Strack & Mai (1991). https://academic.oup.com/poq/article-abstract/55/1/3/1819909 — the r = .32 / r = .67 marital-life satisfaction order reversal. Tier: **primary** (abstract + Bless & Schwarz 2010 secondary summary).
17. **Pew Research Center, "Writing Survey Questions" (methods documentation).** https://www.pewresearch.org/writing-survey-questions/ — documented order effects (8pt, 10pt, 15pt swings), wording effects (25pt), open-vs-closed asymmetry (58%/35%, 43%/8%), acquiescence and social-desirability guidance. Tier: **primary**.
18. **Smyth, J.D., Dillman, D.A., Christian, L.M. & McBride, M. (2009). "Open-Ended Questions in Web Surveys," *POQ* 73(2):325–337.** https://academic.oup.com/poq/article-abstract/73/2/325/1938934 — motivating introductions increase length/themes/time; box size helps late responders. Tier: **primary** (abstract; **full text unreachable — paywalled, flagged for next pass**).
19. **i4a, "Post-Event: The 48-Hour Survey Window"; Clootrack; ActionXM; Explori, "What is a good post-event survey response rate?"** https://www.explori.com/blog/what-is-a-good-post-event-survey-response-rate — the 10–20% conference benchmark and the "48-hour window." Explori is an event-research firm citing "thousands of events" but **discloses no sample size, methodology, or confidence intervals**; the rest are pure vendor content. **All flagged; none used as a number.** Tier: **scraped**.
20. **Mercer, A., Caporaso, A., Cantor, D. & Townsend, R. (2015). "How Much Gets You How Much? Monetary Incentives and Response Rates in Household Surveys," *POQ* 79(1):105–129.** https://academic.oup.com/poq/article-abstract/79/1/105/2330052 — prepaid 2–3× promised. Tier: **primary** (abstract).
21. **Cook, C., Heath, F. & Thompson, R.L. (2000). "A Meta-Analysis of Response Rates in Web- or Internet-Based Surveys," *Educational and Psychological Measurement*.** https://journals.sagepub.com/doi/10.1177/00131640021970934 — number of contacts, personalization, pre-contacts rank 1–3 of 15. Tier: **primary** (abstract).
22. **Dillman, D.A., Smyth, J.D. & Christian, L.M., *Internet, Phone, Mail, and Mixed-Mode Surveys: The Tailored Design Method*; WSU SESRC method summary.** https://sesrc.wsu.edu/about/total-design-method/ — social-exchange framing (reward/cost/trust), multiple contacts. Tier: **primary** (author-institution documentation).
23. **Guder, F., Malliaris, M. et al., "Online Course Evaluations Response Rates," ERIC EJ1054451.** https://files.eric.ed.gov/fulltext/EJ1054451.pdf — Loyola Chicago; faculty in-class encouragement 32% → 47% for undergrads; full text extracted. Tier: **primary**.
24. **Couper, M.P. & Peterson, G.J. (2017). "Why Do Web Surveys Take Longer on Smartphones?" *Social Science Computer Review*.** https://journals.sagepub.com/doi/abs/10.1177/0894439316629932 — with Peterson (2012) on 2× breakoff and 25–50% longer completion for unintended mobile respondents. Tier: **primary** (abstract + secondary summaries).
25. **Wood, C., Conner, M. et al. (2016), *Personality and Social Psychology Review* (116 tests, d = 0.24); Spangenberg et al. (2016), d = 0.28.** https://www.tandfonline.com/doi/full/10.1080/10463283.2016.1245940 — the question-behaviour effect. Tier: **primary** (abstracts).
26. **Marin, A. & Hampton, K.N. (2007), "Simplifying the Personal Network Name Generator," *Field Methods*; Eddens & Fagan (2014), "Check the phone book: ICT recall aids for personal network surveys," *Social Networks*.** https://journals.sagepub.com/doi/10.1177/1525822X06298588 — systematic under-reporting of alters; recall aids raise counts. Tier: **primary** (abstracts).
27. **Peterson, R.A. & Wilson, W.R., "Measuring customer satisfaction: Fact and artifact," *JAMS*.** https://link.springer.com/article/10.1007/BF02723476 — satisfaction distributions invariably negatively skewed with positivity bias. Tier: **primary** (abstract).
28. **Gasquet, I. et al., "Improvement of psychometric properties of a scale measuring inpatient satisfaction with care," *Health and Quality of Life Outcomes*.** https://pmc.ncbi.nlm.nih.gov/articles/PMC2225402/ — ceiling 25%→4% and 61%→8% after response-format revision, plus improved response rate. Tier: **primary** (abstract; **full text redirect not followed — flagged for next pass**).
29. **Agha, Z. et al. (2015), "Choice of rating scale labels: implication for minimizing patient satisfaction response ceiling effect in telemedicine surveys," *Telemedicine and e-Health*.** https://pubmed.ncbi.nlm.nih.gov/25379838/ — loading labels toward the positive end increases high-end discrimination. Tier: **primary** (abstract).
30. **Tourangeau, R. & Yan, T. (2007). "Sensitive questions in surveys," *Psychological Bulletin* 133(5):859–883.** https://pubmed.ncbi.nlm.nih.gov/17723033/ — misreporting is situational and design-dependent; self-administration reduces it. Tier: **primary** (abstract).

### Triangulation notes

- **Survey length (10–20 min band):** triangulated across [7][8][9][10] — four independent peer-reviewed sources, two experimental (stated-length manipulation, 25k observational), two stated-preference across three panels in two countries. They converge on 10–15 min ideal / 20 min practical max. They do **not** converge on any question-count threshold, and the question-count numbers in circulation [11][12] have no academic counterpart. Converging.
- **Optimal scale points:** **genuine disagreement**, not noise. Krosnick & Presser [1] and Krosnick & Fabrigar [13] say 5–7 from experiments that hold everything else constant; Alwin (2007) [13] says no linear relationship with 4–5 unipolar best, from meta-analysis of 300+ repeated questions; Saris & Gallhofer say up to 11. Krosnick rejects the meta-analytic method as confounded [1]. I weight the experimental tradition, but the disagreement is unresolved and the reader should hold both. **Full verbal labeling, by contrast, is uncontested across all three camps** — that is where the confidence sits.
- **Online-vs-in-room response gap:** triangulated across [3] (eight institutional comparisons, 33% vs 56%), [3]'s citation of Dommeyer et al. 2004 (43% vs 75%, 16-case experiment), and [23] (independent Loyola study, +15pp from verbal encouragement alone). All three converge on a 20–30pp gap. **The mechanism is contested**: Nulty argues it's face-to-face administration rather than paper, citing Watt et al. (2002) where mailed paper performed as badly as online. His interpretation is the one that transfers to a QR code, and it is his own explicit hypothesis rather than a tested finding — labeled as such in Pattern 12.
- **NPS predictive validity:** [2] (failed replication, *Journal of Marketing*) and [15] (review finding it "qualified not discredited," r up to .97 with satisfaction) **disagree on the verdict but agree on the fact that matters**: NPS is not superior to satisfaction, and the two measures are near-collinear. I take the convergent fact, not either verdict. Sauro's disclosure that Keiningham advocates a competing metric is a fair caution, and it cuts both ways — Reichheld's original evidence is Bain/Satmetrix proprietary and was never released for independent replication, which is precisely what [2] had to work around by reconstructing scatterplots from published images.
- **Intention → behavior:** triangulated across [5] (47 tests, d = .36), [6] (94 tests, d = .65 for implementation intentions), [25] (116 + tests, d = .24 for mere measurement). Three separate meta-analytic teams, non-overlapping study pools, mutually consistent structure: stating an intention helps a little, specifying when and who helps a lot. Strongly converging — this is the best-evidenced cluster in the brief and it is the one that speaks to what this event is actually for.
