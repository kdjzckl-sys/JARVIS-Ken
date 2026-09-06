#!/usr/bin/env python3
"""Sequence the reels that are actually shippable into a posting order.

Class C: deterministic, no LLM, no keys, no network.

WHY THIS EXISTS

The reel factory's problem has never been supply. It is that 209 reels were
produced and 0 were posted. Everything needed to post is already on disk, but
it is scattered one directory per reel, and nothing says WHICH to post FIRST.

Order is not cosmetic here. `areas/alt-ego/ig-format-spec.md` -> Grid architecture:
at 0 posts the first nine tiles ARE the grid, and the grid is where the follow
decision happens after a Reel drives a profile visit. So the first nine are
sequenced deliberately against the spec's own batch rules rather than by whatever
order the generator happened to emit.

WHAT IT ENFORCES, per rolling batch of 5 (the proposed cadence is 4-5/wk)

  >=1 send-native hook   The spec calls Archetype A the only one that reliably
                         drives a SEND, and sends-per-reach is the top cold-reach
                         signal. Non-negotiable in the spec; enforced here.
  <=40% enemy-naming     Alt. Ego's voice over-indexes on category-negation. On
                         brand, off-signal at 0 followers.
  >=3 distinct archetypes  No single-note weeks.

and, added from the brand audit (`areas/learning/brand-reels/`):

  world spread           44% of the corpus names none of Astra / Higher-Self /
                         Brotherhood, and Brotherhood -- the load-bearing
                         differentiator -- is the least covered at 22%. Left to
                         its own order the first nine would be mostly world-less
                         copy any competitor could post. Brotherhood is pulled
                         forward and no batch is allowed to be all-generic.

ONLY VERIFIED REELS ARE LISTED. Membership is decided the same way the renderer
decides it: probe the mp4's real duration against the expected duration in the
audit corpus. A reel with no mp4, a stale mp4, or a half-written one never
reaches the plan. Re-run this after every render batch.
"""
import argparse
import collections
import io
import json
import os
import subprocess
import sys

BATCH = 5          # posts per rolling batch, per the proposed 4-5/wk cadence
TOL = 0.6


def probe(path):
    if not os.path.exists(path):
        return None
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "default=nw=1:nk=1", path], stdout=subprocess.PIPE)
    try:
        return float(r.stdout.decode().strip())
    except Exception:
        return None


def load(queue, copy_corpus, brand_corpus):
    expected, brand = {}, {}
    for line in io.open(copy_corpus, encoding="utf-8"):
        if line.strip():
            r = json.loads(line)
            if r.get("total_seconds"):
                expected[r["id"]] = r["total_seconds"]
    for line in io.open(brand_corpus, encoding="utf-8"):
        if line.strip():
            r = json.loads(line)
            brand[r["id"]] = r

    out = []
    for rid in sorted(os.listdir(queue)):
        d = os.path.join(queue, rid)
        spec_p = os.path.join(d, "spec.json")
        if not os.path.isdir(d) or not os.path.exists(spec_p):
            continue
        spec = json.load(io.open(spec_p, encoding="utf-8"))
        if (spec.get("brand") or "").lower() != "altego":
            continue
        actual = probe(os.path.join(d, "reel.mp4"))
        exp = expected.get(rid)
        if not (exp and actual and abs(actual - exp) <= TOL):
            continue                       # not shippable: missing, stale, or partial
        b = brand.get(rid, {})
        out.append({
            "id": rid,
            "hook": spec.get("hook", ""),
            "outro": spec.get("outro", ""),
            "caption": spec.get("caption", ""),
            "hashtags": spec.get("hashtags", []),
            "archetype": b.get("archetype_name", "unclassified"),
            "worlds": b.get("worlds", []),
            "seconds": round(actual, 1),
            "cover": os.path.exists(os.path.join(d, "cover.jpg")),
        })
    return out


def is_send_native(a):
    # spec Archetype A: second-person, and it must RESOLVE toward relief.
    # "accusation, no reframe" is explicitly not A.
    return a.startswith("2nd-person") and "no reframe" not in a


def sequence(reels):
    """Greedy: at each slot take the candidate that best fixes the batch's deficits."""
    remaining = list(reels)
    ordered = []
    while remaining:
        pos = len(ordered)
        batch = ordered[pos - (pos % BATCH):]          # the batch being filled
        left_in_batch = BATCH - len(batch)
        have_send = any(is_send_native(r["archetype"]) for r in batch)
        arche = set(r["archetype"] for r in batch if r["archetype"] != "unclassified")
        enemy = sum(1 for r in batch if "enemy" in r["archetype"])
        worlds_in_batch = set(w for r in batch for w in r["worlds"])
        # Brotherhood front-loading: it is the differentiator and the thinnest lane
        seen_brotherhood = any("brotherhood" in r["worlds"] for r in ordered)

        def score(r):
            s = 0
            # a batch that cannot still satisfy the send rule is the worst failure
            if not have_send and is_send_native(r["archetype"]):
                s += 100 if left_in_batch <= 2 else 40
            if r["archetype"] not in arche and r["archetype"] != "unclassified":
                s += 20 if len(arche) < 3 else 4
            if "enemy" in r["archetype"] and (enemy + 1) > BATCH * 0.4:
                s -= 60
            if "brotherhood" in r["worlds"] and not seen_brotherhood:
                s += 35
            new_worlds = [w for w in r["worlds"] if w not in worlds_in_batch]
            s += 10 * len(new_worlds)
            if not r["worlds"]:
                s -= 12                       # world-less copy is nobody's brand
            if r["archetype"] == "unclassified":
                s -= 8
            if not r["cover"]:
                s -= 25                       # the grid tile is the point
            return s

        best = max(remaining, key=score)
        remaining.remove(best)
        ordered.append(best)
    return ordered


def audit_batches(ordered):
    lines = []
    for i in range(0, len(ordered), BATCH):
        b = ordered[i:i + BATCH]
        n = len(b)
        sends = sum(1 for r in b if is_send_native(r["archetype"]))
        enemy = sum(1 for r in b if "enemy" in r["archetype"])
        distinct = len(set(r["archetype"] for r in b if r["archetype"] != "unclassified"))
        worlds = sorted(set(w for r in b for w in r["worlds"]))
        # Only a FULL batch is judged. The trailing partial batch grows as the
        # nightly render works through the queue; flagging it every run is noise.
        flags = []
        if n == BATCH and sends < 1:
            flags.append("NO send-native hook")
        if n == BATCH and enemy > BATCH * 0.4:
            flags.append("enemy-naming over 40%")
        if n == BATCH and distinct < 3:
            flags.append("under 3 distinct archetypes")
        if n == BATCH and not worlds:
            flags.append("names no world")
        lines.append({
            "batch": i // BATCH + 1, "n": n, "sends": sends, "enemy": enemy,
            "distinct": distinct, "worlds": worlds,
            "verdict": ("PASS" if n == BATCH else "partial, still filling") if not flags else "; ".join(flags),
        })
    return lines


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--queue", default="areas/reels/queue")
    ap.add_argument("--copy-corpus", default="areas/learning/reels/corpus.jsonl")
    ap.add_argument("--brand-corpus", default="areas/learning/brand-reels/corpus.jsonl")
    ap.add_argument("--out", default="areas/alt-ego/posting-plan.md")
    a = ap.parse_args()

    reels = load(a.queue, a.copy_corpus, a.brand_corpus)
    if not reels:
        print("no shippable reels: nothing has a verified-current mp4")
        return 1
    ordered = sequence(reels)
    batches = audit_batches(ordered)

    L = []
    L.append("# Alt. Ego posting plan")
    L.append("")
    L.append("> Generated by `python bin/reels/post-order.py`. Deterministic, Class C.")
    L.append("> **Re-run after every render batch** -- this lists only reels whose mp4 is")
    L.append("> verified against the current spec, so it grows as the nightly render works through")
    L.append("> the queue.")
    L.append("")
    L.append("**Kenneth posts these by hand. Nothing here auto-posts.** After posting one, run")
    L.append("`/posted` so the ground-truth store can start learning -- until then every rule")
    L.append("behind this order is reasoned from published platform behaviour, not from your")
    L.append("own audience.")
    L.append("")
    L.append("Each reel's files are in `areas/reels/queue/<id>/`: `reel.mp4` to upload,")
    L.append("`cover.jpg` to set as the custom cover (this is what makes the grid cohere).")
    L.append("")
    L.append("## Order")
    L.append("")
    for n, r in enumerate(ordered, 1):
        wk = (n - 1) // BATCH + 1
        L.append("### %d. %s" % (n, r["hook"]))
        L.append("")
        L.append("- **batch %d** | %ss | %s | worlds: %s"
                 % (wk, r["seconds"], r["archetype"],
                    ", ".join(r["worlds"]) if r["worlds"] else "_none_"))
        L.append("- `areas/reels/queue/%s/`%s" % (r["id"], "" if r["cover"] else "  **(no cover)**"))
        L.append("")
        L.append("```")
        L.append(r["caption"])
        L.append("")
        L.append(" ".join(r["hashtags"]))
        L.append("```")
        L.append("")
        L.append("_on-screen close:_ %s" % r["outro"])
        L.append("")
    L.append("## Batch conformance")
    L.append("")
    L.append("Spec rules, per batch: >=1 send-native (A) hook, <=40% enemy-naming, >=3 distinct archetypes.")
    L.append("")
    L.append("| batch | reels | send-native | enemy | distinct | worlds | verdict |")
    L.append("|---|---|---|---|---|---|---|")
    for b in batches:
        L.append("| %d | %d | %d | %d | %d | %s | %s |"
                 % (b["batch"], b["n"], b["sends"], b["enemy"], b["distinct"],
                    ", ".join(b["worlds"]) or "_none_", b["verdict"]))
    L.append("")
    cov = collections.Counter(w for r in ordered for w in r["worlds"])
    L.append("World coverage across the plan: " +
             ", ".join("%s %d/%d" % (w, cov.get(w, 0), len(ordered))
                       for w in ("astra", "higher-self", "brotherhood")))
    L.append("")

    io.open(a.out, "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
    print("%d shippable reels -> %s" % (len(ordered), a.out))
    for b in batches:
        print("  batch %d: %d reels, %s" % (b["batch"], b["n"], b["verdict"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
