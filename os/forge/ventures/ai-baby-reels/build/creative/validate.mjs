// Validates scripts/abr-*.json against contracts/reel-spec.schema.json (ajv from jarvis-mcp, draft-07)
// plus gate-style checks: hook <=8 words, <=2 hero clips, duration sum +-15%, series length, word rate,
// 1.5 s hook, banned terms, cast-only, voice coverage, unique premise_key, speaker/char look rules.
import { readFileSync, readdirSync } from 'node:fs';
import { createRequire } from 'node:module';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..', '..');
const require = createRequire('C:/Users/lionelke/Downloads/JARVIS/jarvis-mcp/package.json');
const Ajv = require('ajv');
const ajv = new Ajv({ allErrors: true, strict: false, validateFormats: false });
const validate = ajv.compile(JSON.parse(readFileSync(join(ROOT, 'contracts', 'reel-spec.schema.json'), 'utf8')));

const BANNED = ['kids', 'for kids', 'nursery', 'baby song', 'toddler songs', 'cocomelon', 'real baby', 'newborn', 'hurt', 'crying', 'danger', 'rescue', 'drown', 'falls off', 'bath', 'naked', 'beer', 'wine', 'vodka', 'gun', 'realistic', 'photo', 'raw photo'];
const LIMITS = { 'nap-time-pod': [20, 30], 'diaper-and-co': [20, 30], 'street-smalls': [12, 20], 'diaper-and-co-longform': [360, 480] };
const words = (s) => s.trim().split(/\s+/).filter(Boolean).length;
const files = readdirSync(join(ROOT, 'scripts')).filter((f) => /^abr-.*\.json$/.test(f)).sort();
let pass = 0; const keys = new Set(); const fails = [];
for (const f of files) {
  const s = JSON.parse(readFileSync(join(ROOT, 'scripts', f), 'utf8'));
  const errs = [];
  if (!validate(s)) for (const e of validate.errors) errs.push(`schema ${e.instancePath} ${e.message}`);
  if (f !== s.id + '.json') errs.push('filename != id');
  if (words(s.hook.text) > 8) errs.push('hook > 8 words');
  const heroes = s.beats.filter((b) => b.shot_type === 'hero_clip').length;
  if (heroes > 2) errs.push('hero_clip > 2');
  const sum = s.beats.reduce((a, b) => a + b.duration_s, 0);
  if (Math.abs(sum - s.duration_target_s) > 0.15 * s.duration_target_s) errs.push(`duration sum ${sum} vs ${s.duration_target_s}`);
  const [lo, hi] = LIMITS[s.series] || [12, 30];
  if (s.duration_target_s < lo || s.duration_target_s > hi) errs.push(`length ${s.duration_target_s} outside ${lo}-${hi}`);
  for (const b of s.beats) {
    const w = words(b.dialog);
    if (w / b.duration_s > 2.55) errs.push(`beat ${b.n} too fast ${(w / b.duration_s).toFixed(2)} w/s`);
    if ((b.speaker === 'none') !== (b.dialog === '')) errs.push(`beat ${b.n} speaker/dialog mismatch`);
    if (b.speaker !== 'none' && !s.voice[b.speaker]) errs.push(`beat ${b.n} speaker ${b.speaker} lacks voice`);
    if (b.speaker !== 'none' && b.speaker !== 'interviewer' && b.speaker !== 'narrator' && !s.cast.includes(b.speaker)) errs.push(`beat ${b.n} speaker not in cast`);
    for (const c of b.characters_in_shot) if (!s.cast.includes(c)) errs.push(`beat ${b.n} char ${c} not in cast`);
  }
  // hook within 1.5 s: beat 1 speaks on frame 1 and the hook text is on screen from frame 1
  const b1 = s.beats[0];
  if (!b1.dialog || b1.speaker === 'interviewer') errs.push('beat 1 must start speech by a cast member at t=0');
  if (!(b1.onscreen_text || '').trim()) errs.push('beat 1 lacks on-screen hook/question text');
  const blob = JSON.stringify([s.title, s.hook, s.beats.map((b) => [b.dialog, b.shot_prompt, b.onscreen_text]), s.description, s.hashtags, s.premise]).toLowerCase();
  for (const t of BANNED) if (blob.includes(t)) errs.push(`banned term "${t}"`);
  if (s.compliance.similarity_max > 0.3) errs.push(`similarity ${s.compliance.similarity_max}`);
  if (keys.has(s.premise_key)) errs.push('dup premise_key'); keys.add(s.premise_key);
  if (errs.length) fails.push(`${f}: ${errs.join('; ')}`); else pass++;
}
const series = {}; for (const f of files) { const s = JSON.parse(readFileSync(join(ROOT, 'scripts', f), 'utf8')); series[s.series] = (series[s.series] || 0) + 1; }
console.log(`PASS ${pass}/${files.length}`, JSON.stringify(series));
for (const x of fails) console.log('FAIL', x);
process.exit(fails.length ? 1 : 0);
