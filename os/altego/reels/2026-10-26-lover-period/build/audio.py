# Original sound for the 2026-10-08b batch (no library track, so it posts as original audio: H14, n=121, 2.99x).
# Synthesized with ffmpeg aevalsrc from build/audio.json + out/timeline.json (written by render.mjs), then
# loudness-normalized TWO-PASS (measure, gain into a limiter, re-measure, then loudnorm linear with the measured_*
# values) so the file lands at -14 LUFS +-1, TP <= -1.5. The 10-08 single-pass version landed near -16.
# Kicks land on every segment cut. The pulse is ONE periodic term (the unrolled-pluck version made
# aevalsrc fail with "Cannot allocate memory" at ~100 terms). Run from the reel folder.
import json, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE.parent / "out"
cfg = json.loads((HERE / "audio.json").read_text(encoding="utf-8"))
# 10-27: the drama look merges audio.json "drama" over the base (deeper kick, bigger pre-cut lift).
import os
_look = os.environ.get("REEL_LOOK") or json.loads((HERE / "reel.json").read_text(encoding="utf-8")).get("look", "paper")
if _look == "drama" and isinstance(cfg.get("drama"), dict):
    cfg = {**cfg, **cfg["drama"]}
tl = json.loads((OUT / "timeline.json").read_text(encoding="utf-8"))
D = tl["dur"]
cuts = list(tl["cuts"])
TARGET_I, TARGET_TP, TARGET_LRA = -14.0, -2.5, 7.0  # 10-14: TP -2.5 (ledger standard: <= -2.5 dBTP after AAC)

def kick(t0, amp, f0=50, f1=150):
    x = f"(t-{t0:.4f})"
    return f"if(gte({x},0),{amp}*sin(2*PI*({f0}*{x}+{(f1-f0)/30:.4f}*(1-exp(-30*{x}))))*exp(-9*{x}),0)"

def pluck(t0, hz, amp, decay):
    x = f"(t-{t0:.4f})"
    return f"if(gte({x},0),{amp}*sin(2*PI*{hz}*{x})*exp(-{decay}*{x}),0)"

def swell(t0, t1, hz, amp):  # rising tone that cuts off at t1 (pre-cut lift)
    return f"if(between(t,{t0:.4f},{t1:.4f}),{amp}*((t-{t0:.4f})/{t1-t0:.4f})^2*sin(2*PI*{hz}*t),0)"

parts = []
parts.append("+".join(f"{a}*sin(2*PI*{hz}*t)*(0.6+0.4*sin(2*PI*{l}*t))" for hz, a, l in cfg["pad"]))
skip = set(cfg.get("no_kick_cuts", []))
for i, c in enumerate(cuts):
    if i in skip:
        continue
    last = i == len(cuts) - 1
    parts.append(kick(c, 1.0 if last else cfg.get("kick_amp", 0.9), cfg.get("kick_lo", 50), cfg.get("kick_hi", 150)))
    if cfg.get("swell"):
        hz, amp = cfg["swell"]
        parts.append(swell(max(0, c - 0.6), c, hz, amp))
# scene-specific one-shots (message pops etc.): [t, hz, amp, decay], kept short (each is one unrolled term)
for t0, hz, amp, decay in tl.get("extra", []):
    parts.append(pluck(t0, hz, amp, decay))
if cfg.get("pulse"):
    p = cfg["pulse"]; step = 60 / p["bpm"] / p.get("div", 2); s0 = p.get("start", 0.0)
    notes = p["notes"]; n = len(notes)
    last = s0 + step * int((D - 0.8 - s0) / step - 1e-9)
    x = f"mod(t-{s0:.4f},{step:.6f})"
    k = f"mod(floor((t-{s0:.4f})/{step:.6f}),{n})"
    hz = str(notes[-1])
    for i in range(n - 2, -1, -1):
        hz = f"if(eq({k},{i}),{notes[i]},{hz})"
    parts.append(f"if(between(t,{s0:.4f},{last + step:.4f}),{p['amp']}*sin(2*PI*{hz}*{x})*exp(-{p['decay']}*{x}),0)")
fade = f"min(1,t/0.3)*min(1,({D}-t)/0.6)"
expr = f"({'+'.join(parts)})*{fade}"
if len(parts) > 40:
    sys.exit(f"too many aevalsrc terms ({len(parts)}); keep it under 40")

raw = OUT / "audio_raw.wav"
out = Path(sys.argv[1]) if len(sys.argv) > 1 else OUT / "audio.wav"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"aevalsrc='{expr}':s=48000:d={D}",
                "-af", "aformat=channel_layouts=stereo", "-ar", "48000", str(raw)], check=True)

# Loudness: gain + limiter, iterated on the measured integrated loudness, then a final linear trim.
# Why not plain two-pass loudnorm: the synth is kick-heavy (crest ~18 dB), so a linear loudnorm to -14 would
# push true peak above 0 and ffmpeg silently falls back to dynamic mode (measured: -15.1 LUFS on reel 1).
# So: pass 1 measures, we apply the measured offset as gain into a -3 dBFS limiter, re-measure, repeat until
# within 0.3 LU, then pass 2 is loudnorm linear with the measured_* values (a sub-dB trim that stays linear).
def measure(path, extra=""):
    af = (extra + "," if extra else "") + f"loudnorm=I={TARGET_I}:TP={TARGET_TP}:LRA=20:print_format=json"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", af, "-f", "null", "-"],
                       capture_output=True, text=True, check=True)
    return json.loads(re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr).group(0))

m0 = measure(raw)
gain = TARGET_I - float(m0["input_i"])
LIM = 10 ** (-3.8 / 20)  # 10-14: -3.8 dBFS (was -3.0) so true peak after AAC clears -2.5 with margin
chain = lambda g: f"volume={g:.2f}dB,alimiter=limit={LIM:.4f}:attack=1:release=60:level=disabled"
for it in range(6):
    m = measure(raw, chain(gain))
    err = TARGET_I - float(m["input_i"])
    if abs(err) <= 0.3:
        break
    gain += err
limited = OUT / "audio_lim.wav"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), "-af", chain(gain), "-ar", "48000", str(limited)], check=True)
m = measure(limited)
ln2 = (f"loudnorm=I={TARGET_I}:TP={TARGET_TP}:LRA=20:measured_I={m['input_i']}:measured_TP={m['input_tp']}"
       f":measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true:print_format=json")
r2 = subprocess.run(["ffmpeg", "-y", "-hide_banner", "-nostats", "-i", str(limited), "-af", ln2, "-ar", "48000", str(out)],
                    capture_output=True, text=True, check=True)
m2 = json.loads(re.search(r"\{[^{}]*\"output_i\"[^{}]*\}", r2.stderr).group(0))
print("wrote", out, f"({len(parts)} terms, {len(expr)} chars)", f"raw I={m0['input_i']} TP={m0['input_tp']}",
      f"gain {gain:+.1f}dB ({it + 1} iters) -> out I={m2['output_i']} TP={m2['output_tp']} type={m2['normalization_type']}")

# 10-14: final trim against ebur128, the meter the ledger verifies with. On this low-LRA synth, loudnorm's own meter and
# ebur128 disagreed by 0.5 LU (reel B: loudnorm -14.0, ebur128 -13.5). Apply the ebur128 residual as a plain volume
# change, but only if the true peak still clears TARGET_TP afterwards.
def ebur(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-filter_complex", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True, check=True)
    summ = r.stderr[r.stderr.rfind("Summary:"):]
    return float(re.search(r"I:\s+(-?[\d.]+) LUFS", summ).group(1)), float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", summ).group(1))
i3, tp3 = ebur(out)
i3_ln = float(measure(out)["input_i"])
# Aim at the midpoint of the two meters so the file is within +-0.3 LU on both (B: ebur128 -13.52 vs loudnorm -14.0).
err = TARGET_I - (i3 + i3_ln) / 2
if abs(err) > 0.1 and tp3 + err <= TARGET_TP:
    trimmed = OUT / "audio_trim.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(out), "-af", f"volume={err:.2f}dB", "-ar", "48000", str(trimmed)], check=True)
    trimmed.replace(out)
    i4, tp4 = ebur(out)
    print(f"trim {err:+.2f}dB -> ebur128 I={i4} TP={tp4}, loudnorm I={measure(out)['input_i']}")
else:
    print(f"no trim (ebur128 I={i3} TP={tp3}, loudnorm I={i3_ln})")
