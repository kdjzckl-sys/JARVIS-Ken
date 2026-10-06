"""Chasing Greatness sound design: places every SFX on its frame (t = frame/30) and renders the stems.

Run:  python os/altego/reels/2026-10-05-chasing-greatness/pagani/build/mix.py
Outputs (pagani/audio/):
  sfx_stem_BAKE_12s.wav        SFX only. This is what gets baked into the export (Kenneth, 2026-10-05 change).
  bed_stem_120bpm_12s.wav      Royalty-free fallback bed, retimed to 120 BPM, drop at 7.00s, near-silence F195-F209.
  mix_FALLBACK_sfx+bed_12s.wav Both, loudness-normalised. Use only if no Instagram-editor track is added.
The event table below IS the sound map (sound-map.md is generated from it, so they cannot drift).
"""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
AU = os.path.join(os.path.dirname(HERE), "audio")
SRC = os.path.join(AU, "src")
FPS, LEN = 30, 12.0

S = {  # short keys -> source files in audio/src
    "sq1": "freesound-71224_30-sneaker-squeaks.mp3", "sq2": "freesound-88502_sneaker-squeak-rubber.mp3",
    "bnc": "mixkit-2085_basketball-bouncing.wav", "gnd": "mixkit-2083_ball-hitting-ground.wav",
    "rim": "mixkit-2093_basketball-hard-hit.wav", "swish": "freesound-518048_basketball-net-swish.mp3",
    "net": "mixkit-2084_basketball-hitting-net.wav", "cheer": "mixkit-462_huge-crowd-cheering-victory.wav",
    "clay": "freesound-479289_claycourt-slide.mp3", "pop": "freesound-338122_tennis-ball-being-hit.mp3",
    "pop2": "freesound-710041_tennis-ball-hit.mp3", "clap": "mixkit-362_stadium-crowd-light-applause.wav",
    "gun": "freesound-452815_cap-gun-bang.mp3", "feet": "freesound-250538_group-running-concrete.mp3",
    "breath": "freesound-609482_running-breathing-panting.mp3", "roar": "mixkit-3022_stadium-joy-shouting-crowd.wav",
    "riser": "mixkit-790_cinematic-trailer-riser.wav", "bass": "mixkit-2299_short-bass-hit.wav",
    "whoosh": "mixkit-1492_cinematic-whoosh-fast-transition.wav", "logo": "mixkit-2900_movie-logo-intro-impact.wav",
}

# (frame, key, src_in_s, dur_s, gain_db, fade_out_s, note)  -- frame = where the transient lands.
# src_in is set ~10-20ms before each file's detected onset so the hit lands on the frame, not after it.
EV = [
    # Basketball F0-F59: one hit per 5-frame hold; on-beat holds (F0/15/30/45) are the loud ones.
    (0,   "sq1", 4.655, .35, -3, .1, "H1 sneaker squeak, take-off (title + first still on screen)"),
    (5,   "bnc", 0.100, .30, -9, .1, "H2 ball bounce"),
    (10,  "sq1", 5.095, .30, -9, .1, "H3 squeak"),
    (15,  "gnd", 0.230, .40, -3, .1, "H4 ball hits floor (beat)"),
    (20,  "sq2", 7.000, .35, -9, .1, "H5 squeak"),
    (25,  "bnc", 0.100, .30, -10, .1, "H6 bounce"),
    (30,  "sq1", 4.385, .30, -3, .1, "H7 squeak (beat)"),
    (35,  "gnd", 0.230, .35, -10, .1, "H8 floor tap"),
    (40,  "rim", 0.085, .40, -1, .1, "H9 ball over the rim: rim hit (win moment)"),
    (45,  "swish", 5.030, .70, 0, .2, "H10 swish through the net (beat)"),
    (45,  "net", 0.155, .50, -5, .2, "H10 net layer"),
    (47,  "cheer", 1.230, .43, -5, .05, "H10-11 crowd erupts, hard-cut at F60 with the picture"),
    (50,  "sq2", 4.640, .30, -8, .1, "H11 landing squeak"),
    (55,  "bnc", 0.100, .15, -12, .05, "H12 loose ball"),
    # Tennis F60-F119: shot early, reaction late (midas).
    (60,  "clay", 93.840, .45, -4, .15, "H1 shoe slide into the serve (beat, hard cut)"),
    (65,  "clay", 109.645, .30, -10, .1, "H2 slide"),
    (70,  "clay", 119.455, .30, -11, .1, "H3 slide"),
    (75,  "pop", 4.040, .60, 0, .2, "H4 racket pop at contact (beat)"),
    (75,  "pop2", 0.475, .35, -7, .1, "H4 pop layer"),
    (80,  "pop", 7.845, .40, -9, .1, "H5 ball thwock, far court"),
    (85,  "clay", 13.430, .40, -9, .1, "H6 slide, follow-through"),
    (90,  "clap", 4.100, 1.00, -4, .05, "H7-12 crowd reaction (beat), hard-cut at F120"),
    (105, "cheer", 5.370, .50, -11, .05, "H10 crowd swell layer (beat)"),
    # Sprint F120-F179 -> freeze.
    (120, "gun", 0.020, 1.00, 0, .3, "H1 starter gun (beat, hard cut)"),
    (120, "feet", 1.000, 2.00, -9, .2, "H1-12 spikes / feet under the drive phase"),
    (135, "breath", 1.660, 1.50, -9, .3, "H4 breath (beat)"),
    (118, "riser", 0.000, 2.57, -3, .05, "riser: inaudible start, builds F150, peaks F194"),
    (165, "roar", 5.340, .97, -2, .35, "H10 roar at the line (beat); dies out by F194"),
    # F195-F209: nothing. Near-silence is the point.
    (210, "bass", 0.050, 1.10, 0, .3, "DROP: bass hit on CHASE YOUR OWN GREATNESS"),
    (297, "whoosh", 1.050, 1.33, -3, .2, "frozen sprinter -> brand figure (whoosh peaks F297, starts ~F265)"),
    (300, "logo", 4.420, 2.00, -2, .6, "end card: logo impact"),
    (300, "bass", 0.050, 1.10, -5, .3, "end card: sub layer under the logo hit"),
]
# 'whoosh' is anchored to its PEAK (src 1.063s), so it starts 1.05s before F297. All others anchor at src_in.

BED_SRC = os.path.join(AU, "bed", "mixkit-music-33_motivating-mornings_SOURCE.mp3")
BED_TEMPO = 120 / 121.1          # measured 121.1 BPM -> 120 (0.9% slower, inaudible)
BED_DROP_SRC = 12.1536           # downbeat where the track's energy doubles (measured)
BED_IN = BED_DROP_SRC / BED_TEMPO - 7.0   # in the retimed track, so the drop lands at 7.000s

def run(a):
    r = subprocess.run(a, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    if r.returncode: sys.exit(r.stderr[-2000:])

def render_sfx(out):
    args, chains, labels = ["ffmpeg", "-v", "error", "-y"], [], []
    for i, (f, k, sin, dur, g, fo, _) in enumerate(EV):
        start = f / FPS - (1.05 if k == "whoosh" else 0)
        args += ["-ss", f"{sin:.3f}", "-t", f"{dur:.3f}", "-i", os.path.join(SRC, S[k])]
        ms = max(0, round(start * 1000))
        chains.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=0.004,"
                      f"afade=t=out:st={max(0, dur - fo):.3f}:d={fo:.3f},volume={g}dB,adelay={ms}|{ms}[e{i}]")
        labels.append(f"[e{i}]")
    fc = ";".join(chains) + ";" + "".join(labels) + f"amix=inputs={len(EV)}:normalize=0,apad,atrim=0:{LEN},alimiter=limit=0.89[o]"
    run(args + ["-filter_complex", fc, "-map", "[o]", "-ar", "48000", "-c:a", "pcm_s16le", out])

def render_bed(out):
    # 120 BPM, drop at 7.0s. Duck to near-silence F195-F209 (6.5-7.0s); slight dip under the sport hits.
    env = "volume='if(between(t,6.5,7.0),0.03,if(lt(t,6.5),0.55,1.0))':eval=frame"
    run(["ffmpeg", "-v", "error", "-y", "-i", BED_SRC, "-af",
         f"atempo={BED_TEMPO:.6f},atrim=start={BED_IN:.4f}:duration={LEN},asetpts=PTS-STARTPTS,"
         f"aformat=sample_rates=48000:channel_layouts=stereo,{env},afade=t=out:st={LEN-0.05}:d=0.05",
         "-c:a", "pcm_s16le", out])

def render_mix(sfx, bed, out):
    run(["ffmpeg", "-v", "error", "-y", "-i", sfx, "-i", bed, "-filter_complex",
         "[1:a]volume=-5dB[b];[0:a][b]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,"
         f"aresample=48000,atrim=0:{LEN}[o]", "-map", "[o]", "-c:a", "pcm_s16le", out])

def sound_map(out):
    rows = ["| Frame | Time (s) | Hold / beat | Sound | Source file | In (s) | Len (s) | Gain dB |", "|---|---|---|---|---|---|---|---|"]
    for f, k, sin, dur, g, fo, note in sorted(EV, key=lambda e: e[0]):
        rows.append(f"| F{f} | {f/FPS:.3f} | {note} | {k} | `{S[k]}` | {sin:.3f} | {dur:.2f} | {g} |")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write("\n".join(rows) + "\n")

if __name__ == "__main__":
    sfx = os.path.join(AU, "sfx_stem_BAKE_12s.wav"); bed = os.path.join(AU, "bed_stem_120bpm_12s.wav")
    render_sfx(sfx); render_bed(bed); render_mix(sfx, bed, os.path.join(AU, "mix_FALLBACK_sfx+bed_12s.wav"))
    sound_map(os.path.join(AU, "_event_table.md"))
    print(f"bed in-point {BED_IN:.4f}s of the retimed track; stems + mix written to {AU}")
