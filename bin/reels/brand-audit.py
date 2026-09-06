#!/usr/bin/env python3
"""Does a reel carry the BRAND? Class C -- deterministic, no LLM, no keys, no network.

Three audits now sit over the reel factory and they measure different things:

  bin/reels/audit.py         COPY     -- readability, hook budget, attribution
  bin/reels/motion-audit.py  CRAFT    -- cuts, scrim, motion (needs ffprobe)
  bin/reels/brand-audit.py   BRAND    -- this file

WHY A THIRD ONE

`ship-shortlist.md` called 37 of 41 Alt. Ego reels "copy-ready". Measured against
`areas/alt-ego/ig-format-spec.md` on 2026-09-05, those same 37 were 0/37 on the
brand rules: 37/37 carried the outro the spec marks as a DEAD RULE, 37/37 had two
branded tags where the ladder allows exactly one, and 16/37 captions were a single
unbroken line. A readability gate says nothing about whether a reel is on-brand,
and naming its output a "ship" list made that invisible.

WHAT IT CHECKS, and where each rule comes from (all in ig-format-spec.md)

  outro          "SEND-FIRST, TWO-VERB"; the send clause must name a RELATIONSHIP.
                 The save-first form is retained there as a marked DEAD RULE.
  hashtags       "Exactly 4 tags: 1 tiny + 2 mid + 1 branded", exactly ONE branded,
                 never mass-generic (#brotherhood is explicitly banned despite being
                 on-theme).
  caption        "hook line comes first, above the fold", ~110-118 chars against
                 Instagram's ~125-char truncation.
  archetypes     Per-batch: >=1 send-native (A), <=40% enemy-naming (E), >=3 distinct.
  faceless       "Talking-head, synthetic founder, selfie format" are rejects.
                 NOTE: match negation-aware. A naive /face/ regex flags "faceless"
                 and "no faces visible" -- which are the prompts COMPLYING. That
                 false positive was hit and corrected on 2026-09-05.
  worlds         Astra / Higher-Self / Brotherhood. A reel naming none of the three
                 is generic self-development copy that any competitor could post.
  craft          video / hardCut / scrim are per-scene fields the renderer supports.
                 Zero adoption means the renderer is not the constraint, authorship is.
  cover          "The hook card doubles as each Reel's custom cover." Produced by
                 bin/reels/cover.py; at 0 posts the first nine tiles ARE the grid.
"""
import argparse
import collections
import glob
import io
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit import (SEND_VERB, SAVE_VERB, RELATIONSHIP, MASS_GENERIC,   # noqa: E402
                   ALTEGO_BRANDED, AUCTUS_BRANDED, outro_kind, classify_hook,
                   ABOVE_FOLD_MAX)

WORLDS = {
    "astra":       r"astra|know yourself|identity reveal|origin signal|archetype",
    "higher-self": r"higher.self|build yourself|curriculum|pathway|six dimensions",
    "brotherhood": r"brotherhood|inner circle|prove yourself|accountability cell|house",
}
FACE_WANT = re.compile(r"\b(face|portrait|person|man|woman|people|selfie)\b", re.I)
FACE_NEG = re.compile(r"\b(no faces?|faceless|no faces? visible)\b", re.I)
REJECT_REGISTER = re.compile(
    r"\b(character sheet|build sheet|cheat code|quest|XP|level up|loot)\b", re.I)


def blob(spec):
    parts = [spec.get("hook") or "", spec.get("caption") or ""]
    for c in (spec.get("cards") or []):
        if isinstance(c, dict):
            parts += [c.get("text") or "", c.get("sub") or ""]
        else:
            parts.append(str(c))
    st = spec.get("stat") or {}
    parts += [str(st.get("label") or ""), str(st.get("value") or "")]
    return " ".join(parts)


def analyze(rid, spec, d):
    brand = (spec.get("brand") or "?").lower()
    branded_set = ALTEGO_BRANDED if brand == "altego" else AUCTUS_BRANDED
    outro = spec.get("outro") or ""
    caption = spec.get("caption") or ""
    tags = [str(t).lstrip("#").lower() for t in (spec.get("hashtags") or [])]
    # some older specs carry cards as bare strings; only dicts have fields
    cards = [c for c in (spec.get("cards") or []) if isinstance(c, dict)]
    prompts = [c.get("imagePrompt") or "" for c in cards if c.get("imagePrompt")]
    text = blob(spec)
    above = caption.split("\n")[0] if caption else ""
    code, aname = classify_hook(spec.get("hook") or "")
    hit = [k for k, rx in WORLDS.items() if re.search(rx, text, re.I)]
    return {
        "id": rid, "brand": brand,
        # --- outro
        "outro_kind": outro_kind(outro),
        "outro_send_first": outro_kind(outro) == "send-first",
        "outro_names_relationship": bool(RELATIONSHIP.search(outro)),
        # --- tags
        "n_tags": len(tags), "tags_exactly_4": len(tags) == 4,
        "n_branded": sum(1 for t in tags if t in branded_set),
        "branded_exactly_1": sum(1 for t in tags if t in branded_set) == 1,
        "mass_generic": [t for t in tags if t in MASS_GENERIC],
        # --- caption
        "above_fold_chars": len(above),
        "above_fold_ok": 0 < len(above) <= ABOVE_FOLD_MAX,
        "caption_lines": len([l for l in caption.split("\n") if l.strip()]),
        "caption_templated": len([l for l in caption.split("\n") if l.strip()]) >= 2,
        # --- hook taxonomy
        "archetype": code, "archetype_name": aname,
        # --- brand rules
        "face_violations": [p for p in prompts
                            if FACE_WANT.search(p) and not FACE_NEG.search(p)],
        "reject_register": bool(REJECT_REGISTER.search(text)),
        "worlds": hit, "worlds_named": len(hit),
        # --- craft adoption
        "has_video": any(c.get("video") for c in cards),
        "has_hardcut": any(c.get("hardCut") for c in cards),
        "has_scrim": any("scrim" in c for c in cards),
        "has_kicker": bool(spec.get("kicker")),
        # --- shipping surface
        "has_mp4": os.path.exists(os.path.join(d, "reel.mp4")),
        "has_cover": os.path.exists(os.path.join(d, "cover.jpg")),
    }


def bar(n, d):
    return "%d/%d (%.0f%%)" % (n, d, 100.0 * n / d) if d else "0/0"


def report(rows, brand):
    b = [r for r in rows if r["brand"] == brand]
    if not b:
        return
    n = len(b)
    print("\n" + "=" * 74)
    print("  %s  --  %d reels" % (brand.upper(), n))
    print("=" * 74)

    print("\n  OUTRO (spec: send-first two-verb, send clause names a relationship)")
    for k, v in collections.Counter(r["outro_kind"] for r in b).most_common():
        print("    %-24s %s" % (k, bar(v, n)))
    print("    names a relationship        %s" % bar(sum(1 for r in b if r["outro_names_relationship"]), n))

    print("\n  HASHTAG LADDER (spec: exactly 4 = 1 tiny + 2 mid + 1 branded)")
    print("    exactly 4 tags              %s" % bar(sum(1 for r in b if r["tags_exactly_4"]), n))
    print("    exactly 1 branded tag       %s" % bar(sum(1 for r in b if r["branded_exactly_1"]), n))
    print("    free of mass-generic tags   %s" % bar(sum(1 for r in b if not r["mass_generic"]), n))

    print("\n  CAPTION (spec: hook line first, above fold <= %d chars)" % ABOVE_FOLD_MAX)
    print("    above-fold within budget    %s" % bar(sum(1 for r in b if r["above_fold_ok"]), n))
    print("    uses the multi-line template %s" % bar(sum(1 for r in b if r["caption_templated"]), n))

    print("\n  HOOK ARCHETYPE (spec: >=1 A send-native, <=40%% E enemy, >=3 distinct)")
    c = collections.Counter(r["archetype_name"] for r in b)
    for k, v in c.most_common():
        print("    %-36s %s" % (k, bar(v, n)))
    a_like = sum(v for k, v in c.items() if k.startswith("2nd-person"))
    e_like = sum(v for k, v in c.items() if "enemy" in k)
    print("    -> send-native (A-family) %s | enemy (E) %s | distinct %d"
          % (bar(a_like, n), bar(e_like, n), len([k for k in c if k != "unclassified"])))

    print("\n  BRAND RULES")
    fv = sum(len(r["face_violations"]) for r in b)
    print("    image prompts requesting a face (spec: faceless): %d" % fv)
    print("    rejected register (gaming/D&D):                   %d"
          % sum(1 for r in b if r["reject_register"]))

    print("\n  WORLD COVERAGE (Astra / Higher-Self / Brotherhood)")
    per = collections.Counter(w for r in b for w in r["worlds"])
    for w in WORLDS:
        print("    %-14s %s" % (w, bar(per.get(w, 0), n)))
    none = sum(1 for r in b if not r["worlds"])
    print("    names NO world %s  <- generic; any competitor could post it" % bar(none, n))

    print("\n  CRAFT ADOPTION (fields the renderer supports today)")
    for f, lab in (("has_video", "video clip"), ("has_hardcut", "hard cut"),
                   ("has_scrim", "scrim override"), ("has_kicker", "persistent kicker")):
        print("    %-20s %s" % (lab, bar(sum(1 for r in b if r[f]), n)))

    print("\n  SHIPPING SURFACE")
    print("    rendered mp4                %s" % bar(sum(1 for r in b if r["has_mp4"]), n))
    print("    grid cover exported         %s" % bar(sum(1 for r in b if r["has_cover"]), n))

    full = sum(1 for r in b if r["outro_send_first"] and r["outro_names_relationship"]
               and r["tags_exactly_4"] and r["branded_exactly_1"] and not r["mass_generic"]
               and r["above_fold_ok"] and not r["face_violations"] and not r["reject_register"])
    print("\n  >> PASSES EVERY BRAND RULE   %s" % bar(full, n))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--queue", default="areas/reels/queue")
    ap.add_argument("--json", default=None, help="write one JSON row per reel")
    a = ap.parse_args()

    rows = []
    for p in sorted(glob.glob(os.path.join(a.queue, "*", "spec.json"))):
        d = os.path.dirname(p)
        try:
            spec = json.load(io.open(p, encoding="utf-8"))
        except Exception as e:
            print("skip %s: %s" % (d, e))
            continue
        rows.append(analyze(os.path.basename(d), spec, d))

    for brand in sorted(set(r["brand"] for r in rows)):
        report(rows, brand)

    if a.json:
        with io.open(a.json, "w", encoding="utf-8", newline="\n") as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        print("\nwrote %d rows to %s" % (len(rows), a.json))
    return 0


if __name__ == "__main__":
    sys.exit(main())
