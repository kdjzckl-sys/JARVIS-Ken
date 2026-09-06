"""Build lexicon.json from the vendored upstream rule files.

WHY THIS IS A SCRIPT AND NOT A HAND-MAINTAINED FILE

lexicon.json is 500+ rules. A hand-maintained copy drifts from upstream in one
direction only -- toward whatever the last person edited -- and there is no way
to tell an intentional local override from a typo six months later. So the
lexicon is GENERATED: upstream data in `upstream/`, local additions and
overrides declared here, and every rule in the output carries the source it came
from. Re-running this after re-fetching upstream is the whole update procedure.

LICENSING (this is the gate CLAUDE.md Sec.6 cares about, applied to data)

Five upstream sources, ALL MIT, all vendored with their LICENSE text under
`upstream/licenses/`. The MIT notice requirement is satisfied by that directory
plus the attribution block written into lexicon.json itself.

DELIBERATELY EXCLUDED, and this is not an oversight:
  - sam-paech/slop-score        -- no LICENSE file in the repo. Its slop_list /
                                   bigram / trigram data is the best-known set
                                   in this space and is NOT copied here.
  - jalaalrd/anti-ai-slop-writing -- no LICENSE file. Not copied.
An unlicensed public repo is "all rights reserved", not "public domain". Both
are excellent and both stay out until their authors state a licence.

Wikipedia's "Signs of AI writing" (CC BY-SA) is the taxonomy nearly every repo
above descends from. It is cited in the attribution block as an influence; no
text is copied from it, so the share-alike obligation is not triggered.

Usage:
  python bin/slop/build_lexicon.py            # report only, writes nothing
  python bin/slop/build_lexicon.py --write    # regenerate lexicon.json
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import HERE, LEXICON, write_json_atomic  # noqa: E402

UPSTREAM = os.path.join(HERE, "upstream")
EXTRACTED = os.path.join(UPSTREAM, "extracted.json")

SOURCES = {
    "hwajongpark/slop-gate": "MIT",
    "awnist/slop-cop": "MIT",
    "conorbronsdon/avoid-ai-writing": "MIT",
    "t0ddharris/slopster": "MIT",
    "petergyang/no-ai-slop": "MIT",
    "retextjs/retext-simplify": "MIT",
}

# A family is either evidence of MACHINE STYLE or evidence of WORDINESS. They
# are not the same claim and they do not go in the same number. avoid-ai-writing
# makes this distinction in its own weight table -- "Wordiness, not an
# AI-frequency marker. Weighted like tier2 so a clarity fix cannot push a
# document toward an AI classification." Penalising "utilize" as evidence a
# machine wrote something is how a scorer starts lying, so `clarity` families
# are counted and reported and never enter the slop score.
CLARITY_FAMILIES = {"wordiness", "weakwords", "filler_adverbs",
                    "comma_qualifiers", "unnecessary_hyphenation"}

# --- family -> weight ------------------------------------------------------
# Priors, not guesses. avoid-ai-writing (MIT, the largest of the five) ships an
# ISSUE_WEIGHTS table; its keys map almost 1:1 onto the family names the
# extractor derives, so the mapping is mechanical. Repricing a prior from
# published data beats inventing one -- same move as PropSignal migration 025.
# Families with no upstream key get an explicit local prior below, and every
# such choice is a line you can argue with.
LOCAL_PRIOR = {
    "vocabulary": 3,              # slop-gate's core list: delve/leverage/robust
    "bannedwords": 4,             # slopster's hard-banned phrases
    "weakwords": 2,
    "openers": 8,                 # == upstream formulaic-opener
    "aislop": 5,                  # slopster negation-correction regexes
    "intensifiers": 2,
    "intensifier_phrases": 2,
    "verb_intensifiers": 3,
    "elevated_register": 2,
    "filler_adverbs": 2,
    "metaphor_crutches": 3,
    "false_conclusion_phrases": 3,
    "connector_words": 2,
    "unnecessary_contrast_phrases": 3,
    "hedge_words": 2,
    "comma_qualifiers": 2,
    "heres_the_kicker_phrases": 4,
    "pedagogical_phrases": 3,
    "vague_attribution_phrases": 5,
    "noaislop-phrase": 3,
    "punctuation": 4,             # == upstream em-dash
}
# Normalise family -> upstream ISSUE_WEIGHTS key.
UPSTREAM_KEY = {
    "transitions": "transition",
    "chatbot_artifacts": "chatbot",
    "fillers": "filler",
    "generic_conclusions": "generic-conclusion",
    "lets_patterns": "lets-construction",
    "reasoning_artifacts": "reasoning-artifact",
    "acknowledgment_loops": "acknowledgment-loop",
    "significance_inflation": "significance-inflation",
    "vague_attributions": "vague-attribution",
    "hollow_intensifiers": "hollow-intensifier",
    "emotional_flatline": "emotional-flatline",
    "lingering_attention": "lingering-attention",
    "novelty_inflation": "novelty-inflation",
    "cutoff_disclaimers": "cutoff-disclaimer",
    "template_phrases": "template-phrase",
    "false_concession": "false-concession",
    "rhetorical_questions": "rhetorical-question",
    "confidence_calibration": "confidence-calibration",
    "hedge_stack": "hedge-stack",
    "future_narrative": "future-narrative",
    "real_actual_inflation": "real-actual-inflation",
    "social_cta_closer": "social-cta-closer",
    "performed_insight": "performed-insight",
    "negation_chain": "negation-chain",
    "dev_blog_boilerplate": "dev-blog-boilerplate",
    "formulaic_openers": "formulaic-opener",
    "speculative_openers": "speculative-opener",
    "launch_intros": "launch-intro",
    "crowd_contrast": "crowd-contrast",
    "fake_casual_props": "fake-casual-prop",
    "parenthetical_hedge": "parenthetical-hedge",
    "ai_placeholders": "ai-placeholder",
    "ai_citation_markup": "ai-citation-markup",
    "ai_utm_source": "ai-utm-source",
    "unnecessary_hyphenation": "unnecessary-hyphenation",
}

# --- exemptions ------------------------------------------------------------
# The false-positive problem, named. Kenneth writes M&A, markets and trading
# prose. "Leverage" is a capital-structure noun; "vital" belongs to vital signs;
# "robust" is a real property of an estimator; "volatile" describes a tape.
# A slop scorer that cannot tell a finance noun from a consulting verb will be
# ignored within a week, and an ignored gate is the same as no gate.
#
# Each entry: if the exempt regex matches the text around the hit, the hit is
# dropped and counted as exempted (the report shows the count, so a rule that is
# ALWAYS exempted is visible rather than silently dead).
EXEMPT = {
    "leverage": r"\b(?:leverage[sd]?\s+(?:ratio|multiple|point|buyout|finance)"
                r"|(?:financial|operating|net|gross|debt)\s+leverage"
                r"|leveraged\s+(?:buyout|loan|finance|lbo))\b",
    "robust": r"\brobust\s+(?:standard\s+error|regression|estimator|"
              r"covariance|statistic)s?\b",
    "vital": r"\bvital\s+signs?\b",
    "volatile": r"\bvolatil",
    "navigate": r"\bnavigat\w*\s+(?:to|back|the\s+(?:page|menu|site|repo|url))\b",
    "landscape": r"\b(?:landscape\s+(?:mode|orientation)|orientation)\b",
    "harness": r"\b(?:test|eval|build|loop|agent)\s+harness\b",
    "dynamic": r"\bdynamic\s+(?:programming|import|route|type|allocation|hedg)\w*\b",
    "comprehensive": r"\bcomprehensive\s+income\b",
}

# --- structural features ---------------------------------------------------
# Not lists. Computed over the text. `threshold` is the value at which the
# feature starts scoring; `provenance` says where that number came from, and
# "convention" means NOBODY MEASURED IT -- calibrate.py replaces these with
# percentiles from the repo's own corpus and flips provenance to "measured".
# score.py prints which regime it is in. An unmeasured threshold reported as
# fact is how a scoring layer quietly becomes decoration.
STRUCTURAL = {
    "em_dash_rate": {
        "weight": 4, "cap": 12, "threshold": 3.0, "direction": "above",
        "unit": "per_1k_words", "provenance": "convention",
        "cite": "Corpus-level trend is real and measured: em-dash prevalence "
                "4.23% pre-ChatGPT -> 11.58% post (arXiv 2606.29540). The "
                "PER-DOCUMENT heuristic is NOT validated -- human judges using "
                "'too many em-dashes' score near chance. So this is one "
                "weighted feature among many and never a verdict on its own.",
        "desc": "Em dashes per 1,000 words. Flagged by all six upstream "
                "sources; the threshold here is convention, not a study.",
    },
    "sentence_length_cv": {
        "weight": 5, "cap": 15, "threshold": 0.45, "direction": "below",
        "unit": "coeff_of_variation", "provenance": "convention",
        "cite": "This is NOT burstiness. Burstiness as defined by GPTZero is "
                "the variance of per-sentence PERPLEXITY, which requires a "
                "scoring language model. This is the length-only Tier-0 proxy "
                "-- related, cheaper, and weaker. Calling it burstiness would "
                "borrow credibility the measure has not earned.",
        "desc": "Coefficient of variation of sentence length (sd/mean). LOW is "
                "the tell: human prose bursts -- a four-word sentence next to "
                "a forty-word one.",
    },
    "paragraph_length_cv": {
        "weight": 3, "cap": 9, "threshold": 0.35, "direction": "below",
        "unit": "coeff_of_variation", "provenance": "convention",
        "cite": "Same Tier-0 caveat as sentence_length_cv.",
        "desc": "Same measure over paragraph word-counts. Machine drafts tend "
                "to emit paragraphs of near-identical size.",
    },
    "mattr": {
        "weight": 3, "cap": 9, "threshold": 0.72, "direction": "below",
        "unit": "moving_average_ttr_w50", "provenance": "convention",
        "cite": "Covington & McFall (2010), Moving-Average Type-Token Ratio. "
                "Used instead of raw TTR because raw TTR falls mechanically "
                "with document length, so a plain types/tokens ratio compares "
                "document SIZE, not vocabulary. MTLD (McCarthy & Jarvis 2010) "
                "is the other length-stable option; MATTR is chosen for having "
                "no tunable stopping constant.",
        "desc": "Lexical diversity, length-stable. Lower = more repetitive "
                "vocabulary. No published cutoff separates human from machine "
                "-- direction only, calibrated locally.",
    },
    "tricolon": {
        "weight": 3, "cap": 9, "threshold": 2.0, "direction": "above",
        "unit": "per_1k_words", "provenance": "convention",
        "desc": "Rule-of-three lists ('X, Y, and Z'). Named in Wikipedia's "
                "signs-of-AI-writing taxonomy; pleasant once, a tic at volume.",
    },
    "anaphora": {
        "weight": 4, "cap": 12, "threshold": 1.0, "direction": "above",
        "unit": "runs_per_1k_words", "provenance": "convention",
        "desc": "Three or more consecutive sentences opening with the same "
                "word. Reads as rhetoric; usually it is a decoding artifact.",
    },
    "title_case_header": {
        "weight": 4, "cap": 8, "threshold": 0.5, "direction": "above",
        "unit": "fraction_of_headers", "provenance": "convention",
        "desc": "Fraction of markdown headers in Title Case. 'Challenges And "
                "Future Directions' is the canonical example.",
    },
    "smart_punct_signature": {
        "weight": 6, "cap": 6, "threshold": 3.0, "direction": "above",
        "unit": "distinct_glyph_classes", "provenance": "convention",
        "desc": "How many of {curly quote, curly apostrophe, ellipsis char, em "
                "dash, en dash} appear. A keyboard produces one or two; a "
                "model's tokenizer produces all of them at once.",
    },
    "hashtag_stuff": {
        "weight": 12, "cap": 12, "threshold": 3.0, "direction": "above",
        "unit": "count", "provenance": "upstream:avoid-ai-writing",
        "desc": "Three or more hashtags. Weight is upstream's.",
    },
    "emoji_bullets": {
        "weight": 4, "cap": 8, "threshold": 2.0, "direction": "above",
        "unit": "count", "provenance": "convention",
        "desc": "Lines beginning with an emoji, checkmark or rocket. The "
                "LinkedIn-slop signature.",
    },
    "fleet_delta": {
        "weight": 6, "cap": 18, "threshold": None, "direction": "below",
        "unit": "burrows_delta", "provenance": "uncalibrated",
        "cite": "Burrows' Delta (Burrows 2002): z-score each function word's "
                "rate against a reference corpus, take the mean absolute "
                "z-difference. Adapted to human-vs-AI separation in "
                "'Stylometric comparisons of human versus AI-generated "
                "creative writing', Humanities and Social Sciences "
                "Communications (2025).",
        "desc": "Distance from THIS repo's own agent-written corpus on "
                "function-word distribution. Low delta = writes like the "
                "fleet writes. This is the only feature whose reference is "
                "Kenneth's own data rather than a published list, and it is "
                "INERT until calibrate.py builds the profile -- threshold "
                "null means it contributes zero, by design.",
    },
}

# Measured and REPORTED, never scored. Readability indices were built to
# estimate reading difficulty and have no published threshold separating human
# from machine text; n-gram repetition is non-monotonic (both unusually high and
# unusually low occur, depending on decoding temperature) so it mostly measures
# a sampler setting. Both are useful context for an editor and worthless as
# evidence, so they are printed and excluded from the score.
CONTEXT_ONLY = {
    "flesch_kincaid_grade": "0.39*(words/sentences) + 11.8*(syllables/words) "
                            "- 15.59. Reading difficulty. NOT an AI signal.",
    "distinct_2": "Distinct-2 (Li et al. 2016): unique bigrams / total "
                  "bigrams. Non-monotonic for machine text -- reports the "
                  "decoding configuration more than the author.",
    "avg_sentence_words": "Plain average sentence length, for reading the two "
                          "CV features above in context.",
}

# --- local rules -----------------------------------------------------------
# JARVIS-specific, from CLAUDE.md Sec.2 (voice) and the repo's own history.
# These are the tells that matter HERE and appear in none of the five upstream
# sources, because none of them know who Kenneth is.
LOCAL_RULES = [
    ("jarvis_voice", "great-question", r"\bgreat\s+question\b",
     "CLAUDE.md Sec.2 names this one explicitly."),
    ("jarvis_voice", "excited-to-share", r"\b(?:so\s+)?(?:excited|thrilled|"
     r"humbled|honou?red)\s+to\s+(?:share|announce)\b",
     "The LinkedIn announcement opener the compass walks away from."),
    ("jarvis_voice", "grind-post", r"\b(?:rise\s+and\s+grind|the\s+grind|"
     r"hustle\s+(?:harder|culture)|no\s+days\s+off)\b",
     "compass.md: 'grind-posting about the hustle' is the failure mode."),
    ("jarvis_voice", "apology-opener", r"^\s*(?:I\s+)?(?:apolog|sorry\b)",
     "CLAUDE.md Sec.2: no apologies."),
    ("jarvis_voice", "game-changer", r"\bgame[\s-]?chang(?:er|ing)\b",
     "Appears in four of the five upstream lists; kept local so it survives an "
     "upstream re-fetch."),
    ("jarvis_voice", "unlock-potential", r"\bunlock(?:ing)?\s+(?:the\s+)?"
     r"(?:full\s+)?(?:potential|power|value)\b", ""),
    ("jarvis_voice", "empty-superlative", r"\b(?:absolute\s+)?(?:game[\s-]?"
     r"changer|no[\s-]?brainer|next[\s-]?level)\b", ""),
    ("jarvis_voice", "ai-buzz-stack", r"\b(?:AI[\s-]?powered|AI[\s-]?driven|"
     r"powered\s+by\s+AI|leverag\w*\s+AI)\b",
     "Auctus sells AI implementation. Saying 'AI-powered' is the one thing a "
     "real practitioner never has to say."),
    ("jarvis_voice", "north-star-metric",
     r"\b(?:our|the|a)\s+north[\s-]?star\b(?!\s+(?-i:[A-Z]))"
     r"|\bnorth[\s-]?star\s+(?:metric|goal|number|kpi|target)\b",
     "Replaces slop-cop's bare `north star`, which was 93% false-positive "
     "here: 14 of its 15 hits were North Star Title Agency LLC, a live "
     "Auctus prospect. The crutch is the possessive and the metric noun; "
     "the scoped-case lookahead (needs py3.11) drops a following proper "
     "noun, so the company never matches. 7/8 true positive, was 1/15."),
]

# --- local overrides of upstream rules -------------------------------------
# Disabled, not deleted, and each with a stated reason. A rule that vanishes
# silently on the next re-fetch is indistinguishable from a rule that was never
# there; this list is the audit trail. Keyed by "source::rule_id".
LOCAL_DISABLE = {
    "petergyang/no-ai-slop::deep": (
        "Pattern is the bare word `deep`. It came out of a prose skill, not a "
        "phrase list, and it fires on `deep-map` (a bugatti artifact type), "
        "`deep link`, and the /deep command -- 73 hits, no tells. The actual "
        "tells `deep dive` and `deeply` already ship as their own properly-"
        "scoped rules, so this one adds noise and no reach."),
    "awnist/slop-cop::north-star": (
        "Pattern is the bare phrase `north star`. 14 of its 15 hits in this "
        "repo are North Star Title Agency LLC, an Auctus prospect with a "
        "logged phone number. Replaced by the local `north-star-metric`, "
        "which keeps the crutch and drops the company. Revisit if that "
        "prospect ever leaves the pipeline."),
    "t0ddharris/slopster::quiet-w": (
        "Pattern is `quiet\\w*`, which bans quiet/quietly/quieter. Too broad "
        "for prose about markets, where a quiet tape is a description."),
    "t0ddharris/slopster::sharp-w": (
        "Pattern is `sharp\\w*`. It fires on the Sharpe ratio, which is a "
        "named statistic Kenneth writes about weekly. Caught on the first "
        "real document scored."),
    "t0ddharris/slopster::full-potential": (
        "Overlaps the local jarvis_voice `unlock-potential` rule, which is "
        "narrower and carries the hint."),
}


def norm_weight(family, upstream):
    key = UPSTREAM_KEY.get(family, family.replace("_", "-"))
    if key in upstream:
        return upstream[key], "upstream:avoid-ai-writing"
    if family in LOCAL_PRIOR:
        return LOCAL_PRIOR[family], "local-prior"
    return 2, "local-default"


def build():
    ex = json.load(open(EXTRACTED, encoding="utf-8"))
    upstream_weights = ex["upstream_weights"]
    families = {}
    disabled = []
    for r in ex["rules"]:
        key = "%s::%s" % (r["source"], r["id"])
        if key in LOCAL_DISABLE:
            disabled.append(dict(rule=key, reason=LOCAL_DISABLE[key],
                                 pattern=r["pattern"]))
            continue
        fam = r["family"]
        if fam not in families:
            w, prov = norm_weight(fam, upstream_weights)
            cat = "clarity" if fam in CLARITY_FAMILIES else "ai_tell"
            families[fam] = dict(weight=w, weight_provenance=prov,
                                 category=cat, cap=max(w * 3, 6), rules=[])
        families[fam]["rules"].append(dict(
            id=r["id"], kind=r["kind"], pattern=r["pattern"],
            source=r["source"], hint=r.get("hint", "")))

    families["jarvis_voice"] = dict(weight=6, weight_provenance="local-prior",
                                    category="ai_tell", cap=18, rules=[])
    for fam, rid, pat, hint in LOCAL_RULES:
        re.compile(pat, re.I)          # fail the build, never ship a bad rule
        families[fam]["rules"].append(dict(
            id=rid, kind="regex", pattern=pat, source="JARVIS/CLAUDE.md",
            hint=hint))

    for pat in EXEMPT.values():
        re.compile(pat, re.I)

    return dict(
        version=1,
        generated=None,             # filled at write time
        ratified_by_kenneth=False,
        _doc="Generated by bin/slop/build_lexicon.py from bin/slop/upstream/. "
             "Do not hand-edit: add local rules to LOCAL_RULES in the builder "
             "and regenerate, or the next upstream re-fetch silently reverts "
             "your change.",
        attribution=dict(
            sources=SOURCES,
            licenses_vendored_at="bin/slop/upstream/licenses/",
            excluded_unlicensed=[
                "sam-paech/slop-score (no LICENSE file - not copied)",
                "jalaalrd/anti-ai-slop-writing (no LICENSE file - not copied)",
            ],
            taxonomy_influence="Wikipedia:Signs of AI writing (CC BY-SA) - "
                               "cited as the common ancestor of the five "
                               "sources; no text copied.",
        ),
        scale=dict(
            _doc="Raw weighted hits are normalised per 1,000 words, then "
                 "log2-compressed and mapped to 0-100. Log compression is "
                 "upstream's choice and is right: the 40th 'delve' in a "
                 "document tells you nothing the 4th did not.",
            method="log2", full_scale_rate=60.0,
        ),
        bands=dict(
            _doc="Bands are LABELS over the 0-100 score. They are conventional "
                 "until calibrate.py measures the repo's own distribution and "
                 "rewrites them from percentiles.",
            provenance="convention",
            clean=25, watch=45, slop=65,
        ),
        limits=dict(
            _doc="Printed by score.py on every run. These are not disclaimers, "
                 "they are the operating envelope.",
            not_an_authorship_detector=(
                "This measures the density of named, published style tells. It "
                "cannot tell you who or what wrote a passage, and it must never "
                "be used to accuse anyone of anything."),
            non_native_bias=(
                "Liang et al., 'GPT detectors are biased against non-native "
                "English writers' (arXiv:2304.02819): seven commercial "
                "detectors flagged 61.3% of TOEFL essays as AI vs 5.1% of "
                "native-speaker essays. The mechanism is exactly the features "
                "used here -- L2 English genuinely has lower lexical and "
                "syntactic variance, independent of authorship. Every low-"
                "variance feature in this lexicon inherits that bias."),
            thresholds=(
                "Every threshold marked provenance:'convention' was chosen, "
                "not measured. calibrate.py replaces them with percentiles of "
                "this repo's own corpus and flips provenance to 'measured'. "
                "Read the provenance before quoting a number."),
        ),
        disabled_upstream_rules=disabled,
        exempt=EXEMPT,
        structural=STRUCTURAL,
        context_only=CONTEXT_ONLY,
        families=families,
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()

    lex = build()
    nrules = sum(len(f["rules"]) for f in lex["families"].values())
    bysrc = Counter(r["source"] for f in lex["families"].values()
                    for r in f["rules"])
    byprov = Counter(f["weight_provenance"] for f in lex["families"].values())

    print("families      : %d" % len(lex["families"]))
    print("rules         : %d" % nrules)
    print("structural    : %d" % len(lex["structural"]))
    print("exemptions    : %d" % len(lex["exempt"]))
    print("disabled      : %d upstream rule(s) overridden locally"
          % len(lex["disabled_upstream_rules"]))
    print("by source     : %s" % dict(bysrc))
    print("weight source : %s" % dict(byprov))

    if not a.write:
        print("\n(report only - pass --write to regenerate lexicon.json)")
        return 0

    try:
        rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"],
                             capture_output=True, text=True,
                             cwd=HERE).stdout.strip() or "unknown"
    except Exception:
        rev = "unknown"
    from _lib import TODAY
    lex["generated"] = dict(date=TODAY, repo_rev=rev,
                            builder="bin/slop/build_lexicon.py")
    write_json_atomic(LEXICON, lex)
    print("\nwrote %s" % LEXICON)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
