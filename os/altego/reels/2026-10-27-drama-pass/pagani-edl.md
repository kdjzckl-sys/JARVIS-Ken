# Drama pass: Pagani EDL (2026-10-27)

PRISM dispatch on Kenneth's ask, "make it more dramatic". This covers three faceless archetype reels on the shared Playwright+ffmpeg template, all on `look: "drama"`.
Pagani ran `build/footage.sh` in Warrior and Lover, built contact sheets and cut one scratch footage pass for Lover. It also pulled QA frames from the Hero mp4. It did not edit any build file or reel.json, and it did not run build.sh or render.mjs.
Every frame number below was looked at on a sheet in this folder. In footage `fNNNN` is 1-based, and `hook_frames: N` means fN is the last hook frame, where the cut and flash land. In the Hero mp4, `nNNN` is the 0-based frame index.

---

## Warrior (2026-10-26-warrior-weight)

**Set in reel.json:**
```json
"drama": {
  "ink": "#07080B",
  "accent": "#7FD3E6",
  "glow": "#2E6E80",
  "push_y": 35,
  "hook_frames": 137
}
```
`ss` stays **8.0**.

**Why.** The footage is a backlit overhead press, about 50 frames per rep. The bar is at the neck at f113-f121, drives up through f125-f134 and leaves the top of frame at f134. **f137 is the lockout**: arms up into the top corners, bar out of frame, delts flared. That makes it the peak of the lift.
With 137, the 12-frame push tail runs from f126 to f137, so the push speeds up with the drive itself and the flash lands on the lockout.
The head sits at roughly 21-47% of frame height, centre about 34%, so `push_y` 35 pushes at the head and bar line. Before this the push aimed at 40, the black back.
The hook is 137f = 4.57s, which clears the 4.5s floor. The reel comes out at 392f = 13.07s.
The alternative was the next lockout at f188-f194. That is the same beat but a 6.3s hook and a 14.8s reel, so it is slower for no gain.

**Risks**
- **No logo, wordmark or face** anywhere in f1-f195. It is a pure silhouette, back of the head, against window mullions. This is the cleanest of the three.
- The source is 720p and the 405px crop is upscaled 2.67x, then pushed another 1.13x at the cut. The silhouette hides the softness, but the edges of the blown-out window will look soft on a large screen.
- The caption at `hook_top` 1080 runs to about y 1425, inside the 1450 safe line by only ~25px. Mock: `caption-block-mock-lover380-lover1080-warrior1080.png` (third panel). It reads on the black back.
- Audio: the 84 BPM pulse (`div` 1, step 0.714s) does not land on a 4.567s cut. The kick does, because it fires on every cut. Optional fix in `audio.json`, not reel.json: `"pulse": {..., "start": 0.281}` puts a pulse note exactly on the flash.

Evidence: `warrior-sheet-every10.png`, `warrior-sheet-f125-f195.png`.

---

## Lover (2026-10-26-lover-period)

**Set in reel.json:**
```json
"ss": 1.55,
"hook_top": 1080,
"drama": {
  "ink": "#0A0712",
  "accent": "#9B86FF",
  "glow": "#5B3FD0",
  "push_y": 25,
  "hook_frames": 138
}
```

**Why `ss` moves.** At ss 2.2 the beat of the clip is her hands landing on her head, at f117-f120. That is under the 135 floor. Cutting at 135+ on ss 2.2 lands on a static hold at f135-f138.
I re-cut the footage in scratch at **ss 1.55**, without touching reel.json. Now the hands rise through f126-f134, **land at f136 and clamp at f138**. So 138 cuts on the impact, and her face is covered by her hands at the cut.
The hook is 138f = 4.6s and the reel 393f = 13.1s. The opening is still the texting shot (f1-f81 in the scratch sheet).

**Why `push_y` 25.** At the cut, her hands and head sit at about 5-30% of frame height.

**Why `hook_top` moves (not a drama key; flagging it so PRISM decides).** At 380 the caption block covers y 380-725, which is her face and forearms right under her hands, the exact gesture we are cutting on. At 1080 it sits on the camisole and the gesture reads clean. Mock: `caption-block-mock-lover380-lover1080-warrior1080.png`, panels 1 and 2.
The cost at 1080: the white pills sit on a white camisole, so the pill edges merge. The box shadow in the template helps and the dark text still reads. I have not seen this in a render.

**Risks**
- **Readable face.** Her backlit profile, eyes down, is on screen from about f1 to f125 at ss 1.55 (f1 to ~f110 at ss 2.2). That is soft and side-on, but identifiable, and Mixkit footage carries no model release. Her hands cover her face from f136 to ~f165. This is the biggest risk across the three reels.
- **The phone is cropped out.** In the full-frame source she is clearly texting at ss 2.2-4.2s, but the current crop (`607:1080:150:0`) cuts the phone off at the right. I tested `crop 607:1080:330:0` in scratch: the phone is visible in her hand at f1-f81, which makes the "reread one text" hook literal. The catch is that the back of her head clips at the left edge from ~f121 onward. It is optional and a PRISM call. Sheet: `lover-scratch-ss1.55-cropx330-every10.png`.
- At ss 1.55 a silver wall sconce shows in the top-left corner around the cut (f138). It has no logo and the 1.13 push takes part of it out of frame. Minor.
- No brand marks seen in f1-f195 at either ss.
- Audio: 70 BPM `div` 2 has a 0.4286s step against a 4.6s cut. Optional: `"pulse": {..., "start": 0.314}` in `audio.json`.

Evidence: `lover-sheet-every10.png`, `lover-sheet-f105-f175.png` (ss 2.2), `lover-scratch-ss1.55-f120-f150.png`, `lover-scratch-ss1.55-cropx330-every10.png`.

---

## Hero QA (hero-blocks-drama_1080x1920.mp4)

**The file:** 402 frames at 30fps = 13.40s, h264 + aac. The segments are hook n0-n146, card 1 n147-n221, card 2 n222-n296 and end card n297-n401. All of that matches `hook_frames` 147.

**The flash cut reads as dramatic, not as a glitch.** Here is what happens:
- n138-n146: the push speeds up and the dip darkens the frame, so a transition is coming.
- n147-n148: near-white (0.92 opacity), with card 1 ghosted underneath.
- n149-n151: a three-frame ramp from grey to ink.
- n152: the ink card, with the line landing out of blur.

That is one flash, so there is no photosensitivity problem (the limit is 3 flashes per second). The grey frames at n149-n151 could band under IG compression; that is cosmetic.
Card 2 enters at n222 with one glow-only frame and then a blur-in. That reads as a deliberate breath.
The end card at n297 opens on the mark and ALT. EGO, with the motto blurring in by about n300.

**Safe area (x 90-990, y 330-1450): pass, nothing clipped.** Positions are measured off 360x640 tiles, ±10px:
- Hook caption: y 385-725, x 205-875. It is fully inside on n0 and on the full-res n146.
- Card kicker: about y 650. Card lines: about y 720-1000.
- End card: house line about y 555, motto about y 610-700, ALT. EGO y 1150-1195 and the subline y 1300-1335 (both from a full-res crop).
- The end-card subline "12 types. which one are you? link in bio" is small, roughly 13pt on a phone. It is legible but quiet for the CTA.

**Two brand-safety findings that contradict the 10-27 note in scene.mjs:**
1. **Logos are on screen before the cut, not just from f155 on.** A white swoosh-shaped mark shows on her shoes at n120-n129 and again at n141-n146; it is clearest at n123, n126 and n144. Block letters consistent with the NIKE wordmark show on her thigh at n138 and partly at n141 and n144.
   No hook_frames value gets clear of this: the logos start at n120, under the 135 floor. The fixes are a CapCut blur or mosaic track on the shoe (n120-n146) and the thigh (n136-n146), or a different `ss`, or accepting it. The marks are in motion and roughly a third of the frame, so most people won't read them. A trademark-owner or IG brand-filter flag can still catch them.
2. **A readable face.** The runner looks straight into the lens from the crouch, centred under the caption, at about n78-n104 (~0.9s). Same point about no model release as Lover.

Evidence: `hero-qa-cut-n138-n155.png`, `hero-qa-entries.png`, `hero-qa-safearea.png` (red box = safe area), `hero-qa-hook-every6.png`, `hero-qa-logo-n108-n147.png`.

**Verdict:** the cut and the look work, and copy placement passes. **The Hero should not post as-is** until Kenneth decides on the shoe/thigh logos (n120-n146) and the face (n78-n104). The cheapest fix is the blur track in CapCut, under the manual-finish list below.

---

## Manual finish (CapCut, optional): what the template can't do

All times are at 30fps.

- [ ] **Hero, logo blur:** tracked mosaic or blur on the shoe, n120-n146 (4.00-4.90s), and on the thigh, n136-n146 (4.53-4.90s). Use CapCut Effects > Mosaic with a keyframed mask, because the shoe moves.
- [ ] **Hero, face (only if Kenneth wants it gone):** a soft blur on her face at n78-n104 (2.60-3.47s). The other route is a speed ramp through the crouch: 1.0x to 2.0x over n70-n110 hides the stare and tightens the hook, but the caption still needs 4.5s, so hold the overall length.
- [ ] **All three, beat-synced cuts:** the template puts the kick on each cut, but the pulse grid floats. Cards are a fixed 75f (2.5s), which is not a multiple of any of the three pulse steps. To sync, snap the card cuts in CapCut to the nearest pulse note, or set `pulse.start` per the notes above to at least lock the hook cut.
- [ ] **All three, J-cut into the end card:** bring the end-card swell or kick in about 6 frames (0.2s) before the picture cut from card 2. The template cuts audio and picture together.
- [ ] **All three, a micro speed ramp into the flash:** 1.0x to 1.3x over the last 8 hook frames. The push-in fakes this in scale only; the real-time ramp sells the impact more.
- [ ] **Lover, if the phone crop is used:** none of the template's knobs can reframe partway through the shot. A keyframed crop or position move from x 330 (f1-f81, phone visible) to x 150 (f110+, head clear) gets both, and only CapCut keyframes can do that.
- [ ] **Colour grade:** none needed. Natural colour is held by design (contrast 1.2, saturation 1.08), with no grain and no duotone.

## Files in this folder
`warrior-sheet-every10.png`, `warrior-sheet-f125-f195.png`, `lover-sheet-every10.png`, `lover-sheet-f105-f175.png`, `lover-scratch-ss1.55-f120-f150.png`, `lover-scratch-ss1.55-cropx330-every10.png`, `caption-block-mock-lover380-lover1080-warrior1080.png`, `hero-qa-cut-n138-n155.png`, `hero-qa-entries.png`, `hero-qa-safearea.png`, `hero-qa-hook-every6.png`, `hero-qa-logo-n108-n147.png`.
The ss 1.55 scratch frames live outside the repo, in the session scratchpad.
