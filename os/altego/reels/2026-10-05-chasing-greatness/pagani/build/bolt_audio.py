"""Bolt section with the ORIGINAL race audio from Kenneth's screen recording (Kenneth 2026-10-06).

Run:  python os/altego/reels/2026-10-05-chasing-greatness/pagani/build/bolt_audio.py
- SFX stem rebuilt without the sprint feet / breath / roar (the real crowd replaces them). The F120 gun SFX stays:
  the broadcast gun is at 423.18s in the recording, before the picture starts (424.4s), so nothing doubles.
  The riser stays (it's score, not diegetic) and still peaks at F194.
- Recording audio laid in sync with the picture cuts: F120-F134 <- 424.400s, F135-F164 <- 448.733s,
  F165 on <- 449.733s at NORMAL speed (no time-stretch) running through the freeze, faded out by F200.
- Bolt audio level matched to the basketball/tennis sections (short-term loudness), then the whole mix is
  two-pass loudnormed to -14 LUFS / -1.5 dBTP.
Outputs: audio/sfx_stem_noSprintFoley_12s.wav, audio/bolt_source_12s.wav, audio/mix_boltaudio_12s.wav
"""
import os, sys, re, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mix, real

AU = mix.AU
DROP = {("feet", 120), ("breath", 135), ("roar", 165)}
SEGS = [  # (timeline start s, source start s, duration s)
    (120 / 30, 424.400, 15 / 30),
    (135 / 30, 448.733, 30 / 30),
    (165 / 30, 449.733, (200 - 165) / 30 + 0.05),   # runs on at 1x into the freeze, gone by F200
]
FADE_OUT_START = 190 / 30   # crowd spills into the freeze, fades F190 -> F200 under the riser peak

def run(a):
    r = subprocess.run(a, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    if r.returncode: sys.exit(r.stderr[-2000:])
    return r.stderr

def bolt_track(out):
    # The recording's AAC carries odd timestamps (adelay/atrim misbehave on it), so each piece is first
    # cut to a plain WAV, then placed.
    args, chains = ["ffmpeg", "-v", "error", "-y"], []
    for i, (t0, s0, d) in enumerate(SEGS):
        piece = os.path.join(AU, f"_bolt_piece_{i}.wav")
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s0:.3f}", "-i", real.SRC, "-t", f"{d:.3f}", "-vn",
             "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", piece])
        args += ["-i", piece]
        ms = round(t0 * 1000)
        chains.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,asetpts=PTS-STARTPTS,"
                      f"afade=t=in:d=0.008,afade=t=out:st={d-0.008:.3f}:d=0.008,adelay={ms}|{ms}[s{i}]")
    fc = ";".join(chains) + ";" + "".join(f"[s{i}]" for i in range(len(SEGS))) + \
         f"amix=inputs={len(SEGS)}:normalize=0,apad,atrim=0:{mix.LEN}," \
         f"afade=t=out:st={FADE_OUT_START:.3f}:d={200/30-FADE_OUT_START:.3f}[o]"
    run(args + ["-filter_complex", fc, "-map", "[o]", "-ar", "48000", "-c:a", "pcm_s16le", out])
    for i in range(len(SEGS)): os.remove(os.path.join(AU, f"_bolt_piece_{i}.wav"))

def short_term(fn, t0, t1):
    """Mean short-term loudness (LUFS) of fn between t0 and t1."""
    err = run(["ffmpeg", "-hide_banner", "-ss", str(t0), "-t", str(t1 - t0), "-i", fn, "-af", "ebur128", "-f", "null", "-"])
    m = re.search(r"Integrated loudness:\s+I:\s+(-?[\d.]+)", err)
    return float(m.group(1))

def main():
    sfx = os.path.join(AU, "sfx_stem_noSprintFoley_12s.wav")
    keep = [e for e in mix.EV if (e[1], e[0]) not in DROP]
    mix.EV[:] = keep
    mix.render_sfx(sfx)
    bolt = os.path.join(AU, "bolt_source_12s.wav")
    bolt_track(bolt)
    ref = short_term(sfx, 0.0, 4.0)            # basketball + tennis sections
    src = short_term(bolt, 4.0, 6.3)           # the race audio while it's at full level
    gain = ref - src
    print(f"loudness: sfx F0-F119 {ref:.1f} LUFS, bolt source {src:.1f} LUFS -> bolt gain {gain:+.1f} dB")
    pre = os.path.join(AU, "_mix_pre.wav")
    run(["ffmpeg", "-v", "error", "-y", "-i", sfx, "-i", bolt, "-filter_complex",
         f"[1:a]volume={gain:.2f}dB[b];[0:a][b]amix=inputs=2:normalize=0,alimiter=limit=0.95[o]",
         "-map", "[o]", "-c:a", "pcm_s16le", pre])
    err = run(["ffmpeg", "-hide_banner", "-i", pre, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"])
    js = json.loads(err[err.rindex("{"):err.rindex("}") + 1])
    out = os.path.join(AU, "mix_boltaudio_12s.wav")
    run(["ffmpeg", "-v", "error", "-y", "-i", pre, "-af",
         f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:"
         f"measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true,"
         f"aresample=48000,atrim=0:{mix.LEN}", "-c:a", "pcm_s16le", out])
    os.remove(pre)
    print("written:", sfx, bolt, out)

if __name__ == "__main__":
    main()
