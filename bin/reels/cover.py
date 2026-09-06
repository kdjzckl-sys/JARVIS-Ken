#!/usr/bin/env python3
"""Export each reel's settled hook frame as its custom cover.

WHY THIS EXISTS

Two independent sources land on the same mechanic:

1. `areas/alt-ego/ig-format-spec.md` -> "Grid architecture" (2026-08-06):
   "The hook card doubles as each Reel's custom cover. This is the whole trick
   and it costs nothing -- the hook card is already produced as frame 0 of every
   reel. Export it as the cover and the grid coheres while every post remains a
   video."  At 0 posts the first nine tiles ARE the grid, and a Reels-thumbnail
   grid auto-selects mid-motion frames that read as visual noise.

2. `latent-spaces/brag` (decoded 2026-09-05), on why it bakes its poster into
   frame 0: "Slack, Twitter/X, and Discord regenerate thumbnails server-side and
   ignore embedded cover-art metadata, so the only reliable way to control the
   idle image everywhere is to make frame 0 be the poster."

Measured 2026-09-05: the render pipeline had never produced a cover of any kind.
No .jpg existed anywhere under areas/reels/queue, and neither render.mjs nor
stills.mjs mentions one. The rule had been written for a month and never built.

WHICH FRAME

Not literally frame 0. The hook's entrance is capped at MAX_ENTRANCE_FRAMES (12f
= 0.4s) and the scene's exit blend eats the last TRANSITION frames, so frame 0 is
mid-entrance and the last frames are mid-fade. --at defaults to 1.4s: settled,
fully opaque, inside the 3.0s intro.

OUTPUTS
  cover.jpg   next to reel.mp4 -- upload as the IG custom cover
  --bake      additionally overlays cover.jpg as frame 0 of reel.mp4, which is
              what controls the idle thumbnail on surfaces that re-derive it
"""
import argparse
import glob
import os
import subprocess
import sys

DEFAULT_AT = 1.4        # seconds: settled hook, inside the 3.0s intro


def run(cmd):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.returncode, p.stderr.decode("utf-8", "replace")


def extract(mp4, jpg, at):
    return run(["ffmpeg", "-y", "-v", "error", "-ss", str(at), "-i", mp4,
                "-frames:v", "1", "-q:v", "2", jpg])


def bake(mp4, jpg):
    """Overlay the cover as frame 0 so re-deriving surfaces show it."""
    tmp = mp4 + ".baked.mp4"
    rc, err = run([
        "ffmpeg", "-y", "-v", "error", "-i", mp4, "-i", jpg,
        "-filter_complex", "[0:v][1:v]overlay=0:0:enable='eq(n,0)'[v]",
        "-map", "[v]", "-map", "0:a?",
        "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
        "-c:a", "copy", "-movflags", "+faststart", tmp])
    if rc:
        if os.path.exists(tmp):
            os.remove(tmp)
        return rc, err
    os.replace(tmp, mp4)
    return 0, ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--queue", default="areas/reels/queue")
    ap.add_argument("--brand", default=None, help="only ids starting with this brand")
    ap.add_argument("--ids", default=None, help="file of reel ids, one per line")
    ap.add_argument("--at", type=float, default=DEFAULT_AT)
    ap.add_argument("--bake", action="store_true",
                    help="also overlay the cover as frame 0 of reel.mp4")
    ap.add_argument("--force", action="store_true", help="rewrite existing covers")
    a = ap.parse_args()

    if a.ids:
        ids = [l.strip() for l in open(a.ids, encoding="utf-8") if l.strip()]
    else:
        pat = (a.brand + "-*") if a.brand else "*"
        ids = sorted(os.path.basename(d) for d in glob.glob(os.path.join(a.queue, pat))
                     if os.path.isdir(d))

    made = skipped = missing = failed = 0
    for rid in ids:
        mp4 = os.path.join(a.queue, rid, "reel.mp4")
        jpg = os.path.join(a.queue, rid, "cover.jpg")
        if not os.path.exists(mp4):
            missing += 1
            continue
        if os.path.exists(jpg) and not a.force:
            skipped += 1
            continue
        rc, err = extract(mp4, jpg, a.at)
        if rc:
            failed += 1
            print("FAIL extract %s: %s" % (rid, err.strip().splitlines()[-1:] or ""))
            continue
        if a.bake:
            rc, err = bake(mp4, jpg)
            if rc:
                failed += 1
                print("FAIL bake %s: %s" % (rid, err.strip().splitlines()[-1:] or ""))
                continue
        made += 1

    print("covers written %d | skipped(existing) %d | no mp4 yet %d | failed %d"
          % (made, skipped, missing, failed))
    print("cover frame taken at %.2fs%s" % (a.at, " and baked as frame 0" if a.bake else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
