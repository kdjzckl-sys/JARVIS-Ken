# Original sound for reel 3 (no library track): kick per card change, tick on the half-card, D drone, end hit.
# Writes an ffmpeg aevalsrc expression, renders out/audio.wav (48k stereo, 15.0s), loudness-normalized to -14 LUFS.
import subprocess
HOOK, CARD, FPS = 36, 32, 30
kicks = [HOOK / FPS + i * CARD / FPS for i in range(12)] + [420 / FPS]
ticks = [k + CARD / FPS / 2 for k in kicks[:-1]]
def kick(t0, amp):  # pitch-swept sine, phase-integrated sweep 150->50 Hz
    x = f"(t-{t0:.4f})"
    return f"if(gte({x},0),{amp}*sin(2*PI*(50*{x}+3.3333*(1-exp(-30*{x}))))*exp(-9*{x}),0)"
def tick(t0):
    x = f"(t-{t0:.4f})"
    return f"if(gte({x},0),0.10*sin(2*PI*3200*{x})*exp(-60*{x}),0)"
drone = "0.07*sin(2*PI*73.42*t)*(0.6+0.4*sin(2*PI*0.25*t))+0.04*sin(2*PI*110*t)*(0.5+0.5*sin(2*PI*0.5*t))"
fade = "min(1,t/0.4)*min(1,(15-t)/0.6)"
parts = [kick(k, 0.9 if i < 12 else 1.0) for i, k in enumerate(kicks)] + [tick(t) for t in ticks]
expr = f"({drone}+{'+'.join(parts)})*{fade}"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"aevalsrc='{expr}':s=48000:d=15",
                "-af", "aformat=channel_layouts=stereo,loudnorm=I=-14:TP=-1.5:LRA=7", "-ar", "48000", "out/audio.wav"], check=True)
print("wrote out/audio.wav")
