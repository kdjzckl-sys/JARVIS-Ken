#!/usr/bin/env python3
"""
Motion / production-craft audit — deterministic, Class C.

`audit.py` measures the COPY. This measures the CRAFT: how much of a reel is
actually moving, how often it cuts, whether anything but text is on screen, and
how the rendered output compares to real generated footage.

Two sources, because a spec and a rendered file disagree in useful ways:
  * spec.json     -> scene count, cut rate, background coverage, audio setting
  * the mp4       -> real duration, bitrate, and scene-change count via ffmpeg

SCENE-CHANGE DETECTION is the load-bearing measurement. ffmpeg's scene filter
scores frame-to-frame difference; a hard cut scores high, a slow zoom scores
near zero. Run at a low threshold it answers "does this thing ever actually
cut" without anyone having to watch it.

A bits-per-pixel-per-second proxy was tried first and DOES NOT WORK - recorded
here so nobody re-derives it. Measured 2026-08-25: a rendered reel is 0.894
bpps while real generated LTX motion is 0.671 and 1.393 bpps, so the slideshow
sits *between* two real-motion clips. h264 spends bits on fine detail, and a
1080p photographic still under crisp display type is extremely detailed whether
or not anything moves. Bitrate measures detail, not motion.

  python bin/reels/motion-audit.py             # spec-level only (fast)
  python bin/reels/motion-audit.py --probe 12  # also probe N rendered mp4s
"""
import json, os, sys, subprocess, argparse, statistics, collections

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
QUEUE = os.path.join(ROOT, "areas", "reels", "queue")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit import (INTRO_SECONDS, OUTRO_SECONDS, STAT_SECONDS, QUOTE_SECONDS,  # noqa: E402
                   DEFAULT_SPC, readable_seconds, words)

# The renderer's entire motion vocabulary, read from src/shared.tsx.
KEN_BURNS = (1.08, 1.18)     # ImageLayer scale over a scene
BG_DRIFT = (1.04, 1.12)      # Background scale over 300 frames
FPS = 30


def have(cmd):
    try:
        subprocess.run([cmd, "-version"], capture_output=True, timeout=10)
        return True
    except Exception:
        return False


def scenes_for(spec):
    """(label, seconds) for every scene the renderer will lay down."""
    out = [("intro", INTRO_SECONDS)]
    tmpl = spec.get("template", "points")
    spc = spec.get("secondsPerCard") or DEFAULT_SPC
    st = spec.get("stat")
    if tmpl == "stat" and isinstance(st, dict):
        out.append(("stat", readable_seconds(st.get("label"), STAT_SECONDS)))
    elif tmpl == "quote":
        out.append(("quote", QUOTE_SECONDS))
    for c in (spec.get("cards") or []):
        if isinstance(c, dict) and c.get("text"):
            t = c["text"] + ((" " + c["sub"]) if c.get("sub") else "")
            out.append(("card", readable_seconds(t, spc)))
    out.append(("outro", OUTRO_SECONDS))
    return out


def probe(path):
    """Real duration, bitrate and scene-change count for a rendered mp4."""
    try:
        r = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries",
             "format=duration,bit_rate,size", "-show_entries",
             "stream=width,height,nb_frames", "-of", "json", path],
            capture_output=True, text=True, timeout=60)
        d = json.loads(r.stdout or "{}")
        fmt = d.get("format", {})
        vs = next((s for s in d.get("streams", []) if s.get("width")), {})
        dur = float(fmt.get("duration") or 0)
        size = int(fmt.get("size") or 0)
        w, h = int(vs.get("width") or 0), int(vs.get("height") or 0)
        kbps = (size * 8 / dur / 1000.0) if dur else 0.0
        # bits per pixel per second — resolution-independent motion proxy
        bpps = (size * 8 / dur / float(w * h)) if dur and w and h else 0.0
        return {"duration": dur, "kbps": kbps, "w": w, "h": h, "bpps": bpps}
    except Exception as e:
        return {"error": str(e)}


def scene_scores(path):
    """Every frame's scene-change score, as (pts_time, score) pairs.

    HOW THIS IS READ MATTERS, and the first version of this function got it
    wrong in a way that could only ever return one answer. It ran
    `select='gt(scene,T)',showinfo` under `-v error` and counted "pts_time" in
    stderr — but showinfo logs at ffmpeg's INFO level, which `-v error`
    suppresses. The count was therefore 0 for EVERY file, including files with
    real hard cuts in them, and no threshold sweep could have revealed it: the
    instrument was pinned to zero, not the footage.

    That is how "ZERO CUTS at 0.30 / 0.15 / 0.08 / 0.04 / 0.02" was produced.
    The conclusion happened to survive re-measurement (blend boundaries really
    do score ~0.003), but it survived by luck. A sweep across five thresholds
    reads like strong evidence and proves nothing when the reader is broken —
    vary the INSTRUMENT, not just its parameter, before believing a zero.

    `metadata=print:file=-` writes to stdout instead of the log, so it is
    independent of the log level. One pass yields both the count at any
    threshold and the PEAK score, which the count alone hides: two cuts at 0.09
    and two at 0.65 are not the same edit.
    """
    try:
        r = subprocess.run(
            ["ffmpeg", "-v", "error", "-i", path, "-vf",
             "select='gte(scene,0)',metadata=print:file=-", "-f", "null", "-"],
            capture_output=True, text=True, timeout=300)
    except Exception:
        return None
    out, t = [], None
    for line in (r.stdout or "").splitlines():
        line = line.strip()
        if "pts_time:" in line:
            try:
                t = float(line.split("pts_time:")[1].split()[0])
            except Exception:
                t = None
        elif "lavfi.scene_score=" in line and t is not None:
            try:
                out.append((t, float(line.split("=")[1])))
            except Exception:
                pass
    return out


# Measured separation, 2026-08-25, all on this renderer at 1080x1920:
#   cross-blend boundary (the whole 209-reel corpus) .. 0.043 - 0.083
#   hard cut, full scrim ............................. 0.093 - 0.148
#   hard cut, scrim 0.3 .............................. 0.194 - 0.916
# 0.04 counts any frame delta at all and calls a blend a cut, which is how the
# corpus can score "3 cuts" while containing none. 0.15 is where a boundary
# starts being something a viewer perceives as an interrupt.
CUT_DELTA = 0.04       # anything changed on screen
CUT_INTERRUPT = 0.15   # something changed enough to reset attention


def scene_changes(path, thresh=CUT_INTERRUPT):
    """Count of frames scoring above `thresh` — real visual cuts."""
    sc = scene_scores(path)
    if sc is None:
        return None
    return sum(1 for _, v in sc if v > thresh)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--probe", type=int, default=0, help="probe N rendered mp4s")
    ap.add_argument("--file", action="append", default=[],
                    help="probe an arbitrary mp4 (a proof render is not in the queue)")
    a = ap.parse_args()

    # --file short-circuits the corpus pass: it answers "did THIS render cut?"
    if a.file:
        for f in a.file:
            m = probe(f)
            sc = scene_scores(f) or []
            cuts = [(t, v) for t, v in sc if v > CUT_DELTA]
            print("")
            print(f)
            if "error" in m:
                print("  unreadable: %s" % m["error"])
                continue
            print("  %.1fs  %dx%d  %.0f kbps" % (m["duration"], m["w"], m["h"], m["kbps"]))
            print("  interrupts (>%.2f): %d     deltas (>%.2f): %d     peak %.3f"
                  % (CUT_INTERRUPT, sum(1 for _, v in sc if v > CUT_INTERRUPT),
                     CUT_DELTA, len(cuts), max((v for _, v in sc), default=0.0)))
            for t, v in cuts:
                print("    cut at %6.2fs   score %.3f" % (t, v))
        return

    specs = []
    for d in sorted(os.listdir(QUEUE)):
        p = os.path.join(QUEUE, d, "spec.json")
        if not os.path.exists(p):
            continue
        try:
            s = json.load(open(p, encoding="utf-8-sig"))
        except Exception:
            continue
        sc = scenes_for(s)
        total = sum(x[1] for x in sc)
        scene_list = list(s.get("cards") or [])
        if isinstance(s.get("stat"), dict):
            scene_list.append(s["stat"])
        with_bg = sum(1 for c in scene_list
                      if isinstance(c, dict) and c.get("imagePrompt"))
        # A scene boundary is not a cut. Only a `hardCut` boundary is; the rest
        # are 8-frame cross-blends that ffmpeg scores near zero and a viewer
        # does not perceive as an interrupt. Counting all boundaries as cuts is
        # what made the corpus look like it cut every 5 seconds when it never
        # cut at all -- so both numbers are reported, and they are different.
        hard = sum(1 for c in scene_list if isinstance(c, dict) and c.get("hardCut"))
        clips = sum(1 for c in scene_list if isinstance(c, dict) and c.get("video"))
        specs.append({
            "id": d, "brand": (s.get("brand") or "?"), "mp4": os.path.join(QUEUE, d, "reel.mp4"),
            "n_scenes": len(sc), "seconds": total,
            "cuts_per_sec": (len(sc) - 1) / total if total else 0,
            "hard_per_sec": hard / total if total else 0,
            "hard_cuts": hard, "clip_scenes": clips,
            "bg_scenes": with_bg, "body_scenes": len(scene_list),
            "music": s.get("music", "brand"),
        })

    print("=" * 74)
    print("MOTION / PRODUCTION-CRAFT AUDIT".center(74))
    print("=" * 74)

    for brand in sorted(set(s["brand"] for s in specs)):
        b = [s for s in specs if s["brand"] == brand]
        n = len(b)
        cps = [s["cuts_per_sec"] for s in b]
        bg_total = sum(s["bg_scenes"] for s in b)
        body_total = sum(s["body_scenes"] for s in b)
        print("\n%s   n=%d" % (brand.upper(), n))
        print("  scenes per reel     : median %.0f" % statistics.median([s["n_scenes"] for s in b]))
        print("  boundary rate       : median %.2f /sec  (blends -- NOT cuts)"
              % statistics.median(cps))
        print("  HARD CUT RATE       : median %.2f cuts/sec  (short-form norm 0.5-1.5)"
              % statistics.median([s["hard_per_sec"] for s in b]))
        print("  reels with a clip   : %d/%d   (scenes: %d)"
              % (sum(1 for s in b if s["clip_scenes"]), n,
                 sum(s["clip_scenes"] for s in b)))
        print("  body scenes with art: %d/%d  (%.0f%% render on a bare gradient)"
              % (bg_total, body_total,
                 100.0 * (body_total - bg_total) / body_total if body_total else 0))
        mus = collections.Counter(s["music"] for s in b)
        print("  audio               : %s" % dict(mus))

    print("\n" + "-" * 74)
    print("MOTION VOCABULARY (the whole of it, from src/shared.tsx)")
    print("-" * 74)
    print("  ImageLayer  : scale %.2f -> %.2f over the scene   (a %.0f%% slow zoom)"
          % (KEN_BURNS[0], KEN_BURNS[1],
             100.0 * (KEN_BURNS[1] - KEN_BURNS[0]) / KEN_BURNS[0]))
    print("  Background  : scale %.2f -> %.2f over 300 frames  (a %.0f%% drift)"
          % (BG_DRIFT[0], BG_DRIFT[1],
             100.0 * (BG_DRIFT[1] - BG_DRIFT[0]) / BG_DRIFT[0]))
    print("  Text        : per-word rise + fade, capped at 0.40s; optional karaoke sweep")
    print("  Scene edges : 8-frame cross-blend, or a HARD CUT when a scene sets hardCut")
    print("  Camera moves: none.  Cuts within a scene: none.")
    print("  Live footage: SUPPORTED since 2026-08-25 - a scene may set `video`")
    print("                (VideoLayer / OffthreadVideo; no Ken-Burns, the clip is the motion)")
    print("  Scrim       : per-scene, 0-1, default 1. It is the CEILING on cut strength -")
    print("                at the full ramp 85-95% of the frame is brand-bg, so a total")
    print("                background swap still only scores ~0.15. Measured on one reel,")
    print("                same cut, scrim 1.0 -> peak 0.148; scrim 0.3 -> peak 0.916.")

    if a.probe:
        if not (have("ffprobe") and have("ffmpeg")):
            print("\nffmpeg/ffprobe not available - skipping the rendered-file probe")
            return
        pool = [s for s in specs if os.path.exists(s["mp4"])][: a.probe]
        print("\n" + "-" * 74)
        print("RENDERED OUTPUT - probing %d of %d files on disk"
              % (len(pool), sum(1 for s in specs if os.path.exists(s["mp4"]))))
        print("-" * 74)
        rows = []
        for s in pool:
            m = probe(s["mp4"])
            if "error" in m:
                continue
            sc = scene_scores(s["mp4"]) or []
            m["cuts"] = sum(1 for _, v in sc if v > CUT_INTERRUPT)
            m["deltas"] = sum(1 for _, v in sc if v > CUT_DELTA)
            # The peak is reported because the count alone hides edit strength:
            # two boundaries scoring 0.09 and two scoring 0.65 both read "2".
            m["peak"] = max((v for _, v in sc), default=0.0)
            m["id"] = s["id"]
            rows.append(m)
            print("  %-38s %5.1fs %6.0fkbps  interrupts=%s deltas=%s peak=%.3f"
                  % (s["id"][:38], m["duration"], m["kbps"],
                     m["cuts"] if m["cuts"] is not None else "?", m["deltas"], m["peak"]))
        if rows:
            print("\n  median bitrate      : %.0f kbps" % statistics.median([r["kbps"] for r in rows]))
            print("  median bits/px/sec  : %.4f   <- NOT a motion signal, see header"
                  % statistics.median([r["bpps"] for r in rows]))
            det = [r["cuts"] for r in rows if r["cuts"] is not None]
            if det:
                print("  median INTERRUPTS   : %.0f  (vs %.0f scene boundaries authored, %.0f of them hard)"
                      % (statistics.median(det),
                         statistics.median([s["n_scenes"] - 1 for s in pool]),
                         statistics.median([s["hard_cuts"] for s in pool])))
                print("  median PEAK score   : %.3f  (a real footage cut scores 0.4+)"
                      % statistics.median([r["peak"] for r in rows]))
                print("  -> a cross-blend registers a faint DELTA (the still underneath does")
                print("     change) at roughly a tenth the score of a real footage cut. It is")
                print("     not an interrupt, and counting deltas as cuts is what made a")
                print("     corpus with no cuts in it look like it cut every few seconds.")


if __name__ == "__main__":
    main()
