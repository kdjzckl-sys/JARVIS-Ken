# ANVIL -> worker: Keel carousel + carousel reel (2026-11-20)

**Kenneth's words** (relayed by TORQUE in `os/auctus/routed/2026-11-20-anvil-desk-task-ultron-keel-carousel.md` item 4; Kenneth then pointed ANVIL at that file himself): "create a carosoull reel for Keel". Keel has been forge's venture since 10-29.

**Read as both, from the same frames:**
- an Instagram carousel: 6-8 slides at 1080x1350;
- a 9:16 reel (1080x1920) that animates those same slides.

## Read first (all local)
- `os/forge/ventures/keel/PRODUCT.md`, `ANGLE-2026-11-06.md`.
- `os/forge/ventures/keel/brand/`: `BRAND.md`, `tokens.json`, `tokens.css`, and `logo/`. Use the brand's colours, type and logo exactly as BRAND.md specifies.
- `os/forge/ventures/keel/marketing/`: `STRATEGY.md`, `REVIEW.md` (past review notes: obey them), `kit/`, `README.md`.
- Real product screens: `%LOCALAPPDATA%\jarvis\keel-e2e`, 1,791 PNGs from the e2e runs. Pick the 6-8 that best show the flow PRODUCT.md describes. LOOK at every screen you pick (Read shows images).

## Truth rules (binding; this goes on Kenneth's public Instagram)
- **Real Keel screens only.** No mock UI, no generated images, no stock, no Higgsfield, no Pollinations.
- **Every claim maps to a source:** a line in PRODUCT.md/STRATEGY.md, or what the shown screen itself displays. Keel is a closed beta with 0 external users, and the founder test stands at 0/10 (kill check 11-28). So: no user counts, testimonials, ratings, time-saved numbers, logos of customers, "trusted by", or "join thousands". A figure appears only if a repo file states it AND it's true of the product today. Otherwise write mechanism ("Keel drafts the reply; you approve the send"), not outcome.
- **No real personal data on any frame.** If a screen shows a real person's name, email, phone or address (Kenneth's included), crop it out or mask it with a solid brand-colour block. Never use blur, since blur can be reversed. Test or seed data that is obviously fake may stay. Say per screen what you did.
- **The CTA must be honest:** e.g. "Closed beta - DM for an invite", or whatever STRATEGY.md says. Don't promise a launch date.
- The **caption draft** has max 3 hashtags, and no em-dash pile-ups (run `py -3 -I bin/slop/score.py` on it if that CLI exists; read its usage first).

## Build (reproducible)
- **Folder:** `os/forge/ventures/keel/marketing/carousel-2026-11-20/`. Put `build.py` there (py -3 -I, PIL + ffmpeg) to make everything from the chosen screens. The screen list is a constant in build.py, with the full paths.
- **Outputs:**
  - `slides/01.png`..`0N.png` (1080x1350);
  - `reel.mp4` (1080x1920 H.264, yuv420p, 30 fps, about 15-25 s; each slide centred on a brand background with a gentle push-in/slide transition, readable on a phone, no tiny text);
  - `contact-sheet.png` (all slides on one image);
  - `copy.md`: slide text verbatim, the caption draft, and a **claims ledger** (each claim -> source file:line or "shown on screen NN");
  - `NOTES.md`: the screens used, the PII handling per screen, and the fonts used (if a brand font isn't installed, use a close installed one and say so).
- **Reel audio:** silent, no voiceover, no music. Music licensing is Kenneth's choice when he posts; the 11-12 TTS also mispronounced "Keel's". Say so in NOTES.md.
- **ffmpeg:** `C:/Users/lionelke/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-8.1.1-full_build/bin/ffmpeg.exe`. Use `-threads 2`.
- **Render gate:** check that free RAM is at least 1 GB and C: has at least 3 GB free right before rendering. If not, stop and say so. Three other agents share the box.
- **Verify your own output:** ffprobe the reel (size, duration, fps), open the contact sheet and every slide image and look at them, and check that no text overflows or clips.

## Hard limits
Nothing is published, uploaded or sent; no Canva, Instagram MCP or any network call; write only inside the folder above; don't edit BRAND.md, STRATEGY.md, or anything else in keel/. Report: file list, the chosen screens, the reel's ffprobe line, every claim and its source, and anything you were unsure about.
