---
agent: bugatti
query: How do birth-data and personality apps order onboarding (birth fields, unknown time, sign-up, payoff, test format), and what do published drop-off benchmarks say for a birth-first flow plus a short test?
date: 2026-10-28
mode: default
scope: adjacent/direct onboarding teardown (Co-Star, The Pattern, CHANI, Sanctuary, Nebula, Hint, 16Personalities, Dimensional, Truity, Align, astro.com) plus survey-methodology and form-UX benchmarks; PRISM rebuild seat R2
top_finding: Co-Star (205,794 US ratings) runs date, then time (with Skip), then place, then a chart animation, all before phone sign-up. Peer-reviewed survey data says free text (~18% nonresponse vs 1-2% closed, Pew) and slow-early progress bars (21.8% vs 11.3% breakoff, Conrad 2010) are where quizzes bleed. Alt. Ego's prompt-1 loss (5/11) fits both.
---

VERIFY: (1) Co-Star's current order (chart animation BEFORE phone sign-up). It rests on one undated ScreensDesign capture, and v5.43 shipped 2026-08-01. (2) 16Personalities shows results with no account (third-party claim only). (3) "~80% of web-survey breakoffs on the first few pages" is a secondary citation of a 2014 workshop paper.

# Birth-first onboarding and quiz drop-off benchmarks

## Restate
PRISM's rebuild (CONTRACT.md, 2026-10-28) puts birth data back before the test, and the test should stop being the biggest in-app leak. R2's job: tear down how birth-data and personality apps order onboarding, and collect published evidence on per-question attrition, free text vs taps, progress bars, value before effort, required vs optional fields, and low-friction birth entry. Default mode. The full deliverable, with 8 design rules, the per-app table and the benchmark table, is `os/altego/rebuild-2026-10-28/R2-MARKET.md`. This brief is the wiki copy, sorted into buckets.

## Findings (sorted by bucket)

### Competitive threats
1. **Co-Star sets the buyer's expectation: a chart within 4 input screens, no account first.** Welcome → date (wheel) → time (Continue + Skip) → place (type-ahead) → "Building your chart" animation with placements → phone / social / Apple sign-up → notifications → friends → daily horoscope. Date to chart animation takes 22 s of video at tester speed. US: v5.43 (2026-08-01), 205,794 ratings at 4.79. An Alt. Ego birth step that takes a median 113 s (R1, era A) will feel slow next to it. [S1, S7, iTunes]
2. **Nebula is the category's revenue leader on a 29-step funnel.** Birth comes at steps 8-10 ("I Don't Know" on time), sign-up at step 26, then a subscription paywall and a $19.99 reading upsell before the app. 170,897 ratings at 4.57. This shows a long, tap-only, paid-acquisition onboarding can monetise. It is not a model for a friends-beta identity test. [S3, S29]

### Fundraising data points
None. No round, term or investor move came up that bears on this question.

### Product / positioning insights
1. **Date, time and place go on separate screens in 3 of 4 readable birth-first flows** (Co-Star, CHANI, Nebula). The Pattern combines date and time. Alt. Ego's era-A birth screen had all three on one screen, with a 113 s median dwell and a 27% net loss (R1). [S1-S4]
2. **The time screen needs an exit; 4 of 5 readable time-entry points have one in the flow.** Co-Star "Skip", Nebula "I Don't Know", The Pattern "Skip for now" (critiqued as hard to see), astro.com "unknown" (assumes noon). CHANI has no in-flow button; its help article says to enter 12 PM, or check the earliest vs latest time, since "a 1-2 hour window... is a great start". [S1, S3, S5, S6, S18]
3. **The market splits on where sign-up goes.** Payoff before sign-up: Co-Star, Truity (free brief report first, email optional), and 16Personalities (third-party claim). Sign-up first: CHANI, The Pattern, Dimensional (passwordless magic link), Align. Baymard: 18% of US shoppers abandon over forced account creation. [S1, S9, S10, S2, S4, S8, S11, S19]
4. **None of these personality tests opens with free text.** 16Personalities has 60 statements and claims 10 minutes. Truity has 130 questions in 10-15 minutes. Dimensional uses 5-point bipolar sliders. Nebula's quizzes are tap-only. Pew ATP (92 open-ends, 2018-21) shows open-ended nonresponse averaging ~18% (3% to >50%) vs 1-2% for closed. A phrase-length ask has a 13% median vs 18% for sentences. Mobile nonresponse is consistently higher. Hadler (SMR 2025) found that adding open probes raised breakoff. [S9, S10, S8, S12, S13]
5. **Breakoff is front-loaded.** UCLA CHIS 2022: over 40% of breakoffs came in section 1 of 18. It cites Vehovar & Cehovin (2014) for ~80% on the first few pages. Removing transition statements cut breakoff 61-82% on the worst items. Alt. Ego: 5 of 11 lost on prompt 1, 0 after prompt 2 (R1). [S15]
6. **Progress bars cut both ways.** Conrad et al. 2010 (n=3,179): breakoff 21.8% slow-to-fast, 14.4% constant, 12.7% none, 11.3% fast-to-slow. Villar et al. 2013 (32 experiments): constant bars don't help, and fast-to-slow helps. Galesic & Bosnjak 2009: a longer announced length means fewer starts and finishes. [S24, S25, S26]
7. **Chunk the test with an early reveal and pre-credit progress.** Dimensional reveals the Cognition archetype after the first block (~1.5 min of quiz on video). Endowed progress (Nunes & Drèze 2006): 2-of-10 pre-done beats 0-of-8 on persistence. Labor illusion (Buell & Norton 2011): visible work raises perceived value. [S8, S22, S23]
8. **Low-friction birth entry is documented, but only for web forms.** GOV.UK: 3-field typed date with `bday-*` autocomplete and accepted month names (errors "dropped dramatically"), and never auto-advance focus. CMS: no calendar picker for DOB. Baymard: 9% typo rate on manual addresses, and 55% of sites lack an automatic lookup. Hence city type-ahead. [S16, S17, S21]

## Structured data

```json
{
  "rounds": [],
  "investor_moves": [],
  "ranks": [],
  "onboarding_teardowns": [
    {"app": "Co-Star", "version": "5.43", "us_ratings": 205794, "rating": 4.79, "birth_fields": ["date", "time", "place"], "unknown_time": "Skip button", "input_screens_to_payoff": 4, "signup": "after_payoff", "test": null, "source": "ScreensDesign (undated)"},
    {"app": "The Pattern", "version": "5.42.3", "us_ratings": 15753, "rating": 4.04, "birth_fields": ["date+time (one form)", "place"], "unknown_time": "Skip for now (2023)", "signup": "before_birth", "test": null},
    {"app": "CHANI", "version": "2.10.1", "us_ratings": 60011, "rating": 4.92, "birth_fields": ["date", "time", "place"], "unknown_time": "help article: enter 12 PM / earliest-latest check", "screens_to_payoff": 7, "signup": "before_birth"},
    {"app": "Nebula", "version": "6.64.1", "us_ratings": 170897, "rating": 4.57, "birth_fields": ["date", "time", "place"], "unknown_time": "I Don't Know button", "onboarding_steps": 29, "signup_step": 26, "signup": "after_birth_before_payoff", "paywall": "before_payoff"},
    {"app": "Sanctuary", "version": "7.26.0", "us_ratings": 44137, "rating": 4.80, "flow": "UNVERIFIED"},
    {"app": "Hint", "flow": "UNVERIFIED", "note": "not found in US App Store search 2026-10-28"},
    {"app": "16Personalities", "items": 60, "claimed_minutes": 10, "signup": "after_results (UNVERIFIED, third-party)"},
    {"app": "Dimensional", "version": "1.4.290", "us_ratings": 8689, "rating": 4.91, "signup": "before_test (magic link)", "format": "5-point bipolar sliders", "interim_reveal": true},
    {"app": "Truity TypeFinder", "items": 130, "claimed_minutes": "10-15", "signup": "optional_after_results", "tests_last_30d": 411424},
    {"app": "Align (Human Design)", "birth_fields": ["date", "time", "place"], "signup": "before_birth"}
  ],
  "benchmarks": [
    {"metric": "item nonresponse closed vs open", "value": "1-2% vs ~18% (3%->50%+)", "source": "Pew 2021-10-14", "n_items": 92},
    {"metric": "breakoff by progress bar", "value": {"slow_to_fast": 21.8, "constant": 14.4, "none": 12.7, "fast_to_slow": 11.3}, "n": 3179, "source": "Conrad et al 2010"},
    {"metric": "share of breakoffs on first pages", "value": "~80%", "source": "Vehovar & Cehovin 2014 via UCLA CHIS 2023", "status": "secondary"},
    {"metric": "abandon due to forced account", "value": 18, "unit": "pct", "source": "Baymard 2025-09-22"},
    {"metric": "manual address typo rate", "value": 9, "unit": "pct", "source": "Baymard"},
    {"metric": "natal-chart onboarding steps avg", "value": 7.19, "source": "ScreensDesign (vendor)"},
    {"metric": "onboarding quiz screens mean/p90", "value": "3.9 / 10", "n_apps": 119, "source": "Lazyweb 2026-07 (vendor)"},
    {"metric": "share knowing birth time", "value": "UNMEASURED"}
  ]
}
```

## Implications for Alt. Ego
- **Threat:** The bar for "value before effort" is set by Co-Star: 4 input screens, a chart animation, then sign-up. Alt. Ego's restored birth step has to reach its Origin preview at least that fast, or birth-first just re-buys the 27% era-A loss.
- **Fundraising:** No direct read. (inference) A per-screen funnel built on these rules is the first traction artifact a pre-seed conversation can use, and R1 says that today nobody reaches the test.
- **Product:** Borrow Co-Star's order (one field per screen, Skip on time, type-ahead place, chart before any ask). Borrow Dimensional's chunked reveal. Borrow Pew's lesson: open the test with taps and ask for a phrase, not sentences. Reject Nebula's 29-step pre-payoff funnel and any linear "x of N" bar early on. Rules and strengths: R2-MARKET.md.

## Where I'm uncertain
- No flow capture is dated. Co-Star's sign-up-after-chart order is single-source, and rule 5 leans on it.
- I could not read Hint or Sanctuary flows. Hint may be out of the US store.
- No public per-screen drop-off exists for any astrology app. Every drop-off number comes from surveys or e-commerce and is applied here by analogy.
- I found no data on what share of people know their birth time.
- Abstract-level only: Hadler, Revilla & Ochoa, Villar et al., Galesic & Bosnjak, Buell & Norton, Nunes & Drèze. Read in full: Conrad 2010 (PMC), UCLA CHIS, Pew.

## Next pass
- On-device capture of the current Co-Star v5.43 and CHANI v2.10.1 onboarding, dated, to confirm sign-up position and the time-screen exit.
- After E3's telemetry lands: compare Alt. Ego's `birth_submit {has_time: exact|approx|unknown}` split with the 4-of-5 exit pattern.
- Schema: new keys `onboarding_teardowns` and `benchmarks` were added for this run.

## Sources

Accessed 2026-10-28. Tiers: **primary** (SEC filing, fund LP letter, company blog, founder post), **trade** (industry press), **scraped** (third-party aggregator).

1. **ScreensDesign: Co-Star.** https://screensdesign.com/apps/costar-personalized-astrology/ — onboarding chapters with timestamps. Tier: scraped.
2. **ScreensDesign: CHANI.** https://screensdesign.com/apps/chani-your-astrology-guide/ — onboarding chapters. Tier: scraped.
3. **ScreensDesign: Nebula.** https://screensdesign.com/apps/nebula-horoscope-astrology/ — 29-step onboarding. Tier: scraped.
4. **ScreensDesign: The Pattern.** https://screensdesign.com/apps/the-pattern/ — onboarding chapters. Tier: scraped.
5. **CHANI: unknown birth time.** https://chani.com/astro-education/how-can-i-work-with-my-astrology-chart-if-i-dont-know-my-birth-time — 12 PM and 1-2 h window guidance. Tier: primary.
6. **Pratt IxD critique, 2023-02-08.** https://ixd.prattsi.org/?p=34267 — The Pattern's "Skip for now". Tier: trade.
7. **Co-Star reviews.** https://justuseapp.com/en/app/1264782561/co-star-personalized-astrology/reviews — phone or Facebook sign-up. Tier: scraped.
8. **ScreensDesign: Dimensional.** https://screensdesign.com/apps/dimensional-personality-test/ — sign-up first, chunked reveal. Tier: scraped.
9. **16Personalities test page HTML.** https://www.16personalities.com/free-personality-test — 60 items, "10 minutes". Tier: primary.
10. **Truity TypeFinder.** https://www.truity.com/test/type-finder-personality-test-new — 130 questions, optional account. Tier: primary.
11. **ScreensDesign: Align.** https://screensdesign.com/apps/align-the-human-design-app/ — sign-up and birth data together. Tier: scraped.
12. **Pew Decoded, 2021-10-14.** https://www.pewresearch.org/decoded/2021/10/14/why-do-some-open-ended-survey-questions-result-in-higher-item-nonresponse-rates-than-others/ — open vs closed nonresponse. Tier: primary.
13. **Hadler 2025, SMR.** https://ideas.repec.org/a/sae/somere/v54y2025i1p106-139.html — open probes raise breakoff. Tier: primary (peer-reviewed).
14. **Revilla & Ochoa 2016.** https://ideas.repec.org/a/spr/qualqt/v50y2016i6d10.1007_s11135-015-0273-2.html — smartphone free text. Tier: primary (peer-reviewed).
15. **UCLA CHIS working paper, 2023-09.** https://healthpolicy.ucla.edu/sites/default/files/2023-09/transition-statement-experiment-working-paper_09222023.pdf — early breakoff, transition statements. Tier: primary.
16. **GOV.UK Date input.** https://design-system.service.gov.uk/components/date-input/ — DOB entry pattern. Tier: primary.
17. **CMS Date picker.** https://design.cms.gov/components/date-field/date-picker — no picker for DOB. Tier: primary.
18. **astro.com FAQ.** https://www.astro.com/cgi/xa.cgi/faq/fq_de_time_e.htm — unknown time = noon. Tier: primary.
19. **Baymard cart abandonment.** https://baymard.com/lists/cart-abandonment-rate — 18% abandon over forced account; field counts. Tier: trade.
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
- **Birth time needs an exit**: triangulated across [1, 3, 5, 6, 18]. Four of five offer one in the flow; CHANI handles it in a help article. They agree.
- **Free text costs more than taps**: triangulated across [12, 13, 14] plus Alt. Ego R1 internal. They agree on direction. The Lübker figure (0.1 breakoffs per comment) is single-source and left out.
- **Sign-up before or after payoff**: the sources disagree. Co-Star and Truity put payoff first; CHANI, The Pattern, Dimensional and Align put sign-up first. This is surfaced as a split, not averaged.
- **Progress bars**: [24, 25] agree on fast-to-slow < none < constant < slow-to-fast.
