# bin/auctus/reels: reel spec in, Instagram Reel out

Built by TORQUE on 2026-11-13. Kenneth asked to "turn scripts into reels".

This is the renderer behind the Reels Lab (`os/auctus/content/reels-lab/`). A reel spec (JSON) goes in. A 1080x1920 MP4 comes out, with:
- real product screens
- the house "host" AI voice in talk style
- captions timed to the actual speech
- a quiet bed
- loudness at about -14 LUFS

It's deterministic. The only model call is the TTS voice: Gemini free tier through the ai-baby-reels vendor, imported read-only.

**Nothing here posts.** Every reel is posted by Kenneth, by hand.

```
py -3.14 bin/auctus/reels/reel.py <spec.json>                  # vo -> check -> frames -> build
py -3.14 bin/auctus/reels/reel.py <spec.json> validate         # spec errors only, renders nothing
py -3.14 bin/auctus/reels/reel.py <spec.json> vo check --redo 2   # re-voice scene 2 and re-check
py -3.14 bin/auctus/reels/reel.py <spec.json> frames build     # after a crop or headline change
```

Output goes to `os/auctus/content/reels-lab/renders/<id>/`, which is gitignored and rebuilt from the spec:

| File | What it is |
|---|---|
| `reel.mp4` | The video |
| `cover.png` | The first frame, which is the hook |
| `sheet.png` | Every shot, for review |
| `post.txt` | Caption, bio link and the after-posting steps |
| `report.json` | Timeline, checks and loudness |
| `check.json` | Script vs what the voice actually said |

## Stages

| Stage | What it does | Gate |
|---|---|---|
| `vo` | `vo.mjs` voices each scene. A scene is re-voiced only when its text changes, or when it's named in `--redo`. `vo_file` reuses an approved clip; if that file is missing, the scene is voiced from the text. | Exits non-zero if any scene fails |
| `check` | `asr.py` (faster-whisper base.en, on-box, run in the jarvis-voice venv) transcribes every clip. Each clip is compared with the script. | Fails if: match is under 0.88; the clip runs 25% long (the "read twice" defect); or a critical word goes missing. Critical words: free, Keel, Auctus, not, never, can't, won't, don't, only, no, nothing. On 11-13 it caught "Free" heard as "Three". |
| `frames` | Playwright composes one 1080x1920 PNG per shot from the source screen. PNG sources are cropped and Lanczos-scaled. HTML report pages are rendered at phone width (430 px, DPR 2.5) and cut at a text anchor. | RAM floor (default 1,000 MB free) |
| `build` | ffmpeg makes one clip per shot with a 2% push (still on the end card), then 0.25 s crossfades, ASS captions, VO + bed, and loudnorm. Afterwards it verifies: full decode with 0 errors, 1080x1920, duration within 0.2 s of the timeline and 15-60 s, and LUFS. | Refuses to build if the last check failed (`--force` overrides). RAM floor. |

## Layout (1080x1920)

Everything is placed for Instagram's overlays:
- **y 300:** kicker (green, uppercase) and the disclosure chip
- **y 356:** headline (Fraunces, up to 2 lines, auto-shrinks)
- **y 560-1250:** the screen window (900 wide)
- **y 1330:** caption

Below about 1,450 is left empty, because Instagram puts the username, caption and audio label there. The right column above that (x 960 and up) is where the buttons sit.

Palette: Ink #0D0D0B, Paper #ECE7DA, Signal Green #16B36A. These are the same as the 11-12 product video.

## Spec format

**Author rule (Kenneth 2026-11-15).** Fable 5.2 writes every in-house reel spec. `validate` fails any spec outside batches b0, w1, m1 and u1 that doesn't carry `"author_model": "claude-fable-5-2"`. The constants are `REEL_AUTHOR_MODEL` and `LEGACY_BATCHES` in `reel.py`.

```json
{
  "id": "b0-keel-cant-send",
  "batch": "b0",
  "author_model": "claude-fable-5-2",
  "pattern": "pattern id from patterns.json",
  "hypothesis": "what this reel tests",
  "metric": "the one metric it targets",
  "voice": "host",
  "bed": true,
  "motion": "push",
  "kicker": "Keel",
  "chip": "Real screen · demo account · sends simulated",
  "scenes": [
    {
      "vo": "What the voice says in this scene. Write it the way people talk.",
      "vo_file": "optional: an approved mp3 to reuse",
      "shots": [
        { "src": "os/auctus/content/reels-lab/screens/keel/03-queue-first-card.png", "crop": [0, 0, 390, 299],
          "headline": "7 words or fewer" },
        { "src": "os/auctus/content/reels-lab/screens/reports/tempo.html", "anchor": "2. Where the days sit",
          "w": 480, "headline": "Stage by stage.", "at": "stage by stage" },
        { "card": "text", "headline": "...", "lines": ["A new office", "An acquisition"] }
      ]
    },
    { "vo": "Close line. Free twenty-minute call. Link's in the bio.", "shots": [ { "card": "end" } ] }
  ],
  "end": { "headline": "Want this at your firm?", "cta": "Free 20-minute call", "sub": "Link in bio" },
  "caption": "The Instagram caption.",
  "claims": [ { "claim": "every spoken or on-screen claim", "evidence": "where the screen or a file proves it" } ]
}
```

### Shot rules

- **Shot timing.**
  - A scene's first shot starts with the scene.
  - A later shot starts on its `at` phrase, which must appear in that scene's `vo`. It's timed from the transcript, not guessed.
- **PNG source.** `crop` is `[x, y, w, h]` in source pixels. Width scales to 900, and height is capped at 690. For a 390-wide phone screen, keep `h` at 299 or less.
- **HTML source (a report page).**
  - `anchor`: the window starts at the element that contains this text. Or give `y` in CSS px.
  - Optional: `vw` (default 430), `dpr` (2.5), `x`, `w`, `h` and `pad`.
- **Cards.**
  - `"card": "text"` is a typographic card (kicker, headline and 2-4 lines). Use it sparingly, only for a rule or list that no screen shows.
  - `"card": "end"` is the CTA card built from `end`.
- **Disclosure.** `kicker` and `chip` can be set per shot (an empty string hides them). The chip is the demo/synthetic disclosure, so keep it on every product shot.

### v2 fields (2026-11-14; design in reels-lab/runs/2026-11-13-watch/renderer-v2.md)

All optional. A spec without them renders byte for byte as v1. That was checked on the three b0 reels: frames, captions and decoded video (framemd5) were identical before and after the change.

- **`cut`** sets how the reel enters this shot. The options are `"fade"` (default, 0.25 s), `"hard"` (an instant cut, with a 0.25 s minimum gap) or `"whip"` (a 0.2 s smoothleft).
  - Consecutive shots on the same screen, joined by hard cuts, share one continuous push, so there's no snap-back between hops.
- **`box`** draws a green outline (the highlight hop) on a screen shot. Forms:
  - `[x, y, w, h]` in source units: image px for a PNG, CSS px for HTML.
  - `{"name": n}` from the PNG's `<stem>.boxes.json` sidecar, written by `capture_site.py`.
  - `{"sel": css}` or `{"text": t}` on HTML, with optional `"row": n` for one rendered line.
  - Every form takes `"pad"` in output px.
  - A text match is searched only inside the shot's visible band, because the same words often repeat further down the page.
  - It's an error if more than half the box is outside the window.
- **`zoom`** is a punch-in on a 3x window layer, e.g. `{"to": <box or "full">, "from": "full", "ease": "out", "dur": 0.45, "delay": 0, "drift": 0.03}`.
  - After the move it keeps drifting 3% so it never sits still.
  - It's an error if the target is mostly outside the window.
  - Use one effect per shot: `box` or `zoom`, not both.
- **Cards:**
  - `"card": "stat"` takes `big`, `label` and `source`. Use it for a cited number, and put the source on screen.
  - `"card": "quote"` takes `quote`, `source` and optional `em` (the words to colour). Keep the quote under 15 words.
- **`linkedin`** (spec level): the post text for a native LinkedIn video. `build` writes `linkedin.txt` with a direct Calendly link (`utm_source=linkedin&utm_content=<id>`), because LinkedIn posts carry clickable links.
- **Site screens:** `py -3.14 bin/auctus/reels/capture_site.py` captures the live `#calculator` section (logged out, third-party requests blocked) to `screens/site/calculator-430.png` with named boxes and the values it read.
- **Speech check:** the TTS sometimes reads its own style prompt aloud ("Easy and a little amused. American voice..."). The check catches it as `too_long`; re-voice with `vo --redo n`.
  - Lines built like "Not a sales rep." trigger it repeatedly, because they echo the prompt's "not a voice actor reading". Rephrase them.

### Use shots (v3, 2026-11-14; `use.py`)

Kenneth: "it should feel like someone is using it". A use shot records a real page at phone size, frame by frame, while a finger taps, types, drags and swipes on the words the voice says.

**Layout.** The phone screen is 774 x 972 px at x 153, y 270; the kicker and chip sit at y 205; there's no headline.

**Session.** Declared once in `spec.sessions`:
```json
{"url": "https://auctussystemsops.com/", "allow": ["auctussystemsops.com", "fonts.googleapis.com", "fonts.gstatic.com"],
 "setup": [{"click": "#promo-close"}, {"scroll": {"sel": "#calc-h"}, "offset": 70}]}
```
Optional session fields:
- `src` instead of `url`, for a local page.
- `mobile: false` for a page with no viewport meta (a local report). Otherwise a phone lays it out at 980 px and zooms out.
- `css` for phone-fit styling of a page we own. It must never change the page's text.

**Shot.** `{"use": "site", "cut": "hard", "do": [...]}`. Consecutive use shots on the same session are ONE continuous recording, cut per shot. Join them with `"cut": "hard"`.

**Actions** (each takes `"at"`, a phrase in the scene's VO where the press lands, or `"t"`, seconds after the shot starts):

| Action | Fields | What it does |
|---|---|---|
| `tap` | target | Moves, presses with a ripple, and fires a real touch tap. |
| `type` | target, `text`, optional `cps` | Taps the field. The finger then lifts and the characters go in one by one through input events. |
| `drag` | range input, `value`, optional `dur` | Moves the slider. |
| `point` | target, optional `dur`, `x`, `y` | Holds the finger on the target. |
| `scroll` | target with `offset`, or `null` with `by`; optional `dur` | Shown as a swipe. It runs alongside the finger, so a finger move never stalls a scroll. |
| `hide` | | Removes the finger. |

Targets are `{"sel": css}` or `{"text": t}`. With text, the smallest visible element containing `t` is used, preferring one on screen. `innerText` follows CSS uppercase, so target a styled header by `sel`.

**Safety.**
- The network is allowlisted per session; everything else is aborted and logged in `report.json`.
- A tap on a link that leaves the page is shown and never followed.
- Calendly is bot-protected and doesn't load headless. Don't try to get past that; end on the tap and cut to the end card.

**Cost.** About 450 rendered frames per 20 s of screen (idle frames are reused), roughly a minute on this box. One Chromium runs at a time.

**Regression.** A spec without use shots renders byte-identical to v2. Checked on b0-lead-engine-blank: the frame files and the decoded video (framemd5) were identical.

### Content rules (the lab's, enforced by QA and not by code)

- Real screens only, from `os/auctus/content/reels-lab/screens/` (see `assets.md`).
- No invented numbers. Demo numbers can be shown, but never presented as a result.
- No pricing.
- The CTA is the free 20-minute call. "Link's in the bio" is the only clickable link on Instagram. Since 11-14 (Kenneth: "appointments where people will be able to sign immediately") the spoken ask is to book now: "Book the free twenty-minute call. First button in our bio." Linktree tile 1 is the Calendly event. No comment-keyword asks.
- The bio link is shared by every reel: `utm_campaign=ig-reels`.
