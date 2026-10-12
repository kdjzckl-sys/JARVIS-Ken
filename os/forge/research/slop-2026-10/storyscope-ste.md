---
agent: vision
query: Does StoryScope (UMD + Google DeepMind) show AI writing is detectable by structure rather than word choice, does ASD-STE100 work as a de-slop standard, and what should JARVIS's Class C slop layer add?
date: 2026-10-12
mode: litreview
domain: other
top_finding: The Instagram caption has StoryScope backwards. In the paper, word-level and stylometric baselines separate human from AI fiction better (99.7 to 99.8 macro-F1) than narrative structure does (93.2). Structure is a second signal that survives surface edits; it does not replace word choice. Its features come from ~5,000-word fiction and an LLM extractor, so only three ideas carry over to short business prose, and none is proven there yet.
applies_to: [jarvis, auctus]
connects_to: [jarvis, auctus-systems-and-ops, eval-safety-gap, paired-output-contract-evaluation]
dispatched_by: ANVIL (forge), routed brief inbox/routed/2026-10-12-ig-saves-anvil.md item 5
---

VERIFY: (1) StoryScope Table 2: Stylometric+XGB 99.8 and TF-IDF+XGB 99.7 macro-F1, against 93.2 for narrative features alone. This is what refutes the caption. (2) The STEMG FAQ says STE "is not intended for general-purpose writing, such as international correspondence." (3) The CV simulation: at 6 sentences, a writer with true sentence-length CV 0.6 trips the 0.45 threshold 49% of the time. All three feed the Auctus auto-send gate, which carries reputation risk.

# StoryScope and ASD-STE100 as slop-layer inputs

## Mode
I used litreview. The job covers one primary paper, one standard, the secondary coverage that distorted both, and two pieces of local code that the findings have to fit.

## Answer
**(a) StoryScope is real, and the caption has the affiliations right.** The paper is arXiv:2604.03136, "StoryScope: Investigating idiosyncrasies in AI fiction." The authors are Jenna Russell, Rishanth Rajendhran, Chau Minh Pham, Mohit Iyyer (University of Maryland, College Park) and John Wieting (Google DeepMind). It is a cs.CL preprint: v1 on 2026-04-03, current version v6 from 2026-08-10. I found no peer-reviewed venue [1][2][3].

**The caption's claim is wrong.** The paper does not show that AI writing is detectable "by structure, not word choice." In its own Table 2:

- A TF-IDF unigram/bigram classifier scores 99.7 macro-F1.
- A 144-feature stylometric classifier scores 99.8.
- Narrative features alone score 93.2.

The section heading is literally "Style signals are stronger but narrative features close the gap" [1]. The real claim is persistence: narrative differences "persist even when stylistic cues are removed." In the LAMP experiment, rewriting surface spans moved narrative detection only from 95.5 to 93.9 [1]. Secondary coverage dropped the stylometric baselines, and that is where the folklore came from [9][10].

**The genre matters.** Every feature comes from long-form literary fiction: Books3 short stories averaging about 5,000 words, scored by Gemini 3 Flash [1].

**(b) ASD-STE100 is not a de-slop standard.** Its owner writes it for maintenance documentation and says it "is not intended for general-purpose writing, such as international correspondence" [5]. A cold email is correspondence.

## How it works

### StoryScope, mechanically [1]
- **Corpus.** The paper uses 10,272 human short stories from Books3. Gemini 2.5 Flash reverse-engineered a prompt from each one. Five models then wrote a "mirror" story per prompt: Gemini 3 Flash, Kimi K2.5, DeepSeek V3.2, Claude Sonnet 4.6 and GPT-5.4. That gives 61,608 stories. Human stories average 6,403 words. A length-matched audit leaves the narrative score at 93.2.
- **Features.** GPT-5.1 proposed features across 10 NarraBench dimensions: Agent, Social Network, Event, Plot, Structure, Setting, Time, Revelation, Perspective and Style. After deduplication, 408 candidates became 304 features. **Gemini 3 Flash extracted every feature value for every story.** That is a model call per feature per story, so none of the 304 is Class C as published. Extraction reliability: Krippendorff α = 0.90 for repeatability, and mean Cohen's κ = 0.84 against two humans (the humans agreed with each other at κ = 0.74).
- **Classifier.** XGBoost. Binary human-vs-AI macro-F1:

  | Feature set | Macro-F1 |
  |---|---|
  | Narrative only | 93.2 |
  | Narrative + Style | 96.0 |
  | Style only (LLM-judged texture) | 85.8 |
  | Stylometric | 99.8 |
  | TF-IDF | 99.7 |
  | ModernBERT | 99.9 |
  | Binoculars | 55.9 |

  Six-way attribution: narrative 68.4, ModernBERT 99.8. The abstract's "retains over 97%" is 93.2 / 96.0. Measured against the stylometric baseline instead, narrative features retain 93.4% (93.2 / 99.8).
- **Discriminating features.** These are prevalences, AI vs human, from Table 16 and the text, read in two separate passes:

  | Feature | AI | Human |
  |---|---|---|
  | Narrator comments on the theme | 77% | 52% |
  | Thematic explicitness / moralizing (1 to 5 scale) | 3.94 | 3.28 |
  | Embodied emotion | 81% | 38% |
  | Olfactory imagery | 82% | 57% |
  | Protagonist-choice resolution | 69% | 46% |
  | No subplots | 79% | 57% |
  | Vague allusion rather than named reference | 72% | 50% |
  | Named reference to a real text or author | 24% | 47% |
  | Thematically parallel subplots | 21% | 42% |
  | Explicit emotion labels | 8% | 29% |
  | Direct address to the reader | 7% | 28% |
  | Fourth-wall breaks | 39% | 67% |
  | Philosophical debate in dialogue | 59% | 34% |

  The text also says: "AI generally sticks to vague allusions and avoids naming real brands, places, or works."
- **Homogeneity, the strongest finding.** Rarity is defined as "the mean Euclidean distance to a story's 25 nearest neighbors" in feature space. Human stories have mean rarity percentile 0.71 against 0.49 for AI, with Cohen's d = 0.83. Of human stories, 24.7% land in the corpus's rarest 10%, against 7.1% of AI stories [1].
- **Per-model fingerprints are version-specific.** Example: Claude's "strength of event escalation," mean SHAP 0.402, was measured on Sonnet 4.6, not the fleet's current models [1].

### Which StoryScope findings transfer to short business prose and cold email (Q1)

| StoryScope finding | Transfers? | Why |
|---|---|---|
| Vague allusion over named reference (72/50, 24/47) | **Yes**, as specificity | Business prose has the same choice between "a brokerage like yours" and "Camassa's Montclair office" (inference) |
| AI clustering / low rarity (d = 0.83) | **Yes**, the strongest | A batch of emails or a fleet of briefs is exactly a set of generations on similar prompts (inference) |
| Narrator spells out the theme (77/52; 3.94 vs 3.28) | **Partly** | The analog is a closing "this is why X matters" line. The lexicon already covers the phrases, but not their position |
| No subplots / single-track (79/57) | **No, it inverts for email** | One thread and one ask is correct cold-email craft |
| Direct reader address, fourth wall (7/28, 39/67) | **No, it inverts** | Email is entirely direct address |
| Embodied emotion, smell, emotion labels, philosophical dialogue | **No** | Fiction craft, with no business analog |
| Temporal complexity, moral ambiguity, tidy resolution | **No** | Needs a model to extract, and is fiction-only |
| Per-model fingerprints | **No** | Fiction plot events, measured on retired model versions |

The paper's own boundary: about 5,000 words "enabl[es] extraction of fine-grained narrative features that shorter texts cannot support" [1]. Cold email in `human_voice.py` is capped at `MAX_WORDS = 120` (median draft 77), not the 80 to 150 in the routing brief. That is about 1/60th of the paper's length.

### What the paper does validate for JARVIS
The stylometric baseline that won covers sentence, word and paragraph length statistics, vocabulary richness, 100 function-word frequencies, punctuation rates and readability [1]. That is the same family as `score.py`'s `sentence_length_cv`, `mattr`, `em_dash_rate` and `fleet_delta`. The paper validates that family **as inputs to a supervised classifier trained on ~50k labelled 5,000-word texts**. It does not validate hand-set thresholds on single short documents, which is what `score.py` does. The transferable lesson is method, not features: **paired mirrors** (same prompt, human vs machine), which control topic. Topic is the exact confound `exempt_propose.py` hit, where "global lift measures TOPIC, not style" (project memory, slop layer).

### Measured locally while writing this
- **The naive specificity formula inverts on the gate's own fixtures.** I counted digit tokens plus mid-sentence capitalized tokens per 100 words in `bin/outbound/test_human_voice.py`. `HUMAN` scores 10.5 (Camassa, Montclair, Tuesday, 2, Thursday, 11). `TEMPLATE` scores **13.0** (Broker, Record, AI, NJ, 15, Camassa). Title-cased role nouns and house acronyms read as "specific." This is one pair, so it is an illustration, not evidence. But it means specificity has to be **anchored**: it should count only tokens that are rare across the reference corpus or batch.
- **Sentence-length CV is unreliable at email length.** I simulated this with lognormal sentence lengths, mean 14 words, 20,000 draws per cell (inference: the distributional assumption is mine):
  - With 6 sentences, sample CV is biased low: mean 0.369 when the true CV is 0.45.
  - A genuinely bursty writer (true CV 0.6) trips the 0.45 threshold **49%** of the time at 6 sentences, against 11% at 30 sentences.
  - At true CV 0.8, the rates are 27% at 6 sentences and 1% at 30.
- **The live thresholds are not the measured ones.** All 11 structural thresholds in the live `bin/slop/lexicon.json` (generated 2026-09-06) are still `provenance: convention`, including `em_dash_rate` at 3.0. The measured percentiles (em_dash 34.38, sentence_length_cv 0.6435, and so on) exist only in `lexicon.proposed.json` (2026-09-05, `ratified_by_kenneth: false`). The slop-layer memory says "every threshold is now a measured percentile." That is true of the proposed file, not of what `score.py` loads by default (`_lib.load_lexicon` reads `lexicon.json`). The `human` corpus in `baseline.json` has 0 documents and `posted` has 2.

## The add-list for `bin/slop/score.py`, ranked (Q2, Q3)

Every item stays Class C: pure Python at score time, with reference statistics precomputed by `calibrate.py` into `baseline.json`. **Nothing below ships with a nonzero weight until its test passes.** Until then it goes in `context_only`, reported but not scored, the same discipline as WORDINESS.

**Shared test protocol, since `human` is empty.**
- **Labelled data:** at least 85 texts Kenneth writes unaided. Mix them: cold emails he would actually send, short notes, post drafts. Timestamp them as written without AI.
- **Mirrors:** for each text, an Anthropic-lane agent reverse-engineers a one-line prompt and writes one mirror per fleet model in use. That step is Class A, because it contains Kenneth's text and prospect data, so it stays on Anthropic. Only scoring is Class C.
- **Statistic:** paired win rate w = the share of pairs where the mirror sits on the "tell" side of its human twin, ties dropped, with a Wilson 95% CI.
- **Sample size:** n ≥ 85 detects w = 0.65 at 80% power (sign-test approximation, my calculation). At n = 85, w = 0.65 gives a CI lower bound of about 0.54.
- **Strata:** report two, ≤ 150 words and ≥ 400 words. A feature can live for briefs and die for email.

**0. Prerequisite: mirror corpus plus fitted weights (method, not a feature).** Fit an L2 logistic regression in pure Python over the existing 11 features plus any of #1 to #3 that pass. Freeze the coefficients into the lexicon. Score time stays deterministic.
- *Keep if* leave-one-pair-out AUC ≥ 0.75 overall and ≥ 0.65 on the ≤ 150-word stratum.
- *Kill if* overall AUC < 0.65. The slop score is then a linter, not evidence, which matches the existing 2026-12-05 kill check on `observe.py`.

**1. `anchored_specificity`, from "vague allusion over named reference."**
- Formula:
  ```
  conc = {t in prose_tokens : (has_digit(t)) or (t[0].isupper() and not sentence_initial(t) and t.lower() not in FUNCTION_WORDS and t != "I")}
  anchored = {t in conc : df_ref(t.lower()) <= 0.05}   # doc frequency in the reference corpus
  value = 100 * |anchored| / n_words                   # direction: below = tell
  ```
- `words()` uses `[A-Za-z]...` and drops digits, so count numbers with a separate `\b\d[\d,.:%]*\b` pass over `prose`.
- `calibrate.py` must store a lowercase capitalized-token df table (cap it at about 5k entries).
- *Keep if* w ≥ 0.65 with the CI lower bound > 0.5 on both strata.
- *Kill if* the CI includes 0.5, or if the anchored version still ranks `TEMPLATE` ≥ `HUMAN`-style twins in the ≤ 150 stratum, which would mean jargon still dominates.
- Ranked first because it is cheap, it transfers to both genres, and it is a content signal rather than a variance signal. That should make it less exposed to the Liang L2 bias than `mattr` and the CVs (inference, untested).

**2. `shape_rarity`, from the homogeneity finding (d = 0.83).**
- Per document, z-score a vector using reference mean and sd: n_paragraphs, n_sentences, mean sentence words, sentence_length_cv, paragraph_length_cv, share of sentences ending "?", share opening with I/we/our/my, share containing a digit, list-line share, headers per 100 words, first-sentence words, last-sentence words, and whether the doc ends on a question.
- value = mean Euclidean distance to the k = 25 nearest reference docs, the paper's own definition. Direction: below = writes in the fleet's shape.
- Cost: 918 × 13 floats stored, O(N·d) per doc, trivial.
- This is the structural twin of `fleet_delta`, which does the same job on function words.
- *Keep if* the mirror's rarity is lower than its twin's in ≥ 65% of pairs (CI lower bound > 0.5) and Cohen's d (human vs mirror) ≥ 0.5.
- *Kill if* d < 0.3, or if it correlates above 0.8 with `fleet_delta`, in which case it is the same measurement.

**3. `abstract_close`, from "narrator spells out the theme" (77/52).**
- For each paragraph of 3 or more sentences, plus the final paragraph: eligible if the body sentences hold ≥ 1 anchored token. It fires if the closing sentence holds **0** anchored tokens and has ≥ 6 words. The word floor skips "Thanks." and "Let me know."
- value = fired / eligible. Direction: above = tell.
- Purely positional, with no word list.
- *Keep if* the paired test passes.
- *Kill if* the CI includes 0.5, or if more than 50% of its firing spans overlap spans already scored by `false_conclusion_phrases`, `generic_conclusions`, `significance_inflation` or `performed_insight`. In that case it duplicates the lexicon and adds no new evidence.
- Ranked last because it depends on #1's tokenizer and is the weakest analog.

**Fix, not an add: gate the CV features on length.** `cv()` returns a value from 3 samples up. Return `None` for `sentence_length_cv` below about 20 sentences and for `paragraph_length_cv` below 8 paragraphs, or shrink the weight by n. The simulation above is the reason.
- *Kill this fix if* the mirror test shows CV separates pairs at ≤ 150 words anyway (w ≥ 0.65).

**Do not add:** anything from the 304 StoryScope features that needs a model to extract (all of them as published), or any fiction-only feature from the transfer table.

**Housekeeping first.** Settle whether `lexicon.proposed.json`'s measured thresholds get ratified. New features calibrated against convention thresholds would stack a second uncalibrated layer on the first.

## ASD-STE100 verdict (Q4): neither SLOP nor a voice standard; at most one WORDINESS stat

What the standard is, from the primary source [4][5][6]:
- Issue 9, 2025-01-15, now an international standard. It is free, but you request a copy through a form.
- 53 writing rules in 9 sections, plus a controlled dictionary of about 900 approved words, each with one meaning and one part of speech, and about 1,200 non-approved words.
- Built in 1979 to 1986 for aircraft maintenance manuals read by people with limited English.
- Bans "-ing" forms except in technical nouns. Uses the imperative in procedures and active voice, with passive allowed only when the agent is unknown.
- The FAQ: "It is not intended for general-purpose writing, such as international correspondence," though its principles ("short sentences, one topic per sentence, and the use of the active voice") can carry over.
- Numeric limits from secondary sources only, since I did not read the spec text: 20 words per procedural sentence, 25 per descriptive sentence, and 6 sentences per paragraph [7][8]. **Unverified against Issue 9 itself.**

Why it is **not a SLOP signal**:
1. **It works against the detector you already have** (inference from mechanism). A 900-word one-sense vocabulary pushes MATTR down. Uniform short declaratives push sentence-length CV down. `score.py` scores both as machine tells, so STE-compliant prose would score *more* AI-like.
2. **It is the Liang false-positive profile, on purpose.** STE was designed to read like simplified English for L2 readers. Liang et al. show variance-based detectors flag 61.3% of TOEFL essays against 5.1% of native essays through those same low-variance features (as cited in `lexicon.json` limits; I did not re-read it this run).
3. **The STEMG itself says STE-looking text is not proof of anything.** From its AI white paper: AI text "can appear clear, authoritative, and consistent with STE, even when it does not correctly apply the rules... Plausibility must not be confused with verified compliance" [6].

**Not a voice standard for Kenneth: push back.** An 80-word founder email written in STE has no "-ing," restricted tenses, and a 900-word vocabulary where "about" may only mean "concerned with." It reads like a maintenance task card. Kenneth's rule for auto-send is "it can't read like AI." STE trades one robotic register for another. The skills on Instagram selling "ASD-STE100 humanizer" are their sellers' branding. The one I checked says it is "not endorsed, certified, or authorized by ASD" and makes no detection claim [8].

**What to keep.** The three principles the FAQ itself exports (short sentences, one idea per sentence, active voice) belong in Kenneth's own drafting habits, not in a detector. If anything goes in code, make it one reported-not-scored WORDINESS stat: `long_sentences` = count of sentences over 25 words. Most of STE's word-swap overlap ("do" over "accomplish") is already in the vendored retext-simplify `wordiness` family (118 rules). A sentence-length *ceiling* is compatible with burstiness: a 4-word sentence next to a 22-word one passes both. What conflicts is a *uniform* short style, so never score toward it.

## What `human_voice.py` should add, for ANVIL to route to TORQUE (Q5)

TORQUE should add two checks and refuse three.

**Add `batch_shape_share`,** the structural twin of the existing 5-gram `batch_boilerplate`. StoryScope's homogeneity result says model generations converge on a skeleton even when the words differ. Rewording every email beats shingles but keeps the same greeting, observation, pitch, proof and ask. How it works:
- For each body sentence, after the same `core()` trimming, record a kind: Q (ends "?"), N (has a digit), X (has an anchored token), F (opens with I/we/our/my) or S (other).
- Record a length bucket: ≤ 8, 9 to 18, or ≥ 19 words.
- A message's signature is that sequence. Its share is the fraction of batch-plus-history bodies within normalized Levenshtein distance ≤ 0.2 of it.

**Add an anchored-specificity floor:** at least one token outside the greeting, other than the prospect's own name (mail merge does not count), that is either in the prospect record or has batch document frequency ≤ 20%.

**Refuse three checks:**
- **Sentence-length CV:** a coin flip at 6 sentences, per the simulation.
- **MATTR:** the 50-token window covers most of a 77-word email.
- **STE caps:** `MAX_WORDS = 120` and the dash ban already do that work.

**Precondition, before stacking anything.** The gate denies on any single `ai_tell` lexicon hit. That includes "however," "for example," "potentially" and "valuable" (`connector_words`, `hedge_words`, `intensifiers`). Its false-deny rate on Kenneth's own writing has never been measured: the one `HUMAN` fixture is an exemplar of unverified authorship. So first collect at least 30 cold emails Kenneth writes himself and assert at least 90% pass. Fail-closed means a false deny costs throughput, not reputation, but an unmeasured deny rate is an unmeasured send rate.

**Kill test for the shape check.** If Kenneth's own same-campaign emails show a shape-share within 10 points of the agent drafts, it is measuring the cold-email genre, not the generator, so don't ship it. I rate that failure as likely (inference): cold email is a formulaic genre.

## How this applies to Kenneth's stack
- **Auctus auto-send** (`bin/outbound/send_gate.py` and `send_cdp.py` import `check_voice` and `batch_boilerplate`). It is ratified but has never run. That makes this the cheapest moment to measure the gate's false-deny rate, before real throughput depends on it.
- **JARVIS slop layer.** The live scorer runs on convention thresholds, and the human corpus is empty. The highest-value work is the labelled mirror corpus, not another feature. Every add above is blocked on it.
- **Founder content.** Use STE principles as an editing pass at most. Do not use the standard as a target.

## How this connects to the wiki
- Strengthens: `[[eval-safety-gap]]`. The slop score is a proxy whose target, human-vs-machine separation on Kenneth's own text, has never been measured. StoryScope's 93 to 99 F1 is in-distribution on a controlled corpus, and the paper says nothing about in-the-wild results.
- Strengthens: `[[paired-output-contract-evaluation]]`. StoryScope's mirror design is a paired evaluation, and it is the fix for the topic confound already documented in the slop layer.
- Strengthens: `[[jarvis]]` and `[[auctus-systems-and-ops]]`, through the slop-layer and auto-send gate surfaces.
- New page worth writing: `[[ai-text-detection-stylometry]]`. Supervised stylometry vs zero-shot detectors vs hand thresholds, the length floor, and the L2 bias.
- New page worth writing: `[[controlled-natural-language]]`. STE, plain language, and why controlled languages and detectors collide.

## Where we're uncertain
- **The STE numeric rules (20/25 words, 6 sentences) are secondary-only.** I did not read the spec text because the copy is gated behind a request form. The scope quote and the 53-rules / 900-words / Issue 9 facts are from the STEMG site directly.
- **I read the paper through arXiv HTML extraction,** with a summarizing fetch and no PDF tooling on this box. Every number above appeared in at least two separate passes or in a verbatim quote, but none came from my own reading of a rendered Table 2.
- **The paper is a preprint under review.** Books3 is a contested source, the prompts are reverse-engineered, and the feature pipeline runs through models. Gemini 3 Flash was both the extractor and one of the five generators; the paper's visible text does not address that (inference, not the paper's claim).
- **The paper reports Binoculars at 55.9,** near chance on these long stories. I did not chase why.
- **Possible COI:** search results report the first author as interning at Pangram, an AI-detection company (unverified).
- **The CV simulation assumes lognormal sentence lengths.** The direction (small-n downward bias, unstable thresholds) is standard, but the exact percentages depend on that assumption.
- **No item on the add-list has evidence on Kenneth's text yet.** That is the point of the tests.

## If Kenneth wants to push further
- Build the 85-pair mirror corpus. It unblocks every item here, plus the `observe.py` kill check.
- Decide on ratifying `lexicon.proposed.json`, then re-run `calibrate.py` so new features are measured against real thresholds.

## Sources

Accessed 2026-10-12. Tiers: **primary** (spec / paper / official docs / source), **trade**, **scraped**.

1. **Russell, Rajendhran, Pham, Iyyer, Wieting, "StoryScope: Investigating idiosyncrasies in AI fiction," arXiv:2604.03136v6 (HTML).** https://arxiv.org/html/2604.03136v6. Corpus, pipeline, Table 2 baselines, Table 16 prevalences, rarity definition, LAMP result, author block (UMD + Google DeepMind emails). Tier: primary.
2. **arXiv abstract page, 2604.03136.** https://arxiv.org/abs/2604.03136. Five authors, version history v1 to v6, cs.CL. Tier: primary.
3. **arXiv 2604.03136v1.** https://arxiv.org/abs/2604.03136v1. v1 listed four authors; Pham was added later. Tier: primary.
4. **ASD STEMG, "About STE."** https://www.asd-ste100.org/about_STE.html. Origin, Issue 9 (2025-01-15), 53 rules in 9 sections, ~900 approved and ~1,200 non-approved words. Tier: primary.
5. **ASD STEMG, FAQ.** https://www.asd-ste100.org/STE_faq.html. "Not intended for general-purpose writing, such as international correspondence"; -ing ban; voice rules; C1 writer guidance. Tier: primary.
6. **ASD STEMG, Downloads (AI white paper summary).** https://www.asd-ste100.org/STE_downloads.html. "Plausibility must not be confused with verified compliance." Tier: primary.
7. **Wikipedia, "Simplified Technical English."** https://en.wikipedia.org/wiki/Simplified_Technical_English. The 20/25-word, 6-sentence and 3-word noun-cluster limits. Tier: scraped.
8. **skills.sh, samber/cc-skills "humanizer-en-asd-ste100."** https://www.skills.sh/samber/cc-skills/humanizer-en-asd-ste100. The "humanizer" branding, the not-endorsed-by-ASD disclaimer, no detection claim. Tier: scraped.
9. **Antoine Buteau, "AI fiction has a plot fingerprint."** https://www.antoinebuteau.com/ai-fiction-has-a-plot-fingerprint/. Reports 93.2 vs 96.0 and omits the 99.8 stylometric baseline. Tier: scraped.
10. **beSpacific repost of 404 Media.** https://www.bespacific.com/?p=126563. Press framing ("not obvious tells like em-dashes"); confirms UMD + Google DeepMind. Tier: trade/scraped.
11. **Local source:** `bin/slop/score.py`, `bin/slop/_lib.py`, `bin/slop/lexicon.json`, `bin/slop/lexicon.proposed.json`, `areas/learning/slop/baseline.json`, `bin/outbound/human_voice.py`, `bin/outbound/test_human_voice.py`. Feature set, thresholds and provenance, corpus sizes, gate logic, fixtures. Tier: primary.
12. **Liang et al., arXiv:2304.02819,** as cited in `lexicon.json` `limits.non_native_bias`. 61.3% vs 5.1% TOEFL false-flag. Not re-read this run. Tier: primary (second-hand here).

### Triangulation notes
- **Affiliations: UMD College Park plus Google DeepMind.** The arXiv HTML author block [1], the 404 Media excerpt via beSpacific [10], and search-result summaries agree. The caption is correct here.
- **"Structure, not word choice."** The claim is refuted by [1] in three places: Table 2 (TF-IDF 99.7, stylometric 99.8 vs narrative 93.2), the Section 4 heading "Style signals are stronger," and the sentence "the strongest supervised text-based baselines achieve near-perfect separation." Secondary coverage [9][10] reports only narrative vs narrative-plus-style, which is how the inversion spread.
- **STE is out of scope for correspondence.** This is single-source, but the source is the owner [5]. The maintenance-documentation origin is consistent across [4], [5] and [7].
- **STE numeric limits.** [7] and [8] agree with each other, but neither is the spec, so this remains unverified.

Saved to: os/forge/research/slop-2026-10/storyscope-ste.md (forge-dispatched; not a wiki raw file, so no /ingest unless ANVIL promotes it).
