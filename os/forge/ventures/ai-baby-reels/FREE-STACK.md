# Free video stack: readiness check (2026-11-06, nothing rendered)

Authorization: `decisions/2026-11-04-ai-baby-reels-autonomous.md`. Kenneth, 2026-11-06: "Use free video generation for now". Compliance rules in STRATEGY.md are binding: wholesome only, no peril, no real child or celebrity likeness, AI disclosure on every post. `spend.log` does not exist yet (spend is $0). No Higgsfield, no paid vendor.

Checked read-only. Nothing was installed, built, generated, rendered, downloaded, posted or committed.

## Verdict

The stack is **READY except for two gates**: (1) none of the 54 scripted specs is `gated` yet, and the pipeline only renders `gated` specs; (2) the venture C: / RAM floors. Everything else is in place.

## Findings

| Item | Result |
|---|---|
| `jarvis-reels/still-cli.mjs` | EXISTS (1.6 KB). Cloudflare Workers AI FLUX.1-schnell, 1024x1024 only, prompt-only (no seed, no reference image). Delegates to `jarvis-reels/stills.mjs`. |
| Cloudflare Workers AI credentials | PRESENT, by file only: `~/.cf_account` (32 bytes) and `~/.cf_token` (53 bytes). No env vars checked or printed. Values never read. Validity (token scope, free-tier quota) is NOT proven by presence; the 2026-11-04 fixture generated stills with these, so it worked then. |
| `jarvis-reels/src/NapReel.tsx` | EXISTS (6.7 KB), registered by `NapRoot.tsx` / `napIndex.ts`. |
| Does NapReel take a spec from `scripts/`? | **Not directly.** It takes `NapReelProps` (beats, voice, captions, music, aiTag), not a ReelSpec. `pipeline/make.mjs` converts a ReelSpec to `renders/<id>/props.json`, then runs `remotion render src/napIndex.ts NapReel --props=... --public-dir=renders/<id>/ --concurrency=1`. So the path is `scripts/<id>.json -> make.mjs -> props.json -> NapReel`. `beat.kind` = still / clip / card; `hero_clip` beats degrade to Ken-Burns stills under `--free`. The AI-generated tag is always on screen (compliance). Captions are burned in. |
| Remotion runtime | `jarvis-reels/node_modules` present (remotion 4.0.484, `.bin/remotion.cmd`, bundled `chrome-headless-shell` in `.remotion`, 270 MB). No install needed. |
| ffmpeg / ffprobe | Present (WinGet, ffmpeg 8.1.1 full). Node v24.13.1. |
| Closest proof of life | `renders/abr-20261104-90/` (fixture, 22 s, 5 beats): $0, 5.9 MB master, Remotion 461 s at concurrency 1, free RAM at start 2.77 GB. |

## Free TTS on this box

| Option | State | Wired into the pipeline? |
|---|---|---|
| **Gemini TTS (free tier)** | Key present in `jarvis-voice/.env` (`GOOGLE_API_KEY_MERCEDES`, `GOOGLE_API_KEY_FERRARI` set; names only checked). Chain `gemini-3.8-flash-tts` ... `gemini-2.5-pro-preview-tts`. | **YES, it is the pipeline's fallback and what the fixture used.** `pickProvider` falls to it whenever no valid ElevenLabs `sk_` key plus voice ids exist. This is the recommended free voice. Caveats: no word timings (captions spread by character weight), ignores `voice.speed`, ~1.8 words/s pace. |
| Windows SAPI | 3 voices: Microsoft David (en-US male), Microsoft Zira (en-US female), Microsoft Hazel (en-GB female). Zero network, zero cost. | NO adapter. Robotic; poor fit for comedy babies. Offline fallback only. |
| edge-tts | `edge-tts.exe` exists in the Hermes venv (`%LOCALAPPDATA%\hermes\hermes-agent\venv\Scripts`). Free, far better voices than SAPI. | NO adapter. It uses an unofficial Microsoft endpoint with no commercial-use grant, so treat as a licence risk for monetized channels; Ultron should clear it first. |
| piper | ABSENT. | n/a. Would need a download; not allowed now. |

Recommendation: stay on Gemini TTS (already wired, $0). The ElevenLabs key in `jarvis-voice/.env` is a key ID, not an `sk_` key (README, 2026-11-04), so ElevenLabs is not selected and costs nothing. If Gemini quota blocks, a SAPI or edge-tts adapter in `pipeline/vendors/tts.mjs` is a small build, not done here.

## Commands: first 6 specs, once C: has >= 5 GB free

The first 6 launch specs by id: `abr-20261107-01`, `-02`, `abr-20261108-01`, `-02`, `abr-20261109-01`, `-02` (INDEX.md rows 1-6).

Run from `C:\Users\lionelke\Downloads\JARVIS\os\forge\ventures\ai-baby-reels`. Precheck first:

```powershell
(Get-PSDrive C).Free/1GB          # must be >= 5
node pipeline/probe.mjs stills    # read-only probe of the Cloudflare path (one call; run only when ready)
```

Step 1, gate (scripted -> gated). Dry-run by default; `--apply` writes. Uses one Sonnet judge call per spec (Anthropic, not a video vendor, so the "free stack" rule is untouched but it is not literally $0; confirm Kenneth accepts it). Fails closed to `hold`.

```powershell
foreach ($n in '20261107-01','20261107-02','20261108-01','20261108-02','20261109-01','20261109-02') {
  node build/gate/gate.mjs abr-$n          # review verdict
  node build/gate/gate.mjs abr-$n --apply  # only if verdict is pass
}
```

Step 2, dry-run plan (no network, nothing written), then render one reel at a time, `--free` so no hero_clip vendor is ever called:

```powershell
node pipeline/make.mjs scripts/abr-20261107-01.json --dry-run --free
node pipeline/make.mjs scripts/abr-20261107-01.json --free
# repeat for the other five ids, strictly sequentially
```

Optional split if RAM is tight: `--no-render` builds stills, audio, captions and props first (cached by hash, never re-billed), then re-run the same command without it to render. Exit 5 = RAM gate (assets kept, re-run later). Exit 4 = spend guard. Exit 2 = invalid spec / gate fail.

Step 3: Kenneth reviews masters in `renders/<id>/master.mp4`. Nothing posts: approval and `enqueue.mjs` stay dry-run until Ultron re-audits and he flips the live switch.

## Expected cost per render

| Resource | Per reel | 6 reels |
|---|---|---|
| Money | $0.00 (Cloudflare free tier, Gemini free tier, local Remotion) | $0.00; `spend.log` stays at $0 |
| Disk, kept | ~12 MB (master ~6 MB, stills/clips ~5 MB, audio ~0.4 MB, thumb, props) | ~70 MB |
| Disk, transient | ~0.3 to 0.6 GB in `%TEMP%` (Remotion bundle + frames, estimate, not measured) | peak same, reclaimed per render |
| Disk, hard floor | 5 GB free required by Kenneth/RESUME; abort a render if free < 1 GB | |
| RAM | ~1.0 to 1.5 GB peak (Chrome headless + node, concurrency 1, estimate); pipeline refuses below 1.5 GB free physical | |
| Wall time | ~8 to 11 min each (fixture: 461 s Remotion + ~1.5 min stills/TTS); 3/day is the ceiling | ~50 to 65 min sequential |
| API calls | ~5 to 7 FLUX stills, ~5 to 7 Gemini TTS lines (free tier; a 6-reel batch is ~40 of each, watch quota) | |

## Measured now (read-only)

- C: free **1.73 GB** (the brief said 0.16 GB; it has recovered, but is still under the 5 GB floor, so do not render).
- Physical RAM free 2.06 GB of 15.45 GB; commit free 4.85 GB of 30.52 GB (about 84% committed). The 1.5 GB RAM gate would currently pass, but disk would not.

## What is missing

1. **C: >= 5 GB free** (now 1.73). Biggest known win: Windows Update Cleanup on `C:\Windows\SoftwareDistribution\Download` (12.4 GB per RESUME.md).
2. **Gated specs.** 0 of 54 specs are `gated`; all are `scripted` with `compliance` judgment fields `null`. Step 1 above must pass first. Needs an Anthropic key for the gate judge.
3. **Music.** Specs 01-20 reference `auctus-bed.mp3` (`onbox_bed`), which RESUME.md says to replace with a venture-owned bed; batch 2 uses `none`. Decide `none` for the first 6 or supply a licensed bed. Not blocking.
4. **Locked voices.** Spec `voice_id` fields are null, provider says `elevenlabs`; with no valid `sk_` key the pipeline uses Gemini prebuilt voices from `voices.json`. Run `node pipeline/voices.mjs --sample` (writes audio, so only once disk allows) to confirm each character has a distinct Gemini voice.
5. **Character consistency.** FLUX.1-schnell is text-only (no seed/reference), so faces drift between beats. Known quality gap, not fixable on the free path. Barry still needs the re-style decision (LAUNCH.md action 2, studio-franchise lookalike) before any Diaper & Co. post.
6. **Hero clips.** Zero motion beyond Ken-Burns. Under `--free`, `hero_clip` beats (specs 01 has 2) become stills. No lip sync.
7. **Free TTS fallbacks** (SAPI, edge-tts) have no adapter; only needed if Gemini quota blocks.
8. **Ultron re-audit** of the 2026-11-06 fix pass, and the Upload-Post purchase, remain open; neither affects rendering, both block live posting.
