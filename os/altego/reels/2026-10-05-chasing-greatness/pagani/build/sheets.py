"""Contact sheets for the HD source files (source/hd/{bb,tn,sp}.mp4), to pick hd_map.json times + crops.
One tile every STEP seconds (default 1.0), timestamp burned in, 6 columns. HDR is tonemapped for viewing.
Run: python sheets.py [STEP]      Out: source/hd/sheets/<sport>_<n>.png
"""
import os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import real_v7 as v7

STEP = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
OUT = os.path.join(v7.HD, "sheets"); os.makedirs(OUT, exist_ok=True)
for sport, src in v7.SOURCES.items():
    if not os.path.exists(src):
        print(f"{sport}: no file"); continue
    _, _, trc = v7.probe(src)
    pre = v7.TONEMAP if trc in ("smpte2084", "arib-std-b67") else ""
    vf = (f"fps=1/{STEP},{pre}scale=480:-2,drawtext=text='%{{pts\\:hms}}':x=8:y=8:fontsize=22:"
          f"fontcolor=white:box=1:boxcolor=black@0.6,tile=6x6")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", vf, os.path.join(OUT, f"{sport}_%02d.png")],
                   check=True)
    print(f"{sport}: sheets in {OUT}")
