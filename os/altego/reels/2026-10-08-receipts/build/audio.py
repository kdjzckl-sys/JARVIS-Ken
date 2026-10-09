# Original sound for the 2026-10-08 batch (no library track, so it posts as original audio: H14, n=121, 2.99x).
# Synthesized with ffmpeg aevalsrc from build/audio.json, then loudness-normalized (target -14 LUFS, TP -1.5).
# Kicks land on the segment cuts from common.mjs (hook 3.5s, cards 2.4s, end 1.9s). Run from the reel folder.
import json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).parent
cfg = json.loads((HERE / "audio.json").read_text(encoding="utf-8"))
FPS, HOOK, CARD, NC, N = 30, 105, 72, 4, 450
D = N / FPS
cuts = [(HOOK + CARD * i) / FPS for i in range(NC)] + [(HOOK + CARD * NC) / FPS]

def kick(t0, amp, f0=50, f1=150):
    x = f"(t-{t0:.4f})"
    return f"if(gte({x},0),{amp}*sin(2*PI*({f0}*{x}+{(f1-f0)/30:.4f}*(1-exp(-30*{x}))))*exp(-9*{x}),0)"

def pluck(t0, hz, amp, decay):
    x = f"(t-{t0:.4f})"
    return f"if(gte({x},0),{amp}*sin(2*PI*{hz}*{x})*exp(-{decay}*{x}),0)"

def swell(t0, t1, hz, amp):  # rising tone that cuts off at t1 (pre-cut lift)
    return f"if(between(t,{t0:.4f},{t1:.4f}),{amp}*((t-{t0:.4f})/{t1-t0:.4f})^2*sin(2*PI*{hz}*t),0)"

parts = []
# pad: list of [hz, amp, lfo_hz]
parts.append("+".join(f"{a}*sin(2*PI*{hz}*t)*(0.6+0.4*sin(2*PI*{l}*t))" for hz, a, l in cfg["pad"]))
for i, c in enumerate(cuts):
    parts.append(kick(c, cfg.get("kick_amp", 0.9) if i < len(cuts) - 1 else 1.0, cfg.get("kick_lo", 50), cfg.get("kick_hi", 150)))
    if cfg.get("swell"):
        hz, amp = cfg["swell"]
        parts.append(swell(max(0, c - 0.6), c, hz, amp))
# pulse: steady ticks/plucks at a BPM, cycling through notes
# One periodic term instead of ~96 unrolled plucks: the unrolled expression made ffmpeg's
# aevalsrc parser fail with "Cannot allocate memory". Equivalent here because each pluck has
# decayed to ~exp(-decay*step) (~1e-8 at decay 120, 16ths @96bpm) before the next one starts.
if cfg.get("pulse"):
    p = cfg["pulse"]; step = 60 / p["bpm"] / p.get("div", 2); s0 = p.get("start", 0.0)
    notes = p["notes"]; n = len(notes)
    last = s0 + step * int((D - 0.8 - s0) / step - 1e-9)  # last pluck start, as the unrolled loop had it
    x = f"mod(t-{s0:.4f},{step:.6f})"
    k = f"mod(floor((t-{s0:.4f})/{step:.6f}),{n})"
    hz = str(notes[-1])
    for i in range(n - 2, -1, -1):
        hz = f"if(eq({k},{i}),{notes[i]},{hz})"
    parts.append(f"if(between(t,{s0:.4f},{last + step:.4f}),{p['amp']}*sin(2*PI*{hz}*{x})*exp(-{p['decay']}*{x}),0)")
fade = f"min(1,t/0.3)*min(1,({D}-t)/0.6)"
expr = f"({'+'.join(parts)})*{fade}"
out = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / "out" / "audio.wav"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"aevalsrc='{expr}':s=48000:d={D}",
                "-af", "aformat=channel_layouts=stereo,loudnorm=I=-14:TP=-1.5:LRA=7", "-ar", "48000", str(out)], check=True)
print("wrote", out, f"({len(expr)} chars)")
