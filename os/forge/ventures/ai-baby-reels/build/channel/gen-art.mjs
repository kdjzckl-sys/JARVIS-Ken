// Fetch raw character portraits from Pollinations FLUX (free, no key) -> channel/assets/raw/<id>-<seed>.jpg
// Free endpoint returns ~768px with a bottom-right watermark; compose.ps1 crops it out.
import { mkdirSync, writeFileSync, existsSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..', '..');
const out = join(root, 'channel', 'assets', 'raw');
mkdirSync(out, { recursive: true });

// Global style line + verbatim look prompts from contracts/characters.md
const STYLE = 'stylized 3D animated film style, soft global illumination, warm cinematic color grade, expressive cartoon proportions, clean background, not photorealistic';
const LOOK = {
  margot: 'a toddler girl with two tiny dark pigtails on top of her head, big round tortoiseshell glasses, sleepy skeptical eyes, wearing an oversized mustard cardigan over a cream onesie, large studio headphones around her neck',
  barry: 'a chubby toddler boy with a bare round head and two small wispy sandy-blond puffs of hair above his ears, round rosy cheeks, half-lidded unimpressed eyes, one raised eyebrow, wearing a deep teal chunky shawl-collar knit cardigan over an ivory collared romper with rolled sleeves, burnt orange suspenders, chestnut brown leather lace-up booties, an oversized gold wristwatch',
  gus: 'a cheerful bald toddler boy with one curl of black hair on his forehead, huge bright eyes, a wide gummy smile with two tiny teeth, wearing a blue-and-white striped onesie with a lanyard ID badge that says INTERN',
  lolo: 'a toddler girl with a neat auburn bob haircut, a tiny pearl necklace, calm judgmental eyes, wearing a lavender blazer over a white onesie, holding a small clipboard',
};
const BG = 'plain deep indigo studio background with a soft warm amber glow, centered portrait, character fills the frame, 3D render, smooth glossy cartoon skin, no text';
const seeds = (process.argv[2] || '1,2,3').split(',').map(Number);

for (const [id, look] of Object.entries(LOOK)) {
  for (const seed of seeds) {
    const f = join(out, `${id}-${seed}.jpg`);
    if (existsSync(f)) { console.log('skip', f); continue; }
    const p = `${STYLE}, ${look}, ${BG}`;
    const url = `https://image.pollinations.ai/prompt/${encodeURIComponent(p)}?width=1024&height=1024&model=flux&nologo=true&seed=${seed}`;
    for (let a = 1; a <= 3; a++) {
      try {
        const r = await fetch(url, { signal: AbortSignal.timeout(120000) });
        const buf = Buffer.from(await r.arrayBuffer());
        if (r.ok && buf.length > 20000) { writeFileSync(f, buf); console.log('ok', id, seed, buf.length); break; }
        console.log('bad', id, seed, r.status);
      } catch (e) { console.log('err', id, seed, e.message); }
      await new Promise(r => setTimeout(r, 6000));
    }
  }
}
