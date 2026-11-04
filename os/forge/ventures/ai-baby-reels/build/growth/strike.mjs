// Record a strike / restriction / demonetization notice: pauses that platform the same day (queue.md section 5).
// Usage: node strike.mjs --platform youtube|instagram|facebook|tiktok --note "text" [--root DIR] [--now ISO]
// Writes queue/PAUSE.<platform> (empty file), appends analytics/strikes.log (JSONL) and a line in analytics/recommendations.md.
import fs from 'node:fs';
import path from 'node:path';
import { parseArgs, nowFrom, toET, etDay, PLATFORMS, writeAtomic } from './lib.mjs';

const args = parseArgs(process.argv.slice(2));
const plat = args.platform;
if (!PLATFORMS.includes(plat) || typeof args.note !== 'string') {
  console.error('usage: node strike.mjs --platform <youtube|instagram|facebook|tiktok> --note "..." [--root DIR]');
  process.exit(2);
}
const now = nowFrom(args);
const entry = { at: toET(now), day: etDay(now), platform: plat, note: args.note.slice(0, 500) };
fs.mkdirSync(path.join(args.root, 'queue'), { recursive: true });
fs.mkdirSync(path.join(args.root, 'analytics'), { recursive: true });
writeAtomic(path.join(args.root, 'queue', `PAUSE.${plat}`), '');
fs.appendFileSync(path.join(args.root, 'analytics', 'strikes.log'), JSON.stringify(entry) + '\n');
const rec = path.join(args.root, 'analytics', 'recommendations.md');
let txt = ''; try { txt = fs.readFileSync(rec, 'utf8'); } catch { /* new */ }
if (!txt.includes('## Strike log')) txt += `${txt && !txt.endsWith('\n') ? '\n' : ''}\n## Strike log\n\n`;
txt = txt.replace('None recorded.\n', '');
writeAtomic(rec, txt.replace(/\n*$/, '\n') + `- ${entry.at} ${plat} PAUSED: ${entry.note}\n`);
console.log(JSON.stringify({ paused: plat, file: `queue/PAUSE.${plat}`, ...entry }));
