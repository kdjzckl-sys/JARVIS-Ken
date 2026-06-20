import urllib.parse, urllib.request, os, time

OUT = os.path.dirname(os.path.abspath(__file__))

shots = {
    "shot1-tunnel-mouth": ("cinematic vertical 9:16, lone male figure seen from behind in full silhouette, standing still at the mouth of a long dark concrete tunnel, faint cold blue light glowing at the far end, volumetric haze, wet concrete floor reflecting the distant light, deep shadows, no visible face, anonymous, moody, teal and charcoal color grade, film grain, anamorphic, shot on cinema camera, shallow depth of field, dark minimal, atmospheric, high contrast, premium", 77),
    "shot2-predawn-runner": ("cinematic vertical 9:16, lone runner seen from behind mid-stride on an empty wet asphalt road, pre-dawn blue hour, cold breath visible in the air, faint headlamp glow, distant streetlights bokeh, low fog at ground level, no visible face, anonymous athlete silhouette, moody cold blue grade, film grain, motion energy, atmospheric, shallow depth of field, dark cinematic, premium", 88),
    "shot3-tunnel-walk": ("cinematic vertical 9:16, lone male figure walking away from camera through a dark concrete tunnel toward a growing warm light at the end, rim-lit silhouette, volumetric god rays, haze, wet reflective floor, deep shadows transitioning to warm glow ahead, no visible face, anonymous, teal-to-amber color transition, film grain, anamorphic flare, cinematic, premium, high contrast", 77),
    "shot4-spotlight-void": ("cinematic vertical 9:16, lone male figure standing in a single hard top-down spotlight inside a pure black void, shoulders back, faint atmospheric haze catching the light cone, dramatic chiaroscuro, no visible face, anonymous silhouette, theatrical, minimal, isolated, warm white key light against total black, film grain, premium, cinematic, high contrast", 99),
    "shot6-emerge-warm-light": ("cinematic vertical 9:16, lone male figure walking toward camera emerging from a dark tunnel into full warm golden light, strong backlight and lens flare obscuring the face completely, face lost in glare, anonymous, rim-lit shoulders, volumetric warm haze, dust particles in the light, amber and gold grade, hopeful resolve, film grain, anamorphic flare, cinematic, premium, shallow depth of field", 77),
}

for name, (prompt, seed) in shots.items():
    enc = urllib.parse.quote(prompt, safe="")
    url = f"https://image.pollinations.ai/prompt/{enc}?width=1080&height=1920&nologo=true&model=flux&enhance=true&seed={seed}"
    dest = os.path.join(OUT, name + ".jpg")
    ok = False
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=90) as r:
                data = r.read()
            with open(dest, "wb") as f:
                f.write(data)
            print(f"OK   {name}  {len(data)//1024} KB")
            ok = True
            break
        except Exception as e:
            print(f"retry {name} ({attempt+1}): {e}")
            time.sleep(4)
    if not ok:
        print(f"FAIL {name}")
print("DONE")
