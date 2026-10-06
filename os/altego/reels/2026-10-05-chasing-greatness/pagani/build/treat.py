"""Stop-motion treatment for Chasing Greatness. Stdlib only; shells out to ffmpeg.

Run:  python os/altego/reels/2026-10-05-chasing-greatness/pagani/build/treat.py
Grid (midas/beat-sheet.md): 30fps timeline, 5-frame holds (6 images/s), 12 holds = 60 frames per sport.

Per hold: grab ONE source frame at an exact time -> crop 9:16 around the subject -> 1080x1920
-> contrast -> luminance -> duotone (#06070b shadows to #9D7FFF highlights). Then the 12 stills are
held 5 frames each and film grain is added AFTER the hold, so the grain boils on every frame while
the picture stutters at 6 images/s.
"""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                        # .../pagani
CLIPS, FRAMES, TREATED = (os.path.join(ROOT, d) for d in ("clips", "frames", "treated"))
FF = "ffmpeg"

# Duotone endpoints (BRAND.md / brief). Shadow = reel bg, highlight = brand violet.
SH = (0x06, 0x07, 0x0B)
HI = (0x9D, 0x7F, 0xFF)
# Tone: contrast up, mids slightly down so a full-white title keeps >=3:1 on the brightest highlight.
TONE = "eq=contrast=1.30:brightness=-0.02:gamma=0.92"
GRAIN = "noise=c0s=16:c0f=t+u"       # luma-only, temporal + uniform: boils every frame
VIGNETTE = "vignette=angle=PI/4.5"

def duotone():
    lut = ":".join(f"{c}='{s}+({h}-{s})*val/255'" for c, s, h in zip("rgb", SH, HI))
    return f"format=gray,format=rgb24,lutrgb={lut}"

# (source file, src width, src height, [(src_time_s, crop_centre_x_fraction), ... x12])
# Times are the exact stop-motion samples. Win moments are placed per midas/beat-sheet.md.
SPORTS = {
    # Ball over the rim at hold 9 (5.33s) and through it at hold 10 (5.50s) = F40-F49.
    "basketball": ("basketball_mixkit-2274_1080.mp4", 1920, 1080,
                   [(4.000 + k / 6, 0.47) for k in range(12)]),
    # Serve: racket loop -> contact at hold 4 (3.63s), follow-through 5-7, then the held stare 8-12.
    # Non-uniform spacing on purpose: stop-motion lets the shot compress and the reaction stretch.
    "tennis": ("tennis_pexels-10340707_4k.mp4", 4096, 2160,
               [(2.60, .52), (3.13, .50), (3.47, .50), (3.63, .50), (3.80, .56), (3.97, .56),
                (4.13, .54), (4.60, .50), (5.10, .50), (5.60, .50), (6.10, .50), (6.60, .50)]),
    # Drive phase from the blocks; reframe follows the lead runner (a stop-motion jump-reframe).
    # Hold 10 (F165) = the stride Midas wanted for the tape; hold 12 (16.00s) = the freeze still.
    "sprint": ("sprint_mixkit-8983_720.mp4", 1280, 720,
               [(14.167 + k / 6, c) for k, c in enumerate(
                   [.24, .25, .27, .30, .33, .36, .39, .42, .45, .48, .52, .55])]),
}

def run(args):
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"ffmpeg failed: {' '.join(args)}\n{r.stderr[-1500:]}")

def grab(src, sw, sh, t, cx, out):
    cw = round(sh * 9 / 16 / 2) * 2
    x = int(min(max(cx * sw - cw / 2, 0), sw - cw))
    vf = f"crop={cw}:{sh}:{x}:0,scale=1080:1920:flags=lanczos,{TONE},{duotone()}"
    run([FF, "-v", "error", "-y", "-threads", "2", "-ss", f"{t:.3f}", "-i", src,
         "-frames:v", "1", "-vf", vf, out])

def holds_to_clip(pattern, out, frames=60):
    run([FF, "-v", "error", "-y", "-threads", "2", "-framerate", "6", "-i", pattern,
         "-vf", f"fps=30,format=yuv420p,{GRAIN},{VIGNETTE}", "-frames:v", str(frames),
         "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p",
         "-r", "30", "-movflags", "+faststart", out])

def freeze(still, out):
    """F180-F209 (30f). F180-F194: blend toward the bg (#06070b) 0 -> ~50%. F195: athlete drops out to bg.
    Grain keeps running so the black still breathes."""
    T = 0.5  # F195 = 15 frames = 0.5s into the segment
    expr = f"if(lt(T,{T}),A+(B-A)*(T/{T})*0.5,B)"
    fc = (f"[0:v]loop=loop=-1:size=1:start=0,fps=30,format=gbrp,setsar=1[a];"
          f"color=c=0x06070b:s=1080x1920:r=30,format=gbrp[b];"
          f"[a][b]blend=all_expr='{expr}',format=yuv420p,{GRAIN},{VIGNETTE}[v]")
    run([FF, "-v", "error", "-y", "-threads", "2", "-i", still, "-filter_complex", fc,
         "-map", "[v]", "-frames:v", "30", "-c:v", "libx264", "-preset", "slow", "-crf", "14",
         "-pix_fmt", "yuv420p", "-r", "30", "-movflags", "+faststart", out])

def main():
    os.makedirs(TREATED, exist_ok=True)
    for name, (f, sw, sh, holds) in SPORTS.items():
        d = os.path.join(FRAMES, name)
        os.makedirs(d, exist_ok=True)
        for i, (t, cx) in enumerate(holds, 1):
            grab(os.path.join(CLIPS, f), sw, sh, t, cx, os.path.join(d, f"hold_{i:02d}.png"))
        holds_to_clip(os.path.join(d, "hold_%02d.png"), os.path.join(TREATED, f"{name}_60f_30fps.mp4"))
        print(f"{name}: 12 holds -> treated/{name}_60f_30fps.mp4")
    freeze(os.path.join(FRAMES, "sprint", "hold_12.png"), os.path.join(TREATED, "freeze_F180-209_30f.mp4"))
    print("freeze -> treated/freeze_F180-209_30f.mp4")

if __name__ == "__main__":
    main()
