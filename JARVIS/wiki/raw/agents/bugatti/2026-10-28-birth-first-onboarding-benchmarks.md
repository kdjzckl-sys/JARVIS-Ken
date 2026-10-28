---
agent: bugatti
query: How do birth-data and personality apps order onboarding (birth fields, unknown time, sign-up, payoff, test format), and what do published drop-off benchmarks say for a birth-first flow plus a short test?
date: 2026-10-28
mode: default
scope: adjacent/direct onboarding teardown (Co-Star, The Pattern, CHANI, Sanctuary, Nebula, Hint, 16Personalities, Dimensional, Truity, Align, astro.com) plus survey-methodology and form-UX benchmarks; PRISM rebuild seat R2
top_finding: Co-Star (v5.43, 205,794 US ratings) runs date, time (with Skip), place, then a "Building your chart" animation, all before phone sign-up. Pew finds open-ended nonresponse averages ~18% against 1-2% for closed items, and Conrad 2010 finds slow-to-fast progress bars lose 21.8% against 11.3% for fast-to-slow.
---

VERIFY: (1) Co-Star's current order (chart animation before phone sign-up). It rests on one undated ScreensDesign capture, and v5.43 shipped 2026-08-01. (2) 16Personalities shows results with no account (third-party claim only). (3) "~80% of web-survey breakoffs on the first few pages" is a secondary citation of a 2014 workshop paper.

# Birth-first onboarding and quiz drop-off benchmarks

## Restate
PRISM's rebuild contract (`os/altego/rebuild-2026-10-28/CONTRACT.md`) moves birth data back in front of the test. Seat R2 asked two things: how ten birth-data and personality apps order their onboarding, and what published research says about per-question attrition, free text against taps, progress bars, value before effort, required fields and birth-date entry. Default mode. The Findings section reports what the sources say and nothing about Alt. Ego. Every Alt. Ego reading sits under Implications, keyed to finding IDs (T1, P1...). The long-form deliverable, with the per-app table, is `os/altego/rebuild-2026-10-28/R2-MARKET.md`.

## Findings (sorted by bucket)

### Competitive threats
**T1. Co-Star shows a chart after 4 input screens and asks for an account after that.** Order per the ScreensDesign capture: welcome → date (wheel picker) → time (Continue + Skip) → place (type-ahead) → "Building your chart" animation listing placements → phone / social / Apple sign-up → notifications → friends → daily horoscope. Date entry to the animation runs 22 s of video at tester speed. US App Store: v5.43 (2026-08-01), 205,794 ratings, 4.79 average. [S1, S7, iTunes]

**T2. Nebula, the category's revenue leader, runs a 29-step funnel with the paywall before the payoff.** Birth data lands at steps 8-10 (time screen has an "I Don't Know" button). Sign-up is step 26. A subscription paywall follows, then a $19.99 reading upsell, then the app. US App Store: v6.64.1, 170,897 ratings, 4.57 average. Every question in the funnel is a tap. [S3, S29]

### Fundraising data points
None. No round, term or investor move surfaced that bears on onboarding order.

### Product / positioning insights
**P1. Three of the four birth-first flows that could be read put date, time and place on separate screens.** Co-Star, CHANI and Nebula use one field per screen. The Pattern puts date and time on one form and place on the next. ScreensDesign's natal-chart category averages 7.19 onboarding steps. [S1-S4, S27]

**P2. Four of five readable birth-time entry points offer an in-flow way out.** Co-Star: "Skip". Nebula: "I Don't Know". The Pattern: "Skip for now", which a 2023 Pratt IxD critique calls hard to see. astro.com: an "unknown" option that computes for noon. CHANI has no in-flow button; its help article says to enter 12 PM, or compare the earliest and latest plausible time, because "a 1-2 hour window... is a great start." [S1, S3, S5, S6, S18]

**P3. Sign-up position splits the market 3 to 4.** Payoff before sign-up: Co-Star, Truity (free brief report first, email optional) and 16Personalities (third-party claim). Sign-up before birth or test: CHANI, The Pattern, Dimensional (passwordless magic link) and Align. In e-commerce, Baymard measures 18% of US shoppers abandoning a purchase over forced account creation. [S1, S9, S10, S2, S4, S8, S11, S19]

**P4. None of the four personality tests opens with free text.** 16Personalities: 60 statements, "10 minutes" claimed. Truity TypeFinder: 130 questions, 10-15 minutes, 411,424 tests in the past 30 days per its own page. Dimensional: 5-point bipolar sliders. Nebula: taps only. Pew's American Trends Panel (92 open-ended items, 2018-21) averages ~18% open-ended nonresponse, with a 3% to over-50% range, against 1-2% for closed items. Phrase-length asks run a 13% median against 18% for sentence-length. Nonresponse runs higher on mobile. Hadler (Sociological Methods & Research, 2025) found that adding open probes raised breakoff. [S9, S10, S8, S12, S13, S14]

**P5. Survey breakoff concentrates at the start.** In UCLA's California Health Interview Survey 2022 web mode, over 40% of breakoffs happened in section 1 of 18. The same paper cites Vehovar & Čehovin (2014) for ~80% on the first few pages. Removing transition statements cut breakoff 61-82% on the worst items. [S15]

**P6. Progress bars change breakoff in both directions.** Conrad et al. 2010 (n=3,179): breakoff 21.8% with a slow-to-fast bar, 14.4% constant, 12.7% no bar, 11.3% fast-to-slow. Villar, Callegaro & Yang 2013 (meta-analysis, 32 experiments): constant bars show no benefit, fast-to-slow reduces breakoff. Galesic & Bosnjak 2009: a longer announced survey length lowers both starts and completions. [S24, S25, S26]

**P7. Dimensional reveals a partial result mid-test; two lab findings explain why that holds people.** Dimensional shows the Cognition archetype after the first block, about 1.5 minutes into the quiz on video. Nunes & Drèze 2006 (endowed progress): a loyalty card with 2 of 10 stamps pre-filled outperformed a 0-of-8 card on completion, the same 8 required. Buell & Norton 2011 (labor illusion): visible work raises the perceived value of the output. [S8, S22, S23]

**P8. Published birth-date and place-entry guidance comes from web forms, not apps.** GOV.UK: a 3-field typed date with `bday-day/month/year` autocomplete that accepts month names; errors "dropped dramatically," and focus must never auto-advance between fields. CMS design system: no calendar picker for date of birth. Baymard: 9% of manually typed addresses contain a typo, and 55% of sites lack automatic address lookup. [S16, S17, S21]

## Structured data

```json
{
  "rounds": [],
  "investor_moves": [],
  "ranks": [],
  "onboarding_teardowns": [
    {"app": "Co-Star", "version": "5.43", "release": "2026-08-01", "us_ratings": 205794, "rating": 4.79, "birth_fields": ["date", "time", "place"], "unknown_time": "Skip button", "input_screens_to_payoff": 4, "date_to_payoff_seconds_video": 22, "signup": "after_payoff", "test": null, "source": "ScreensDesign (undated)"},
    {"app": "The Pattern", "version": "5.42.3", "us_ratings": 15753, "rating": 4.04, "birth_fields": ["date+time (one form)", "place"], "unknown_time": "Skip for now (2023)", "signup": "before_birth", "test": null},
    {"app": "CHANI", "version": "2.10.1", "us_ratings": 60011, "rating": 4.92, "birth_fields": ["date", "time", "place"], "unknown_time": "help article: enter 12 PM / earliest-latest check", "screens_to_payoff": 7, "signup": "before_birth"},
    {"app": "Nebula", "version": "6.64.1", "us_ratings": 170897, "rating": 4.57, "birth_fields": ["date", "time", "place"], "birth_steps": "8-10", "unknown_time": "I Don't Know button", "onboarding_steps": 29, "signup_step": 26, "signup": "after_birth_before_payoff", "paywall": "before_payoff", "upsell_usd": 19.99},
    {"app": "Sanctuary", "version": "7.26.0", "us_ratings": 44137, "rating": 4.80, "flow": "UNVERIFIED"},
    {"app": "Hint", "flow": "UNVERIFIED", "note": "not found in US App Store search 2026-10-28"},
    {"app": "16Personalities", "items": 60, "claimed_minutes": 10, "signup": "after_results (UNVERIFIED, third-party)"},
    {"app": "Dimensional", "version": "1.4.290", "us_ratings": 8689, "rating": 4.91, "signup": "before_test (magic link)", "format": "5-point bipolar sliders", "interim_reveal": "Cognition archetype after block 1 (~1.5 min)"},
    {"app": "Truity TypeFinder", "items": 130, "claimed_minutes": "10-15", "signup": "optional_after_results", "tests_last_30d": 411424},
    {"app": "Align (Human Design)", "birth_fields": ["date", "time", "place"], "signup": "before_birth"},
    {"app": "astro.com", "unknown_time": "unknown option, computes noon"}
  ],
  "benchmarks": [
    {"metric": "item nonresponse closed vs open", "value": "1-2% vs ~18% (3% to 50%+)", "source": "Pew 2021-10-14", "n_items": 92},
    {"metric": "open-ended nonresponse phrase vs sentence ask", "value": "13% vs 18% median", "source": "Pew 2021-10-14"},
    {"metric": "breakoff by progress bar", "value": {"slow_to_fast": 21.8, "constant": 14.4, "none": 12.7, "fast_to_slow": 11.3}, "unit": "pct", "n": 3179, "source": "Conrad et al 2010"},
    {"metric": "share of breakoffs in section 1 of 18", "value": ">40", "unit": "pct", "source": "UCLA CHIS 2022 web, working paper 2023-09"},
    {"metric": "share of breakoffs on first pages", "value": "~80", "unit": "pct", "source": "Vehovar & Cehovin 2014 via UCLA CHIS 2023", "status": "secondary"},
    {"metric": "breakoff cut from removing transition statements", "value": "61-82", "unit": "pct", "source": "UCLA CHIS 2023"},
    {"metric": "abandon due to forced account", "value": 18, "unit": "pct", "source": "Baymard 2025-09-22"},
    {"metric": "manual address typo rate", "value": 9, "unit": "pct", "source": "Baymard"},
    {"metric": "sites lacking address lookup", "value": 55, "unit": "pct", "source": "Baymard"},
    {"metric": "natal-chart onboarding steps avg", "value": 7.19, "source": "ScreensDesign (vendor)"},
    {"metric": "onboarding quiz screens mean/p90", "value": "3.9 / 10", "n_apps": 119, "source": "Lazyweb 2026-07 (vendor)"},
    {"metric": "US adults consulting astrology yearly", "value": 28, "unit": "pct", "source": "Pew 2025-05-21"},
    {"metric": "share knowing birth time", "value": "UNMEASURED"}
  ]
}
```

## Implications for Alt. Ego
Internal numbers below come from PRISM seat R1 (era-A funnel): birth screen median dwell 113 s with a 27% net loss; 5 of 11 testers lost on test prompt 1; 0 lost after prompt 2.

- **Threat (T1, T2):** Co-Star sets the time-to-payoff a Co-Star user already carries: 4 input screens, about 22 s at tester speed, no account. Alt. Ego's era-A birth screen took a median 113 s on one screen. (inference) If the restored birth step does not reach the Origin preview inside roughly Co-Star's 4 screens, birth-first rebuys the 27% era-A loss. Nebula (T2) proves a 29-step paid funnel can monetise on paid acquisition. A friends beta has no paid traffic and no paywall to fund, so its order does not transfer.
- **Fundraising:** No direct read from this run. (inference) A per-screen funnel for the rebuilt flow, measured against P5 and P6, is the first traction artifact a pre-seed conversation can use. R1 shows nobody currently reaches the test.
- **Product, borrow:**
  - *Birth step (P1, P2, P8):* one field per screen; a visible "I don't know my time" exit, not a faint link like The Pattern's; city type-ahead for place, because Baymard's 9% typo rate is the cost of a free-text place field; typed 3-field date with `bday-*` autocomplete rather than a wheel or calendar if the web build ships first.
  - *Sign-up (T1, P3):* chart preview before the account ask, Co-Star style. The 4 sign-up-first apps (CHANI, The Pattern, Dimensional, Align) have brand or press pull that a friends beta does not.
  - *Test (P4, P5, P7):* open with taps, not text. R1's 5-of-11 loss on prompt 1 matches Pew's 18%-vs-2% gap and UCLA's front-loaded breakoff. If any text survives, ask for a phrase (13% median nonresponse), not a sentence (18%), and place it after prompt 2, where R1 saw 0 losses. Add one Dimensional-style partial reveal after the first block.
- **Product, reject:** Nebula's pre-payoff paywall (T2); any linear "x of N" progress bar on the opening screens (P6: slow-to-fast 21.8% breakoff vs 12.7% with no bar); announcing total test length up front (Galesic & Bosnjak, P6).
- **Owner:** PRISM rebuild seats. Rules and per-rule strength sit in R2-MARKET.md. This brief adds nothing PRISM has not been handed.

## Where I'm uncertain
- No flow capture is dated. Co-Star's sign-up-after-chart order is single-source, and the sign-up recommendation above leans on it.
- Hint and Sanctuary flows could not be read. Hint may have left the US store.
- No public per-screen drop-off exists for any astrology app. Every drop-off number here comes from surveys or e-commerce and applies to Alt. Ego by analogy only.
- No source measures what share of people know their birth time.
- Read at abstract level only: Hadler, Revilla & Ochoa, Villar et al., Galesic & Bosnjak, Buell & Norton, Nunes & Drèze. Read in full: Conrad 2010 (PMC), UCLA CHIS, Pew.
- This rewrite (autoresearch iter 1, voice_fit) made no new web reads. All source data is from the 2026-10-28 morning pass.

## Next pass
- On-device capture of current Co-Star v5.43 and CHANI v2.10.1 onboarding, dated, to confirm sign-up position and the time-screen exit.
- When E3's telemetry lands: compare Alt. Ego's `birth_submit {has_time: exact|approx|unknown}` split against the P2 pattern.
- Schema: keys `onboarding_teardowns` and `benchmarks` were added for this run.

## Sources

Accessed 2026-10-28. Tiers: **primary** (SEC filing, fund LP letter, company blog, founder post, peer-reviewed paper), **trade** (industry press), **scraped** (third-party aggregator).

1. **ScreensDesign: Co-Star.** https://screensdesign.com/apps/costar-personalized-astrology/ — onboarding chapters with timestamps. Tier: scraped.
2. **ScreensDesign: CHANI.** https://screensdesign.com/apps/chani-your-astrology-guide/ — onboarding chapters. Tier: scraped.
3. **ScreensDesign: Nebula.** https://screensdesign.com/apps/nebula-horoscope-astrology/ — 29-step onboarding. Tier: scraped.
4. **ScreensDesign: The Pattern.** https://screensdesign.com/apps/the-pattern/ — onboarding chapters. Tier: scraped.
5. **CHANI: unknown birth time.** https://chani.com/astro-education/how-can-i-work-with-my-astrology-chart-if-i-dont-know-my-birth-time — 12 PM and 1-2 h window guidance. Tier: primary.
6. **Pratt IxD critique, 2023-02-08.** https://ixd.prattsi.org/?p=34267 — The Pattern's "Skip for now". Tier: trade.
7. **Co-Star reviews.** https://justuseapp.com/en/app/1264782561/co-star-personalized-astrology/reviews — phone or Facebook sign-up. Tier: scraped.
8. **ScreensDesign: Dimensional.** https://screensdesign.com/apps/dimensional-personality-test/ — sign-up first, chunked reveal. Tier: scraped.
9. **16Personalities test page HTML.** https://www.16personalities.com/free-personality-test — 60 items, "10 minutes". Tier: primary.
10. **Truity TypeFinder.** https://www.truity.com/test/type-finder-personality-test-new — 130 questions, optional account, 30-day test count. Tier: primary.
11. **ScreensDesign: Align.** https://screensdesign.com/apps/align-the-human-design-app/ — sign-up and birth data together. Tier: scraped.
12. **Pew Decoded, 2021-10-14.** https://www.pewresearch.org/decoded/2021/10/14/why-do-some-open-ended-survey-questions-result-in-higher-item-nonresponse-rates-than-others/ — open vs closed nonresponse. Tier: primary.
13. **Hadler 2025, SMR.** https://ideas.repec.org/a/sae/somere/v54y2025i1p106-139.html — open probes raise breakoff. Tier: primary (peer-reviewed).
14. **Revilla & Ochoa 2016.** https://ideas.repec.org/a/spr/qualqt/v50y2016i6d10.1007_s11135-015-0273-2.html — smartphone free text. Tier: primary (peer-reviewed).
15. **UCLA CHIS working paper, 2023-09.** https://healthpolicy.ucla.edu/sites/default/files/2023-09/transition-statement-experiment-working-paper_09222023.pdf — early breakoff, transition statements. Tier: primary.
16. **GOV.UK Date input.** https://design-system.service.gov.uk/components/date-input/ — DOB entry pattern. Tier: primary.
17. **CMS Date picker.** https://design.cms.gov/components/date-field/date-picker — no picker for DOB. Tier: primary.
18. **astro.com FAQ.** https://www.astro.com/cgi/xa.cgi/faq/fq_de_time_e.htm — unknown time = noon. Tier: primary.
19. **Baymard cart abandonment.** https://baymard.com/lists/cart-abandonment-rate — 18% abandon over forced account. Tier: trade.
20. **Baymard required/optional fields.** https://baymard.com/blog/required-optional-form-fields — 14% of sites mark both. Tier: trade.
21. **Baymard automatic address lookup.** https://baymard.com/blog/automatic-address-lookup — 9% typos, 55% lack lookup. Tier: trade.
22. **Buell & Norton 2011.** https://econbiz.de/Record/the-labor-illusion-how-operational-transparency-increases-perceived-value-buell-ryan/10009312560 — labor illusion. Tier: primary (peer-reviewed).
23. **Nunes & Drèze 2006.** https://econpapers.repec.org/RePEc:oup:jconrs:v:32:y:2006:i:4:p:504-512 — endowed progress. Tier: primary (peer-reviewed).
24. **Conrad et al. 2010.** https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2910434/ — progress-bar breakoff rates. Tier: primary (peer-reviewed).
25. **Villar, Callegaro & Yang 2013.** https://research.google/pubs/where-am-i-a-meta-analysis-of-experiments-on-the-effects-of-progress-indicators-for-web-surveys/ — meta-analysis. Tier: primary (peer-reviewed).
26. **Galesic & Bosnjak 2009.** https://bibbase.org/network/publication/galesic-bosnjak-effectsofquestionnairelengthonparticipationandindicatorsofresponsequalityinawebsurvey-2009 — announced length. Tier: primary (peer-reviewed).
27. **ScreensDesign natal-chart category.** https://screensdesign.com/categories/natal-chart-apps/ — 7.19 average steps. Tier: scraped.
28. **Lazyweb quiz-length study.** https://www.lazyweb.com/research/how-many-quiz-questions-onboarding.md — 119 apps. Tier: scraped.
29. **Pew 2025-05-21.** https://www.pewresearch.org/religion/2025/05/21/3-in-10-americans-consult-astrology-tarot-cards-or-fortune-tellers/ — 28% consult astrology yearly. Tier: primary.
30. **Refinery29 Hint review.** https://www.refinery29.com/en-us/hint-astrology-app-review — Hint features. Tier: trade.

### Triangulation notes
- **Birth-time exit (P2):** [1, 3, 5, 6, 18]. Four of five offer one in-flow; CHANI covers it in a help article. Sources agree.
- **Free text costs more than taps (P4):** [12, 13, 14]. Sources agree on direction. The Lübker figure (0.1 breakoffs per comment) is single-source and left out.
- **Sign-up before or after payoff (P3):** sources disagree. Co-Star, Truity and 16Personalities put payoff first; CHANI, The Pattern, Dimensional and Align put sign-up first. Reported as a split, not averaged.
- **Progress bars (P6):** [24, 25] agree on the ordering fast-to-slow < none < constant < slow-to-fast.
