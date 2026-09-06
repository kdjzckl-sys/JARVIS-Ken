"""Score a piece of writing for slop. Deterministic, offline, Class C.

  python bin/slop/score.py <file> [<file> ...]
  python bin/slop/score.py --stdin < draft.md
  python bin/slop/score.py <file> --json
  python bin/slop/score.py <file> --max 45        # exit 1 if over -- gate mode
  python bin/slop/score.py <file> --fix           # print the rewrite checklist

WHAT THE NUMBER MEANS

  0-100, computed from (a) the density of 646 named tells drawn from six MIT
  sources and (b) 11 structural features. Rate is per 1,000 words and
  log2-compressed, so a 200-word post and a 4,000-word brief are comparable and
  the 40th "delve" does not count as much as the 4th.

WHAT IT DOES NOT MEAN

  It is not an authorship verdict. See lexicon.limits -- printed on every run --
  and in particular the non-native-English bias finding, which applies directly
  to the low-variance features here.

THE TWO NUMBERS ARE SEPARATE ON PURPOSE

  SLOP is machine-style evidence. WORDINESS is prose bloat ("utilize", "in order
  to"). Merging them would let a clarity nit push a document toward an
  "AI-written" reading, which is a lie the tool would tell fluently. Upstream
  avoid-ai-writing draws the same line in its own weight table.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import (defang, extract_prose, load_lexicon, paragraphs,  # noqa: E402
                  per_1k, read_text, sentences, words)

MATTR_WINDOW = 50

# Below this, a per-1,000-word rate is arithmetic, not a measurement: one hit in
# a 31-word caption extrapolates to 32 hits per 1k and pins the score at 100.
# Seen on the first archived Instagram post scored. The denominator is floored
# rather than the document refused, so short posts -- which is most of what
# Kenneth publishes -- still get a usable number, and `short_document` says the
# floor was applied so nobody quotes the score as if it were dense evidence.
MIN_WORDS_FOR_RATE = 150


# --- compiled rule set ------------------------------------------------------

class RuleSet:
    """Compiles the lexicon once. Phrase rules in a family are fused into ONE
    alternation so a 948-document calibration pass is seconds, not minutes."""

    def __init__(self, lex):
        self.lex = lex
        self.families = {}
        self.exempt = {k: re.compile(v, re.I) for k, v in lex["exempt"].items()}
        for fam, spec in lex["families"].items():
            phrases, regexes = [], []
            for r in spec["rules"]:
                if r["kind"] == "phrase":
                    phrases.append(r)
                elif r["kind"] == "literal":
                    regexes.append((r, re.compile(re.escape(r["pattern"]))))
                else:
                    try:
                        regexes.append((r, re.compile(r["pattern"], re.I)))
                    except re.error:
                        continue
            fused = None
            lookup = {}
            if phrases:
                alts = []
                for r in phrases:
                    p = re.escape(r["pattern"]).replace(r"\ ", r"\s+")
                    alts.append(p)
                    lookup[r["pattern"].lower()] = r["id"]
                # Word boundaries only where the phrase starts/ends with a word
                # character; "e.g." and "-ly" would never match otherwise.
                fused = re.compile(r"(?<!\w)(?:%s)(?!\w)" % "|".join(alts), re.I)
            self.families[fam] = dict(spec=spec, fused=fused, lookup=lookup,
                                      regexes=regexes)

    def scan(self, text):
        """Return {family: [(rule_id, matched_text, position)]} plus an
        exemption tally. `text` must already be defanged."""
        hits = defaultdict(list)
        exempted = Counter()
        for fam, comp in self.families.items():
            if comp["fused"] is not None:
                for m in comp["fused"].finditer(text):
                    got = m.group(0)
                    rid = comp["lookup"].get(re.sub(r"\s+", " ", got.lower()),
                                             got.lower())
                    if self._is_exempt(text, m, rid, got):
                        exempted[rid] += 1
                        continue
                    hits[fam].append((rid, got, m.start()))
            for r, rx in comp["regexes"]:
                for m in rx.finditer(text):
                    got = m.group(0)
                    if self._is_exempt(text, m, r["id"], got):
                        exempted[r["id"]] += 1
                        continue
                    hits[fam].append((r["id"], got, m.start()))
        return hits, exempted

    def _is_exempt(self, text, m, rid, got):
        """A hit is dropped if an exemption regex matches the surrounding
        window. Exemptions are keyed by the word they protect, so the check is
        cheap: only consult one if the hit text contains its key."""
        low = got.lower()
        for key, rx in self.exempt.items():
            if key in low or key in rid:
                lo = max(0, m.start() - 40)
                hi = min(len(text), m.end() + 40)
                if rx.search(text[lo:hi]):
                    return True
        return False


# --- structural features ----------------------------------------------------

EM_DASH_RE = re.compile(r"—")
SMART_GLYPHS = {"curly_dq": "“”", "curly_sq": "‘’", "ellipsis": "…",
                "em_dash": "—", "en_dash": "–"}
TRICOLON_RE = re.compile(
    r"\b[\w'-]+,\s+[\w'-]+,?\s+and\s+[\w'-]+\b", re.I)
HEADER_RE = re.compile(r"^[ \t]*#{1,6}[ \t]+(.+?)[ \t]*$", re.M)
EMOJI_BULLET_RE = re.compile(
    r"^[ \t]*(?:[\U0001F300-\U0001FAFF✀-➿☀-⛿]|✅|✔|→|🚀)",
    re.M)
HASHTAG_RE = re.compile(r"(?<!\w)#[A-Za-z][A-Za-z0-9_]{1,30}\b")
VOWEL_GROUP_RE = re.compile(r"[aeiouy]+")


def cv(values):
    """Coefficient of variation. Returns None below 3 samples -- a CV over two
    sentences is not a measurement, and reporting one as if it were is how a
    threshold gets crossed by a two-line document."""
    vals = [v for v in values if v > 0]
    if len(vals) < 3:
        return None
    mean = sum(vals) / len(vals)
    if mean == 0:
        return None
    var = sum((v - mean) ** 2 for v in vals) / len(vals)
    return round(math.sqrt(var) / mean, 4)


def mattr(toks, window=MATTR_WINDOW):
    """Moving-average type-token ratio (Covington & McFall 2010). Length-stable,
    unlike raw TTR, which falls mechanically with document length and therefore
    measures size rather than vocabulary."""
    toks = [t.lower() for t in toks]
    if len(toks) < window:
        return round(len(set(toks)) / len(toks), 4) if toks else None
    ratios = []
    for i in range(len(toks) - window + 1):
        ratios.append(len(set(toks[i:i + window])) / window)
    return round(sum(ratios) / len(ratios), 4)


def syllables(word):
    w = word.lower().strip("'’-")
    if not w:
        return 0
    n = len(VOWEL_GROUP_RE.findall(w))
    if w.endswith("e") and n > 1 and not w.endswith(("le", "ee", "ye")):
        n -= 1
    return max(1, n)


def anaphora_runs(sents):
    """Count runs of 3+ consecutive sentences opening with the same word."""
    firsts = []
    for s in sents:
        w = words(s)
        firsts.append(w[0].lower() if w else "")
    runs, i = 0, 0
    while i < len(firsts):
        j = i
        while j + 1 < len(firsts) and firsts[j + 1] == firsts[i] and firsts[i]:
            j += 1
        if j - i + 1 >= 3:
            runs += 1
        i = j + 1
    return runs


def distinct_n(toks, n=2):
    if len(toks) < n + 1:
        return None
    grams = [tuple(t.lower() for t in toks[i:i + n])
             for i in range(len(toks) - n + 1)]
    return round(len(set(grams)) / len(grams), 4)


def structural_features(raw, prose, toks, sents, paras, profile=None):
    """Every value here is computed on RAW or PROSE deliberately: punctuation
    features need the original glyphs (defanging would erase the em dash before
    it is counted), text features need the stripped prose."""
    nw = len(toks)
    feats = {}
    feats["em_dash_rate"] = per_1k(len(EM_DASH_RE.findall(raw)), nw)
    feats["sentence_length_cv"] = cv([len(words(s)) for s in sents])
    feats["paragraph_length_cv"] = cv([len(words(p)) for p in paras])
    feats["mattr"] = mattr(toks)
    feats["tricolon"] = per_1k(len(TRICOLON_RE.findall(prose)), nw)
    feats["anaphora"] = per_1k(anaphora_runs(sents), nw)

    heads = HEADER_RE.findall(raw)
    if heads:
        tc = sum(1 for h in heads if _is_title_case(h))
        feats["title_case_header"] = round(tc / len(heads), 4)
    else:
        feats["title_case_header"] = None

    feats["smart_punct_signature"] = float(
        sum(1 for _, gl in SMART_GLYPHS.items() if any(g in raw for g in gl)))
    feats["hashtag_stuff"] = float(len(HASHTAG_RE.findall(raw)))
    feats["emoji_bullets"] = float(len(EMOJI_BULLET_RE.findall(raw)))
    feats["fleet_delta"] = burrows_delta(toks, profile) if profile else None
    return feats


def _is_title_case(header):
    ws = [w for w in re.findall(r"[A-Za-z][A-Za-z'-]*", header)]
    if len(ws) < 3:
        return False
    minor = {"a", "an", "the", "and", "or", "but", "for", "of", "to", "in",
             "on", "at", "by", "as", "is", "vs"}
    caps = sum(1 for w in ws[1:] if w[0].isupper() or w.lower() in minor)
    return caps == len(ws) - 1


FUNCTION_WORDS = [
    "the", "of", "and", "to", "a", "in", "that", "is", "was", "it", "for",
    "as", "with", "but", "on", "be", "at", "by", "this", "not", "are", "or",
    "from", "an", "they", "which", "you", "were", "we", "there", "been",
    "their", "has", "would", "will", "what", "so", "up", "out", "if", "about",
    "who", "them", "then", "these", "into", "than", "its", "also", "when",
    "more", "no", "just", "only", "over", "such", "how", "any", "our", "may",
]


def function_word_profile(token_lists):
    """Mean and sd of each function word's per-1k rate across a corpus. This is
    the reference half of Burrows' Delta; without it fleet_delta is inert."""
    rates = defaultdict(list)
    for toks in token_lists:
        if len(toks) < 100:
            continue
        low = [t.lower() for t in toks]
        c = Counter(low)
        for fw in FUNCTION_WORDS:
            rates[fw].append(1000.0 * c[fw] / len(low))
    prof = {}
    for fw, vals in rates.items():
        if len(vals) < 10:
            continue
        mean = sum(vals) / len(vals)
        var = sum((v - mean) ** 2 for v in vals) / len(vals)
        prof[fw] = dict(mean=round(mean, 4), sd=round(math.sqrt(var), 4))
    return dict(n_docs=len(token_lists), words=prof)


def burrows_delta(toks, profile):
    """Mean absolute z-difference on function-word rates vs the reference
    profile (Burrows 2002). LOW delta = writes like the reference corpus."""
    if not profile or not profile.get("words") or len(toks) < 100:
        return None
    low = [t.lower() for t in toks]
    c = Counter(low)
    zs = []
    for fw, st in profile["words"].items():
        if st["sd"] <= 0:
            continue
        rate = 1000.0 * c[fw] / len(low)
        zs.append(abs((rate - st["mean"]) / st["sd"]))
    return round(sum(zs) / len(zs), 4) if zs else None


# --- scoring ----------------------------------------------------------------

def score_text(raw, rules, profile=None, baseline=None):
    lex = rules.lex
    prose = extract_prose(raw)
    toks = words(prose)
    sents = sentences(prose)
    paras = paragraphs(prose)
    nw = len(toks)

    hits, exempted = rules.scan(defang(prose))

    fam_detail, slop_pts, clarity_hits = {}, 0.0, 0
    for fam, hl in hits.items():
        spec = lex["families"][fam]
        is_clarity = spec.get("category") == "clarity"
        raw_pts = len(hl) * spec["weight"]
        # A clarity family carries ZERO points, not "points we remember not to
        # add". Storing a non-zero number on it is a footgun: any downstream
        # consumer that sums families[*].points -- a dashboard, a gate, a future
        # reweighter -- would silently fold wordiness into an authorship claim.
        pts = 0.0 if is_clarity else min(raw_pts, spec["cap"])
        top = Counter(h[0] for h in hl).most_common(4)
        fam_detail[fam] = dict(category=spec.get("category", "ai_tell"),
                               n=len(hl), weight=spec["weight"],
                               points=pts,
                               capped=(not is_clarity) and raw_pts > spec["cap"],
                               examples=[h[1] for h in hl[:4]], top_rules=top)
        if is_clarity:
            clarity_hits += len(hl)
        else:
            slop_pts += pts

    feats = structural_features(raw, prose, toks, sents, paras, profile)
    struct_detail = {}
    for name, spec in lex["structural"].items():
        val, thr = feats.get(name), spec.get("threshold")
        fired, pts = False, 0.0
        if val is not None and thr is not None:
            if spec["direction"] == "above" and val > thr:
                fired = True
                pts = min(spec["weight"] * (val / thr), spec["cap"])
            elif spec["direction"] == "below" and val < thr:
                fired = True
                ratio = (thr - val) / thr if thr else 0
                pts = min(spec["weight"] * (1 + ratio), spec["cap"])
        struct_detail[name] = dict(value=val, threshold=thr, fired=fired,
                                   points=round(pts, 2),
                                   provenance=spec.get("provenance"))
        slop_pts += pts

    denom = max(nw, MIN_WORDS_FOR_RATE)
    rate = 1000.0 * slop_pts / denom if nw else 0.0
    full = lex["scale"]["full_scale_rate"]
    score = 0.0 if rate <= 0 else min(
        100.0, 100.0 * math.log2(1 + rate) / math.log2(1 + full))

    b = lex["bands"]
    band = ("clean" if score < b["clean"] else
            "watch" if score < b["watch"] else
            "slop" if score < b["slop"] else "heavy")

    return dict(
        score=round(score, 1), band=band, words=nw, sentences=len(sents),
        short_document=nw < MIN_WORDS_FOR_RATE,
        paragraphs=len(paras), slop_points=round(slop_pts, 2),
        points_per_1k=round(rate, 2), clarity_hits=clarity_hits,
        exempted=sum(exempted.values()), exempted_detail=dict(exempted),
        families=fam_detail, structural=struct_detail,
        context=dict(
            flesch_kincaid_grade=_fk(toks, sents),
            distinct_2=distinct_n(toks, 2),
            avg_sentence_words=round(nw / len(sents), 1) if sents else None),
        bands_provenance=b.get("provenance"),
        fleet_percentile=fleet_percentile(score, baseline),
    )


def fleet_percentile(score, baseline):
    """Where this score sits in the fleet's own distribution.

    A raw 0-100 is not interpretable on its own -- 65 is only meaningful next to
    what the other 918 documents scored. "Sloppier than 62% of what the fleet
    writes" is a sentence somebody can act on; "65.0" is not. Interpolates
    between the stored percentiles, so it degrades to None rather than lying
    when the baseline is missing.
    """
    ag = ((baseline or {}).get("corpora", {}) or {}).get("agents", {})
    dist = ag.get("score") or {}
    pts = sorted((int(k[1:]), v) for k, v in dist.items()
                 if k.startswith("p") and isinstance(v, (int, float)))
    if len(pts) < 2:
        return None
    if score <= pts[0][1]:
        return pts[0][0]
    if score >= pts[-1][1]:
        return pts[-1][0]
    for (p0, v0), (p1, v1) in zip(pts, pts[1:]):
        if v0 <= score <= v1:
            if v1 == v0:
                return p1
            return round(p0 + (p1 - p0) * (score - v0) / (v1 - v0))
    return None


def _fk(toks, sents):
    if not toks or not sents:
        return None
    syl = sum(syllables(t) for t in toks)
    return round(0.39 * (len(toks) / len(sents))
                 + 11.8 * (syl / len(toks)) - 15.59, 2)


# --- reporting --------------------------------------------------------------

BAR = "-" * 66


def render(path, r, lex, verbose=False, fix=False):
    out = []
    out.append(BAR)
    fp = r.get("fleet_percentile")
    pct_s = ("  p%d vs fleet" % fp) if fp is not None else ""
    out.append("%-40s SLOP %5.1f  [%s]%s"
               % (path[-40:], r["score"], r["band"], pct_s))
    out.append("%d words / %d sentences   %.2f pts per 1k words%s"
               % (r["words"], r["sentences"], r["points_per_1k"],
                  "   SHORT (rate floored at %d words)" % MIN_WORDS_FOR_RATE
                  if r["short_document"] else ""))
    if not str(r["bands_provenance"] or "").startswith("measured"):
        out.append("bands are CONVENTION, not measured -- run calibrate.py")
    out.append(BAR)

    fams = sorted((f for f in r["families"].items()
                   if f[1]["category"] == "ai_tell" and f[1]["points"] > 0),
                  key=lambda kv: -kv[1]["points"])
    if fams:
        out.append("TELLS")
        for name, d in fams[: (99 if verbose else 8)]:
            ex = ", ".join(repr(e) for e in d["examples"][:3])
            cap = " (capped)" if d["capped"] else ""
            out.append("  %-26s %2d hit  %4.1f pts%s  %s"
                       % (name, d["n"], d["points"], cap, ex))
    else:
        out.append("TELLS  none")

    fired = [(n, d) for n, d in r["structural"].items() if d["fired"]]
    if fired:
        out.append("STRUCTURE")
        for name, d in sorted(fired, key=lambda kv: -kv[1]["points"]):
            mark = ("" if str(d["provenance"] or "").startswith("measured")
                    else "  [thr:conv]")
            out.append("  %-26s %-9s vs %-7s %4.1f pts%s"
                       % (name, d["value"], d["threshold"], d["points"], mark))

    if r["clarity_hits"]:
        cl = sorted((f for f in r["families"].items()
                     if f[1]["category"] == "clarity"),
                    key=lambda kv: -kv[1]["n"])
        out.append("WORDINESS  %d hits (reported, NOT scored)" % r["clarity_hits"])
        for name, d in cl[:4]:
            out.append("  %-26s %2d  %s" % (name, d["n"],
                       ", ".join(repr(e) for e in d["examples"][:3])))

    c = r["context"]
    out.append("CONTEXT  FK grade %s | distinct-2 %s | avg sentence %s words"
               % (c["flesch_kincaid_grade"], c["distinct_2"],
                  c["avg_sentence_words"]))
    if r["exempted"]:
        out.append("EXEMPT   %d hit(s) dropped as domain terms: %s"
                   % (r["exempted"], dict(list(r["exempted_detail"].items())[:6])))

    if fix:
        out.append(BAR)
        out.append("REWRITE CHECKLIST")
        for name, d in fams[:10]:
            hint = ""
            for rr in lex["families"][name]["rules"]:
                if rr["id"] == d["top_rules"][0][0] and rr.get("hint"):
                    hint = " -- " + rr["hint"]
                    break
            out.append("  [ ] %s (%d)%s" % (name, d["n"], hint))
        for name, d in fired:
            out.append("  [ ] %s: %s (want %s %s)"
                       % (name, d["value"],
                          "<" if lex["structural"][name]["direction"] == "above"
                          else ">", d["threshold"]))
    return "\n".join(out)


def limits_notice(lex):
    lim = lex["limits"]
    return ("\n" + BAR + "\nWHAT THIS IS NOT\n  " +
            lim["not_an_authorship_detector"].replace(". ", ".\n  ") +
            "\n  " + lim["non_native_bias"].split(": ")[0] + ".\n" + BAR)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--stdin", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--max", type=float, default=None,
                    help="gate mode: exit 1 if any input scores above this")
    ap.add_argument("--fix", action="store_true", help="print rewrite checklist")
    ap.add_argument("-v", "--verbose", action="store_true")
    ap.add_argument("--lexicon", default=None)
    ap.add_argument("--no-limits", action="store_true")
    a = ap.parse_args()

    lex = load_lexicon(a.lexicon)
    rules = RuleSet(lex)

    from _lib import BASELINE, read_json
    base = read_json(BASELINE) or {}
    profile = base.get("function_word_profile")

    items = []
    if a.stdin:
        items.append(("<stdin>", sys.stdin.read()))
    for p in a.paths:
        if not os.path.exists(p):
            print("no such file: %s" % p, file=sys.stderr)
            return 2
        items.append((p, read_text(p)))
    if not items:
        ap.print_help()
        return 2

    results = []
    for path, raw in items:
        r = score_text(raw, rules, profile, base)
        r["path"] = path
        results.append(r)

    if a.json:
        print(json.dumps(results if len(results) > 1 else results[0],
                         indent=2, ensure_ascii=False))
    else:
        for r in results:
            print(render(r["path"], r, lex, a.verbose, a.fix))
        if not a.no_limits:
            print(limits_notice(lex))

    if a.max is not None:
        worst = max(r["score"] for r in results)
        if worst > a.max:
            print("\nGATE FAIL: %.1f > %.1f" % (worst, a.max), file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
