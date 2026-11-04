// Probe free image endpoints; save samples to a temp dir passed as argv[2].
import { writeFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';
const out = process.argv[2]; mkdirSync(out, { recursive: true });
const p = 'stylized 3D animated film style, soft global illumination, warm cinematic color grade, a chubby toddler boy with slicked-back light brown hair in a tiny navy pinstripe suit and red tie, clean dark indigo background, not photorealistic, no text';
const tries = [
  ['pol-flux', `https://image.pollinations.ai/prompt/${encodeURIComponent(p)}?width=1024&height=1024&model=flux&nologo=true&seed=7&enhance=false`],
  ['pol-turbo', `https://image.pollinations.ai/prompt/${encodeURIComponent(p)}?width=1024&height=1024&model=turbo&nologo=true&seed=7`],
  ['pol-gen', `https://gen.pollinations.ai/image/${encodeURIComponent(p)}?width=1024&height=1024&model=flux&seed=7`],
];
for (const [n, u] of tries) {
  const t = Date.now();
  try {
    const r = await fetch(u, { signal: AbortSignal.timeout(120000) });
    const b = Buffer.from(await r.arrayBuffer());
    console.log(n, r.status, r.headers.get('content-type'), b.length, Date.now() - t, 'ms');
    if (r.ok && b.length > 10000) writeFileSync(join(out, n + '.jpg'), b);
  } catch (e) { console.log(n, 'err', e.message); }
}
