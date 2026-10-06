"""REAL-athlete cut v4 (Kenneth 2026-10-06: "crisp, and better transitions"). Full-bleed only.

Same grid, sources and peaks as v3 fullbleed (real_v3.SEG). Changes:
  * Crispness: grain OFF (IG's encoder turns grain into mush), unsharp -> cas (contrast-adaptive sharpen).
    The ceiling is the SOURCE (1080p screen capture; Bolt is SD); Real-ESRGAN was tested on-box 2026-10-06
    and gave no visible gain (x4plus 75 s/frame, animevideov3 ~5 s/frame, both just smooth).
  * Transitions (fx pass over the 210-frame picture, before the title overlay so the title stays still):
      - whip pan at the sport changes F60 and F120: 3 frames out + 3 in, zoom + horizontal travel + dblur
      - punch-in on the beat hits: strong on the F45 swish / F75 forehand freeze-hits, light on beat cuts
      - slow push-in F165 -> F194 on Bolt's arms + freeze, then a 4-frame flash to paper F191 -> F195
        (replaces v3's 50% blend + hard snap)
Run:  python .../build/real_v4.py
Out:  v4/picture_F000-209.mp4
"""
import os, sys, subprocess
os.environ["VARIANT"] = "fullbleed"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import real_v3 as v3, treat

OUT = os.path.join(treat.ROOT, "v4")
v3.OUT = OUT
v3.GRAIN = "null"
v3.UNSHARP = "cas=strength=0.55"
PAPER = v3.PAPER
ENC = v3.ENC

W, H, N = 1080, 1920, 210

def tables():
    z = [1.0] * N; dx = [0] * N; blur = [0] * N
    def punch(f0, amp, length):
        for k in range(length):
            if f0 + k < N:
                z[f0 + k] = max(z[f0 + k], 1 + amp * (1 - k / length) ** 2)
    for f in (15, 30, 90, 105, 135):          # beat cuts: light punch
        punch(f, 0.045, 6)
    for f in (45, 75):                        # freeze-hits: strong punch
        punch(f, 0.10, 9)
    for c in (60, 120):                       # whip pans at the sport changes
        for k, (zz, xx, bb) in enumerate([(1.06, 0, 0), (1.16, 70, 22), (1.30, 150, 48)]):
            f = c - 3 + k; z[f], dx[f], blur[f] = zz, xx, bb
        for k, (zz, xx, bb) in enumerate([(1.30, -150, 48), (1.13, -55, 22), (1.04, -12, 6)]):
            f = c + k; z[f], dx[f], blur[f] = max(z[f], zz), xx, bb
    for f in range(165, 195):                 # push-in on Bolt's arms through the freeze (ease-in-out)
        p = (f - 165) / 29
        z[f] = max(z[f], 1 + 0.11 * (p * p * (3 - 2 * p)))
    return z, dx, blur

def piecewise(vals, default):
    """ffmpeg expression in n: nested ifs for frames that differ from default."""
    e = f"{default}"
    for f, v in enumerate(vals):
        if v != default:
            e = f"if(eq(n\\,{f})\\,{v:.4f}\\,{e})"
    return e

def fx(src, dst):
    z, dx, blur = tables()
    Z = piecewise(z, 1.0); X = piecewise(dx, 0)
    chain = [f"scale=w='trunc({W}*({Z})/2)*2':h='trunc({H}*({Z})/2)*2':eval=frame:flags=lanczos",
             f"crop={W}:{H}:x='(iw-{W})/2+({X})':y='(ih-{H})/2'"]
    for r in sorted(set(b for b in blur if b)):
        frames = "+".join(f"eq(n\\,{f})" for f, b in enumerate(blur) if b == r)
        chain.append(f"dblur=angle=0:radius={r}:enable='{frames}'")
    # Flash to paper: 0 until F190, ramps to 100% by F195 (ease-in), paper after.
    t0, t1 = 190 / 30, 195 / 30
    a = f"if(lt(T\\,{t0:.4f})\\,0\\,if(lt(T\\,{t1:.4f})\\,pow((T-{t0:.4f})/{t1-t0:.4f}\\,2)\\,1))"
    fc = (f"[0:v]{','.join(chain)},setsar=1,format=gbrp[p];color=c={PAPER}:s={W}x{H}:r=30,format=gbrp[b];"
          f"[p][b]blend=all_expr='A+(B-A)*{a}':shortest=1,format=yuv420p[v]")
    v3.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", fc, "-map", "[v]",
            "-frames:v", str(N), *ENC, dst])

def main():
    os.makedirs(OUT, exist_ok=True)
    parts = [v3.segment(i, *s) for i, s in enumerate(v3.SEG)]
    still = os.path.join(OUT, "freeze_still.png")
    v3.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{v3.FREEZE_T:.3f}", "-i", v3.SRC, "-an", "-frames:v", "1",
            "-vf", v3.geom(v3.FREEZE_T, (940, 590, 940), v3.FR_SD, v3.real.PIC_SD), still])
    frz = os.path.join(OUT, "seg_99_freeze.mp4")
    v3.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-i", still,
            "-vf", "format=yuv420p,setsar=1", "-frames:v", "30", *ENC, frz])
    parts.append(frz)
    lst = os.path.join(OUT, "concat.txt")
    with open(lst, "w") as fh:
        fh.writelines(f"file '{p.replace(os.sep, '/')}'\n" for p in parts)
    raw = os.path.join(OUT, "picture_raw_F000-209.mp4")
    v3.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", raw])
    fx(raw, os.path.join(OUT, "picture_F000-209.mp4"))
    print("v4/picture_F000-209.mp4")

if __name__ == "__main__":
    main()
