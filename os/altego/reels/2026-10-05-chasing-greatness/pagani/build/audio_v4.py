"""v4 audio = v3 Bolt-audio mix + two short whooshes on the whip pans (F60, F120).

The whoosh file peaks at src 1.063 s; each whip uses src 0.85-1.25 s, placed so the peak lands on the cut.
Writes to audio/v4/ so the v3 stems stay untouched.
Run:  python .../build/audio_v4.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mix, bolt_audio

AU4 = os.path.join(mix.AU, "v4")
os.makedirs(AU4, exist_ok=True)
mix.S["whip"] = mix.S["whoosh"]
LEAD = 1.063 - 0.85                       # seconds from the clip's in-point to its peak
for cut in (60, 120):
    f = cut - round(LEAD * mix.FPS)       # start frame so the peak sits on the cut
    mix.EV.append((f, "whip", 0.85, 0.40, -7, 0.15, f"whip pan into F{cut}"))
bolt_audio.AU = AU4
bolt_audio.main()
