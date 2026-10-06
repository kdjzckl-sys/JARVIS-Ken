"""REAL-athlete cut v3 (Kenneth 2026-10-06): actual motion at normal speed, natural colour, two framings.

  * Real-time footage, hard cuts on the beat. Peaks stay on their marks: rim F40 / swish F45,
    forehand F75, Bolt arms F165-F175 (slight slow-mo into it). 3-frame freeze-hit on F45 and F75 only.
  * Natural colour: per-clip levels/white-balance normalise only (ffmpeg `normalize`, partial strength),
    no desaturation, no tint, no lifted blacks; grain at a trace.
  * VARIANT=framed   : picture uncropped, scaled to the full 1080 width, centred on #F4F3F0 paper
                       (16:9 window for MJ/Djokovic, 4:3 for the SD Bolt broadcast).
    VARIANT=fullbleed: 9:16 crops (as loose as the broadcast graphics allow), hqdn3d + lanczos + unsharp.
  No AI upscaling anywhere. Scaling = ffmpeg lanczos.
Run:  VARIANT=framed python .../build/real_v3.py   (then VARIANT=fullbleed)
Out:  v3_<variant>/picture_F000-209.mp4 + v3_<variant>/freeze_still.png
"""
import os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import treat, real

VARIANT = os.environ.get("VARIANT", "framed")
OUT = os.path.join(treat.ROOT, f"v3_{VARIANT}")
SRC = real.SRC
PAPER = "0xF4F3F0"
NORM = "normalize=blackpt=black:whitept=white:smoothing=20:independence=0.3:strength=0.45"
GRAIN = "noise=c0s=3:c0f=t+u"
SHARP = "hqdn3d=1.5:1.5:3:3"   # before scaling
UNSHARP = "unsharp=5:5:0.6:5:5:0.0"

# Pointers parked in the recording: MJ doc (screen ~898,644) and the Bolt start player (~1650,884).
def delogo(t):
    if 81.0 <= t <= 110: return "delogo=x=890:y=636:w=24:h=32,"
    if 420 <= t <= 430: return "delogo=x=1640:y=874:w=26:h=34,"
    return ""

# Picture rects for FRAMED (whole picture). Bolt's start comes from a non-fullscreen player whose
# progress bar overlaps the bottom of the picture, so that one segment loses ~50px at the bottom (still 4:3).
FR_HD = (0, 63, 1920, 1074)  # inset: the player draws a dark line on the top edge        # x, y, w, h
FR_SD = (242, 63, 1436, 1076)
FR_SD_START = (276, 62, 1368, 1026)

# segment = (sport, out_first_frame, n_frames, src_start, speed, fullbleed_box(cx, cy, h), framed_rect)
SEG = [
    ("bb", 0,  15, 78.667, 1.0, (1000, 600, 1072), FR_HD),   # crossover on Russell (high angle)
    ("bb", 15, 30, 82.167, 1.0, (1120, 600, 1072), FR_HD),   # ball in flight -> F40 above rim (82.833)
    ("bb", 45,  3, 83.167, 0.0, (1180, 600, 1072), FR_HD),   # F45 swish (beat): 3-frame freeze-hit
    ("bb", 48, 12, 106.000, 1.0, (1000, 600, 1072), FR_HD),  # arms up
    ("tn", 60, 15, 361.067, 1.0, (1075, 565, 760), FR_HD),   # rally -> F75 contact
    ("tn", 75,  3, 361.567, 0.0, (1075, 565, 760), FR_HD),   # F75 forehand (beat): 3-frame freeze-hit
    ("tn", 78, 12, 361.600, 1.0, (1075, 565, 760), FR_HD),   # ball goes past Alcaraz
    ("tn", 90, 15, 364.000, 1.0, (950, 666, 940), FR_HD),    # F90 (beat) arms out
    ("tn", 105, 15, 386.000, 1.0, (900, 600, 1072), FR_HD),  # F105 (beat) drops to the clay
    ("sp", 120, 15, 424.400, 1.0, (910, 560, 900), FR_SD_START),  # F120 (beat, gun) the field away
    ("sp", 135, 30, 448.733, 1.0, (1250, 615, 690), FR_SD),  # F135 (beat) Bolt pulling clear
    ("sp", 165, 15, 449.733, 0.53, (940, 590, 940), FR_SD),  # F165 (beat) arms wide, slow-mo into F179
]
FREEZE_T = 449.933

def run(a):
    r = subprocess.run(a, capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr[-2000:])

def geom(t, box, rect, pic):
    if VARIANT == "framed":
        x, y, w, h = rect
        return (f"{delogo(t)}crop={w}:{h}:{x}:{y},scale=1080:-2:flags=lanczos,setsar=1,{NORM},format=yuv420p,{GRAIN},"
                f"pad=1080:1920:0:(oh-ih)/2:color={PAPER}")
    cx, cy, h = box
    x, y, w, hh = real.rect(cx, cy, h, pic)
    return (f"{delogo(t)}crop={w}:{hh}:{x}:{y},{SHARP},scale=1080:1920:flags=lanczos,{UNSHARP},setsar=1,"
            f"{NORM},format=yuv420p,{GRAIN}")

def pic_for(sport):
    return real.PIC_SD if sport == "sp" else real.PIC_HD

ENC = ["-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-r", "30"]

def segment(i, sport, f0, n, t, speed, box, rect):
    out = os.path.join(OUT, f"seg_{i:02d}.mp4")
    g = geom(t, box, rect, pic_for(sport))
    if speed == 0.0:   # freeze-hit: one frame held n frames
        run(["ffmpeg", "-v", "error", "-y", "-threads", "2", "-ss", f"{t:.3f}", "-i", SRC, "-an", "-frames:v", "1",
             "-vf", f"{g},loop=loop={n-1}:size=1:start=0,setpts=N/30/TB", *ENC, "-frames:v", str(n), out])
    else:
        run(["ffmpeg", "-v", "error", "-y", "-threads", "2", "-ss", f"{t:.3f}", "-i", SRC, "-an",
             "-vf", f"setpts=(PTS-STARTPTS)/{speed},fps=30,{g}", *ENC, "-frames:v", str(n), out])
    return out

def main():
    os.makedirs(OUT, exist_ok=True)
    parts = [segment(i, *s) for i, s in enumerate(SEG)]
    # Freeze F180-F209 from the arms-wide still: blend to paper 0->50% F180-F194, hard drop F195.
    still = os.path.join(OUT, "freeze_still.png")
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{FREEZE_T:.3f}", "-i", SRC, "-an", "-frames:v", "1",
         "-vf", geom(FREEZE_T, (940, 590, 940), FR_SD, real.PIC_SD).replace(f",{GRAIN}", ""), still])
    frz = os.path.join(OUT, "seg_99_freeze.mp4")
    expr = "if(lt(T,0.5),A+(B-A)*(T/0.5)*0.5,B)"
    run(["ffmpeg", "-v", "error", "-y", "-i", still, "-filter_complex",
         f"[0:v]loop=loop=-1:size=1:start=0,fps=30,format=gbrp,setsar=1[a];color=c={PAPER}:s=1080x1920:r=30,format=gbrp[b];"
         f"[a][b]blend=all_expr='{expr}',format=yuv420p,{GRAIN}[v]", "-map", "[v]", "-frames:v", "30", *ENC, frz])
    parts.append(frz)
    lst = os.path.join(OUT, "concat.txt")
    with open(lst, "w") as fh:
        fh.writelines(f"file '{p.replace(os.sep, '/')}'\n" for p in parts)
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy",
         os.path.join(OUT, "picture_F000-209.mp4")])
    print(f"{VARIANT}: v3_{VARIANT}/picture_F000-209.mp4 + freeze_still.png")

if __name__ == "__main__":
    main()
