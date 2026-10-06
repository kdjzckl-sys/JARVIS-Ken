"""REAL-athlete cut, v2 'editorial' grade (Kenneth 2026-10-06: drop the purple; reference = vetted.cv Vibiz edit).

Same holds, same crops, same 5-frame grid as real.py. Only the look changes:
  desaturated natural (~20% saturation), lifted blacks, gentle contrast, slightly cool neutral,
  finer/lighter grain, no colour wash, no heavy vignette. Freeze drops to the off-white paper, not ink.
Run:  python os/altego/reels/2026-10-05-chasing-greatness/pagani/build/real_v2.py
Outputs: frames_real_v2/<sport>/hold_NN.png, treated/REAL_v2_<sport>_60f_30fps.mp4, treated/REAL_v2_freeze_F180-209_30f.mp4
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import treat, real

PAPER = "0xF4F3F0"   # off-white of the v2 cards / end card
GRADE = ("eq=contrast=0.90:brightness=0.035:saturation=0.20:gamma=1.04,"
         "curves=all='0/0.075 0.5/0.52 1/0.965',"          # lifted blacks, soft shoulder
         "colorbalance=rs=-0.02:bs=0.03:rm=-0.01:bm=0.015")  # slightly cool neutral
GRAIN = "noise=c0s=7:c0f=t+u"
FR = os.path.join(treat.ROOT, "frames_real_v2")

def grab(t, cx, cy, h, mode, pic, out):
    x, y, w, hh = real.rect(cx, cy, h, pic)
    vf = f"{real.cursor_fix(t)}crop={w}:{hh}:{x}:{y},scale=1080:1920:flags=lanczos,setsar=1,{GRADE},format=rgb24"
    treat.run(["ffmpeg", "-v", "error", "-y", "-threads", "2", "-ss", f"{t:.3f}", "-i", real.SRC,
               "-frames:v", "1", "-an", "-vf", vf, out])

def holds_to_clip(pattern, out):
    treat.run(["ffmpeg", "-v", "error", "-y", "-threads", "2", "-framerate", "6", "-i", pattern,
               "-vf", f"fps=30,setsar=1,format=yuv420p,{GRAIN}", "-frames:v", "60",
               "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-r", "30",
               "-movflags", "+faststart", out])

def freeze(still, out):
    """F180-F194 blend toward the paper (0 -> 50%), F195 hard drop to paper. Grain keeps running."""
    expr = "if(lt(T,0.5),A+(B-A)*(T/0.5)*0.5,B)"
    fc = (f"[0:v]loop=loop=-1:size=1:start=0,fps=30,format=gbrp,setsar=1[a];"
          f"color=c={PAPER}:s=1080x1920:r=30,format=gbrp[b];"
          f"[a][b]blend=all_expr='{expr}',format=yuv420p,{GRAIN}[v]")
    treat.run(["ffmpeg", "-v", "error", "-y", "-threads", "2", "-i", still, "-filter_complex", fc,
               "-map", "[v]", "-frames:v", "30", "-c:v", "libx264", "-preset", "slow", "-crf", "16",
               "-pix_fmt", "yuv420p", "-r", "30", "-movflags", "+faststart", out])

def main():
    for name, holds, pic in (("basketball", real.B, real.PIC_HD), ("tennis", real.T, real.PIC_HD),
                             ("sprint", real.S, real.PIC_SD)):
        d = os.path.join(FR, name); os.makedirs(d, exist_ok=True)
        for i, (t, cx, cy, h, mode) in enumerate(holds, 1):
            grab(t, cx, cy, h, mode, pic, os.path.join(d, f"hold_{i:02d}.png"))
        holds_to_clip(os.path.join(d, "hold_%02d.png"), os.path.join(treat.TREATED, f"REAL_v2_{name}_60f_30fps.mp4"))
        print(f"{name}: treated/REAL_v2_{name}_60f_30fps.mp4")
    freeze(os.path.join(FR, "sprint", "hold_12.png"), os.path.join(treat.TREATED, "REAL_v2_freeze_F180-209_30f.mp4"))
    print("freeze: treated/REAL_v2_freeze_F180-209_30f.mp4")

if __name__ == "__main__":
    main()
