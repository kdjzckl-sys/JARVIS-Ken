# NOTES: Keel carousel + reel (2026-11-20)

Rebuild: `py -3 -I build.py` (slides + contact sheet + reel; `--no-reel` skips the reel). The reel step refuses to run if free RAM < 1 GB or free C: < 3 GB. At the 2026-11-20 render it read 6.15 GB RAM free and 22.19 GB on C:.

## Screens used
All from `C:/Users/lionelke/AppData/Local/jarvis/keel-e2e/2026-11-07T10-06-03-905Z/iphone-390-dark/` (390x844, dark theme, scaled 1.3x with Lanczos, rounded corners, thin brand border; nothing drawn on them):
01 `01-signin.png`, 02 `03-queue-first-card.png`, 03 `07-card-calendar-move.png`, 04 `12-card-editing.png`, 05 `15-card-injection-confirm.png`, 06 `24-profile.png`, 07 `26-receipt.png`. Slide 08 is a brand-only close (logo SVG and text), no screen.

## PII handling per screen
The whole e2e fixture is one invented person (Rae Calder, "an invented person whose inbox and calendar are a fixture on example.com", stated on screen 01). I looked at each screen: no real name, email, phone or address on any. So no mask was applied, and nothing was blurred or cropped for PII.
- 01: Rae Calder, example.com (invented). Kept.
- 02: ap.contoso@example.com, "Invoice 1042, $4,800.00" (invented). Kept.
- 03: Dev Okoro, Mara Quill, calendar entries (invented). Kept.
- 04: ines.halvorsen@example.com, Fabrikam Capital (invented). Kept.
- 05: billing-desk@example.com, records@example.com, a planted test email that tries to instruct Keel (invented). Kept.
- 06: ines.halvorsen@, dev.okoro@example.com (invented). Kept.
- 07: counts from a test week (Oct 31 to Nov 7). Kept; slide footer says so.
Every slide footer says the inbox is a test inbox. Screen 02 shows a "Sends are simulated" badge as captured. Screens whose action bar said "phase-1 fake executor" were not chosen.

## Fonts
Brand sans stack lists Segoe UI; used installed Segoe UI Semibold (headlines) and Segoe UI (body, footers). Serif text appears only inside the real screens. Logo: `brand/logo/keel-lockup-on-dark.svg` rasterised with PyMuPDF, not retyped. Colors from `brand/tokens.json` dark theme (bg #091d1f, ink #e7f1ee, ink-2 #b8ccc9, ink-3 #93aaa8, line-strong #638182). Brass appears only as the logo bulb.

## Reel
1080x1920 H.264 yuv420p 30 fps, 23.6 s, silent (no audio stream). Slides centred on the brand background, 1.00 to 1.035 push-in, 0.45 s slide transitions. No music or voiceover: music licensing is Kenneth's call when he posts, and the 11-12 TTS mispronounced "Keel's". Slides sit in the middle 1350 px of the 1920 frame, clear of most Instagram top and bottom UI.

## Unsure / for Kenneth
- Source screens are 390 px wide, so they are upscaled 1.3x; readable but soft on close zoom. A 2x re-capture would fix it.
- Screen 04's draft is partly hidden by the sticky action bar, and screen 05's draft box is cut off; both as captured.
- The fill-in lock ("a draft with a missing fact blocks Approve") is deliberately not claimed: BRAND.md says its test coverage was not checked.
- Screens date from the 2026-11-07 e2e run; the app may have changed since. Screen 07 shows a test week, not usage.
- CTA says "DM to ask about a seat" with no handle, since none is in the files. STRATEGY.md:391 says seats only follow a passed founder test, so Kenneth should confirm he wants the CTA live before the 11-28 kill check.
- Slide 05's quoted injection text is the product's own test fixture; "a mail tried to instruct Keel" is true of the test inbox only, which the footer says.
