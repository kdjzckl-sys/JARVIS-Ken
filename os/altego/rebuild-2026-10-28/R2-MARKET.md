# R2: Birth-first onboarding in the market, plus quiz drop-off benchmarks

Seat R2 (bugatti), 2026-10-28, public sources only. No code was touched. Strength labels: **STRONG** means peer-reviewed or a meta-analysis, or a first-party dataset with n in the thousands. **MODERATE** means first-party practice that several apps converge on, or one large first-party dataset. **WEAK** means one app, expert advice, or vendor data. **UNVERIFIED** means a single secondary source or something I could not read myself.

Internal anchor (R1-FUNNEL.md, prod events): in era A, 15 starters saw the birth step and 11 reached prompt 1, a net loss of 4/15 (27%). Median dwell on the birth screen was **113 s** (max 360 s), roughly the time all 8 written prompts take together. Prompt 1 then lost 5/11, and nobody who got past prompt 2 quit. These people had already signed in through Google before reaching birth. n is tiny, so read every comparison below as direction, not magnitude.

---

## Answer first: 8 design rules the evidence supports

| # | Rule | Evidence | Strength |
|---|---|---|---|
| 1 | **One birth field per screen, date first, and date is the only required field.** Time and place each get their own screen, and each has an exit. | Three of the four birth-first apps with readable screen chapters split date / time / place into three screens: Co-Star (date 00:04, time 00:11, place 00:17), CHANI (01:04 / 01:17 / 01:28), Nebula (00:33 / 00:44 / 00:57) [S1, S2, S3]. The Pattern puts date and time on one form, with place on its own picker [S4]. Baymard: marking required vs optional fields explicitly prevents validation errors and abandonment, yet only 14% of sites mark both [S20]. The ideal checkout is 7-8 fields vs a US average of 14.88, so most forms can cut 20-60% [S19]. Alt. Ego's era A put all three fields on one screen with a 113 s median dwell (R1). | MODERATE (convergent practice plus form research; no birth-data RCT exists) |
| 2 | **Date input: typed numeric day / month / year on web, the native wheel inside the app, never a calendar grid.** Use `inputmode="numeric"`, `autocomplete="bday-day/bday-month/bday-year"`, accept month names, and don't auto-advance focus. | GOV.UK Design System: use the 3-field date input for dates people already know. Set the bday autocomplete tokens (needed for WCAG 2.2 SC 1.3.5) and accept month names; when the teacher-training service did that, errors "dropped dramatically." Never auto-tab [S16]. CMS Design System: don't use a date picker for distant-past or memorable dates like DOB [S17]. Co-Star's native app uses a wheel [S1]. | MODERATE (government design systems with research behind them; web context) |
| 3 | **Birth time: put an "I don't know" button on the time screen as visibly as Continue. Optionally offer a rough window (morning / afternoon / evening / night). Compute without it rather than invent a time, and label what's missing.** | Nebula has an "I Don't Know" button on the time screen [S3]. Co-Star's time screen has Continue + **Skip** [S1]. The Pattern has "Skip for now", which a 2023 critique found "noticeably hard to discern as a button" [S6]. CHANI tells users to enter 12 PM and ignore rising sign and houses, or to check the earliest and latest possible times, noting that "a 1-2 hour window... is a great start" [S5]. astro.com's "unknown" option assumes 12:00 [S18]. The window-bucket idea itself has **no tested UX data** behind it. | MODERATE that an exit must exist (4 of 5 readable time screens have one in the flow; CHANI's answer is a help article that says to type 12 PM); WEAK on time bands |
| 4 | **Place: a city type-ahead (not an address form) with a skip, and the lookup must fail visibly, not silently.** | Co-Star: "Location field with search suggestions" [S1]. The Pattern: "Birth Location Picker" [S4]. Baymard: 9% of manually typed addresses had typos, and 55% of sites lack a fully automatic lookup [S21]. R1 notes a failed geo lookup is invisible today (`intake_birth_submit` never fires). | MODERATE (address data is a proxy for city entry) |
| 5 | **Pay off before any test item and before any sign-in: the chart / Origin preview appears the moment birth is submitted.** Show the build briefly ("building your chart", under ~15 s). | Co-Star: 4 input screens, then a "Building Your Chart" animation showing placements (00:26-00:41), and only **then** phone/Apple sign-up [S1]. Truity: brief free report first, account optional after [S10]. 18% of US shoppers abandon because "the site wanted me to create an account" (Baymard) [S19]. Labor illusion: showing work being done raises perceived value even when it adds wait (Buell & Norton 2011, 5 experiments) [S22]. **Counter-evidence:** CHANI, The Pattern, Dimensional and Align all put sign-up **before** birth data or the test [S2, S4, S8, S11]. The market splits; Alt. Ego's own guest run is the tiebreaker. | MODERATE |
| 6 | **Frame the test as already started, and give an interim reveal partway.** Count birth + chart as done steps ("2 of 4") and reveal something after the first block. | Endowed progress: an 8-step task re-framed as 10 steps with 2 pre-done raised persistence (Nunes & Drèze 2006, JCR). The 34% vs 19% completion figure is secondary [S23]. Dimensional reveals the Cognition archetype after its first quiz block (~1.5 min of video) and puts the values quiz later in the app [S8]. | MODERATE on the mechanism (peer-reviewed); WEAK on transfer to apps (one app) |
| 7 | **Open the test with taps, not typing. Move written prompts later, ask for a phrase rather than sentences, and make each one skippable.** | Pew ATP, 92 open-ends from 40+ surveys (2018-21): closed-ended items run 1-2% nonresponse vs ~18% average for open-ended (range 3% to just over 50%). The median is 13% for one-word/phrase questions vs 18% for multi-sentence ones, and the one-word advantage holds on mobile. Nonresponse is consistently higher on mobile [S12]. Adding open-ended probes raised breakoff in a randomized experiment (Hadler, SMR 2025) [S13]. Smartphone respondents write fewer characters (Revilla & Ochoa 2016) [S14]. About 80% of web-survey breakoffs fall on the first few pages (Vehovar & Cehovin 2014, cited by UCLA CHIS 2023) [S15]. Alt. Ego: prompt 1 lost 5 of 11 (R1). | STRONG |
| 8 | **Progress: no linear "x of N" bar in the opening stretch. If one is shown, it must move fast early (fast-to-slow) or use milestones. State no duration that hasn't been timed.** | Conrad et al. 2010, n=3,179: breakoff was 21.8% with slow-to-fast, 14.4% constant, 12.7% no indicator and 11.3% fast-to-slow (χ²(3)=31.57, p<.001) [S24]. Villar, Callegaro & Yang 2013 meta-analysis of 32 experiments: constant bars don't significantly reduce drop-off and raise it when small incentives are promised; fast-to-slow reduces it and slow-to-fast increases it [S25]. Galesic & Bosnjak 2009: the longer the announced length, the fewer people start and complete [S26]. Early stop makes N variable anyway, so a fixed count would be false. | STRONG |

**What the evidence does NOT support.** It doesn't support claiming a birth step can be free. Every birth-first app spends at least 2 input screens (The Pattern) and usually 3 (Co-Star, CHANI, Nebula) before the chart. Co-Star's video moves from date to chart animation in 22 s at tester speed, while Alt. Ego's median was 113 s on one combined screen. The gap is UNMEASURED for real users, but it is the clearest lever. It also doesn't support a long pre-payoff quiz. Nebula runs 29 onboarding steps with sign-up at step 26 and the paywall at 28 [S3]. That is a paid-acquisition subscription funnel, not a friends-beta identity test.

---

## Per-app teardown

Store data: iTunes Search API, US, read 2026-10-28. Flow data: ScreensDesign chapter timestamps (third-party flow library; capture date not stated on any page, so the current build may differ) unless noted otherwise.

| App (v, US ratings) | Screen order (onboarding) | Birth fields | "Don't know my time" | Screens to first payoff | Sign-up vs payoff | Test length / format | Progress display | Src / strength |
|---|---|---|---|---|---|---|---|---|
| **Co-Star** (v5.43, 2026-08-01; 205,794 @ 4.79) | Welcome (horoscope card, Get Started) → date (wheel) → time (picker, privacy note, Continue + Skip) → place (search suggestions) → "Building your chart" animation (placements, traits) → sign-up (phone, social, Apple) → loading → notif warm-up → notif OS prompt → add friends → contacts prompt → daily horoscope | Date, time, place; time skippable; place skip not shown | **Skip** button | **4** input screens, then the chart animation as screen 5 | **After** the chart animation, before the feed. Phone or Facebook was required in older reviews [S7] | No test | None captured | S1, S7 · MODERATE (undated capture) |
| **The Pattern** (v5.42.3, 2026-10-03; 15,753 @ 4.04) | Welcome → sign-up options → email → email verification → personal details (birth date + time) → birth location picker → review details → notif prompt → paywall | Date, time, place | "Skip for now" after the time prompt (2023 critique) | 6+, no free payoff identified before the paywall | **Before** | No test | n/a | S4, S6 · MODERATE |
| **CHANI** (v2.10.1, 2026-10-20; 60,011 @ 4.92) | Notif prompt → feature carousel → account creation → email verification → DOB → time (hour/min, AM/PM, help button) → location → **chart summary reveal** → free content preview → tutorial | Date, time, place | No button captured. Help article: enter **12 PM**, or check earliest vs latest time; "1-2 hour window" | 7 (excluding notif prompt) | **Before** | No test | n/a | S2, S5 · MODERATE |
| **Nebula** (v6.64.1, 2026-10-28; 170,897 @ 4.57) | ATT → welcome/login → goals quiz → confirmation → main-reason quiz → reinforcement → value prop → **DOB → time → place** → value prop → testimonial → gender → name → value prop → testimonial → relationship quiz → interests quiz → value prop → testimonial → premium features → notif warm-up → notif prompt → source survey → before/after → **account creation (step 26)** → profile animation → subscription paywall → one-time $19.99 reading upsell → main app | Date, time, place | **"I Don't Know"** button on the time screen | 29 steps; payoff only after the paywall | After birth, but before payoff | ~5 tap quizzes, no free text | Not stated | S3 · MODERATE |
| **Sanctuary** (v7.26.0, 2026-10-12; 44,137 @ 4.80) | Not captured by any flow library I could reach. Store copy: "interactive birth chart and live, on-demand readings". Now positioned as psychic readings | Birthday, time, place (Wikipedia, secondary) | UNVERIFIED | UNVERIFIED | UNVERIFIED | No test | n/a | S27 · UNVERIFIED |
| **Hint** (not found in US App Store search on 2026-10-28) | No flow source found. Refinery29 (2022): adding a friend needs birth time and place; 7-day trial; tabs Horoscope / Compatibility / You / Guidance | Time + place for friends | UNVERIFIED | UNVERIFIED | UNVERIFIED | No test | n/a | S28 · UNVERIFIED (may be delisted in US) |
| **16Personalities** (web) | Test loads directly at /free-personality-test | None | n/a | Payoff after **60** statements (counted in page source, 2026-10-28) | No account before results (third-party claim; the first-party page didn't state it) | 60 statements; "discover your personality type in **10 minutes**" (first-party meta). Scale points UNVERIFIED (one secondary source says 5-point) | Not readable from the HTML | S9 · MODERATE / UNVERIFIED on sign-up |
| **Dimensional** (v1.4.290, 2026-08-05; 8,689 @ 4.91) | Notif prompt → value props → **account creation (email magic link, then username)** → referral code → Cognition quiz (5-point bipolar sliders) → "Computing results" → **Cognition archetype reveal** → AI counselor → main app → Values quiz later | None | n/a | Reveal after the first dimension block (~1.5 min of quiz on video) | **Before** the test (passwordless) | Chunked by dimension; a teardown counts 41+ onboarding steps (UNVERIFIED); taps/sliders, no free text | Top progress bar / dimension indicator | S8 · MODERATE |
| **Truity TypeFinder** (web) | Test page → 130 questions → brief free report → optional account (email) | None | n/a | After 130 questions | **After** (optional). "If you do not log in... your progress will not be saved" | **130 questions, "about 10-15 minutes"**; 411,424 tests in the last 30 days (first-party counter, 2026-10-28) | Not read | S10 · STRONG (first-party page) |
| **Align (Human Design)** (added) | Value prop → auth gateway → **sign-up & data collection (birth date, time, location)** → "Building your plan" → biometric prompt → notif prompt → explore personal design | Date, time, place | Not shown | ~6 | **Before** | No test | n/a | S11 · MODERATE |
| **astro.com** (added, web reference) | Chart form | Date, time, place | "unknown" time = noon assumed, or enter your own hypothetical time | n/a | n/a | n/a | n/a | S18 · STRONG (first-party FAQ) |

**Patterns across the table.**
1. Of the 4 birth-first apps with readable chapters, 3 split date / time / place into three screens (Co-Star, CHANI, Nebula). The Pattern combines date + time, and Align's single chapter can't be split.
2. Of 5 readable time-entry points, 4 offer an in-flow exit: Co-Star Skip, Nebula I Don't Know, The Pattern Skip for now, astro.com "unknown". CHANI shows none in the capture and handles it in a help article ("select 12 PM").
3. The sign-up position splits. Payoff before sign-up: Co-Star and Truity, plus 16Personalities on a third-party claim. Sign-up before: CHANI, The Pattern, Dimensional, Align. Nebula puts sign-up after birth but before payoff.
4. Not one of the personality tests in this set opens with free text. Each runs on taps or sliders: Dimensional, 16Personalities, Truity and Nebula's quizzes.
5. Only Dimensional chunks the test with an early reveal.
6. ScreensDesign's natal-chart category averages **7.19 onboarding steps**, and its most common paywall is a "Free Trial - Soft Paywall" (vendor aggregate, no methodology) [S29].

---

## Benchmarks: quiz and onboarding drop-off

| Topic | Number | Source | Strength |
|---|---|---|---|
| Free text vs tap: item nonresponse | Closed-ended 1-2%; open-ended ~18% average (range 3% to >50%) over 92 questions | Pew Research Center, Asare-Marfo, 2021-10-14 [S12] | STRONG (first-party, large panel) |
| Free text: expected answer length | Median nonresponse 13% for one-word / phrase questions vs 18% for multiple sentences. Medium-burden questions run 2x the low-burden rate, high-burden 3x. About 60% of ATP respondents are on mobile, where nonresponse is higher | Pew [S12] | STRONG |
| Adding open-ended probes | Higher breakoff, plus more backtracking and answer changes (randomized) | Hadler, *Sociological Methods & Research* 54(1), 2025 [S13] | STRONG (direction); magnitude not read |
| Cost per open comment | 0.1 breakoffs and ~3.7 item missings per meaningful comment, N=22,306 | Lübker 2021, *mda* (secondary summary; primary blocked) [S13] | UNVERIFIED |
| Smartphone free text | Fewer characters and more abbreviations on smartphones; no device difference in non-answers | Revilla & Ochoa 2016, *Quality & Quantity* [S14] | STRONG (abstract-level) |
| Where breakoff happens | ~80% of web-survey breakoffs fall on the first few pages | Vehovar & Cehovin 2014 workshop meta-study, cited in UCLA CHIS working paper 2023-09 [S15] | MODERATE (secondary citation of a non-journal paper) |
| Same, single large survey | Over 40% of CHIS 2022 breakoffs came in section 1 of 18. Removing transition statements ("The following questions are about...") cut breakoff 61-82% on the worst items | UCLA CHIS 2023 [S15] | STRONG (first-party experiment) |
| Progress bar speed | Breakoff: slow-to-fast 21.8%, constant 14.4%, none 12.7%, fast-to-slow 11.3% (n=3,179) | Conrad, Couper, Tourangeau & Peytchev 2010, *Interacting with Computers* 22(5) [S24] | STRONG (read in full text) |
| Progress bars, meta | 32 experiments: constant bars don't significantly reduce drop-off; fast-to-slow reduces it, slow-to-fast increases it | Villar, Callegaro & Yang 2013, *SSCR* 31(6) [S25] | STRONG |
| Announced length | Longer stated length → fewer start and finish; later questions get faster, shorter, more uniform answers | Galesic & Bosnjak 2009, *POQ* 73(2) [S26]. The 75/65/62% start rates for 10/20/30 min are secondary | STRONG (direction) / UNVERIFIED (figures) |
| Forced account creation | 18% of US shoppers abandoned because the site "wanted me to create an account"; 17% because checkout was too long | Baymard, updated 2025-09-22 [S19] | MODERATE (e-commerce proxy) |
| Field count | Average US checkout has 14.88 fields vs an ideal of 7-8 | Baymard [S19] | MODERATE |
| Required/optional marking | Only 14% of sites mark both | Baymard (2021 benchmark) [S20] | MODERATE |
| Manual address entry | 9% typo rate; 55% of sites lack an automatic lookup | Baymard 2023 [S21] | MODERATE |
| Labor illusion | Visible work raises perceived value even with a longer wait (5 experiments) | Buell & Norton 2011, *Management Science* 57(9) [S22] | STRONG (abstract-level) |
| Endowed progress | 2-of-10 pre-done beats 0-of-8 on persistence. The 34% vs 19% completion is secondary | Nunes & Drèze 2006, *JCR* 32(4) [S23] | STRONG mechanism / UNVERIFIED figures |
| Onboarding quiz length in market | 119 quiz apps: mean 3.9 captured question screens, p90 10, max 65; recommends 4-10 | Lazyweb, 2026-07 [S30] | WEAK (vendor; capture-based, no drop-off data) |
| Natal-chart onboarding length | Category average 7.19 steps | ScreensDesign [S29] | WEAK (vendor; no methodology) |
| Who the user is | 28% of US adults consult astrology at least yearly (37% of women, 46% of women 18-49). 20% do these practices mostly "just for fun" vs 10% for insight (17% of under-30s for insight). Survey Oct 21-27 2024, n=9,593 | Pew 2025-05-21 [S31] | STRONG |
| Share who know their birth time | **No survey found.** UNMEASURED | — | — |
| Duolingo sign-up after first lesson | Described in product breakdowns; **no metric found** in any filing | [S32] | UNVERIFIED |

**What the Pew "just for fun" figure means for the birth step (inference).** Most astrology users are casual. A required birth time asks a casual user to find a birth certificate, so the exit on the time screen is the main path, not an edge case.

---

## Sources (accessed 2026-10-28)

- S1 ScreensDesign, Co-Star walkthrough: https://screensdesign.com/apps/costar-personalized-astrology/ (scraped)
- S2 ScreensDesign, CHANI: https://screensdesign.com/apps/chani-your-astrology-guide/ (scraped)
- S3 ScreensDesign, Nebula: https://screensdesign.com/apps/nebula-horoscope-astrology/ (scraped)
- S4 ScreensDesign, The Pattern: https://screensdesign.com/apps/the-pattern/ (scraped)
- S5 CHANI, "What if I don't know my birth time?": https://chani.com/astro-education/how-can-i-work-with-my-astrology-chart-if-i-dont-know-my-birth-time (primary, undated)
- S6 Pratt IxD critique of The Pattern, 2023-02-08: https://ixd.prattsi.org/?p=34267 (trade/academic)
- S7 Co-Star user reviews (phone or Facebook required): https://justuseapp.com/en/app/1264782561/co-star-personalized-astrology/reviews (scraped, older)
- S8 ScreensDesign, Dimensional: https://screensdesign.com/apps/dimensional-personality-test/ (scraped)
- S9 16Personalities test page, raw HTML (60 `mq_` items; meta "10 minutes"): https://www.16personalities.com/free-personality-test (primary)
- S10 Truity TypeFinder page text: https://www.truity.com/test/type-finder-personality-test-new (primary)
- S11 ScreensDesign, Align: https://screensdesign.com/apps/align-the-human-design-app/ (scraped)
- S12 Pew Research Center Decoded, 2021-10-14: https://www.pewresearch.org/decoded/2021/10/14/why-do-some-open-ended-survey-questions-result-in-higher-item-nonresponse-rates-than-others/ (primary)
- S13 Hadler 2025, SMR 54(1):106-139: https://ideas.repec.org/a/sae/somere/v54y2025i1p106-139.html (peer-reviewed, abstract)
- S14 Revilla & Ochoa 2016, Quality & Quantity 50(6): https://ideas.repec.org/a/spr/qualqt/v50y2016i6d10.1007_s11135-015-0273-2.html (peer-reviewed, abstract)
- S15 UCLA CHIS transition-statement working paper, 2023-09: https://healthpolicy.ucla.edu/sites/default/files/2023-09/transition-statement-experiment-working-paper_09222023.pdf (primary, read in full)
- S16 GOV.UK Design System, Date input: https://design-system.service.gov.uk/components/date-input/ (primary)
- S17 CMS Design System, Date picker: https://design.cms.gov/components/date-field/date-picker (primary)
- S18 astro.com FAQ, birth time: https://www.astro.com/cgi/xa.cgi/faq/fq_de_time_e.htm (primary, via search snippet)
- S19 Baymard, cart abandonment, updated 2025-09-22: https://baymard.com/lists/cart-abandonment-rate (trade research)
- S20 Baymard, required and optional fields: https://baymard.com/blog/required-optional-form-fields (trade research)
- S21 Baymard, automatic address lookup, 2023-03-24: https://baymard.com/blog/automatic-address-lookup (trade research, via search snippet)
- S22 Buell & Norton 2011, Management Science 57(9): https://econbiz.de/Record/the-labor-illusion-how-operational-transparency-increases-perceived-value-buell-ryan/10009312560 (peer-reviewed, abstract)
- S23 Nunes & Drèze 2006, JCR 32(4): https://econpapers.repec.org/RePEc:oup:jconrs:v:32:y:2006:i:4:p:504-512 (peer-reviewed, abstract)
- S24 Conrad et al. 2010, Interacting with Computers 22(5), PMC2910434: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2910434/ (peer-reviewed, read in full)
- S25 Villar, Callegaro & Yang 2013, SSCR 31(6): https://research.google/pubs/where-am-i-a-meta-analysis-of-experiments-on-the-effects-of-progress-indicators-for-web-surveys/ (peer-reviewed, abstract)
- S26 Galesic & Bosnjak 2009, POQ 73(2): https://bibbase.org/network/publication/galesic-bosnjak-effectsofquestionnairelengthonparticipationandindicatorsofresponsequalityinawebsurvey-2009 (peer-reviewed, abstract)
- S27 Sanctuary App Store description, iTunes lookup id 1417411962 (primary); https://en.wikipedia.org/wiki/Sanctuary_(app) (secondary)
- S28 Refinery29 Hint review, updated 2022-05-17: https://www.refinery29.com/en-us/hint-astrology-app-review (trade)
- S29 ScreensDesign natal-chart category: https://screensdesign.com/categories/natal-chart-apps/ (vendor)
- S30 Lazyweb quiz-length study, 2026-07: https://www.lazyweb.com/research/how-many-quiz-questions-onboarding.md (vendor)
- S31 Pew Research Center, 2025-05-21: https://www.pewresearch.org/religion/2025/05/21/3-in-10-americans-consult-astrology-tarot-cards-or-fortune-tellers/ (primary)
- S32 Medium product breakdown of Duolingo: https://medium.com/product-breakdown/product-breakdown-3-learnings-from-the-duolingo-app-7cb4a2e15cb3 (trade, no metric)

## Where this could be wrong
- Every ScreensDesign flow is **undated**. The order of Co-Star's sign-up and chart could have changed by v5.43, and that order underpins rule 5. Re-verify on a device before anyone cites it publicly.
- No one publishes per-screen drop-off for an astrology app. Every "drop-off" number here comes from surveys or e-commerce and is applied to Alt. Ego by analogy.
- I couldn't reach Hint or Sanctuary flows. Hint may no longer be in the US store.
- The time-window bucket (rule 3b) rests on CHANI's advice and has no tested evidence. Ship it as optional, and measure `birth_submit {has_time: exact|approx|unknown}`.
