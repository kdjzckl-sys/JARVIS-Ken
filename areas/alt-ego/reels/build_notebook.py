#!/usr/bin/env python3
"""Builds the Colab LTX-Video animate notebook for the Alt. Ego keystone batch.
Free surface: Colab T4 GPU (no quota). Image-to-video via diffusers LTXImageToVideoPipeline.
This notebook is the MANUAL free-surface step - Kenneth uploads frames, runs cells, downloads clips.
"""
import json, os

# per-card LTX animate prompts: subtle cinematic motion, LTX likes gentle moves
ANIM = {
 # Reel 1
 "r1-c1": "slow cinematic push-in toward the glowing face-down phone, dust motes drifting in cold moonlight, faint breathing of light on the sheets",
 "r1-c2": "the faint amber prompt text softly pulses and glows brighter, extreme macro, subtle focus rack across the black glass",
 "r1-c3": "rain streaks slide slowly down the window, the glowing question mark reflection shimmers and warps gently",
 "r1-c4REVEAL": "left panel dissolves into drifting ash particles while the right panel crystallizes and brightens in cold white light, thin divider line glows, premium slow reveal",
 "r1-c5": "slow orbit around the cracked mask under the hard spotlight, shadows shifting, faint dust in the beam",
 "r1-c6": "white blueprint light-lines draw and assemble the faceless silhouette upward out of darkness, energy flowing along the lines",
 "r1-c7": "the thin amber line slowly draws across the frame left to right, subtle grain shimmer, near-still hold",
 # Reel 2
 "r2-c1": "the hand drifts slowly toward the glowing phone, cold rim light flickers gently, shallow slow push-in",
 "r2-c2": "the single dot of white light pulses slowly like a heartbeat on pure black, faint bloom",
 "r2-c3REVEAL": "left name-card stays greyed and dim while the right card ignites in warm gold light, thin divider line flares, slow premium reveal",
 "r2-c4": "the hall of neon masks recedes and blurs deeper into darkness, colors dissolving to black, slow dolly back",
 "r2-c5": "the faceless silhouette steps forward out of the fog into the cold shaft of light, fog curling",
 "r2-c6": "slow lateral drift past the three glowing monoliths, inner light pulsing faintly, volumetric haze",
 "r2-c7": "the gold line slowly draws across the frame, subtle grain, near-still hold",
 # Reel 3
 "r3-c1": "steam rises and curls slowly off the cold plunge water, cold overhead light flickers, slow push-in",
 "r3-c2": "dust drifts through the shaft of blue light over the barbell, slow cinematic dolly across the empty gym",
 "r3-c3": "the amber phone screen glow pulses softly, chalk dust drifts, shallow slow focus rack",
 "r3-c4REVEAL": "the thin divider line ignites and sweeps across splitting the diagnostic card top from bottom, cold high-contrast panels brighten, slow premium reveal",
 "r3-c5": "the lone costume sways almost imperceptibly under the spotlight, dust falling through the beam, slow orbit",
 "r3-c6": "blueprint light-lines redraw and reassemble the daily schedule on the black wall, energy flowing",
 "r3-c7": "the white checkmark carves and glows into the black stone, light blooming outward, near-still",
 "r3-c8": "the amber line slowly draws across the frame, subtle grain shimmer, near-still hold",
 # Reel 4
 "r4-c1": "slow push between the two faceless silhouettes in fog, one sharpening one blurring, cold backlight breathing",
 "r4-c2": "dust motes drift through the single spotlight on the taped X, slow cinematic push-in on the empty stage",
 "r4-c3REVEAL": "top panel dissolves grey while the bottom panel ignites white, thin line flares between them, slow premium reveal",
 "r4-c4": "slow cinematic track across the thin bridge of light spanning the black chasm, faint particles rising",
 "r4-c5": "architectural light-lines assemble the faceless silhouette as it steps forward, cold energy flowing",
 "r4-c6": "slow orbit around the glowing stone rank-emblem, cold light pulsing, faint haze",
 "r4-c7": "the white line slowly draws across the frame, subtle grain, near-still hold",
 # Reel 5
 "r5-c1": "slow push-in on the lone figure at the fork of two glowing paths, fog drifting, cold light breathing",
 "r5-c2": "the two roads of light animate - one loops back on itself, one climbs away into the distance, slow reveal",
 "r5-c3": "the spiral of faint quiz-cards dissolves and scatters into dust, slow rotation into darkness",
 "r5-c4REVEAL": "the archetype name-card ignites and the blank counter frame beside it pulses and fills with cold white light, slow premium reveal",
 "r5-c5": "the two glowing rings drift and merge together on black, light flaring at the overlap, slow motion",
 "r5-c6": "slow push-in on the single chain-link of light on black stone, faint pulse along the metal",
 "r5-c7": "the crossroads sign of light dissolves into a rising shaft of dawn, particles lifting, slow reveal",
 "r5-c8": "the gold line slowly draws across the frame, subtle grain, near-still hold",
}

def md(txt):
    return {"cell_type":"markdown","metadata":{},"source":[l+"\n" for l in txt.split("\n")]}
def code(txt):
    return {"cell_type":"code","metadata":{},"execution_count":None,"outputs":[],"source":[l+"\n" for l in txt.split("\n")]}

cells = []
cells.append(md("""# Alt. Ego — Keystone Reel Batch · LTX-Video animate (FREE / Colab T4)

**This is the MANUAL free-surface step.** Nothing auto-exports. You run each cell top-to-bottom.

**Order:**
1. Runtime → Change runtime type → **T4 GPU** → Save.
2. Run **Cell 1** (GPU check) — confirm a GPU is listed.
3. Run **Cell 2** (install) — ~3–5 min.
4. Run **Cell 3** (upload) — upload all 37 `.jpg` start frames from `areas/alt-ego/reels/frames/`.
5. Run **Cell 4** (load model) — ~2 min first time.
6. Run **Cell 5** (animate all) — loops every frame → 3s clip. ~20–40 min for 37 clips on T4.
7. Run **Cell 6** (zip + download) — grabs `altego_clips.zip`.

License note: **LTX-Video is commercial-safe** (the only thing you post). No watermark.
Reveal cards (`*REVEAL`) are animated as text-free backplates — you composite the label text in Canva/CapCut after."""))

cells.append(md("## Cell 1 — GPU check"))
cells.append(code("!nvidia-smi"))

cells.append(md("## Cell 2 — Install (LTX-Video via diffusers)"))
cells.append(code("!pip -q install \"diffusers>=0.32.0\" transformers accelerate imageio imageio-ffmpeg sentencepiece\nprint('installed')"))

cells.append(md("## Cell 3 — Upload start frames\nUpload every `.jpg` in `areas/alt-ego/reels/frames/` (37 files). Re-run if you miss any."))
cells.append(code("""import os
from google.colab import files
os.makedirs('frames', exist_ok=True)
up = files.upload()
for name, data in up.items():
    with open(os.path.join('frames', name), 'wb') as f:
        f.write(data)
print('frames present:', sorted(os.listdir('frames')))"""))

cells.append(md("## Cell 4 — Load LTX-Video image-to-video pipeline"))
cells.append(code("""import torch
from diffusers import LTXImageToVideoPipeline
pipe = LTXImageToVideoPipeline.from_pretrained('Lightricks/LTX-Video', torch_dtype=torch.bfloat16)
pipe.to('cuda')
pipe.enable_model_cpu_offload()  # fits T4 VRAM
print('LTX ready')"""))

anim_lines = ",\n".join([f'    {json.dumps(k)}: {json.dumps(v)}' for k,v in ANIM.items()])
cell5 = """import os, torch
from diffusers.utils import load_image, export_to_video

ANIM = {
%s
}

NEG = "blurry, low quality, distorted faces, extra limbs, text artifacts, watermark, logo, jpeg artifacts, oversaturated"
os.makedirs('clips', exist_ok=True)
frames = sorted(f for f in os.listdir('frames') if f.lower().endswith(('.jpg','.png')))
gen = torch.Generator('cuda')

for fn in frames:
    cid = os.path.splitext(fn)[0]
    prompt = ANIM.get(cid, "subtle slow cinematic motion, dark premium, gentle light shimmer")
    img = load_image(os.path.join('frames', fn))
    img = img.resize((704, 1216))  # LTX-friendly 9:16 (multiple of 32)
    gen.manual_seed(hash(cid) %% (2**31))
    out = pipe(image=img, prompt=prompt, negative_prompt=NEG,
               width=704, height=1216, num_frames=73, num_inference_steps=40,
               guidance_scale=3.0, generator=gen).frames[0]
    dest = os.path.join('clips', cid + '.mp4')
    export_to_video(out, dest, fps=24)   # 73f/24 ~= 3.0s
    print('rendered', dest)
print('ALL CLIPS DONE:', sorted(os.listdir('clips')))""" % anim_lines
cells.append(md("## Cell 5 — Animate all frames → 3s clips\n~3s per card at 24fps (73 frames). Reveal cards use text-free motion; add text in finishing."))
cells.append(code(cell5))

cells.append(md("## Cell 6 — Zip + download all clips"))
cells.append(code("""import shutil
from google.colab import files
shutil.make_archive('altego_clips', 'zip', 'clips')
files.download('altego_clips.zip')
print('downloaded altego_clips.zip — drop clips into CapCut/Canva to finish')"""))

nb = {"cells":cells,
      "metadata":{"accelerator":"GPU","colab":{"provenance":[],"gpuType":"T4"},
                  "kernelspec":{"display_name":"Python 3","name":"python3"},
                  "language_info":{"name":"python"}},
      "nbformat":4,"nbformat_minor":0}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "colab", "altego_keystone_ltx_colab.ipynb")
with open(out, "w", encoding="utf-8") as f:
    json.dump(nb, f, indent=1)
print("wrote", out, "cells:", len(cells))
