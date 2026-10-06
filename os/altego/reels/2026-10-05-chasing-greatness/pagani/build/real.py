"""REAL-athlete cut: stop-motion holds pulled from Kenneth's own screen recording (he sourced it; agents
download nothing). Same treatment as the fallback (treat.py: tone -> duotone #06070B..#9D7FFF -> grain).

Run:  python os/altego/reels/2026-10-05-chasing-greatness/pagani/build/real.py
Source: pagani/source/screen-recording-2026-10-06.mp4 (1920x1200 desktop capture, 30fps).
Every time below was picked by looking at frames (segments.md). Coordinates are SCREEN pixels of the
recording; each crop is clamped to the video picture so no browser/player chrome gets in.
Outputs: frames_real/<sport>/hold_NN.png, treated/REAL_<sport>_60f_30fps.mp4, treated/REAL_freeze_F180-209_30f.mp4
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import treat  # reuse TONE / duotone / GRAIN / holds_to_clip / freeze / run

ROOT = treat.ROOT
SRC = os.path.join(ROOT, "source", "screen-recording-2026-10-06.mp4")
FR, TR = os.path.join(ROOT, "frames_real"), treat.TREATED

# Video picture inside the recording (cropdetect + eyeball): full-width 16:9 player for MJ/Djokovic,
# a 4:3 pillarboxed SD player for Bolt. Slight inset top/bottom keeps the progress bar out.
PIC_HD = (0, 64, 1920, 1136)      # x0, y0, x1, y1
PIC_SD = (240, 64, 1680, 1138)

# hold = (time_s, cx, cy, h, mode). mode "fill": 9:16 box of height h centred on (cx, cy).
#                                   mode "fit": rect (x0,y0,x1,y1) in cx, letterboxed into 9:16 on #06070B.
B = [  # MJ, 1998 Finals G6 "last shot" (the 1988 free-throw dunk is NOT in the recording)
    (78.667,  900, 600, 1072, "fill"), (78.833,  800, 600, 1072, "fill"), (79.000, 1000, 600, 1072, "fill"),
    (79.333, 1150, 600, 1072, "fill"), (79.667,  905, 600, 1072, "fill"), (80.333,  830, 600, 1072, "fill"),
    (81.167, 1150, 600, 1072, "fill"), (81.500, 1080, 600, 1072, "fill"),
    (82.833, 1100, 600, 1072, "fill"),   # H9  F40 ball above the rim
    (83.167, 1180, 600, 1072, "fill"),   # H10 F45 ball through the net (beat)
    (106.000, 1050, 600, 1072, "fill"), (106.500, 860, 600, 1072, "fill"),  # H11-12 arms up
]
T = [  # Djokovic, Paris 2024 gold-medal match point -> collapse
    (361.000, 1095, 640, 980, "fill"),  # H1 rally, far court, full height
    (361.200, 1106, 430,  780, "fill"),  # H2 stop-motion crash zoom...
    (361.400, 1150, 330,  560, "fill"),  # H3
    (361.567, 1140, 300,  440, "fill"),  # H4 F75 forehand contact (beat) -- 2.4x zoom of a far-court player
    (362.200, 1135, 640, 980, "fill"),  # H5 Alcaraz stretches, ball gone
    (364.000,  950, 640, 980, "fill"),  # H6 Djokovic arms out
    (364.500,  950, 640, 980, "fill"),  # H7 F90 reaction (beat)
    (365.600, 1080, 600, 1072, "fill"),  # H8 roar at the net
    (382.200,  980, 600, 1072, "fill"),  # H9 hands over face
    (382.700,  980, 600, 1072, "fill"),  # H10 F105 scream (beat)
    (386.000,  900, 600, 1072, "fill"),  # H11 drops to the clay
    (388.700, 1000, 600, 1072, "fill"),  # H12 head on the clay
]
FITBOLT = (280, 230, 1600, 1138)  # (unused) letterbox rect; tried, it kept the 9.68/OMEGA timer in frame
# H10-12 use a 552x980 box (x 659-1211, y 100-1080) that sits between the WR box, wind gauge, NBC bug and timer.
S = [  # Bolt, Beijing 2008 100m final
    (424.900, 900, 560, 900, "fill"),   # H1 F120 the start (gun)
    (446.000, 1250, 600, 640, "fill"), (446.450, 1250, 600, 640, "fill"), (446.900, 1245, 600, 640, "fill"),
    (447.350, 1225, 600, 640, "fill"), (447.800, 1290, 600, 640, "fill"), (448.250, 1270, 600, 640, "fill"),
    (448.700, 1225, 600, 640, "fill"), (449.150, 1225, 600, 640, "fill"),   # H2-9 pulling away (tight: keeps the NBC bug + timer out)
    (449.733, 940, 590, 940, "fill"),     # H10 F165 arms flung wide before the line (beat)
    (449.833, 940, 590, 940, "fill"),     # H11
    (449.933, 940, 590, 940, "fill"),     # H12 F175 = THE FREEZE STILL (arms fully wide) + cover + morph
]

def rect(cx, cy, h, pic):
    x0p, y0p, x1p, y1p = pic
    h = min(h, y1p - y0p); w = round(h * 9 / 16 / 2) * 2; h = round(h / 2) * 2
    x = min(max(cx - w / 2, x0p), x1p - w); y = min(max(cy - h / 2, y0p), y1p - h)
    return int(x), int(y), w, h

def cursor_fix(t):
    """The recording's mouse pointer sits on the MJ doc at screen (~898, 644) from ~81.4s. Paint it out."""
    return "delogo=x=890:y=636:w=24:h=32," if 81.3 <= t <= 110 else ""

def grab(t, cx, cy, h, mode, pic, out):
    if mode == "fit":
        x0, y0, x1, y1 = cx
        crop = f"crop={x1-x0}:{y1-y0}:{x0}:{y0},scale=1080:1920:force_original_aspect_ratio=decrease:flags=lanczos,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black"
    else:
        x, y, w, hh = rect(cx, cy, h, pic)
        crop = f"crop={w}:{hh}:{x}:{y},scale=1080:1920:flags=lanczos"
    vf = f"{cursor_fix(t)}{crop},setsar=1,{treat.TONE},{treat.duotone()}"
    treat.run(["ffmpeg", "-v", "error", "-y", "-threads", "2", "-ss", f"{t:.3f}", "-i", SRC,
               "-frames:v", "1", "-an", "-vf", vf, out])

def main():
    for name, holds, pic in (("basketball", B, PIC_HD), ("tennis", T, PIC_HD), ("sprint", S, PIC_SD)):
        d = os.path.join(FR, name); os.makedirs(d, exist_ok=True)
        for i, (t, cx, cy, h, mode) in enumerate(holds, 1):
            grab(t, cx, cy, h, mode, pic, os.path.join(d, f"hold_{i:02d}.png"))
        treat.holds_to_clip(os.path.join(d, "hold_%02d.png"), os.path.join(TR, f"REAL_{name}_60f_30fps.mp4"))
        print(f"{name}: treated/REAL_{name}_60f_30fps.mp4")
    treat.freeze(os.path.join(FR, "sprint", "hold_12.png"), os.path.join(TR, "REAL_freeze_F180-209_30f.mp4"))
    print("freeze: treated/REAL_freeze_F180-209_30f.mp4")

if __name__ == "__main__":
    main()
