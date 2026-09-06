#!/usr/bin/env python3
"""Split a reel caption into the IG format spec's 3-line template.

`areas/alt-ego/ig-format-spec.md` -> "Caption structure":

    [Hook line - same tension as the reel opener, ~60-80 chars]
    [1-2 lines of context or tension escalation]
    -> [Soft CTA]

with an above-fold target of ~110-118 chars, against IG's ~125-char truncation.

Measured 2026-09-05 on the 37 copy-ready Alt. Ego reels: 16 captions were a
SINGLE line, and only 2 of 37 put anything in the 60-80 target. The eight that
failed `above_fold_ok` failed for one reason -- the caption was never split, so
the trailing "-> Alt. Ego" counted against the above-fold budget.

This is a RESTRUCTURE, not a rewrite. It moves whole sentences across a line
break and re-points the trailing CTA at the waitlist. It never deletes, reorders
or reworks a sentence, and it asserts word-for-word equality before writing --
caption copy is brand voice, and a regex has no business editing it.
"""
import argparse
import io
import json
import os
import re
import shutil
import sys

TARGET = 118          # spec above-fold target; IG hard-truncates ~125
HARD = 125
CTA_RE = re.compile(r"\s*(?:→|->)\s*.*$", re.S)
SENT = re.compile(r"(?<=[.!?])\s+")
CTA = "→ Waitlist in bio."
# the brand name is not a sentence boundary
GUARD = [("Alt. Ego", "AltEgo")]


def sentences(text):
    for a, b in GUARD:
        text = text.replace(a, b)
    out = [p.strip() for p in SENT.split(text) if p.strip()]
    for a, b in GUARD:
        out = [p.replace(b, a) for p in out]
    return out


def restructure(caption):
    body = CTA_RE.sub("", (caption or "").strip()).strip()
    body = " ".join(l.strip() for l in body.split("\n") if l.strip())
    ss = sentences(body)
    line1 = []
    for s in ss:
        if line1 and len(" ".join(line1 + [s])) > TARGET:
            break
        line1.append(s)
        if len(" ".join(line1)) > TARGET:   # one over-long sentence still takes the slot
            break
    head, tail = " ".join(line1), " ".join(ss[len(line1):])
    return head + ("\n" + tail if tail else "") + "\n" + CTA


def words_only(s):
    return re.sub(r"\W+", "", s or "").lower()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ids_file", help="newline-separated reel ids")
    ap.add_argument("--queue", default="areas/reels/queue")
    ap.add_argument("--apply", action="store_true", help="write; otherwise dry-run")
    a = ap.parse_args()

    ids = [l.strip() for l in io.open(a.ids_file, encoding="utf-8") if l.strip()]
    fixes, before = {}, {}
    for rid in ids:
        p = os.path.join(a.queue, rid, "spec.json")
        spec = json.load(io.open(p, encoding="utf-8"))
        before[rid] = spec.get("caption") or ""
        fixes[rid] = restructure(before[rid])

    # ---- gates. Any failure means nothing is written.
    bad = [(r, len(c.split("\n")[0])) for r, c in fixes.items()
           if len(c.split("\n")[0]) > HARD]
    changed = [r for r, c in fixes.items()
               if words_only(CTA_RE.sub("", before[r])) != words_only(c.rsplit("\n", 1)[0])]
    if bad or changed:
        for r, n in bad:
            print("FAIL above-fold %d > %d: %s" % (n, HARD, r))
        for r in changed:
            print("FAIL copy changed: %s" % r)
        return 1

    fl = sorted(len(c.split("\n")[0]) for c in fixes.values())
    n = len(fl)
    print("line-1 chars: min %d  median %d  max %d   (gate <=%d)" % (fl[0], fl[n // 2], fl[-1], HARD))
    print("in the 60-%d band: %d/%d" % (TARGET, sum(1 for v in fl if 60 <= v <= TARGET), n))
    print("gates pass: above-fold within budget, zero words changed")

    if not a.apply:
        print("\n(dry run - pass --apply to write)")
        return 0

    for rid, cap in fixes.items():
        for name in ("spec.json", "status.json"):
            p = os.path.join(a.queue, rid, name)
            if not os.path.exists(p):
                continue
            if not os.path.exists(p + ".pre-sendfirst"):
                shutil.copy2(p, p + ".pre-sendfirst")
            d = json.load(io.open(p, encoding="utf-8"))
            d["caption"] = cap
            io.open(p, "w", encoding="utf-8", newline="\n").write(
                json.dumps(d, ensure_ascii=False, indent=2) + "\n")
    print("captions restructured on %d reels (backups at *.pre-sendfirst)" % len(fixes))
    return 0


if __name__ == "__main__":
    sys.exit(main())
