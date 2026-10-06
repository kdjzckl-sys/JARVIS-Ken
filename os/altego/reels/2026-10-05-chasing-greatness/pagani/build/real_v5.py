"""REAL-athlete cut v5 picture (Kenneth 2026-10-06: slow the Bolt -> card handoff).

Same as v4 (whips, beat punches) EXCEPT the ending: the push-in on Bolt runs F165 -> F209 (no flash to
paper here). The slow paper dissolve and the title colour change are drawn by cards_v5.mjs as a transparent
overlay on F180-F209, so the title and paper move together.
Reuses v4/picture_raw_F000-209.mp4 (run real_v4.py first).
Run:  python .../build/real_v5.py      Out: v5/picture_F000-209.mp4
      CUTS=hard python .../build/real_v5.py   Out: v5_hard/picture_F000-209.mp4 (hard cuts, push-in only)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import real_v4 as v4

HARD = os.environ.get("CUTS") == "hard"     # CUTS=hard: no whips, no beat punches; only the Bolt push-in
OUT = os.path.join(v4.treat.ROOT, "v5_hard" if HARD else "v5")

def tables():
    z, dx, blur = v4.tables()
    if HARD:
        z, dx, blur = [1.0] * v4.N, [0] * v4.N, [0] * v4.N
    for f in range(165, 210):                 # push-in F165-F209 is added analytically in fx() (PUSH)
        z[f] = 1.0
    return z, dx, blur

# Push-in through the whole freeze (smoothstep 0 -> +12%), closed form: a per-frame nested if() is too deep for ffmpeg.
PUSH = "if(gte(n\,165)\,1+0.12*pow(min((n-165)/44\,1)\,2)*(3-2*min((n-165)/44\,1))\,{rest})"

def fx(src, dst):
    z, dx, blur = tables()
    Z = PUSH.format(rest=v4.piecewise(z, 1.0)); X = v4.piecewise(dx, 0)
    chain = [f"scale=w='trunc({v4.W}*({Z})/2)*2':h='trunc({v4.H}*({Z})/2)*2':eval=frame:flags=lanczos",
             f"crop={v4.W}:{v4.H}:x='(iw-{v4.W})/2+({X})':y='(ih-{v4.H})/2'"]
    for r in sorted(set(b for b in blur if b)):
        frames = "+".join(f"eq(n\\,{f})" for f, b in enumerate(blur) if b == r)
        chain.append(f"dblur=angle=0:radius={r}:enable='{frames}'")
    v4.v3.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", ",".join(chain) + ",setsar=1,format=yuv420p",
               "-frames:v", str(v4.N), *v4.ENC, dst])

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    fx(os.path.join(v4.OUT, "picture_raw_F000-209.mp4"), os.path.join(OUT, "picture_F000-209.mp4"))
    print(os.path.relpath(OUT, v4.treat.ROOT) + "/picture_F000-209.mp4")
