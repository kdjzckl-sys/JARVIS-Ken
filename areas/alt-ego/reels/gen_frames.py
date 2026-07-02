#!/usr/bin/env python3
"""Alt. Ego keystone reel batch - Pollinations start-frame generator.
Free stack: image.pollinations.ai (FLUX-backed, no key). Vertical 1080x1920.
Reveal cards (r*-c*REVEAL) are generated as EMPTY premium UI backplates -
the label text is composited in Canva/CapCut finishing (FLUX text is unreliable).
"""
import os, sys, time, urllib.parse, urllib.request

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "frames")
os.makedirs(OUT, exist_ok=True)
STYLE = ", dark cinematic, premium, high contrast, film grain, moody volumetric light, 9:16 vertical composition, no text, no watermark, no people faces"

# (id, seed, prompt)  -- reveal cards use a text-free UI backplate prompt
CARDS = [
 # ---- Reel 1: "The app read me" (secret) ----
 ("r1-c1", 1101, "Dark minimalist bedroom at 6am, a single phone glowing face-down on rumpled sheets, cold blue moonlight through blinds, no people"),
 ("r1-c2", 1102, "Extreme macro of a black glass smartphone screen, one faint amber glowing prompt on pure-black UI, shallow depth of field, no face"),
 ("r1-c3", 1103, "Dim room, a single glowing question mark reflected on a rain-streaked window, deep shadow, teal and black palette, no people"),
 ("r1-c4REVEAL", 1104, "Cinematic UI backplate on black glass: two vertical identity panels split by a thin glowing divider line, left panel dissolving into faint ash particles, right panel crystallizing in cold white light, premium empty motion-graphic card, no text, no face"),
 ("r1-c5", 1105, "A cracked theatrical mask under a single hard spotlight on a black stage, dramatic chiaroscuro, no people"),
 ("r1-c6", 1106, "Blueprint lines of white light assembling a faceless human silhouette out of darkness, architectural, no identifiable features"),
 ("r1-c7", 1107, "Matte-black end card, one thin amber horizontal line across the lower third, vast negative space, premium minimal"),
 # ---- Reel 2: "POV: it stops you lying to yourself" (identity) ----
 ("r2-c1", 1201, "Dark scene, a hand reaching toward a glowing phone on a black marble table, cold cinematic rim light, no face"),
 ("r2-c2", 1202, "Pure-black screen with a single pulsing dot of white light, minimal premium UI, deep black"),
 ("r2-c3REVEAL", 1203, "Cinematic UI backplate on black glass: split-frame with two blank name-cards side by side divided by a thin line, left card greyed and dim, right card igniting warm gold light, premium empty motion-graphic, no text, no face"),
 ("r2-c4", 1204, "A hall of blurred neon masks receding into darkness, escapist chaotic color dissolving to black, no people"),
 ("r2-c5", 1205, "A single sharp faceless silhouette stepping out of fog into a shaft of cold white light, dark"),
 ("r2-c6", 1206, "Three glowing monoliths standing in a black void, faintly lit from within, architectural, premium"),
 ("r2-c7", 1207, "Matte-black end card, thin gold horizontal line lower third, vast negative space, minimal"),
 # ---- Reel 3: "Day in my life, but it called me out" (contrarian) ----
 ("r3-c1", 1301, "Dark pre-dawn, steam rising off a cold plunge tub in a bare concrete room, single cold overhead light, no people"),
 ("r3-c2", 1302, "Empty industrial gym at dawn, one loaded barbell, dust drifting in a shaft of blue light, no people"),
 ("r3-c3", 1303, "A phone resting on a chalk-dusted bench, screen glowing faint amber, deep shadow, cinematic close-up, no face"),
 ("r3-c4REVEAL", 1304, "Cinematic UI backplate on black glass: a single wide diagnostic card split top and bottom by a thin glowing line, cold high-contrast blank panels, premium empty motion-graphic, no text, no face"),
 ("r3-c5", 1305, "A single theatrical costume hanging alone in a dark locker-room under one spotlight, chiaroscuro, no people"),
 ("r3-c6", 1306, "Blueprint-of-light daily schedule reassembling on a black wall, architectural glow, faceless"),
 ("r3-c7", 1307, "A single checkmark of white light carved into black stone, minimal"),
 ("r3-c8", 1308, "Matte-black end card, thin amber horizontal line lower third, vast negative space, premium minimal"),
 # ---- Reel 4: "Someone your age already knows who they are" (status-threat) ----
 ("r4-c1", 1401, "Two faceless silhouettes standing in fog facing each other, one sharp one blurred, cold cinematic backlight, dark"),
 ("r4-c2", 1402, "An empty audition stage, single spotlight on a taped X mark on the floor, dust motes, dramatic chiaroscuro, no people"),
 ("r4-c3REVEAL", 1403, "Cinematic identity-card backplate on black glass: two stacked blank panels divided by a thin igniting line, top panel dissolving grey, bottom panel igniting white, premium empty motion-graphic, no text, no face"),
 ("r4-c4", 1404, "A thin bridge of white light spanning a black chasm between two dark cliffs, minimal, no people"),
 ("r4-c5", 1405, "A faceless silhouette assembled from architectural light-lines stepping forward, cold white on black"),
 ("r4-c6", 1406, "A glowing rank-emblem carved from dark stone, cold light, no numbers no logos, premium"),
 ("r4-c7", 1407, "Matte-black end card, thin white horizontal line lower third, vast negative space, minimal"),
 # ---- Reel 5: "In a year you'll be him - or still guessing" (future-pacing) ----
 ("r5-c1", 1501, "A lone faceless figure silhouette standing at a fork of two glowing paths in dark fog, cold light"),
 ("r5-c2", 1502, "Two diverging roads of light on black, one looping back on itself, one climbing away into distance, minimal, cinematic"),
 ("r5-c3", 1503, "A spiral of faint quiz-cards dissolving into dust in darkness, no people"),
 ("r5-c4REVEAL", 1504, "Cinematic UI backplate on black glass: an archetype name-card with a large blank glowing numeric counter frame beside it, cold white light on deep black, premium empty motion-graphic, no text, no face"),
 ("r5-c5", 1505, "Two overlapping glowing rings merging on black, one faintly lit, premium"),
 ("r5-c6", 1506, "A single unbreakable chain-link of white light resting on black stone, minimal"),
 ("r5-c7", 1507, "A crossroads sign made of light dissolving into a shaft of dawn, dark, no people"),
 ("r5-c8", 1508, "Matte-black end card, thin gold horizontal line lower third, vast negative space, minimal"),
]

def fetch(cid, seed, prompt):
    full = prompt + STYLE
    enc = urllib.parse.quote(full, safe="")
    url = f"https://image.pollinations.ai/prompt/{enc}?width=1080&height=1920&seed={seed}&nologo=true&model=flux"
    dest = os.path.join(OUT, cid + ".jpg")
    for attempt in range(1, 4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "altego-reel/1.0"})
            with urllib.request.urlopen(req, timeout=90) as r:
                data = r.read()
            if len(data) < 3000:
                raise ValueError(f"tiny payload {len(data)}B")
            with open(dest, "wb") as f:
                f.write(data)
            print(f"OK  {cid:14s} {len(data)//1024:4d}KB seed={seed}")
            return True
        except Exception as e:
            print(f"..  {cid:14s} attempt {attempt} failed: {e}")
            time.sleep(4)
    print(f"XX  {cid:14s} ALL ATTEMPTS FAILED")
    return False

if __name__ == "__main__":
    ok = 0
    for cid, seed, prompt in CARDS:
        if fetch(cid, seed, prompt):
            ok += 1
        time.sleep(1.5)
    print(f"\nDONE {ok}/{len(CARDS)} frames -> {OUT}")
