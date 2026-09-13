// encode-usage.mjs — raw/usage.webm → a clean, postable screen recording.
//
//   node bin/demo-video/encode-usage.mjs
//
// Output: out/jarvis-usage-1920x1080.mp4 — H.264, yuv420p, native 25fps, silent.
//
// Deliberately minimal: trim the lead-in, short fade at each end, encode. No
// overlays, no captions, no cuts. It's a recording of the product being used, and
// every frame of treatment added to that is a frame the viewer has to discount.
//
// Frame rate is left at the source's native 25fps. Forcing 30 would duplicate every
// fifth frame and make continuous mouse movement judder — the one motion in the shot.

import { execFileSync } from 'node:child_process';
import { existsSync, mkdirSync, readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));
const RAW = join(HERE, 'raw');
const OUTDIR = join(HERE, 'out');
const SRC = join(RAW, 'usage.webm');
const OUT = join(OUTDIR, 'jarvis-usage-1920x1080.mp4');

const BIN =
  'C:/Users/lionelke/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-8.1.1-full_build/bin';
const FFMPEG = join(BIN, 'ffmpeg.exe');
const FFPROBE = join(BIN, 'ffprobe.exe');

const FADE_IN = 0.4;
const FADE_OUT = 0.6;

if (!existsSync(SRC)) {
  console.error(`missing ${SRC} — run capture-usage.mjs first`);
  process.exit(2);
}

const total = parseFloat(
  execFileSync(FFPROBE, [
    '-v', 'error',
    '-show_entries', 'format=duration',
    '-of', 'default=nw=1:nk=1',
    SRC,
  ]).toString().trim()
);

let startAt = 0;
const manifest = join(RAW, 'usage.json');
if (existsSync(manifest)) {
  startAt = JSON.parse(readFileSync(manifest, 'utf8')).startAt ?? 0;
} else {
  console.warn('no usage.json — not trimming the lead-in');
}

const dur = +(total - startAt).toFixed(2);
if (dur <= FADE_IN + FADE_OUT) {
  console.error(`usable duration is ${dur}s — nothing to encode`);
  process.exit(1);
}

mkdirSync(OUTDIR, { recursive: true });

// -ss before -i seeks fast; the webm is all-keyframe enough for this to be exact.
// A light tone lift. The UI is dim grey on near-black, which survives a desktop
// monitor but disappears on a phone in daylight and gets mangled by LinkedIn's
// re-encode (dark, low-contrast gradients are what block-compression destroys first).
// Kept deliberately gentle — push contrast much past this and the orb's particle
// field posterises into flat bands, which looks worse than the dimness it fixes.
const TONE = 'eq=contrast=1.12:brightness=0.045:saturation=1.06:gamma=1.06';

const vf = [
  TONE,
  `fade=t=in:st=0:d=${FADE_IN}`,
  `fade=t=out:st=${(dur - FADE_OUT).toFixed(2)}:d=${FADE_OUT}`,
  'format=yuv420p',
].join(',');

console.log(`source ${total.toFixed(1)}s → trim ${startAt}s → ${dur}s out`);

execFileSync(
  FFMPEG,
  [
    '-v', 'error', '-stats', '-y',
    '-ss', String(startAt),
    '-i', SRC,
    '-t', String(dur),
    '-vf', vf,
    '-c:v', 'libx264',
    '-crf', '18',
    '-preset', 'slow',
    '-profile:v', 'high',
    '-movflags', '+faststart',
    '-an',
    OUT,
  ],
  { stdio: 'inherit' }
);

console.log(`\n✓ ${OUT}`);
