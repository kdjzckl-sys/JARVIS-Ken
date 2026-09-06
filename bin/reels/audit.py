#!/usr/bin/env python3
"""
Reel corpus audit - deterministic, Class C (no LLM, no keys, no network).

Measures the produced reel corpus in areas/reels/queue against the rules the
fleet already wrote down (areas/alt-ego/ig-format-spec.md), plus structural
properties the spec never covered (hook-skeleton collapse, shipping rate).

This is the MEASUREMENT half of the reels learning layer. It does not judge
taste; it counts things that are true or false about each spec.json.

Usage:
  python bin/reels/audit.py                 # summary
  python bin/reels/audit.py --json <path>   # machine-readable, for the ledger
  python bin/reels/audit.py --brand altego  # filter
"""
import json, re, sys, os, argparse, collections, statistics

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
QUEUE = os.path.join(ROOT, "areas", "reels", "queue")

# ---------------------------------------------------------------- spec rules
# From areas/alt-ego/ig-format-spec.md. Alt. Ego rules are authored; Auctus has
# no equivalent spec on disk, so its rows are measured and reported but only the
# brand-agnostic rules are scored as pass/fail.
HOOK_MAX_WORDS = 9          # alt-ego spec: "Hook length: <=9 words"
TAG_COUNT = 4               # "Exactly 4 tags per post"
ABOVE_FOLD_MAX = 125        # IG truncates ~125 chars; spec targets 110-118

# ------------------------------------------------------- renderer constants
# Read from jarvis-reels/src/schema.ts and src/shared.tsx. These are facts about
# the pipeline, not preferences. RisingText staggers word i by STAGGER_FRAMES*i,
# so a hook whose word count exceeds the intro window is physically truncated.
FPS = 30
INTRO_SECONDS = 3.0
OUTRO_SECONDS = 2.4
STAT_SECONDS = 4.8
QUOTE_SECONDS = 4.4
DEFAULT_SPC = 2.6
STAGGER_FRAMES = 3          # shared.tsx: spring({ frame: frame - delay - i * step })
INTRO_FRAMES = int(round(INTRO_SECONDS * FPS))
OUTRO_FRAMES = int(round(OUTRO_SECONDS * FPS))
# last word index whose animation even BEGINS before the intro cuts away
MAX_WORDS_ONSCREEN = (INTRO_FRAMES - 1) // STAGGER_FRAMES + 1
MAX_OUTRO_WORDS = (OUTRO_FRAMES - 1) // STAGGER_FRAMES + 1

# ---------------------------------------------------------------- readability
# A scene's duration is not its reading time. Subtract the entrance (now capped
# at MAX_ENTRANCE_FRAMES by RisingText) and the exit blend, and what remains is
# the window a viewer actually has to read.
#
# 250 wpm is comfortable silent reading; on-screen scanning while a video plays
# is at or below that, so it is used as a ceiling, not a target. Measured before
# the 2026-08-25 fix: median EFFECTIVE 735 wpm (Auctus) and 804 (Alt. Ego), with
# 95% and 97% of scenes over the ceiling.
MAX_ENTRANCE_FRAMES = 12    # shared.tsx RisingText.maxEntranceFrames
TRANSITION_FRAMES = 8       # shared.tsx: export const TRANSITION = 8
READ_WPM = 250


def read_window(scene_seconds):
    """Seconds actually available to read, after entrance and exit."""
    return max(scene_seconds - MAX_ENTRANCE_FRAMES / float(FPS) - TRANSITION_FRAMES / float(FPS), 0.1)


def word_budget(scene_seconds):
    """Words a scene of this length can carry at READ_WPM."""
    return int(read_window(scene_seconds) * READ_WPM / 60.0)


MAX_CARD_SECONDS = 8.0      # schema.ts MAX_CARD_SECONDS


def readable_seconds(text, authored):
    """Mirror of schema.ts readableSeconds(): a scene grows to fit its text.

    Must track the TS implementation exactly — if these drift, the audit reports
    durations the renderer does not produce.
    """
    n = len(words(text))
    if not n:
        return authored
    needed = (n / float(READ_WPM)) * 60.0 + (MAX_ENTRANCE_FRAMES + TRANSITION_FRAMES) / float(FPS)
    return min(max(authored, needed), MAX_CARD_SECONDS)
MASS_GENERIC = set(["motivation", "mindset", "success", "inspiration",
                    "brotherhood", "entrepreneur", "hustle", "business",
                    "ai", "marketing"])
ALTEGO_BRANDED = set(["altego", "identityintelligence", "altdotego"])
AUCTUS_BRANDED = set(["auctus", "auctussystemsandops", "auctussystems"])

# --------------------------------------------------------------- archetypes
# The spec's A-F taxonomy, plus the structural distinction the taxonomy never
# named: NEGATION-REFRAME ("X isn't Y. It's Z."). The corpus is dominated by it.
# Whether an instance is A or E depends on its SUBJECT, which is the whole
# ranking question -- second person implies a relationship (drives sends);
# third-person/category invites an argument (drives comments).
NEGATION = re.compile(
    r"\b(?:isn't|is not|aren't|are not|doesn't|does not|don't|do not|can't|cannot|"
    r"won't|will not|never|no longer|not just|neither)\b", re.I)
# a reframe clause: a second sentence/clause that asserts the replacement
REFRAME = re.compile(
    r"[.?!;]\s*\S|\b(?:it's|it is|that's|that is|but|however|instead)\b", re.I)
SECOND_PERSON = re.compile(r"\b(?:you|you're|your|yours|yourself)\b", re.I)

ARCHETYPES = [
    ("C", "number/stat", re.compile(
        r"^\s*(?:[\$€£]\s*[\d,]+|\d[\d,]*(?:\.\d+)?\s*"
        r"(?:%|percent|hrs?|hours?|minutes?|mins?|days?|weeks?|months?|years?|x\b))", re.I)),
    ("D", "POV/identity", re.compile(r"^\s*(?:pov\b|imagine\b|picture\b)", re.I)),
    ("F", "future-pace", re.compile(
        r"\bwhat would\b|\bwhat if\b|\bimagine if\b|\bin (?:6|six|12|twelve) months\b", re.I)),
    ("B", "self-revelation", re.compile(
        r"\b(?:told me|taught me|i (?:learned|realized|found out)|something true about)\b", re.I)),
]


def classify_hook(hook):
    """Return (code, name). Negation-reframe is resolved by subject: second
    person -> A (send-native), category/third person -> E (argue-native)."""
    h = hook or ""
    for code, name, rx in ARCHETYPES:
        if rx.search(h):
            return code, name
    if NEGATION.search(h):
        if SECOND_PERSON.search(h):
            return ("A", "2nd-person negation-reframe") if REFRAME.search(h) \
                else ("A-", "2nd-person accusation, no reframe")
        return ("E", "category negation (enemy)")
    # A2 is an addition to the spec's A-F taxonomy, not part of it. A plain
    # second-person statement of the reader's own situation ("Your GC invoice is
    # waiting on someone's handwriting") carries no negation, so A/E cannot see
    # it -- yet it is second-person and self-identifying, which is the property
    # that matters for sends. Reported separately from A so the distinction
    # stays visible rather than being quietly folded into the send-native count.
    if SECOND_PERSON.search(h):
        return "A2", "2nd-person statement"
    return "-", "unclassified"

SEND_VERB = re.compile(r"\bsend (?:this|it)\b", re.I)
SAVE_VERB = re.compile(r"\bsave (?:this|it)\b", re.I)
COMMENT_VERB = re.compile(r"\bcomment\b", re.I)
FOLLOW_BAIT = re.compile(r"\bfollow for more\b", re.I)
# spec: send clause must name a RELATIONSHIP, not a number
RELATIONSHIP = re.compile(
    r"\bto the (?:one|person|friend|guy|man|founder|operator|owner)\b|"
    r"\bto your\b|\bto one of your\b", re.I)
# Must mirror extractCtaKeyword() in jarvis-ui/apps/web/lib/performance.ts, which
# is what actually writes cta_keyword at post time. An earlier version of this
# regex required parentheses -- `(//workflow)` -- while production accepted a bare
# `//workflow`, so the audit reported 0/11 attributable on reels whose keywords
# production would have extracted fine. An audit stricter than the thing it audits
# reports failures that do not exist.
KEYWORD_RX = re.compile(r"(?:^|[^:\w/])//([A-Za-z0-9][A-Za-z0-9_-]*)")
KEYWORD_QUOTED_RX = re.compile(
    r"\b(?:reply|comment|dm|text)\s+[\"']([A-Za-z0-9][A-Za-z0-9_-]*)[\"']", re.I)


def extract_keyword(*texts):
    """Caption first, then outro — the same precedence logPostedReel uses."""
    for t in texts:
        m = KEYWORD_RX.search(t or "")
        if m:
            return m.group(1).lower()
        m = KEYWORD_QUOTED_RX.search(t or "")
        if m:
            return m.group(1).lower()
    return ""


def words(s):
    return [w for w in re.split(r"\s+", (s or "").strip()) if w]


def hook_skeleton(hook):
    """Normalize a hook to its structural skeleton so template-collapse is visible.
    Numbers -> #, money -> $, lowercase, punctuation stripped, first 12 tokens."""
    s = (hook or "").lower()
    s = re.sub(r"[\$€£]\s*[\d,]+(?:\.\d+)?", " $ ", s)
    s = re.sub(r"\b\d[\d,]*(?:\.\d+)?\b", " # ", s)
    s = re.sub(r"[^a-z#\$\s]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return " ".join(s.split()[:12])


def outro_kind(outro):
    o = outro or ""
    ms, mv, mc = SEND_VERB.search(o), SAVE_VERB.search(o), COMMENT_VERB.search(o)
    if ms and mv:
        return "send-first" if ms.start() < mv.start() else "save-first"
    if ms:
        return "send-only"
    if mc:
        return "comment-bait"
    if mv:
        return "save-only(DEAD RULE)"
    if FOLLOW_BAIT.search(o):
        return "follow-bait"
    return "none/other"


def analyze(rid, spec, status, path):
    brand = (spec.get("brand") or status.get("brand") or "?").lower()
    hook = spec.get("hook") or ""
    caption = spec.get("caption") or status.get("caption") or ""
    tags = [str(t).lstrip("#").lower()
            for t in (spec.get("hashtags") or status.get("hashtags") or [])]
    outro = spec.get("outro") or ""
    cards = spec.get("cards") or ([spec["stat"]] if isinstance(spec.get("stat"), dict) else [])
    spc = spec.get("secondsPerCard") or 0
    branded_set = ALTEGO_BRANDED if brand == "altego" else AUCTUS_BRANDED
    code, aname = classify_hook(hook)
    above_fold = caption.split("\n")[0] if caption else ""
    n_branded = sum(1 for t in tags if t in branded_set)
    # caption first, then outro — mirrors logPostedReel's precedence exactly
    cta_kw = extract_keyword(caption, outro)

    # ---- renderer truth: how much of the hook is ever on screen
    nw = len(words(hook))
    shown = min(nw, MAX_WORDS_ONSCREEN)
    last_word_frame = STAGGER_FRAMES * max(nw - 1, 0)
    ow = len(words(outro))

    # ---- scenes, at the durations the renderer will actually give them.
    # schema.ts readableSeconds() grows a scene to fit its own text, so a scene's
    # length is derived, not authored. Mirror that here or the audit reports
    # durations the renderer does not produce.
    tmpl = spec.get("template", "?")
    scenes = []
    if tmpl == "stat" and isinstance(spec.get("stat"), dict):
        lab = spec["stat"].get("label") or ""
        scenes.append((lab, readable_seconds(lab, STAT_SECONDS)))
    elif tmpl == "quote" and isinstance(spec.get("quote"), dict):
        q = spec["quote"]
        scenes.append((q.get("text") or q.get("label") or "", QUOTE_SECONDS))
    for c in cards:
        if isinstance(c, dict) and c.get("text"):
            t = c["text"] + ((" " + c["sub"]) if c.get("sub") else "")
            scenes.append((t, readable_seconds(t, spc or DEFAULT_SPC)))

    if scenes:
        body = sum(s for _, s in scenes)
    elif tmpl == "quote":
        body = QUOTE_SECONDS
    else:
        body = (spc or DEFAULT_SPC) * max(len(cards), 1)
    # The outro grows to fit its own text too, as of 2026-09-05. It was the last
    # fixed scene: at 2.4s it carried 7 words, and the IG spec mandated
    # send-first CTA is ~21. Mirror schema.ts outroSeconds() or the audit reports
    # a duration the renderer does not produce.
    outro_secs = readable_seconds(outro, OUTRO_SECONDS)
    total = round(INTRO_SECONDS + body + outro_secs, 1)
    # a scene pinned at the cap is one whose text needs cutting, not more time
    capped = sum(1 for _, s in scenes if s >= MAX_CARD_SECONDS - 1e-6)
    # the hook is a scene too, and the most important one
    hook_wpm = (nw / read_window(INTRO_SECONDS)) * 60.0 if nw else 0.0
    scene_wpm = [(len(words(t)) / read_window(s)) * 60.0 for t, s in scenes if words(t)]
    # readable_seconds() lands a grown scene at exactly READ_WPM, which float
    # arithmetic renders as 250.00000000000003. Tolerate half a wpm so a scene
    # the renderer just fixed is not reported as still broken.
    over = [w for w in scene_wpm if w > READ_WPM + 0.5]

    return {
        "id": rid,
        "brand": brand,
        "template": spec.get("template", "?"),
        "status": status.get("status", "?"),
        "platforms": status.get("platforms", []),
        "has_mp4": os.path.exists(os.path.join(path, "reel.mp4")),
        "hook": hook,
        "hook_words": len(words(hook)),
        "hook_chars": len(hook),
        "hook_over_limit": len(words(hook)) > HOOK_MAX_WORDS,
        "archetype": code,
        "archetype_name": aname,
        "skeleton": hook_skeleton(hook),
        "n_cards": len(cards),
        "body_seconds": round(body, 1),
        "total_seconds": total,
        "hook_words_shown": shown,
        "hook_words_cut": nw - shown,
        "hook_truncated": nw > MAX_WORDS_ONSCREEN,
        "hook_last_word_frame": last_word_frame,
        "hook_resolve_seconds": round(last_word_frame / float(FPS), 2),
        "outro_words": ow,
        "outro_seconds": round(outro_secs, 2),
        "outro_budget": word_budget(OUTRO_SECONDS),
        "outro_grew": outro_secs > OUTRO_SECONDS + 1e-6,
        "outro_truncated": outro_secs >= MAX_CARD_SECONDS - 1e-6,
        "hook_wpm": round(hook_wpm),
        "hook_budget": word_budget(INTRO_SECONDS),
        "hook_over_budget": nw > word_budget(INTRO_SECONDS),
        "n_scenes": len(scene_wpm),
        "worst_scene_wpm": round(max(scene_wpm)) if scene_wpm else 0,
        "scenes_over_budget": len(over),
        "scenes_capped": capped,
        "readable": (not over) and hook_wpm <= READ_WPM + 0.5,
        "outro": outro,
        "outro_kind": outro_kind(outro),
        "n_tags": len(tags),
        "tags": tags,
        "tag_count_ok": len(tags) == TAG_COUNT,
        "n_branded": n_branded,
        "branded_ok": n_branded == 1,
        "mass_generic": [t for t in tags if t in MASS_GENERIC],
        "above_fold_chars": len(above_fold),
        "above_fold_ok": 0 < len(above_fold) <= ABOVE_FOLD_MAX,
        "caption_chars": len(caption),
        "cta_keyword": cta_kw,
    }


def load():
    rows = []
    if not os.path.isdir(QUEUE):
        return rows
    for d in sorted(os.listdir(QUEUE)):
        p = os.path.join(QUEUE, d)
        if not os.path.isdir(p):
            continue
        spec_p = os.path.join(p, "spec.json")
        status_p = os.path.join(p, "status.json")
        if not os.path.exists(spec_p):
            continue
        try:
            spec = json.load(open(spec_p, encoding="utf-8-sig"))
        except Exception as e:
            rows.append({"id": d, "error": "spec unreadable: %s" % e})
            continue
        status = {}
        if os.path.exists(status_p):
            try:
                status = json.load(open(status_p, encoding="utf-8-sig"))
            except Exception:
                pass
        rows.append(analyze(d, spec, status, p))
    return rows


def pct(n, d):
    return ("%5.1f%%" % (100.0 * n / d)) if d else "  n/a"


def report(rows, brands=None):
    bad = [r for r in rows if "error" in r]
    rows = [r for r in rows if "error" not in r]
    if brands:
        rows = [r for r in rows if r["brand"] in brands]
    if not rows:
        print("no reels found")
        return

    print("=" * 78)
    print("REEL CORPUS AUDIT".center(78))
    print("=" * 78)

    st = collections.Counter(r["status"] for r in rows)
    print("\nCORPUS: %d reels   |   rendered mp4 on disk: %d   |   unreadable specs: %d"
          % (len(rows), sum(1 for r in rows if r["has_mp4"]), len(bad)))
    print("\nSTATUS FUNNEL")
    for k in ["draft", "rendering", "rendered", "render_failed",
              "changes_requested", "approved", "posted"]:
        if st.get(k, 0) or k in ("approved", "posted"):
            flag = "   <-- NEVER FIRED" if k in ("approved", "posted") and not st.get(k) else ""
            print("  %-20s %4d  %s%s" % (k, st.get(k, 0), pct(st.get(k, 0), len(rows)), flag))

    for brand in sorted(set(r["brand"] for r in rows)):
        b = [r for r in rows if r["brand"] == brand]
        n = len(b)
        print("\n" + "-" * 78)
        print("BRAND: %s   n=%d" % (brand.upper(), n))
        print("-" * 78)

        hw = [r["hook_words"] for r in b]
        over = sum(1 for r in b if r["hook_over_limit"])
        print("\n  HOOK LENGTH (spec limit %d words)" % HOOK_MAX_WORDS)
        print("    median %.0fw | mean %.1fw | range %d-%dw"
              % (statistics.median(hw), statistics.mean(hw), min(hw), max(hw)))
        print("    over limit: %d/%d  %s" % (over, n, pct(over, n)))

        # ---- the renderer gate: what the viewer can actually read
        trunc = [r for r in b if r["hook_truncated"]]
        rs = [r["hook_resolve_seconds"] for r in b]
        print("\n  RENDER GATE - hook words that reach the screen")
        print("    intro window %.1fs = %d frames; RisingText staggers %d frames/word"
              % (INTRO_SECONDS, INTRO_FRAMES, STAGGER_FRAMES))
        print("    => at most %d words can even BEGIN animating before the cut"
              % MAX_WORDS_ONSCREEN)
        print("    hooks truncated mid-sentence: %d/%d  %s"
              % (len(trunc), n, pct(len(trunc), n)))
        if trunc:
            cut = sorted(r["hook_words_cut"] for r in trunc)
            print("    words never displayed: median %d, worst %d"
                  % (statistics.median(cut), max(cut)))
        print("    time for the LAST hook word to start: median %.2fs (intro ends %.1fs)"
              % (statistics.median(rs), INTRO_SECONDS))
        ot = sum(1 for r in b if r["outro_truncated"])
        print("    outros truncated (limit %d words): %d/%d  %s"
              % (MAX_OUTRO_WORDS, ot, n, pct(ot, n)))

        # ---- the readability gate: can a human read it in the time given
        hb = word_budget(INTRO_SECONDS)
        hw_over = sum(1 for r in b if r["hook_over_budget"])
        sc_over = sum(1 for r in b if r["scenes_over_budget"])
        readable = sum(1 for r in b if r["readable"])
        wpms = [r["hook_wpm"] for r in b if r["hook_wpm"]]
        worst = [r["worst_scene_wpm"] for r in b if r["worst_scene_wpm"]]
        print("\n  READABILITY (ceiling %d wpm; entrance %.2fs + exit %.2fs are not reading time)"
              % (READ_WPM, MAX_ENTRANCE_FRAMES / float(FPS), TRANSITION_FRAMES / float(FPS)))
        print("    the %.1fs intro leaves %.2fs to read = a %d-word hook budget"
              % (INTRO_SECONDS, read_window(INTRO_SECONDS), hb))
        if wpms:
            print("    hook demands:  median %d wpm | worst %d wpm"
                  % (statistics.median(wpms), max(wpms)))
        print("    hooks over budget:        %d/%d  %s" % (hw_over, n, pct(hw_over, n)))
        if worst:
            print("    body scenes: worst-scene demand median %d wpm | worst %d wpm"
                  % (statistics.median(worst), max(worst)))
        print("    reels with >=1 scene over: %d/%d  %s" % (sc_over, n, pct(sc_over, n)))
        cap = sum(1 for r in b if r.get("scenes_capped"))
        if cap:
            print("    scenes pinned at the %.0fs cap:  %d/%d  %s  <- text needs CUTTING"
                  % (MAX_CARD_SECONDS, cap, n, pct(cap, n)))
        print("    FULLY READABLE:            %d/%d  %s" % (readable, n, pct(readable, n)))

        print("\n  HOOK ARCHETYPE MIX (spec: >=3 distinct/batch, >=1 A, <=40%% E)")
        ac = collections.Counter(r["archetype"] for r in b)
        names = {}
        for r in b:
            names[r["archetype"]] = r["archetype_name"]
        for k in ["A", "A2", "A-", "B", "C", "D", "E", "F", "-"]:
            if ac.get(k):
                bar = "#" * int(30.0 * ac[k] / n)
                print("    %-3s %-30s %4d  %s  %s"
                      % (k, names.get(k, "?"), ac[k], pct(ac[k], n), bar))
        if not ac.get("A"):
            print("    !! ZERO send-native (A) hooks - the only archetype that drives sends")
        elif ac.get("A", 0) / float(n) < 0.15:
            print("    !! send-native (A) is only %s of the batch" % pct(ac["A"], n))
        if ac.get("E", 0) / float(n) > 0.40:
            print("    !! enemy-naming (E) exceeds the 40%% batch cap")

        sk = collections.Counter(r["skeleton"] for r in b)
        print("\n  HOOK SKELETON DIVERSITY (structural templates, numbers normalized)")
        print("    %d distinct skeletons across %d reels -> %.0f%% structural uniqueness"
              % (len(sk), n, len(sk) * 100.0 / n))
        print("    largest clusters:")
        shown = 0
        for s, c in sk.most_common(8):
            if c > 1:
                print("      %4dx  \"%s\"" % (c, s[:60]))
                shown += 1
        if not shown:
            print("      (none - every hook is structurally distinct)")
        clustered = sum(c for _, c in sk.items() if c > 1)
        print("    reels sharing a skeleton with >=1 other: %d/%d  %s"
              % (clustered, n, pct(clustered, n)))

        print("\n  OUTRO / CTA (spec: send-first two-verb)")
        oc = collections.Counter(r["outro_kind"] for r in b)
        for k, c in oc.most_common():
            print("    %-24s %4d  %s" % (k, c, pct(c, n)))
        sends = [r for r in b if SEND_VERB.search(r["outro"] or "")]
        if sends:
            rel = sum(1 for r in sends if RELATIONSHIP.search(r["outro"] or ""))
            print("    of %d send-CTAs, %d name a relationship (spec requires all)"
                  % (len(sends), rel))
        kw = collections.Counter(r["cta_keyword"] for r in b if r["cta_keyword"])
        if kw:
            print("    coined //keywords: %s  (%d/%d attributable)"
                  % (dict(kw), sum(kw.values()), n))
        else:
            print("    coined //keywords: NONE - 0/%d attributable to a booked call" % n)

        print("\n  HASHTAG LADDER (spec: exactly %d = 1 tiny + 2 mid + 1 branded)" % TAG_COUNT)
        tc = collections.Counter(r["n_tags"] for r in b)
        print("    tag counts: %s" % dict(sorted(tc.items())))
        okc = sum(1 for r in b if r["tag_count_ok"])
        print("    exactly %d tags:    %d/%d  %s" % (TAG_COUNT, okc, n, pct(okc, n)))
        bc = collections.Counter(r["n_branded"] for r in b)
        print("    branded-tag count: %s   (spec: exactly 1)" % dict(sorted(bc.items())))
        if bc.get(0):
            print("      -> %d reels carry NO branded tag: no branded corpus is being built"
                  % bc[0])
        if bc.get(2):
            print("      -> %d reels carry 2 branded tags: off-ladder, one slot wasted" % bc[2])
        mg = [r for r in b if r["mass_generic"]]
        print("    contains mass-generic tag: %d/%d  %s" % (len(mg), n, pct(len(mg), n)))
        if mg:
            off = collections.Counter(t for r in mg for t in r["mass_generic"])
            print("      offenders: %s" % dict(off.most_common(5)))

        af = [r["above_fold_chars"] for r in b]
        ok = sum(1 for r in b if r["above_fold_ok"])
        print("\n  CAPTION ABOVE-FOLD (IG truncates ~%d chars)" % ABOVE_FOLD_MAX)
        print("    median %.0f chars | over limit: %d/%d  %s"
              % (statistics.median(af), n - ok, n, pct(n - ok, n)))

        dur = [r["total_seconds"] for r in b if r["total_seconds"]]
        if dur:
            print("\n  DURATION (intro %.1fs + body + outro %.1fs)"
                  % (INTRO_SECONDS, OUTRO_SECONDS))
            print("    median %.1fs | range %.1f-%.1fs"
                  % (statistics.median(dur), min(dur), max(dur)))
            under10 = sum(1 for d in dur if d < 10)
            print("    under 10s: %d/%d  %s" % (under10, n, pct(under10, n)))
            print("    cards: %s" % dict(sorted(collections.Counter(r["n_cards"] for r in b).items())))

    print("\n" + "=" * 78)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", help="write machine-readable rows here")
    ap.add_argument("--brand", action="append", help="filter to brand(s)")
    a = ap.parse_args()
    rows = load()
    if a.json:
        d = os.path.dirname(os.path.abspath(a.json))
        if d:
            os.makedirs(d, exist_ok=True)
        with open(a.json, "w", encoding="utf-8", newline="\n") as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        print("wrote %d rows -> %s" % (len(rows), a.json))
    report(rows, set(a.brand) if a.brand else None)


if __name__ == "__main__":
    main()
