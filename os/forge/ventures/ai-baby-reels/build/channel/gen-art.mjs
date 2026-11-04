// Fetch raw art from Pollinations FLUX (free, no key). Output: channel/assets/raw/*.jpg
import { mkdirSync, writeFileSync, existsSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..', '..');
const out = join(root, 'channel', 'assets', 'raw');
mkdirSync(out, { recursive: true });

const STYLE = 'stylized 3D animated film style, soft global illumination, warm cinematic color grade, expressive cartoon proportions, clean background, not photorealistic';
const MARGOT = 'a toddler girl with two tiny dark pigtails on top of her head, big round tortoiseshell glasses, sleepy skeptical eyes, wearing an oversized mustard cardigan over a cream onesie, large studio headphones around her neck';
const BARRY = 'a chubby toddler boy with a single slicked-back tuft of light brown hair, round rosy cheeks, half-lidded unimpressed eyes, wearing a tiny navy pinstripe suit jacket over a white onesie, a red power tie, an oversized gold wristwatch';
const GUS = 'a cheerful bald toddler boy with one curl of black hair on his forehead, huge bright eyes, a wide gummy smile with two tiny teeth, wearing a blue-and-white striped onesie with a lanyard ID badge that says INTERN';
const LOLO = 'a toddler girl with a neat auburn bob haircut, a tiny pearl necklace, calm judgmental eyes, wearing a lavender blazer over a white onesie, holding a small clipboard';

const jobs = [
  { name: 'avatar', w: 1024, h: 1024, seed: 11,
    p: `${STYLE}, 1:1 square framing, centered close-up portrait of ${MARGOT}, seated at a podcast microphone, deep indigo and warm amber studio background with soft neon glow, shallow depth of field, premium, no text` },
  { name: 'banner', w: 1792, h: 1024, seed: 21,
    p: `${STYLE}, 16:9 widescreen framing, four toddler friends in a cozy dark indigo television studio lined up in a wide row: ${MARGOT}; ${BARRY}; ${GUS}; ${LOLO}. Wide empty dark space in the middle, characters spread to far left and far right edges, warm amber rim light, premium, no text` },
  { name: 'cover-pod', w: 1024, h: 1792, seed: 31,
    p: `${STYLE}, 9:16 vertical framing, ${MARGOT}, at a podcast microphone on a boom arm with a sippy cup, cozy podcast studio with acoustic foam, deep indigo and amber, premium, no text` },
  { name: 'cover-diaper', w: 1024, h: 1792, seed: 41,
    p: `${STYLE}, 9:16 vertical framing, ${BARRY}, sitting in a tiny leather executive chair in a corporate boardroom scaled for toddlers, holding a baby bottle like a coffee mug, pastel glass walls, premium, no text` },
  { name: 'cover-street', w: 1024, h: 1792, seed: 51,
    p: `${STYLE}, 9:16 vertical framing, ${GUS}, holding a plain foam microphone handed in from off-camera, sunny city sidewalk, adult legs as background blur, earnest expression, premium, no text` },
];

for (const j of jobs) {
  const f = join(out, `${j.name}.jpg`);
  if (existsSync(f)) { console.log('skip', j.name); continue; }
  const url = `https://image.pollinations.ai/prompt/${encodeURIComponent(j.p)}?width=${j.w}&height=${j.h}&model=flux&nologo=true&seed=${j.seed}`;
  let ok = false;
  for (let a = 1; a <= 3 && !ok; a++) {
    try {
      const r = await fetch(url, { signal: AbortSignal.timeout(180000) });
      const buf = Buffer.from(await r.arrayBuffer());
      if (r.ok && buf.length > 20000) { writeFileSync(f, buf); ok = true; console.log('ok', j.name, buf.length); }
      else console.log('bad', j.name, r.status, buf.length);
    } catch (e) { console.log('err', j.name, a, e.message); }
    if (!ok) await new Promise(r => setTimeout(r, 8000));
  }
}
