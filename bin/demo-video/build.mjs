// build.mjs — the demo videos, end to end.
//
//   node bin/demo-video/build.mjs --usage    screen recording of JARVIS in use  ← default deliverable
//   node bin/demo-video/build.mjs            the composed 4:5 reel
//   node bin/demo-video/build.mjs --render   reel, render only (reuse existing clips)
//
// Two different films from the same rig:
//
//   --usage  → out/jarvis-usage-1920x1080.mp4 — 16:9, 25fps, one unbroken session,
//              no captions, no cuts. What "a demo video" normally means.
//   (reel)   → out/jarvis-demo-1080x1350.mp4 — 4:5, 30fps, title cards, stat
//              overlays, per-beat framing. An edited piece, not a recording.
//
// The three steps are separable on purpose. Capture needs the live surfaces up on
// :3001; render doesn't. When you're iterating on typography or framing (which is
// most of the time) you want --render and a 3-minute loop, not a 6-minute one.
//
// PREREQUISITE: jarvis-ui running on :3001. Capture films what is actually there —
// if a surface is down, the beat is cut rather than faked.

import { spawnSync } from 'node:child_process';
import { existsSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));
const REELS = resolve(HERE, '..', '..', 'jarvis-reels');
const OUT = join(HERE, 'out', 'jarvis-demo-1080x1350.mp4');
const renderOnly = process.argv.includes('--render');
const usage = process.argv.includes('--usage');

const run = (cmd, args, cwd) => {
  console.log(`\n$ ${cmd} ${args.join(' ')}`);
  const r = spawnSync(cmd, args, { cwd, stdio: 'inherit', shell: true });
  if (r.status !== 0) {
    console.error(`\nfailed: ${cmd} exited ${r.status}`);
    process.exit(r.status ?? 1);
  }
};

if (usage) {
  run('node', [join(HERE, 'capture-usage.mjs')]);
  run('node', [join(HERE, 'encode-usage.mjs')]);
  console.log('\n✓ out/jarvis-usage-1920x1080.mp4');
  process.exit(0);
}

if (!renderOnly) {
  run('node', [join(HERE, 'capture.mjs')]);
  run('node', [join(HERE, 'prepare.mjs')]);
} else if (!existsSync(join(REELS, 'src', 'demoClips.ts'))) {
  console.error('--render needs clips: run without the flag first.');
  process.exit(2);
}

// --image-format=png overrides the project default (jpeg). The footage is a dark,
// low-contrast dashboard, which is precisely what JPEG intermediates smear.
run(
  'npx',
  [
    'remotion', 'render', 'src/index.ts', 'JarvisDemo', OUT,
    '--image-format=png',
    '--crf=16',
    '--x264-preset=slow',
    '--log=info',
  ],
  REELS
);

console.log(`\n✓ ${OUT}`);
